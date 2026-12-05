"""csvpeek: print the first rows of a CSV file as an aligned table.

Usage: csvpeek FILE [--rows N] [--columns A,B]
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="csvpeek", description="Preview a CSV file.")
    parser.add_argument("file", type=Path, help="CSV file to preview")
    parser.add_argument("--limit", type=int, default=5, help="number of data rows to show")
    parser.add_argument("--columns", default=None, help="comma-separated column names to keep")
    parser.add_argument("--count", action="store_true", help="print only the number of data rows")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not args.file.exists():
        print(f"csvpeek: no such file: {args.file}", file=sys.stderr)
        return 2
    with args.file.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if args.count:
        print(len(rows))
        return 0
    names = args.columns.split(",") if args.columns else list(rows[0].keys())
    missing = [name for name in names if name not in rows[0]]
    if missing:
        print(f"csvpeek: unknown column: {missing[0]}", file=sys.stderr)
        return 2
    shown = rows[: args.limit]
    widths = {n: max(len(n), *(len(r[n]) for r in shown)) for n in names}
    print("  ".join(n.ljust(widths[n]) for n in names))
    for row in shown:
        print("  ".join(row[n].ljust(widths[n]) for n in names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
