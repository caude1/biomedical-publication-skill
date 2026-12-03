import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile


SCRIPT = Path(__file__).resolve().parents[1] / "skills/biomedical-publication-suite/scripts/source_readback.py"


class SourceReadbackTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)

    def run_helper(self, name, *args, ok=True):
        run = subprocess.run([sys.executable, str(SCRIPT), str(self.directory / name), *args],
                             capture_output=True, text=True)
        if ok:
            self.assertEqual(run.returncode, 0, run.stderr)
            return json.loads(run.stdout)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(run.stdout, "")
        self.assertNotIn("Traceback", run.stderr)
        return run.stderr

    def test_text_round_trip_and_source_version_changes(self):
        data = b"heading\r\nAcross all referrals\r\nraw result"
        path = self.directory / "source.md"
        path.write_bytes(data)
        first = self.run_helper(path.name, "--lines", "2", "3")
        self.assertEqual(first["text"], "Across all referrals\r\nraw result")
        self.assertEqual(first["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(first, self.run_helper(path.name, "--lines", "2", "3",
                                               "--expect-sha256", first["sha256"]))
        path.write_bytes(data.replace(b"all", b"booked"))
        error = self.run_helper(path.name, "--lines", "2", "3",
                                "--expect-sha256", first["sha256"], ok=False)
        self.assertIn("SHA-256", error)
        self.run_helper(path.name, "--lines", "2", "4", ok=False)

    def test_delimited_uses_record_locations_and_preserves_strings(self):
        path = self.directory / "results.csv"
        path.write_bytes(b'group,"adjusted, risk"\r\n"all\r\nreferrals",0.040\r\nsubset,\r\n')
        result = self.run_helper(path.name, "--cell", "b2")
        self.assertEqual(result["selected"], {"address": "B2", "value": "0.040"})
        self.assertEqual(result["column_context"]["value"], "adjusted, risk")
        self.assertEqual(result["first_cell_in_row"]["value"], "all\r\nreferrals")
        self.assertEqual(self.run_helper(path.name, "--cell", "B3")["selected"]["value"], "")
        self.run_helper(path.name, "--cell", "C3", ok=False)
        self.run_helper(path.name, "--cell", "B4", ok=False)
        self.run_helper(path.name, "--cell", "A0", ok=False)
        self.run_helper(path.name, "--cell", "A2", "--sheet", "Sheet1", ok=False)

    def test_tsv_with_nonfirst_header(self):
        path = self.directory / "results.tsv"
        path.write_text("Summary\ncohort\trisk\nfull\t0\n", encoding="utf-8")
        result = self.run_helper(path.name, "--cell", "B3", "--header-row", "2")
        self.assertEqual(result["selected"]["value"], "0")
        self.assertEqual(result["column_context"], {"address": "B2", "value": "risk"})

    @unittest.skipUnless(importlib.util.find_spec("openpyxl"), "optional XLSX dependency")
    def test_xlsx_preserves_sheet_context_formula_and_stored_cache(self):
        from openpyxl import Workbook

        book = Workbook()
        book.active.title = "All"
        book.active["B3"] = 80
        adjusted = book.create_sheet("Adjusted")
        adjusted["B2"] = "estimated percentage"
        adjusted["A3"] = "all referrals"
        adjusted["B3"] = "=40/100"
        adjusted["B3"].number_format = "0%"
        original = io.BytesIO()
        book.save(original)
        book.close()
        path = self.directory / "data.xlsx"
        path.write_bytes(original.getvalue())
        result = self.run_helper(path.name, "--sheet", "Adjusted", "--cell", "B3", "--header-row", "2")
        self.assertEqual(result["selected"]["value"], "=40/100")
        self.assertEqual(result["selected"]["number_format"], "0%")
        self.assertIsNone(result["selected"]["cached_value"])
        self.assertEqual(result["column_context"]["value"], "estimated percentage")
        self.assertEqual(result["first_cell_in_row"]["value"], "all referrals")
        self.run_helper(path.name, "--sheet", "Missing", "--cell", "B3", ok=False)
        self.run_helper(path.name, "--sheet", "All", "--cell", "B4", ok=False)

        # Supply a cached result without calculating the formula.
        with ZipFile(original) as source, ZipFile(path, "w") as target:
            for member in source.infolist():
                contents = source.read(member)
                if member.filename == "xl/worksheets/sheet2.xml":
                    sheet = ET.fromstring(contents)
                    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
                    cached = sheet.find(".//x:c[@r='B3']/x:v", ns)
                    self.assertIsNotNone(cached)
                    cached.text = "0.39"
                    contents = ET.tostring(sheet, encoding="utf-8")
                target.writestr(member, contents)
        reread = self.run_helper(path.name, "--sheet", "Adjusted", "--cell", "B3")
        self.assertEqual(reread["selected"]["cached_value"], 0.39)
        self.assertEqual(reread["selected"]["value"], "=40/100")
        self.assertNotEqual(reread["sha256"], result["sha256"])


if __name__ == "__main__":
    unittest.main()
