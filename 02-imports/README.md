# Which Python library is more widely used?

## The first five minutes

A team has money to maintain one of two Python libraries. They want to reach as many projects as possible. They send you [a file of imports](data/imports.csv).

> Which library is more widely used, pandas or Torch? Give us a two-row table with counts and percentages, and a sentence we can put on our website.

Use GenAI. Save the first answer and the code that produced it. Write out in words what a row in your table counts. Pick one number and mark the lines in the input that contributed to it.

Stop here until everyone has an answer.

## A maintainer writes back

“I just split my training script into twenty files. Each one imports Torch. Did that change which library we should support?”

Predict what your code will do. Try it on a copy of the file. Now undo that change and imagine instead that nineteen other teams wrote those files, one per project. Which of your numbers should distinguish these two events?

## The scan log arrives

Here is [the log](data/scan_log.csv). For this exercise, repository names ignore case. File paths are relative to each repository. The scanner records only the two libraries under discussion. An `ok` attempt finished the scan. A failed attempt tells us nothing about imports. A retry can succeed.

1. Account for every project on the list. Where do `port/reef`, `shore/cloud` and `dune/road` enter your calculation?
2. Give two different percentages for pandas that are both correct. Write a question above each that it answers exactly.
3. Could the missing information change the winner? Show two ways the missing scan could turn out.
4. A colleague suggests multiplying your percentages by the number of Python projects on GitHub. What would you need to know before doing that?

Hand in the original sentence, the revised sentence, the table, and the smallest input change that exposed an assumption. If you kept your original answer, show why it survived.
