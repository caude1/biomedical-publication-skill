import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "biomedical-publication-suite"
SCRIPT = SKILL / "scripts" / "figure_proof.py"
EXAMPLE = SKILL / "assets" / "figure-example.pdf"
PACKET = Path(__file__).resolve().parent / "manuscript-audit-pilot" / "packet"
POPPLER = all(shutil.which(tool) for tool in ("pdfinfo", "pdffonts", "pdftoppm"))


class FigureProofTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def run_proof(self, *args, **kwargs):
        return subprocess.run([sys.executable, SCRIPT, *args], cwd=self.root, capture_output=True,
                              text=True, **kwargs)

    def test_invalid_width_and_missing_input(self):
        for width in ("0", "-8", "inf", "nan", "1e300"):
            with self.subTest(width=width):
                result = self.run_proof(EXAMPLE, "--width-mm", width)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("--width-mm must", result.stderr)
        self.assertIn("Missing PDF", self.run_proof("missing.pdf").stderr)
        self.assertFalse(list(self.root.iterdir()))

    def test_missing_poppler_reports_dependency(self):
        result = self.run_proof(EXAMPLE, env=dict(os.environ, PATH=str(self.root)))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing Poppler tool pdfinfo", result.stderr)
        self.assertFalse(list(self.root.iterdir()))

    def test_preserves_existing_files(self):
        existing = self.root / "color.png"
        existing.write_bytes(b"prior proof")
        result = self.run_proof(EXAMPLE, "--out-dir", ".")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("already exists", result.stderr)
        self.assertEqual(existing.read_bytes(), b"prior proof")
        self.assertFalse((self.root / "grayscale.png").exists())

    @unittest.skipUnless(POPPLER, "Poppler required")
    def test_rejects_invalid_and_multipage_pdfs(self):
        invalid = self.root / "invalid.pdf"
        invalid.write_text("no PDF here")
        for pdf, message in [(invalid, "pdfinfo"), (PACKET / "manuscript.pdf", "single-page")]:
            with self.subTest(pdf=pdf):
                result = self.run_proof(pdf, "--out-dir", "proof")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertFalse((self.root / "proof").exists())

    @unittest.skipUnless(POPPLER, "Poppler required")
    def test_shipped_figure_print_width_and_density(self):
        result = self.run_proof(EXAMPLE, "--width-mm", "85", "--out-dir", "new proof")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["fonts"]["all_embedded"])
        self.assertEqual(report["print_mm"][0], 85)
        self.assertAlmostEqual(report["scale"], 85 * 72 / 25.4 / report["source_pt"][0], places=5)
        self.assertIn("unverified", report["limits"])
        for mode in ("color", "grayscale"):
            image = (self.root / report["files"][mode]).read_bytes()
            self.assertEqual(list(struct.unpack_from(">II", image, 16)), report["pixels"])
            self.assertEqual(report["pixels"][0], 482)
            density = image.index(b"pHYs")
            self.assertEqual(struct.unpack_from(">IIB", image, density + 4), (5669, 5669, 1))
            self.assertEqual(struct.unpack_from(">I", image, density + 13)[0],
                             zlib.crc32(image[density:density + 13]))

    @unittest.skipUnless(POPPLER, "Poppler required")
    def test_portrait_with_unembedded_fonts_and_default_width(self):
        result = self.run_proof(PACKET / "supplement.pdf")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertIs(report["fonts"]["all_embedded"], False)
        self.assertEqual(report["pixels"][0], 1009)
        self.assertTrue((self.root / "supplement-proof" / "color.png").exists())

    @unittest.skipUnless(POPPLER, "Poppler required")
    def test_rotated_image_only_cropbox(self):
        # A red one-pixel image fills a 200 x 100 pt crop, rotated to portrait.
        stream = "q 200 0 0 100 0 0 cm BI /W 1 /H 1 /CS /RGB /BPC 8 /F /AHx ID FF0000> EI Q"
        pdf = self.root / "rotated.pdf"
        pdf.write_text(f"""%PDF-1.4
1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj
2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj
3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 300 300] /CropBox [0 0 200 100]
/Rotate 90 /Resources << >> /Contents 4 0 R >> endobj
4 0 obj << /Length {len(stream)} >> stream
{stream}
endstream
endobj
trailer << /Root 1 0 R /Size 5 >>
%%EOF
""")
        result = self.run_proof(pdf, "--width-mm", "25.4")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["source_pt"], [100, 200])
        self.assertEqual(report["pixels"], [144, 288])
        self.assertEqual(report["print_mm"], [25.4, 50.8])
        self.assertIsNone(report["fonts"]["all_embedded"])
        color = (self.root / report["files"]["color"]).read_bytes()
        gray = (self.root / report["files"]["grayscale"]).read_bytes()
        self.assertNotEqual(color, gray)
