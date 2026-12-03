#!/usr/bin/env python3
"""Read a chosen passage or table cell from one local source version."""

import argparse
import csv
import hashlib
import io
import json
import re
from contextlib import closing
from pathlib import Path
from zipfile import BadZipFile


def read_lines(data, start, end):
    # Preserve original line endings in the returned excerpt, including a missing final newline.
    lines = io.StringIO(data.decode("utf-8-sig"), newline="").readlines()
    if not 1 <= start <= end <= len(lines):
        raise ValueError(f"Requested lines must be within 1–{len(lines)}.")
    return {"lines": [start, end], "text": "".join(lines[start - 1:end])}


def parse_cell(address):
    match = re.fullmatch(r"([A-Za-z]{1,3})([1-9][0-9]{0,6})", address)
    if not match:
        raise ValueError("Use a single A1-style cell address, such as C4.")
    letters = match[1].upper()
    column = 0
    for letter in letters:
        column = 26 * column + ord(letter) - ord("A") + 1
    row = int(match[2])
    if row > 1048576 or column > 16384:
        raise ValueError("Cell address exceeds the supported A1 worksheet dimensions.")
    return letters, column, row


def read_delimited(data, delimiter, addresses):
    records = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""),
                         delimiter=delimiter, strict=True)
    cells = {}
    # A quoted field can span physical lines. Row numbers count CSV records, including the header.
    for row_number, fields in enumerate(records, start=1):
        for role, (address, row, column) in addresses.items():
            if row == row_number:
                if column > len(fields):
                    raise ValueError(f"Cell {address} is outside record {row}.")
                cells[role] = {"address": address, "value": fields[column - 1]}
        if len(cells) == len(addresses):
            break
    for role, (address, _, _) in addresses.items():
        if role not in cells:
            raise ValueError(f"Record for cell {address} was not found.")
    return {"row_basis": "CSV records starting at 1", **cells}


def read_workbook(data, sheet, addresses):
    try:
        from openpyxl import load_workbook
    except ImportError as error:
        raise ValueError("XLSX needs openpyxl. Open the named sheet in a spreadsheet "
                         "application, or run this helper in an environment with openpyxl.") from error
    with closing(load_workbook(io.BytesIO(data), read_only=True, data_only=False)) as workbook:
        if sheet not in workbook.sheetnames:
            raise ValueError(f"Worksheet {sheet!r} is absent. Available sheets: {workbook.sheetnames}")
        worksheet = workbook[sheet]
        cells = {}
        for role, (address, row, column) in addresses.items():
            if ((worksheet.max_row is not None and row > worksheet.max_row) or
                    (worksheet.max_column is not None and column > worksheet.max_column)):
                raise ValueError(f"Cell {address} is outside the worksheet's recorded dimensions.")
            cell = worksheet[address]
            if cell.data_type == "f" and not isinstance(cell.value, str):
                raise ValueError(f"Open {sheet!r} cell {address} in a spreadsheet application "
                                 "to inspect its special formula.")
            cells[role] = {"address": address, "value": cell.value, "data_type": cell.data_type,
                           "number_format": cell.number_format}
    formulas = [entry for entry in cells.values() if entry["data_type"] == "f"]
    if formulas:
        with closing(load_workbook(io.BytesIO(data), read_only=True, data_only=True)) as cached:
            for entry in formulas:
                entry["cached_value"] = cached[sheet][entry["address"]].value
                entry["cache_note"] = "Stored workbook cache, possibly absent or stale. No recalculation."
    return {"sheet": sheet, **cells}


def read_source(args):
    data = args.source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if args.expect_sha256 and args.expect_sha256.lower() != digest:
        raise ValueError("SHA-256 differs from the requested source version. Choose the intended file.")
    version = {"source": args.source.name, "sha256": digest}
    suffix = args.source.suffix.lower()
    if args.lines:
        if suffix not in {".md", ".txt"} or args.sheet is not None or args.header_row is not None:
            raise ValueError("--lines applies to UTF-8 .md and .txt only, without table options.")
        return {**version, **read_lines(data, *args.lines)}

    letters, column, row = parse_cell(args.cell)
    header = args.header_row if args.header_row is not None else 1
    if header < 1 or header > 1048576:
        raise ValueError("Header row must be within the supported A1 worksheet dimensions.")
    addresses = {"selected": (f"{letters}{row}", row, column),
                 "column_context": (f"{letters}{header}", header, column),
                 "first_cell_in_row": (f"A{row}", row, 1)}
    if suffix in {".csv", ".tsv"} and args.sheet is None:
        return {**version, **read_delimited(data, "," if suffix == ".csv" else "\t", addresses)}
    if suffix == ".xlsx" and args.sheet:
        return {**version, **read_workbook(data, args.sheet, addresses)}
    raise ValueError("Use --cell with a CSV/TSV, or specify --sheet and --cell for an XLSX workbook.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--lines", type=int, nargs=2, metavar=("START", "END"),
                           help="inclusive one-based UTF-8 text line range")
    selection.add_argument("--cell", help="single A1-style address in CSV/TSV/XLSX")
    parser.add_argument("--sheet", help="exact XLSX worksheet name")
    parser.add_argument("--header-row", type=int, help="row for column context (default 1)")
    parser.add_argument("--expect-sha256", help="require an earlier readback's source digest")
    args = parser.parse_args(argv)
    try:
        result = read_source(args)
    except (OSError, ValueError, csv.Error, BadZipFile, KeyError) as error:
        parser.exit(1, f"Source readback failed: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
