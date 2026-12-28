# Which library reaches more projects?

Give out the first prompt and the imports file. Keep the scan log for later. Ask two groups to put their numbers on the board before they explain them. Different answers can come from perfectly good code.

## Let the unit change the winner

Ask a student to circle every appearance of `app.py`. Is that one file? Then ask who owns the first and last rows. Give out the rule about case if anyone asks. The eight lines reduce to seven distinct combinations of repository, path and module. One file can contribute to both libraries.

| What we count | Torch | pandas |
|---|---:|---:|
| Rows | 5 | 3 |
| Distinct files importing the library | 4 | 3 |
| Distinct repositories importing the library | 2 | 3 |

Have students name the two Torch users. Three files belong to `meadow/river` and the fourth to `beacon/atlas`. Now ask who uses pandas. Keeping just one row per repository would throw away one of the two imports in `meadow/river`. Keep one row per **repository and module**.

The file split adds 19 Torch files and no new project. Nineteen new teams each starting a new repository would add 19 of both. Ask which count a team planning a file-by-file migration would want. Which would the original funder want? Even a count of projects cannot tell us how many *people* use either library.

## Ask for the denominator before showing the log

Only four projects appear in the imports file. If a team reports 75% for pandas, ask them to finish the phrase “75% of …”. Now hand out the log. Seven attempts cover six projects. Five have a completed scan. The successful retry puts `port/reef` in once. The completed scan of `shore/cloud` recorded neither library. We don't know what `dune/road` uses.

| Question | Torch | pandas |
|---|---:|---:|
| Among projects with a hit for either library? | 2/4 = 50% | 3/4 = 75% |
| Among projects with a completed scan? | 2/5 = 40% | 3/5 = 60% |
| What share of the roster has a recorded hit? | 2/6 = 33.3% | 3/6 = 50% |

The middle row happens to sum to 100%. Ask which project contributes twice and which contributes zero. Those cancel here. For a quick test, add pandas to `beacon/atlas`. The sum becomes 120%.

If the failed scan would find only Torch, the two libraries tie at three projects each. If it would find only pandas, pandas leads four to two. No outcome of that scan can give Torch an outright lead. This argument assumes the five completed scans caught every relevant import.

A defensible sentence is “Of the five projects we scanned successfully, three imported pandas and two imported Torch. A sixth project could not be scanned.” The files say nothing about how the six projects were selected, whether an import appears only in tests, or whether anyone uses the code.

## Show the larger example last

This exercise uses invented records. The reversal also occurs in the [recorded imports for 70,011 projects](https://github.com/recite/user/blob/5b6e29a283d72286697b1c7ca034d1755fbb3684/README.md).

| Import | Files | Repositories |
|---|---:|---:|
| torch | 20,833 | 6,941 |
| pandas | 19,299 | 9,895 |

The archive has 8,200 roster entries with no import records and no recoverable scan outcome. Using the full roster gives 14.13% for pandas and 9.91% for Torch. With the repository records, we can also count projects importing either library. The two totals above don't tell us how many imported both. We can't recover the share among completed scans without the missing log.

Hide the log in the small example. Which records give us 3/4 and 2/4? What information do we need to get from there to 3/5 and 2/5?
