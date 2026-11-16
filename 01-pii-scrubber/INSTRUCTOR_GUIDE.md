# Instructor Guide: Driving Closer Thinking with `01-pii-scrubber`

## Goal

Students almost always start by pasting the prompt into GenAI and getting a 60-line Python script (often using regexes or `presidio-analyzer` on `.csv` files). When they run `benchmark/grade.py`, that first draft fails in specific, instructive ways.

Use the grader's **Diagnostic Breakdown** to lead a discussion around five hidden assumptions.

---

## 1. "What data can we read?" (Input & File Accounting Assumptions)

- **What GenAI assumes:** Everything is a clean UTF-8 `.csv`.
- **What the benchmark tests:**
  - `.dta` (Stata with variable labels), `.xlsx`, `.parquet`, `.tsv`, `.jsonl`
  - `qualtrics/export.csv` (3 header rows: variable name, question text, `ImportId`)
  - `unreadable/corrupt.csv` and `unreadable/legacy.doc`
- **Discussion questions:**
  - If your script crashes on `corrupt.csv` or silently skips `survey.dta` and `legacy.doc`, what does a researcher think happened? ("No PII found!" — a silent false negative.)
  - Why is *"every file accounted for as `ok`, `unsupported`, or `failed`"* a core design principle in `piinata`?
  - In `qualtrics/export.csv`, row 2 is the actual question text (*"What is the best number to reach you?"*). If you use `pd.read_csv()` naively, you lose the label *and* pollute the data rows.

---

## 2. "What are we assuming about the schema?" (Column & Table-Level Assumptions)

- **What GenAI assumes:**
  1. PII columns have obvious names (`email`, `phone`, `name`).
  2. Each column can be judged in isolation.
- **What the benchmark tests:**
  - `q12`–`q26`: PII hidden behind meaningless question numbers (`q12` = emails, `q13` = phones, `q14` = 12-digit IDs, `q15` = names, `q21`/`q22`/`q23` = addresses, `q24`/`q25`/`q26` = SSN/cards/IBAN).
  - `gps_lat` & `gps_lon` (and `LocationLatitude` / `LocationLongitude`): **Latitude and longitude live in separate neighboring columns.** A single-column or cell-by-cell scanner (including Presidio!) cannot tell `26.482910` from any other decimal number without looking at the neighboring column.
- **Discussion questions:**
  - Why did Presidio miss `gps_lat`/`gps_lon`? How does `piinata` detect coordinates? (Two neighboring numeric columns in degree range with >=4 decimals, at least one within ±90, excluding rates/prices/scores.)

---

## 3. "Is the data dirty?" (Normalization & Script Assumptions)

- **What GenAI assumes:** ASCII, clean whitespace, Title Case English names.
- **What the benchmark tests:**
  - `dirty/survey_dirty.csv`: zero-width spaces (`\u200b`) inside emails, non-breaking spaces (`\u00a0`), full-width Unicode digits (`９８７６５４３２１０`), en-dashes (`–`) instead of hyphens in SSNs.
  - `q17`: lowercase names (`sunita devi`).
  - `q16`: Devanagari names (`सुनीता देवी`).
- **Discussion questions:**
  - Why does `piinata` have an explicit **normalize** stage (NFKC compatibility normalization, script digits -> ASCII digits, stripping zero-width/format chars) *before* detection?
  - What happens when an NER model trained mostly on Title Case English text sees `sunita devi` or `सुनीता देवी`?

---

## 4. "How do we avoid crying wolf?" (Precision, Traps & Thresholds)

- **What GenAI assumes:** Substring keyword matching (`"lat" in col`) + "flag a column if any row matches."
- **What the benchmark tests:**
  - **Keyword traps:** `reason_visit` (`"son"`), `latrine_type` (`"lat"`), `long_term_plan` (`"long"`), `season` (`"son"`), `personal_income` (`"personal"`), `household_size`, `relation_head`, etc.
  - **Entity decoys:** `q32`–`q39` (Indian villages, health centers, government schemes like *Mahatma Gandhi NREGA*, castes, crop varieties, US cities, businesses, street names). Capitalized multi-word strings fool NER models into flagging them as `PERSON` or `ADDRESS`!
  - **Format decoys:** `q40` is 9-digit order numbers (`100000000`–`999999999`), which look identical to unhyphenated SSNs without column context or validation.
- **Discussion questions:**
  - Why does `piinata` split `snake_case`/`camelCase` into **whole tokens** instead of substring matching?
  - Why does `piinata` require a **share of rows** (e.g., 5% or >=5 values) rather than flagging on 1 stray hit?
  - How do check-digit validators (Luhn for cards, mod-97 for IBAN) and context evidence (`name` + `value` agreement) separate real IDs from random numbers?

---

## 5. "What does 'scrubbing' actually mean?" (Pipeline & Safety)

- **Discussion questions after grading:**
  - **Propose vs. dispose:** Should an automated scrubber silently delete columns, or produce an auditable report + allowlist (`.piinata.yml`) so a human decides?
  - **Scanner leaks:** If your report prints raw example values (`"Sunita Devi, 9876543210"`), the report itself is now a PII leak!
  - **Redaction methods:** Dropping vs. `<PLACEHOLDER>` vs. keyed pseudonymization (preserving joins/counts across tables).
  - **Git hygiene:** If `survey_redacted.csv` is written next to `survey.csv`, the original PII is still in the repo unless `.gitignore`d.
