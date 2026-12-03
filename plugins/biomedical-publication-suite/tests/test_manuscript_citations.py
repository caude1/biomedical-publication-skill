import importlib.util
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


SCRIPT = Path(__file__).resolve().parents[1] / "skills/biomedical-publication-suite/scripts/manuscript_citations.py"
SPEC = importlib.util.spec_from_file_location("manuscript_citations", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = module
SPEC.loader.exec_module(module)

NAMESPACE = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def run(text, superscript=False):
    align = '<w:rPr><w:vertAlign w:val="superscript"/></w:rPr>' if superscript else ""
    return f"<w:r>{align}<w:t>{escape(text)}</w:t></w:r>"


def paragraph(content, heading=0):
    style = f'<w:pPr><w:pStyle w:val="Heading{heading}"/></w:pPr>' if heading else ""
    return f"<w:p>{style}{content}</w:p>"


def field_char(action):
    return f'<w:r><w:fldChar w:fldCharType="{action}"/></w:r>'


def word_fixture(path, content):
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", f'<w:document xmlns:w="{NAMESPACE}"><w:body>{content}</w:body></w:document>')


class ManuscriptCitationTests(unittest.TestCase):
    def test_md_occurrences_clustering_and_scoped_bibliography(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.md"
            path.write_text("A [2, 4–6]. Also [2].\n## References\n[2] Author\n### Articles\n[4] Author\n"
                            "## Appendix\n| Measure | Source [2] |\n```\nexample [1]\n```\n`[1]` and [3].\n")
            report = module.inventory(path)
        self.assertEqual(report["candidate_count"], 4)
        self.assertEqual([x["numbers"] for x in report["candidates"]], [[2, 4, 5, 6], [2], [2], [3]])
        self.assertEqual([x["location"] for x in report["candidates"]], ["line 1", "line 1", "line 7", "line 11"])
        self.assertEqual(report["candidates"][0]["column"], 3)
        self.assertEqual(report["bibliography_blocks_skipped"], 3)
        self.assertNotIn("context", report["candidates"][0])

    def test_docx_nested_split_field_repeated_plain_citations_and_captions(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            start = field_char("begin")
            instruction = "<w:r><w:instrText> ADDIN ZOT</w:instrText></w:r><w:r><w:instrText>ERO_ITEM PRIVATE_LIBRARY_DATA</w:instrText></w:r>"
            nested = '<w:fldSimple w:instr="HYPERLINK url">' + run("2") + "</w:fldSimple>"
            scoped_field = start + instruction + field_char("separate") + run("[1, ") + nested + run("]") + field_char("end")
            content = paragraph(run("Prior reports ") + scoped_field + run(" support [2]."))
            table = "<w:tbl><w:tr><w:tc>" + paragraph(run("Smith [2]")) + "</w:tc></w:tr></w:tbl>"
            content += table + paragraph(run("References"), 2) + paragraph(run("[2] Author"))
            content += paragraph(run("Figure legends"), 2) + paragraph(run("Figure 1. Cohort [3]."))
            word_fixture(path, content)
            report = module.inventory(path, context=True)
            self.assertNotIn("PRIVATE_LIBRARY_DATA", str(report))
        hits = report["candidates"]
        self.assertEqual([(x["kind"], x["marker"]) for x in hits], [("word_field", "[1, 2]"),
                         ("numeric_bracket", "[2]"), ("numeric_bracket", "[2]"), ("numeric_bracket", "[3]")])
        self.assertEqual(hits[0]["context"], "Prior reports [1, 2] support [2].")
        self.assertIn("table 1, row 1, cell 1", hits[2]["location"])

    def test_markdown_footnote_citations_and_hidden_draft_comments(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.md"
            lines = ["A claim.[^detail]", "[^detail]: The earlier estimate [4] applied to adults.",
                     "Estimate <!-- PRIVATE [7] --> [2]. <!-- PRIVATE",
                     "```", "PRIVATE [8] --> Final [3].", "Literal `<!--` and [5].",
                     "[link]: https://example.org/ignored/[6]"]
            path.write_text("\n".join(lines))
            report = module.inventory(path, context=True)
        self.assertEqual([hit["marker"] for hit in report["candidates"]], ["[4]", "[2]", "[3]", "[5]"])
        self.assertEqual(report["candidates"][1]["column"], lines[2].index("[2]") + 1)
        self.assertNotIn("PRIVATE", str(report))

    def test_hidden_word_runs_exclude_text_but_preserve_field_boundaries(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            hidden = '<w:r><w:rPr><w:vanish/></w:rPr>'
            visible = '<w:r><w:rPr><w:vanish w:val="0"/></w:rPr><w:t>[3]</w:t></w:r>'
            content = run("A [1]. ") + hidden + "<w:t>PRIVATE [8]</w:t></w:r>"
            # Field markers can be hidden independently of their displayed result.
            content += hidden + '<w:fldChar w:fldCharType="begin"/></w:r>'
            content += '<w:r><w:instrText>CITATION tag</w:instrText></w:r>' + field_char("separate")
            content += run("[2]") + hidden + '<w:fldChar w:fldCharType="end"/></w:r>' + visible
            content += '<w:fldSimple w:instr="CITATION hidden">' + hidden + "<w:t>[9]</w:t></w:r></w:fldSimple>"
            word_fixture(path, paragraph(content))
            report = module.inventory(path, context=True)
        self.assertEqual([(hit["kind"], hit["marker"]) for hit in report["candidates"]],
                         [("numeric_bracket", "[1]"), ("word_field", "[2]"), ("numeric_bracket", "[3]")])
        self.assertEqual(report["candidates"][0]["context"], "A [1]. [2][3]")

    def test_word_table_cells_do_not_set_or_end_bibliography_boundaries(self):
        def table(*cells):
            return "<w:tbl><w:tr>" + "".join("<w:tc>" + paragraph(run(cell)) + "</w:tc>"
                                              for cell in cells) + "</w:tr></w:tbl>"

        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            body = table("References", "[2]") + paragraph(run("Observed elsewhere [3]."))
            bibliography = paragraph(run("References")) + table("Tables", "[7] Reference entry")
            appendix = paragraph(run("Appendix A")) + paragraph(run("Additional data [4]."))
            word_fixture(path, body + bibliography + appendix)
            report = module.inventory(path)
        self.assertEqual([hit["marker"] for hit in report["candidates"]], ["[2]", "[3]", "[4]"])

    def test_docx_excludes_multiblock_bibliography_field_and_deleted_text(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            code = field_char("begin") + "<w:r><w:instrText>ADDIN ZOTERO_BIBL</w:instrText></w:r>" + field_char("separate")
            content = paragraph(code + run("[1] First")) + paragraph(run("[2] Second") + field_char("end"))
            content += paragraph("<w:del>" + run("[3]") + "</w:del>" + run("As reported") + run("1–3", True))
            word_fixture(path, content)
            report = module.inventory(path)
        self.assertEqual([(x["kind"], x["numbers"]) for x in report["candidates"]], [("superscript", [1, 2, 3])])

    def test_docx_adjacent_author_date_fields_and_split_bracket_runs(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            field = '<w:fldSimple w:instr="CITATION tag">' + run("(Lee, 2020)") + "</w:fldSimple>"
            word_fixture(path, paragraph(field + field + run(" [") + run("3]")))
            report = module.inventory(path)
        self.assertEqual([x["marker"] for x in report["candidates"]], ["(Lee, 2020)", "(Lee, 2020)", "[3]"])
        self.assertEqual(report["candidates"][0]["numbers"], [])

    def test_empty_citation_field_and_later_section_after_unstyled_bibliography(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.docx"
            empty_field = field_char("begin") + "<w:r><w:instrText>CITATION SecretKey</w:instrText></w:r>" + field_char("end")
            word_fixture(path, paragraph(run("References")) + paragraph(run("[3] Author")) +
                         paragraph(run("Further analyses"), 2) + paragraph(run("Unavailable citation") + empty_field))
            report = module.inventory(path)
        self.assertEqual([x["kind"] for x in report["candidates"]], ["word_field_no_display"])
        self.assertNotIn("SecretKey", str(report))

    def test_pdf_and_corrupt_docx_are_not_empty_successes(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.pdf"
            path.write_bytes(b"%PDF-1.6")
            with self.assertRaises(ValueError):
                module.inventory(path)
            docx = path.with_suffix(".docx")
            word_fixture(docx, paragraph(field_char("begin") + run("hidden")))
            with self.assertRaisesRegex(ValueError, "unterminated"):
                module.inventory(docx)


if __name__ == "__main__":
    unittest.main()
