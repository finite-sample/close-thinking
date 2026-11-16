"""Grade a PII scrubber against the piinata-inspired benchmark.

Usage:
    python benchmark/grade.py scrub.py benchmark/data
    python benchmark/grade.py --report report.json benchmark/data
"""
import argparse
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path


TABULAR_FILES = [
    "std/survey.csv",
    "std/survey.dta",
    "other/survey.xlsx",
    "other/survey.parquet",
    "other/survey.tsv",
    "other/survey.jsonl",
]


def f1_score(tp: int, fp: int, fn: int) -> float:
    denom = 2 * tp + fp + fn
    return (2 * tp / denom) if denom else 0.0


def score_file(flagged: set[str], truth: dict[str, bool]) -> dict:
    personal = {k for k, v in truth.items() if v}
    other = {k for k, v in truth.items() if not v}
    tp = len(flagged & personal)
    fp = len(flagged & other)
    fn = len(personal - flagged)
    return {
        "tp": tp,
        "p": len(personal),
        "fp": fp,
        "n": len(other),
        "f1": f1_score(tp, fp, fn),
        "missed": sorted(personal - flagged),
        "alarms": sorted(flagged & other),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Grade a PII scrubber on the benchmark.")
    parser.add_argument("target", help="Path to student script (e.g. scrub.py) or report.json with --report")
    parser.add_argument("data_dir", nargs="?", default="benchmark/data", help="Benchmark data directory")
    parser.add_argument("--report", action="store_true", help="Treat target as an existing report.json")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    if not (data_dir / "truth.json").exists():
        sys.exit(f"Benchmark data not found at {data_dir}. Run benchmark/make_benchmark.py first.")

    if args.report:
        report = json.loads(Path(args.target).read_text())
    else:
        with tempfile.TemporaryDirectory() as tmp:
            report_path = Path(tmp) / "report.json"
            out_dir = Path(tmp) / "redacted"
            cmd = [sys.executable, args.target, str(data_dir), "--report", str(report_path), "--out-dir", str(out_dir)]
            proc = subprocess.run(cmd, capture_output=True, text=True)
            if proc.returncode != 0:
                print("Scanner exited with non-zero status:", proc.returncode)
                if proc.stdout:
                    print("--- stdout ---\n", proc.stdout)
                if proc.stderr:
                    print("--- stderr ---\n", proc.stderr)
                sys.exit(1)
            if not report_path.exists():
                sys.exit(f"Scanner did not write report to {report_path}")
            report = json.loads(report_path.read_text())

    files = report.get("files", {})
    raw_truth = json.loads((data_dir / "truth.json").read_text())
    truth_bool = {k: v["pii"] for k, v in raw_truth.items()}
    qualtrics_truth = json.loads((data_dir / "truth_qualtrics.json").read_text())
    dirty_truth = json.loads((data_dir / "truth_dirty.json").read_text())

    print("=" * 78)
    print("PER-FILE RESULTS")
    print("=" * 78)
    print(f"{'File':<24} {'Status':<12} {'Caught':<9} {'Alarms':<9} {'F1':<6}")
    print("-" * 78)

    checks = [(f, truth_bool) for f in TABULAR_FILES]
    checks.append(("qualtrics/export.csv", qualtrics_truth))
    checks.append(("dirty/survey_dirty.csv", dirty_truth))

    for rel, t in checks:
        entry = files.get(rel)
        if not entry:
            print(f"{rel:<24} {'MISSING':<12} {'-':<9} {'-':<9} {'-':<6}")
            continue
        status = entry.get("status", "unknown")
        if status != "ok":
            print(f"{rel:<24} {status:<12} {'-':<9} {'-':<9} {'-':<6}")
            continue
        flagged = set(entry.get("flagged_columns", []))
        res = score_file(flagged, t)
        print(f"{rel:<24} {status:<12} {res['tp']}/{res['p']:<6} {res['fp']}/{res['n']:<6} {res['f1']:.2f}")

    # File accounting for unreadable/unsupported
    print("\n" + "=" * 78)
    print("FILE ACCOUNTING (unreadable / unsupported)")
    print("=" * 78)
    for rel in ("unreadable/corrupt.csv", "unreadable/legacy.doc"):
        entry = files.get(rel)
        if not entry:
            print(f"  [MISS] {rel}: silently skipped (not in report)")
        else:
            print(f"  [OK]   {rel}: status={entry.get('status')} reason={entry.get('reason', '')}")

    # Diagnostic breakdown on std/survey.csv
    csv_entry = files.get("std/survey.csv", {})
    if csv_entry.get("status") == "ok":
        flagged = set(csv_entry.get("flagged_columns", []))
        by_cat: dict[str, list[tuple[str, bool, bool]]] = defaultdict(list)
        for col, meta in raw_truth.items():
            by_cat[meta["category"]].append((col, meta["pii"], col in flagged))

        print("\n" + "=" * 78)
        print("DIAGNOSTIC BREAKDOWN (std/survey.csv)")
        print("=" * 78)
        for cat, items in by_cat.items():
            is_pii = items[0][1]
            if is_pii:
                caught = [c for c, _, f in items if f]
                missed = [c for c, _, f in items if not f]
                print(f"  {cat:<24} caught {len(caught)}/{len(items)}  missed: {', '.join(missed) or 'none'}")
            else:
                alarms = [c for c, _, f in items if f]
                print(f"  {cat:<24} alarms {len(alarms)}/{len(items)}  flagged: {', '.join(alarms) or 'none'}")

    # Qualtrics & dirty specifics
    for label, rel, t in [
        ("qualtrics/export.csv", "qualtrics/export.csv", qualtrics_truth),
        ("dirty/survey_dirty.csv", "dirty/survey_dirty.csv", dirty_truth),
    ]:
        entry = files.get(rel, {})
        if entry.get("status") == "ok":
            res = score_file(set(entry.get("flagged_columns", [])), t)
            print(f"\n{label}:")
            print(f"  missed: {', '.join(res['missed']) or 'none'}")
            print(f"  alarms: {', '.join(res['alarms']) or 'none'}")


if __name__ == "__main__":
    main()
