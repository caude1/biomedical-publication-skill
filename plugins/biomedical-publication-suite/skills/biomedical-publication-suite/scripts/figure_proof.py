#!/usr/bin/env python3
"""Render a single-page PDF at print width in color and grayscale using local Poppler tools."""

import argparse
import json
import os
import re
import struct
import subprocess
import zlib
from pathlib import Path

DPI = 144
MM_PER_INCH = 25.4


def poppler(tool, *args):
    try:
        return subprocess.check_output([tool, *args], env=dict(os.environ, LC_ALL="C"))
    except FileNotFoundError:
        raise ValueError(f"Missing Poppler tool {tool}. Requires pdfinfo, pdffonts and pdftoppm.") from None
    except subprocess.CalledProcessError:
        raise ValueError(f"{tool} could not process this PDF.") from None


def page_size(pdf):
    info = poppler("pdfinfo", pdf).decode(errors="replace")
    if not re.search(r"^Pages:\s+1\s*$", info, re.MULTILINE):
        raise ValueError("Supply a single-page PDF.")
    size = re.search(r"^Page size:\s+(\S+) x (\S+) pts", info, re.MULTILINE)
    rotation = re.search(r"^Page rot:\s+(\d+)", info, re.MULTILINE)
    if not size or not rotation:
        raise ValueError("Could not read PDF size and rotation.")
    width, height = map(float, size.groups())
    if int(rotation[1]) in (90, 270):
        width, height = height, width
    if not (width > 0 and height > 0):
        raise ValueError("Invalid PDF page dimensions.")
    return width, height


def font_report(pdf):
    # Font names and types may contain spaces. The last five fields start with 'emb'.
    rows = poppler("pdffonts", pdf).splitlines()
    if len(rows) < 2 or b"emb" not in rows[0].split():
        raise ValueError("Could not read pdffonts output.")
    embedded = []
    for row in rows[2:]:
        fields = row.split()
        if len(fields) < 5 or fields[-5] not in (b"yes", b"no"):
            raise ValueError("Could not determine font embedding.")
        embedded.append(fields[-5] == b"yes")
    return {
        "listed": len(embedded),
        "embedded": sum(embedded),
        "all_embedded": all(embedded) if embedded else None,
    }


def print_density(png):
    # Poppler tags the original page's density. Update just the PNG pHYs chunk
    # so viewers that honor print size use the proof width without resampling.
    ppm = round(DPI * 1000 / MM_PER_INCH)
    data = b"pHYs" + struct.pack(">IIB", ppm, ppm, 1)
    chunk = struct.pack(">I", 9) + data + struct.pack(">I", zlib.crc32(data))
    offset = png.find(chunk[:8], 33, png.find(b"IDAT"))
    if offset < 0:
        return png[:33] + chunk + png[33:]  # Immediately after the PNG header.
    return png[:offset] + chunk + png[offset + len(chunk):]


def render(pdf, width_mm, out_dir):
    if not 1 <= width_mm <= 1000:
        raise ValueError("--width-mm must be between 1 and 1000.")
    if not pdf.is_file():
        raise ValueError(f"Missing PDF file {pdf}")
    if out_dir.exists():
        raise ValueError(f"Choose a new output directory. {out_dir} already exists.")

    width_pt, height_pt = page_size(pdf)
    width_px = round(width_mm * DPI / MM_PER_INCH)
    height_px = width_px * height_pt / width_pt
    if width_px * height_px > 20_000_000:
        raise ValueError("Proof exceeds 20 megapixels. Reduce --width-mm.")
    fonts = font_report(pdf)

    # Use the visible page (CropBox) and preserve its displayed aspect ratio.
    options = [
        "-png", "-singlefile", "-cropbox", "-scale-dimension-before-rotation",
        "-scale-to-x", str(width_px), "-scale-to-y", "-1",
    ]
    images = {}
    for name, mode in (("color", []), ("grayscale", ["-gray"])):
        png = poppler("pdftoppm", *options, *mode, pdf)
        if not png.startswith(b"\x89PNG\r\n\x1a\n") or len(png) < 33:
            raise ValueError("Poppler did not produce a PNG.")
        pixels = struct.unpack_from(">II", png, 16)
        if pixels[0] != width_px or abs(pixels[1] - height_px) > 1:
            raise ValueError("Unexpected rendered dimensions. Check PDF page bounds and rotation.")
        images[name] = print_density(png)

    out_dir.mkdir(parents=True)
    files = {}
    for name, png in images.items():
        path = out_dir / f"{name}.png"
        path.write_bytes(png)
        files[name] = str(path)
    return {
        "source_pt": [width_pt, height_pt],
        "print_mm": [width_mm, round(width_mm * height_pt / width_pt, 2)],
        "scale": round(width_mm * 72 / (MM_PER_INCH * width_pt), 5),
        "dpi": DPI, "pixels": pixels, "fonts": fonts,
        "files": files,
        "limits": "Inspect both proofs at print size. Text, legibility, overlap and contrast are unverified.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--width-mm", type=float, default=178, help="Print width in mm (default 178).")
    parser.add_argument("--out-dir", type=Path, help="New directory (default <PDF stem>-proof).")
    args = parser.parse_args(argv)
    try:
        report = render(args.pdf.resolve(), args.width_mm, args.out_dir or Path(f"{args.pdf.stem}-proof"))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
