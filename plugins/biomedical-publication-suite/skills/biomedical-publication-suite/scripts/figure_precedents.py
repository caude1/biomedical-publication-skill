#!/usr/bin/env python3
"""Find metadata for possible figure precedents in the CNS Paper Figure Gallery."""
import argparse
import json
import re
import urllib.request
from http.client import HTTPException
from pathlib import Path

GALLERY = "https://daydayup-xq.github.io/cns-paper-figure-gallery/"
SEARCH = GALLERY + "api/v1/search/"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MAX_BYTES = 2_000_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Gallery redirected the request. No redirect was followed.")


def read_json(stream):
    data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Gallery JSON exceeds the size limit.")
    doc = json.loads(data)
    if not isinstance(doc, dict):
        raise ValueError("Expected a gallery JSON object.")
    return doc


def fetch(filename):
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(SEARCH + filename, timeout=12) as stream:
        return read_json(stream)


def get_topics():
    rows = fetch("topics.json").get("topics")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Missing gallery topic index.")
    topics = {}
    for row in rows:
        slug = row.get("slug") if isinstance(row, dict) else None
        if not isinstance(slug, str) or not SLUG.fullmatch(slug):
            raise ValueError("Invalid gallery topic.")
        topics[slug] = {k: row.get(k) for k in ("slug", "label", "total", "hero", "results")}
    return topics


def candidate(row):
    if not isinstance(row, dict) or row.get("sec") not in ("hero", "results"):
        raise ValueError("Invalid gallery figure record or section.")
    for field in ("title", "doi", "fig", "j", "pat", "cap", "page"):
        if row.get(field) is not None and not isinstance(row[field], str):
            raise ValueError(f"Invalid figure metadata in {field}.")
    if row.get("y") is not None and type(row["y"]) is not int:
        raise ValueError("Invalid figure year.")
    tags = row.get("tags")
    if tags is not None and (not isinstance(tags, list) or not all(isinstance(t, str) for t in tags)):
        raise ValueError("Expected a list of figure tags.")
    palette = row.get("pal")
    if palette is not None and (not isinstance(palette, list) or not all(
        isinstance(c, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", c) for c in palette
    )):
        palette = None

    page = row.get("page") or ""
    if not re.fullmatch(re.escape(GALLERY) + r"#fig=[a-zA-Z0-9_.-]+", page):
        page = None
    return {
        "paper": row.get("title"), "doi": row.get("doi"), "gallery": page,
        "figure": row.get("fig"), "year": row.get("y"), "journal": row.get("j"),
        "section": row["sec"], "type": row.get("pat"), "tags": tags,
        "caption_excerpt": row.get("cap"), "gallery_palette": palette,
    }


def shortlist(doc, args):
    topic = doc.get("topic")
    rows = doc.get("items")
    if not isinstance(topic, str) or not SLUG.fullmatch(topic) or not isinstance(rows, list):
        raise ValueError("Expected a gallery topic file with an items array.")
    if args.topic and topic != args.topic:
        raise ValueError("The gallery returned a different topic.")

    if doc.get("returned", len(rows)) != len(rows):
        raise ValueError("Incomplete gallery topic file.")

    counts = {
        "both": doc.get("total_matches"),
        "hero": doc.get("hero_matches"),
        "results": doc.get("result_matches"),
    }
    total = counts["both"]
    for section, count in counts.items():
        if count is not None and (type(count) is not int or count < 0):
            raise ValueError(f"Invalid count for {section}.")
    if total is not None and total < len(rows):
        raise ValueError("Inconsistent topic count.")

    # Keep the gallery's order within each group. Show one figure per paper first.
    seen = set()
    first, extra = [], []
    for row in rows:
        item = candidate(row)
        if args.section != "both" and item["section"] != args.section:
            continue
        # Every page URL contains the same gallery name, which would cause false matches.
        if args.contains and not any(
            args.contains in str(value).casefold()
            for key, value in item.items() if key != "gallery" and value
        ):
            continue
        paper = (item["doi"] or item["paper"] or "").strip().casefold()
        if paper and paper in seen:
            extra.append(item)
        else:
            first.append(item)
            seen.add(paper)

    items = (first + extra)[:args.limit or 5]
    return {
        "scope": "Gallery metadata only. No images inspected. Filters apply only to the supplied sample.",
        "topic": topic, "section": args.section,
        "coverage": {
            "topic_matches": total, "section_matches": counts[args.section],
            "sample_size": len(rows), "sample_capped": len(rows) < total if total is not None else None,
            "sample_matches": len(first) + len(extra), "shown": len(items),
        },
        "items": items,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--list-topics", action="store_true", help="List public topic slugs and counts.")
    source.add_argument("--topic", help="Public topic slug, e.g. clinical, survival, heatmap, brain.")
    source.add_argument("--input", type=Path, help="Read a saved topic JSON file entirely offline.")
    parser.add_argument("--section", choices=("hero", "results", "both"), default="both")
    parser.add_argument("--contains", type=str.casefold, help="Filter metadata locally by literal substring.")
    parser.add_argument("--limit", type=int, help="Maximum figures (default 5) or topics (default all).")
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.topic is not None and not SLUG.fullmatch(args.topic):
        parser.error("use a public slug from --list-topics")
    if args.list_topics and args.section != "both":
        parser.error("--section applies to figures only")

    try:
        if args.input is not None:
            with args.input.open("rb") as stream:
                doc = read_json(stream)
        else:
            topics = get_topics()
            if args.list_topics:
                rows = [
                    row for row in topics.values()
                    if not args.contains or args.contains in f"{row['slug']} {row['label']}".casefold()
                ]
                print(json.dumps(rows[:args.limit], indent=2, ensure_ascii=False))
                return
            if args.topic not in topics:
                parser.error("unknown public topic, see --list-topics")
            # Only a confirmed public slug can enter a request. Ignore URLs in the index.
            doc = fetch(f"topics/{args.topic}.json")
        print(json.dumps(shortlist(doc, args), indent=2, ensure_ascii=False))
    except (OSError, HTTPException, ValueError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
