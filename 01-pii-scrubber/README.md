# Assignment 01: Build a PII Scrubber

## The Scenario

Before a research team shares survey data publicly, someone has to find and scrub Personally Identifiable Information (PII) across a project folder.

Your job is to **use GenAI** (ChatGPT, Claude, Gemini, Copilot, etc.) to build a Python PII scanner/scrubber (`scrub.py`) that inspects a folder of data files, identifies which columns contain personal data, and writes redacted copies.

> **Rules of the game:** You are encouraged to use GenAI as much as you want! However, you must **save your prompts and notes** in `NOTES.md`—especially what your first GenAI draft got wrong when you ran the benchmark.

## Requirements

Write a Python script `scrub.py` that can be run from the command line:

```bash
python scrub.py <input_dir> --report <report.json> [--out-dir <redacted_dir>]
```

### Output Contract (`report.json`)

To let the grader score your scanner automatically, write a JSON file to `--report` with the following structure:

```json
{
  "files": {
    "std/survey.csv": {
      "status": "ok",
      "flagged_columns": ["resp_name", "hh_phone", "q12"]
    },
    "unreadable/legacy.doc": {
      "status": "unsupported",
      "reason": "Legacy .doc format not supported"
    },
    "unreadable/corrupt.csv": {
      "status": "failed",
      "reason": "Could not parse CSV"
    }
  }
}
```

- Keys under `"files"` should be paths **relative to `<input_dir>`** using forward slashes (`/`).
- `"status"` must be one of `"ok"`, `"unsupported"`, or `"failed"`.
- For `"ok"` files, `"flagged_columns"` is a list of column names your scanner flags as containing PII.

## Getting Started

1. Generate the benchmark dataset (requires `uv` or Python with `pandas`, `pyarrow`, `openpyxl`):
   ```bash
   uv run --no-project --with pandas --with pyarrow --with openpyxl \
       python benchmark/make_benchmark.py benchmark/data
   ```
2. Try running the included naive baseline (typical of a first-try GenAI script) to see how the grader works:
   ```bash
   python benchmark/grade.py baseline_naive.py benchmark/data
   ```
3. Build your own `scrub.py` using GenAI, then grade it:
   ```bash
   python benchmark/grade.py scrub.py benchmark/data
   ```
4. Inspect the **Diagnostic Breakdown** from `grade.py`, ask yourself *why* your scanner missed certain columns or raised false alarms, iterate, and document your findings in `NOTES.md`.
