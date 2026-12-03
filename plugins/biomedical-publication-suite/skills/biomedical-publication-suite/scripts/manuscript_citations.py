#!/usr/bin/env python3
"""Inventory visible citation candidates for a local, read-only manuscript audit."""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass, field
from pathlib import Path


NUMBER = r"[1-9][0-9]{0,4}"
GROUP = rf"{NUMBER}(?:\s*[-–—]\s*{NUMBER})?(?:\s*[,;]\s*{NUMBER}(?:\s*[-–—]\s*{NUMBER})?)*"
BRACKETS = re.compile(rf"\[\s*{GROUP}\s*\]")
REFERENCE_TITLE = re.compile(r"(?:references(?: cited)?|bibliography|literature cited)", re.I)
BACK_MATTER = re.compile(r"(?:figure (?:legends|captions)|tables|acknowledg[e]?ments|appendix(?: [A-Z0-9]+)?|supplement(?:ary|al)?(?: (?:material[s]?|information|appendix))?)", re.I)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SKIP_WORD = {W + tag for tag in ("del", "moveFrom", "drawing", "pict", "txbxContent", "object")}
SKIP_WORD.add("{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent")
MARKDOWN_INLINE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)|(?<!\\)<!--")


def numbers(marker):
    """Expand a numeric marker conservatively. Unusual ranges keep their raw text."""
    value = marker.strip().strip("[]()").strip()
    if not re.fullmatch(GROUP, value):
        return []
    result = []
    for part in re.split(r"[,;]", value):
        bounds = [int(item) for item in re.split(r"[-–—]", part)]
        if len(bounds) == 1:
            result.append(bounds[0])
        elif 0 <= bounds[1] - bounds[0] <= 1000:
            result.extend(range(bounds[0], bounds[1] + 1))
        else:
            return []
    return result


@dataclass
class Block:
    location: str
    text: str
    heading_level: int = 0
    # Spans are Word field results, ambiguous superscripts or excluded material.
    spans: list[tuple[int, int, str]] = field(default_factory=list)
    in_table: bool = False


def markdown_line(line, in_comment):
    """Mask comments without moving source columns, and locate simple inline code."""
    visible = list(line)
    excluded = []
    cursor = 0
    while cursor < len(line):
        if in_comment:
            start = cursor
        else:
            match = MARKDOWN_INLINE.search(line, cursor)
            if not match:
                break
            if match[1]:
                excluded.append((match.start(), match.end(), "exclude"))
                cursor = match.end()
                continue
            start, cursor = match.span()
        end = line.find("-->", cursor)
        in_comment = end == -1
        cursor = len(line) if in_comment else end + 3
        visible[start:cursor] = " " * (cursor - start)
    return "".join(visible), excluded, in_comment


def markdown_blocks(path):
    fence = ""
    in_comment = False
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        stripped = line.strip()
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", stripped):
                fence = ""
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening and not in_comment:
            fence = opening[1]
            continue
        line, excluded, in_comment = markdown_line(line, in_comment)
        # A footnote definition can contain visible prose and citations.
        if re.match(r"^\s*\[(?!\^)[^\]]+\]:\s", line):
            continue
        heading = re.match(r"^ {0,3}(#{1,6})\s+", line)
        yield Block(f"line {number}", line, len(heading[1]) if heading else 0, excluded)


@dataclass(eq=False)
class WordField:
    instruction: str = ""
    result: bool = False
    kind: str = ""
    displayed: bool = False


def field_kind(instruction):
    command = instruction.lstrip().upper()
    if re.match(r"(?:ADDIN\s+(?:ZOTERO_BIBL|EN\.REFLIST)|BIBLIOGRAPHY)\b", command):
        return "exclude"
    if re.match(r"(?:ADDIN\s+(?:ZOTERO_ITEM|CSL_CITATION|EN\.CITE(?:\.DATA)?)|CITATION)\b", command):
        return "word_field"
    return ""


def word_block(paragraph, location, stack, in_table):
    pieces, tagged = [], []
    offset = 0

    def close_field():
        item = stack.pop()
        if (item.kind or field_kind(item.instruction)) == "word_field" and not item.displayed:
            tagged.append((offset, offset, "word_field_no_display", item))

    def read(node, superscript=False, hidden=False):
        nonlocal offset
        if node.tag in SKIP_WORD:
            return
        if node.tag == W + "fldSimple":
            kind = field_kind(node.get(W + "instr", ""))
            stack.append(WordField(result=True, kind=kind))
            for child in node:
                read(child, superscript, hidden)
            close_field()
            return
        if node.tag == W + "fldChar":
            action = node.get(W + "fldCharType")
            if action == "begin":
                stack.append(WordField())
            elif action == "separate" and stack:
                stack[-1].kind = field_kind(stack[-1].instruction)
                stack[-1].result = True
            elif action == "end" and stack:
                close_field()
            return
        if node.tag == W + "instrText":
            if stack and not stack[-1].result:
                # Only the command prefix is used. Embedded library metadata is private.
                stack[-1].instruction = (stack[-1].instruction + (node.text or ""))[:128]
            return
        if node.tag == W + "r":
            alignment = node.find(W + "rPr/" + W + "vertAlign")
            superscript = alignment is not None and alignment.get(W + "val") == "superscript"
            vanish = node.find(W + "rPr/" + W + "vanish")
            hidden = vanish is not None and vanish.get(W + "val", "on") not in {"off", "false", "0"}
        if node.tag in {W + "t", W + "tab", W + "br", W + "cr"}:
            if any(not item.result for item in stack):
                return
            value = (node.text or "") if node.tag == W + "t" else ("\t" if node.tag == W + "tab" else "\n")
            # Enclosing fields own their complete displayed result, including nested runs.
            if value:
                for item in stack:
                    item.displayed = True
            # Hidden results still close normally and do not represent a missing field result.
            if hidden:
                return
            owner = next((item for item in stack if item.kind), None)
            kind = owner.kind if owner else ("superscript" if superscript else "")
            if kind and value:
                if tagged and tagged[-1][1:] == (offset, kind, owner):
                    start, _, _, _ = tagged.pop()
                else:
                    start = offset
                tagged.append((start, offset + len(value), kind, owner))
            offset += len(value)
            pieces.append(value)
            return
        for child in node:
            read(child, superscript, hidden)

    read(paragraph)
    style = paragraph.find(W + "pPr/" + W + "pStyle")
    style_name = (style.get(W + "val") or "") if style is not None else ""
    heading = re.fullmatch(r"Heading\s*([1-9])", style_name, re.I)
    return Block(location, "".join(pieces), int(heading[1]) if heading else 0,
                 [(a, b, kind) for a, b, kind, _ in tagged], in_table)


def word_blocks(path):
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    body = root.find(W + "body")
    if body is None:
        raise ValueError("unrecognized Word document namespace or missing document body")
    stack = []
    paragraph_number = table_number = 0

    def visit(node, where=""):
        nonlocal paragraph_number, table_number
        if node.tag in SKIP_WORD:
            return
        if node.tag == W + "p":
            paragraph_number += 1
            location = f"paragraph {paragraph_number}" + (f", {where}" if where else "")
            yield word_block(node, location, stack, in_table=bool(where))
            return
        if node.tag == W + "tbl":
            table_number += 1
            where = f"table {table_number}"
        row = cell = 0
        for child in node:
            child_where = where
            if child.tag == W + "tr":
                row += 1
                child_where = f"{where}, row {row}"
            elif child.tag == W + "tc":
                cell += 1
                child_where = f"{where}, cell {cell}"
            yield from visit(child, child_where)

    yield from visit(body)
    if stack:
        raise ValueError("unterminated Word field in document body; inspect the rendered copy")


def find_markers(block):
    hits = []
    occupied = []
    for start, end, kind in block.spans:
        if kind == "superscript" and not numbers(block.text[start:end]):
            continue
        occupied.append((start, end))
        if kind != "exclude":
            hits.append((start, end, kind))
    for match in BRACKETS.finditer(block.text):
        if not any(start < match.end() and match.start() < end for start, end in occupied):
            hits.append((match.start(), match.end(), "numeric_bracket"))
    return sorted(hits)


def inventory(path, context=False):
    suffix = path.suffix.lower()
    if suffix not in {".md", ".markdown", ".docx"}:
        raise ValueError("use a Markdown or DOCX input; inspect the rendered PDF separately")
    blocks = word_blocks(path) if suffix == ".docx" else markdown_blocks(path)
    candidates, skipped = [], 0
    reference_level = None
    for block in blocks:
        title = block.text.strip()
        if block.heading_level and suffix != ".docx":
            title = title.lstrip("#").strip().rstrip("#").strip()
        if not block.in_table and REFERENCE_TITLE.fullmatch(title):
            reference_level = block.heading_level or 9
            continue
        if reference_level is not None:
            if not block.in_table and ((block.heading_level and block.heading_level <= reference_level)
                                       or BACK_MATTER.fullmatch(title)):
                reference_level = None
            else:
                skipped += bool(title)
                continue
        for start, end, kind in find_markers(block):
            marker = block.text[start:end]
            hit = {"location": block.location, "column": start + 1, "marker": marker,
                   "kind": kind, "numbers": numbers(marker)}
            if context:
                hit["context"] = block.text
            candidates.append(hit)
    scope = ("One candidate per visible marker or recognized Word citation field. A grouped marker "
             "counts once and a repeated use counts again. Reconcile candidates with the reader copy. "
             "Numeric brackets and especially unfielded superscripts can be ordinary numbers. "
             "Inspect unmarked bibliography boundaries, unfielded author–date and parenthesized citations, "
             "other conventions, uncited claims and attribution against the manuscript.")
    if suffix == ".docx":
        scope += (" Scans main-body paragraphs, captions and table cells, omitting explicitly hidden runs. "
                  "Check style-dependent visibility against the render. Inspect notes, headers, "
                  "footers, embedded figures/text boxes, tracked changes and any unrecognized fields separately.")
    else:
        scope += (" Scans Markdown source lines, including footnote text and excluding "
                  "HTML comments, fenced code, simple inline code and link definitions. "
                  "Review Pandoc keys and LaTeX citations separately.")
    return {"scope": scope, "bibliography_blocks_skipped": skipped, "candidate_count": len(candidates),
            "candidates": candidates}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--context", action="store_true", help="also print the manuscript paragraph or line for each candidate")
    args = parser.parse_args()
    try:
        report = inventory(args.manuscript, args.context)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        parser.exit(1, f"Cannot inventory manuscript: {exc}\n")
    json.dump(report, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
