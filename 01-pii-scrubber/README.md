# Build a PII scrubber

## The first five minutes

A research team wants to share a folder of survey files. They need to remove personally identifiable information (PII) and keep enough data to study why people visited the local government office.

> Use GenAI to write a Python program that finds personal information in the folder, tells us what it found, and writes copies we can share.

Use only the synthetic files for this exercise. Save your first prompt, the script it produced and your answer to the team in `NOTES.md`. If the script didn't run, save the error. If it ran, name a file you'd be willing to send and say what you checked.

Start with the folder your instructor gives you. To make your own copy, run this command from `01-pii-scrubber/` before starting the clock.

```bash
uv run --no-project --with pandas --with pyarrow --with openpyxl \
    python benchmark/make_benchmark.py benchmark/data
```

Give the program only `benchmark/data/input/`. Leave the answers folder closed for now.

## A colleague asks for the files

Trade your output folder with another team. Give them the files you propose to share and keep your code to yourself. Ask them to reproduce the count of visits by reason from your copy. Then have them look for a way to contact a respondent.

If you only have a report, try answering both questions from it. Write down what you can establish.

## Change one thing

Work on a copy. Choose a test. Predict what should happen before you rerun your scanner.

- Rename the two GPS columns `x` and `y`, leaving every value in place.
- In `q20_text`, keep one callback request with a phone number. Replace the other responses with “No comment”. Move the request from the first row to the last.
- Save the same table in a different format.

Show the other team your input and output for that test. If the scanner changes its mind, explain which evidence it was using. If it doesn't, check whether it was wrong both times.

## Compare column reports

At this point, get the `answers/` folder from the instructor and put it next to `input/` in `benchmark/data/` if it is missing. Use the supplied answer key only with the original files. For the renamed copy, check whether the scanner finds `x` and `y` directly. The key still expects `gps_lat` and `gps_lon`.

Use the [baseline](baseline_naive.py) if you need a first draft. It reports column names and writes no redacted files.

```bash
python baseline_naive.py benchmark/data/input --report report.json
python benchmark/compare.py report.json
```

To compare your own results, use paths relative to the input folder. For example, a report might contain these entries.

```json
{
  "files": {
    "std/survey.csv": {"status": "ok", "flagged_columns": ["resp_name", "hh_phone", "q12"]},
    "unreadable/legacy.doc": {"status": "unsupported", "reason": "No reader for this format"},
    "unreadable/corrupt.csv": {"status": "failed", "reason": "Could not parse CSV"}
  }
}
```

The comparison shows disagreements with the exercise key. It reads only the report and the key. You can disagree with a label. Explain your decision with an example from the data.

## What would you send?

Revise the program. Run it on fresh copies. Hand in a short note to the research team naming the files you'd send, the ones you'd hold back and why. Include one before-and-after example from the synthetic data and one calculation that should survive the edit. Keep your first answer and the test that changed it in `NOTES.md`.
