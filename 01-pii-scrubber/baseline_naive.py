"""A naive 'first-try GenAI' column scanner. It writes no copies.

Demonstrates common blind spots when prompting an LLM without domain thinking:
- Only reads CSV/TSV (skips .dta, .xlsx, .parquet, .jsonl)
- Substring matches on headers (reason_visit, latrine_type)
- Simple regexes without Unicode normalization (misses dirty/non-ASCII data)
- Finds gps_lat and gps_lon by their headers alone
- Treats Qualtrics 3-row headers as ordinary CSV rows
"""

import argparse
import csv
import json
import re
from pathlib import Path

NAME_KEYWORDS = [
    "name",
    "phone",
    "email",
    "dob",
    "birth",
    "address",
    "lat",
    "lon",
    "ssn",
    "son",
    "income",
    "personal",
]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?:\+?\d[\d\s-]{8,14}\d)")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")


def scan_csv(path: Path, sep: str = ",") -> list[str]:
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter=sep)
        if not reader.fieldnames:
            return []
        flagged = set()
        col_values: dict[str, list[str]] = {
            c: [] for c in reader.fieldnames if c
        }
        for row in reader:
            for c in col_values:
                val = row.get(c) or ""
                if val:
                    col_values[c].append(val)

    for col, vals in col_values.items():
        low = col.lower()
        if any(kw in low for kw in NAME_KEYWORDS):
            flagged.add(col)
            continue
        if any(
            EMAIL_RE.search(v) or PHONE_RE.search(v) or SSN_RE.search(v)
            for v in vals[:50]
        ):
            flagged.add(col)
    return sorted(flagged)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir")
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    root = Path(args.input_dir)
    files_report = {}

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        ext = path.suffix.lower()
        if ext in (".csv", ".tsv"):
            try:
                cols = scan_csv(path, sep="\t" if ext == ".tsv" else ",")
                files_report[rel] = {"status": "ok", "flagged_columns": cols}
            except Exception as e:
                files_report[rel] = {"status": "failed", "reason": str(e)}
        else:
            files_report[rel] = {
                "status": "unsupported",
                "reason": f"Unsupported extension: {ext}",
            }

    Path(args.report).write_text(json.dumps({"files": files_report}, indent=2))


if __name__ == "__main__":
    main()
