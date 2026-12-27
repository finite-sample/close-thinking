# Which file would you send?

Before class, generate the files using the [student instructions](README.md). Hand out just the first prompt and the `input/` folder. Keep the exercise key and baseline for discussion. All examples below come from the synthetic survey or from the small changes described here.

## Ask for a copy

When a team says “it worked,” ask them to hand you the file. If it's a list of columns, ask which attachment to send to a colleague. If it's a new CSV, ask what happened to the other files in the folder.

Run the baseline and compare the report. It flags 12 of the 20 target columns in the standard CSV, plus six other columns. It writes no copies. Now give the class this thought experiment. Two programs flag exactly the same 20 target columns. One writes the original data back unchanged. The other drops every column. Which program looks better in the report? Which lets us answer why people came to the office?

Ask students to check a proposed copy twice. Can they still find a planted phone number? Can they reproduce the original counts by `reason_visit`? In the 200 rows, 69 people said work, 68 health and 63 family. A check for the number alone would accept an empty file. A check for the counts alone would accept the original. Together they test two particular promises about the copy. Other disclosures can still slip through.

## What did the program actually read?

Have someone inventory the folder before looking at the scanner's output. The ten files include six versions of the same survey, each with 200 respondents and 46 columns. Use those six as a controlled experiment. The people and answers stayed the same. Only the container changed.

| Input | What the baseline reports | What to inspect |
|---|---|---|
| CSV and TSV | 12 of 20 targets, six other flags in each | Compare the actual column names across copies. |
| Stata, Excel, Parquet, JSON Lines | Unsupported | Which readers would you use? Which preserve variable labels and identifiers with leading zeros? |
| Qualtrics | Eight of nine targets, one other flag | Count respondents before and after parsing the headers. |
| Dirty CSV | One of three targets, one other flag | Compare the same answers in the ordinary CSV. |
| Corrupt CSV and legacy document | Failed and unsupported, respectively | Which files will be held back? What would an absent report entry mean? |

Open the Qualtrics export in a text editor. Under `Q2`, the first three entries after the header are “Who is the head of your household?”, an import identifier, and “Imran Ansari”. A plain CSV reader counts 202 rows. Discarding the first two rows of data fixes the count but loses the best clue about Q2. Keep the question as a label. The same name appears under `q15` in the ordinary survey.

## Make a successful detection fail

The baseline catches **both** GPS columns. Ask how. In the first record they hold 26.099877 and 75.809572. Rename them `x` and `y`. The baseline now misses both, even though the coordinates didn't change. Its keyword list happens to include `lat` and `lon`. That also explains why it flags `latrine_type` and `long_term_plan`.

Ask for a pair of columns that would fool a rule based on two precise numbers in range. Two prices can do it. Would a column label, nearby fields, the number of decimal places or a map help? What if longitude comes first? In [piinata's table detector](https://github.com/gojiplus/piinata/blob/main/R/detect_table.R), the evidence includes neighboring fields and words that suggest a competing explanation.

Work through the six other flags. The word `reason` contains `son`, as does `season`. The word `relation` contains `lat`. Splitting headers into words avoids these mistakes. It still leaves `personal_income`. Ask whether the researchers need income, whether a very high income could single someone out, and who should make that decision. The synthetic key is a working definition for this exercise.

## How much can a value tell you?

The first row contains “Imran Ansari”, “मोहम्मद मीणा”, “suresh devi”, “Hindaun Pura” and “Giriraj Bajra”. Ask which are people's names before revealing the columns. The last two are a place and a crop variety. Elsewhere the survey contains names of facilities and government programs. A person's name inside a program name tells us little about the respondent.

Compare `village` and `q32`. The key treats the first as the respondent's village and the second as a list of places. Could a scanner infer that distinction from the values? Which question would you ask the survey designer? Try the same exercise with a nine-digit order number in `q40`. A check digit can rule out some candidate identifiers. Passing a format check establishes neither ownership nor how the field is used.

Have students inspect the dirty file with Python's `repr`. The email in `q12` has a zero-width space immediately before the @ sign. The separators in `q24` are en dashes. Both evade the baseline. The phone in `q13` still matches because Python's digit and space patterns recognize the full-width digits and nonbreaking space in this example. Normalize a working copy for detection. How would you locate the original text to edit if normalization changed its length?

## How much of a column did we see?

In a copy of `q20_text`, replace all but one response with “No comment”. Put the remaining callback request first, then last. The baseline reads the whole file but tests only the first 50 nonempty values per column. Sorting the rows changes the answer.

The original 200 comments include 43 callback requests with phone numbers, 34 directions to a house and 43 instances of “The road is bad”. Dropping the column protects the phone numbers and loses those 43 complaints. Removing only phone numbers leaves the directions. Ask the team to defend a choice. A minimum share of matching values can help prioritize review while overlooking the one comment that matters.

## Make the release decision

Ask which fields must still join across files. Dropping an identifier, replacing it everywhere with the same placeholder and giving each person a consistent substitute have different consequences for counting and linking people. A substitute can also make someone easier to trace across tables. Have students name the analysis they need to preserve.

Finally, open the proposed attachment, the report and the logs. Are original values in an example or error message? Did someone put originals and copies in the same folder? Can the recipient retrieve a prior version? Adding a file to `.gitignore` leaves earlier commits intact.

For the debrief, compare the decisions students made with [how piinata works](https://github.com/gojiplus/piinata/blob/main/vignettes/articles/design.Rmd). It records unreadable files, combines evidence from labels and values, masks examples by default, and lets a reviewer record exceptions. Ask which decision each team would still want a person to make.
