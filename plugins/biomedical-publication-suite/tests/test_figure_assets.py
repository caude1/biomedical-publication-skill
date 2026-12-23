"""Mechanical checks of the synthetic scientific figures, independent of design review."""
import csv
import math
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "skills/biomedical-publication-suite/assets"
EXAMPLES = ["figure-example", "forest-example", "patient-example", "recovery-example", "recovery-compact"]


def rows(name):
    with (ASSETS / f"{name}.csv").open(encoding="utf-8") as source:
        return list(csv.DictReader(source))


def text_in_pdf(name, directory=ASSETS):
    text = subprocess.check_output(["pdftotext", "-layout", directory / f"{name}.pdf", "-"])
    return " ".join(text.decode().split())


class FigureAssets(unittest.TestCase):
    def test_preview_widths(self):
        for name in EXAMPLES:
            with self.subTest(name=name):
                header = (ASSETS / f"{name}.png").read_bytes()[:24]
                self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
                width, height = struct.unpack(">II", header[16:24])
                self.assertEqual(width, 1050 if name == "recovery-compact" else 2100)
                self.assertGreater(height, 0)

    def test_linked_rows_and_assays(self):
        patients = rows("patient-example")
        self.assertEqual(len({p["patient_id"] for p in patients}), len(patients))
        self.assertEqual(sum(p["endpoint"] == "Recurrence" for p in patients), 6)
        self.assertEqual(sum(p["endpoint"] == "Censored" for p in patients), 8)
        assays = [p[m] for p in patients for m in ["M1", "M2", "M3", "M4"]]
        self.assertEqual([assays.count(a) for a in ["Positive", "Negative", "Unassayed"]], [15, 36, 5])

    def test_same_model_contrasts(self):
        # These particular synthetic means and differences come from one model.
        source = rows("recovery-example")
        means = {(r["week"], r["series"]): int(r["metres"]) for r in source}
        for week in ("2", "6", "12", "18", "24"):
            self.assertEqual(means[week, "Supervised"] - means[week, "Home"],
                             means[week, "Supervised minus home"])

    @unittest.skipUnless(shutil.which("pdftotext"), "Poppler required")
    def test_published_numbers(self):
        for name in ("recovery-example", "recovery-compact"):
            self.assertIn("36 m (15 to 57)", text_in_pdf(name))
        self.assertIn("10 m (−13 to 33)", text_in_pdf("recovery-example"))
        self.assertIn("Telephone (n = 150)", text_in_pdf("figure-example"))
        self.assertIn("Portal (n = 200)", text_in_pdf("figure-example"))
        forest = text_in_pdf("forest-example")
        for row in rows("forest-example"):
            a, n, b, m = [int(row[key]) for key in ("missed_low", "total_low", "missed_high", "total_high")]
            ratio = (a / (n - a)) / (b / (m - b))
            half = 1.95996398454 * math.sqrt(1/a + 1/(n-a) + 1/b + 1/(m-b))
            self.assertIn(f"{ratio:.2f} ({ratio * math.exp(-half):.2f}–{ratio * math.exp(half):.2f})", forest)

    @unittest.skipUnless(shutil.which("Rscript"), "Rscript required")
    def test_render_and_reverse_input_order(self):
        deps = 'quit(status=as.integer(!(capabilities("cairo") && requireNamespace("ragg", quietly=TRUE) && requireNamespace("ggplot2", quietly=TRUE) && packageVersion("ggplot2") >= "3.5.0")))'
        if subprocess.run(["Rscript", "--vanilla", "-e", deps]).returncode:
            self.skipTest("R examples require ragg, ggplot2 >= 3.5 and Cairo")
        with tempfile.TemporaryDirectory(prefix="figure render ") as folder:
            root = Path(folder)
            for path in ASSETS.iterdir():
                if path.suffix in (".csv", ".R"):
                    shutil.copy(path, root)
            for script in sorted(root.glob("*.R")):
                subprocess.run(["Rscript", "--vanilla", script], cwd=root, check=True)
            for name in EXAMPLES:
                self.assertTrue((root / f"{name}.pdf").read_bytes().startswith(b"%PDF"))
            if shutil.which("pdftotext"):
                self.assertIn("36 m (15 to 57)", text_in_pdf("recovery-compact", root))
            # Compare renders made with the same fonts and packages in this run.
            for table in sorted(root.glob("*.csv")):
                plot = table.with_suffix(".png")
                before = plot.read_bytes()
                plot.unlink()
                header, *records = table.read_text().splitlines()
                table.write_text("\n".join([header, *reversed(records)]) + "\n")
                subprocess.run(["Rscript", "--vanilla", table.with_suffix(".R")], cwd=root, check=True)
                self.assertEqual(plot.read_bytes(), before, table.name)


if __name__ == "__main__":
    unittest.main()
