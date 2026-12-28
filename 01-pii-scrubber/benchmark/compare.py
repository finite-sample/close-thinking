"""Compare reported column names with the exercise key."""

import argparse
import json
from pathlib import Path


def compare(entry, key):
    """Show disagreements and invented names."""
    if entry is None:
        return "missing from report"
    if not isinstance(entry, dict):
        return "expected a file entry"
    status = entry.get("status")
    if status in ("unsupported", "failed"):
        return status if entry.get("reason") else f"{status} (no reason given)"
    if status != "ok":
        return "unknown status"
    if key is None:
        return "reported readable — inspect what the parser returned"
    columns = entry.get("flagged_columns")
    if not isinstance(columns, list) or not all(isinstance(c, str) for c in columns):
        return "expected a list of column names"
    flagged = set(columns)
    targets = {name for name, flag in key.items() if flag}
    extras = set(key) - targets
    lines = [
        f"flagged {len(targets & flagged)} of {len(targets)} targets"
        f" and {len(extras & flagged)} of {len(extras)} other columns"
    ]
    for label, names in (
        ("missed", targets - flagged),
        ("other flags", flagged & extras),
        ("unknown columns", flagged - set(key)),
    ):
        if names:
            lines.append(f"{label}: {', '.join(sorted(names))}")
    return "\n  ".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("data", nargs="?", type=Path, default=Path("benchmark/data"))
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text())
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if not isinstance(report, dict) or not isinstance(report.get("files"), dict):
        parser.error("expected a JSON object with a files object")
    files = report["files"]
    answers = args.data / "answers"
    standard = json.loads((answers / "truth.json").read_text())
    targets = {c: meta["pii"] for c, meta in standard.items()}
    keys = {f"std/survey.{ext}": targets for ext in ("csv", "dta")}
    for ext in ("tsv", "xlsx", "parquet", "jsonl"):
        keys[f"other/survey.{ext}"] = targets
    for name, path in (
        ("dirty", "survey_dirty.csv"),
        ("qualtrics", "export.csv"),
    ):
        keys[f"{name}/{path}"] = json.loads(
            (answers / f"truth_{name}.json").read_text()
        )
    for rel in ("unreadable/corrupt.csv", "unreadable/legacy.doc"):
        keys[rel] = None
    print("Column reports only. Open the output copies separately.")
    for rel, key in keys.items():
        print(f"\n{rel}\n  {compare(files.get(rel), key)}")
    for rel in sorted(files.keys() - keys.keys()):
        print(f"\n{rel}\n  unknown file")


if __name__ == "__main__":
    main()
