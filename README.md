# Python Exercises

Learn Python with **444 self-grading exercises** using Python 3.12 or newer and the standard library. No packages or accounts are required to run them.

- **New to Python** · Start with [Phase 1 · Python foundations](foundations/README.md). Its 180 exercises take you from running a file to validating CSV records and writing JSON reports.
- **After Foundations** · Follow the [Intermediate Python guide](intermediate/README.md) for 122 exercises in modules, classes, types, functions, generators, testing and regular expressions. Start with `python grader.py I01 01`.
- **Returning learners** · The [original 142 exercises](#course-order) retain their numeric commands. Use `python grader.py --core` to resume that dashboard.

- **Ready to build an application?** Choose from [15 capstone projects](capstones/README.md) with 75 milestones and 225 optional hints, graded separately from the 444 exercises. Start with the [Personal Expense Tracker](capstones/C01_personal_expense_tracker/README.md) after F10.

The course sequence was inspired by Amigoscode. You can start with no previous programming experience.

The interview sequence runs from [Data structures](review/04_data_structures/README.md) through [Algorithms](interview_prep/05_algorithms/README.md) to [LeetCode prep](interview_prep/06_leetcode_prep/README.md). The local exercises work offline. Follow the external links when you want to try the related challenges.

## Quick start

1. On GitHub, open **Code** and choose **Download ZIP**, then extract the archive. If you use Git, you can clone the repository instead. A fork gives you your own copy on GitHub.
2. Open the extracted or cloned folder in your editor. Open a terminal in the directory containing [grader.py](grader.py).
3. Check your Python version and run the grader.

```sh
python --version
python grader.py
```

Use `python3` on macOS or Linux or `py` on Windows if that is how you launch Python 3.12+. Use the same launcher for all commands in these guides. If you need Python, see [Python downloads](https://www.python.org/downloads/).

A fresh copy starts at F01.

```text
F01_getting_started [..........] 0/10 (0%)
Needs work 0 | Unstarted 10
Next: python grader.py F01 01
```

## Study resources

Open an exercise file to find its study link, grading command and required inputs and outputs. In Foundations, write code only under **TODO**. A **Self-check** is a reminder for the console and needs no written answer.

| If you want to… | Start here |
| --- | --- |
| Learn Python from the beginning | [Harvard CS50P lectures](https://cs50.harvard.edu/python/) and [notes on functions and variables](https://cs50.harvard.edu/python/notes/0/) |
| Understand functions and return values | [Defining functions](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) and [tuples](https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences) |
| Run a demonstration without printing during grading | [Python's main guard](https://docs.python.org/3.12/library/__main__.html#idiomatic-usage) |
| Make sense of an error message | [Errors and exceptions](https://docs.python.org/3.12/tutorial/errors.html) |
| Learn to choose test cases | [CS50P notes on unit tests](https://cs50.harvard.edu/python/notes/5/) and [Python's unittest examples](https://docs.python.org/3.12/library/unittest.html#basic-example) |

The readings are free and optional. The Python documentation links use the course minimum version, 3.12. CS50P also introduces other tools. You only need the Python standard library for these assignments.

## Your first exercise

1. Open [First run](foundations/F01_getting_started/exercise_01_first_run.py) in your editor. Write one print statement under the TODO.
2. Save the file. Run `python grader.py F01 01` from the project root.
3. Compare the console with the example below. The [setup guide](foundations/F01_getting_started/README.md) explains what to do if the file does not run.

```text
Your TODO 1 output: Hello Python
```

Each printed line uses the nearest numbered TODO above the print statement. Multiple lines from one TODO share its number. Exercise F01 02 displays

```text
Your TODO 1 output: Start
Your TODO 2 output: Finish
```

## Optional hints

Every exercise has three offline hints. Start with **1 · Concept** to recall the idea, try **2 · Direction** for an approach, or use **3 · Breakdown** to trace smaller steps. Each request shows only the chosen hint. It never runs your submission or updates progress.

```sh
python grader.py --hint 1
python grader.py I07 --hint 2
python grader.py F01 02 --hint 3
```

The first command uses your most recently modified attempt across all tracks. The second searches only I07. Files with syntax errors count as attempts. Comment-only starters are skipped. With no attempts, the grader chooses the first exercise in the selected level or F01 01 across tracks.

Use both identifiers as in the third command to choose an exercise directly, even before you start it. Leave out `--all` and `--core` when asking for a hint.

## Mastery assessments

Finish the exercises in your level, then complete its ten [assessment questions](assessments/README.md). Score **80/100 or higher** to unlock the next level. Start with [F01 question 1](assessments/F01/question_01_comments.py). Save all ten answers before submitting. A submission with some answers missing scores those questions as zero.

```sh
python grader.py F01 --assess
python grader.py --mastery
```

The two paths start at F01 and 01. The first runs through F10 and continues with I01–I07. The second runs from 01 through 10 including interview prep. Capstones remain independent. If you already have saved practice, your files stay intact. Take the assessments in order to unlock levels in the grader.

## How scoring works

Passing an exercise earns a completion message. Passing every exercise in a level earns a separate congratulations and opens the assessment. The dashboard remembers previous notices in the local, Git-ignored file `.practice/completion.json`. Selecting a specific exercise shows its success again when it passes. Your saved Python files determine your exercise score. The best passing assessment score keeps the next level unlocked, even after a lower retake.

| Command | What you see |
| --- | --- |
| `python grader.py` | Resume at the level of your most recently saved exercise with code. A fresh copy starts at F01. |
| `python grader.py F01 01` | Detailed feedback on your first run |
| `python grader.py F07` | The foundations module on collections |
| `python grader.py --core` | The first unfinished level in the original curriculum |
| `python grader.py 02` | The progress bar and feedback for level 02 |
| `python grader.py 01 03` | Detailed results for exercise 03 and the progress bar for all 20 beginner exercises |
| `python grader.py 05` | Algorithms practice and progress |
| `python grader.py 06 01` | Grade Repeat visitors and see the recommended LeetCode challenge when it passes |
| `python grader.py C01` | Show the [capstone](capstones/README.md) dashboard and five milestone results |
| `python grader.py C01 04 --hint 2` | Request direction for the spending summary without running the project |
| `python grader.py --all` | A plain summary for every level including interview prep and capstones |

Each position in the bar represents one exercise in order. `#` means passed, `!` means needs work and `.` means unstarted. The next command points to the first unfinished exercise. The grader rechecks the whole level for progress and shows the most recently saved attempt. Supply an exercise number to see a different attempt.

A starter containing only comments is unstarted. Every check must pass for credit. A failed check, an error or a ten-second timeout counts as an attempt that needs work. Selecting a single exercise gives a nonzero exit status until it passes. Unstarted files alone do not fail a full level check.

## Working with the grader

Use the filenames, variable names and parameter order specified in the course guides. In F01–F07 the grader runs scripts and supplies input lines automatically. Read those lines at the top level when requested. F08–F10 and most original exercises use named functions. The grader shows printed output, including prints before an error. The first 8,000 characters of each captured output are shown. Exercises that teach printing check the exact lines.

For function exercises, keep interactive demonstrations under a main guard (`if __name__ == "__main__":`). The grader skips that block. Run the file directly to see output from that block or run local assertions. In [Testing](review/10_testing/README.md), use the grader to supply the behavior your tests check.

[The runner](grader.py) uses [beginner checks](tests/beginners.py), [behavior checks](tests/check.py) and [testing challenges](tests/challenges.py). It executes local Python code, so only run copies you trust.

## Course order

| # | Course | Topics |
|---|---|---|
| 01 | [Beginners](review/01_beginners/README.md) | Variables to calculator |
| 02 | [Developers](review/02_developers/README.md) | Text matching to log file summary |
| 03 | [Object oriented programming](review/03_object_oriented_programming/README.md) | Classes to login monitor |
| 04 | [Data structures](review/04_data_structures/README.md) | Lists to activity report |
| 05 | [Algorithms](interview_prep/05_algorithms/README.md) | Linear search to weighted paths |
| 06 | [LeetCode prep](interview_prep/06_leetcode_prep/README.md) | Apply 24 patterns to original problems |
| 07 | [Type hints and generics](review/07_type_hints_and_generics/README.md) | Annotations to typed totals |
| 08 | [Functions and callbacks](review/08_functions_and_callbacks/README.md) | Function values to notification pipeline |
| 09 | [Iteration and generators](review/09_iteration_and_generators/README.md) | Comprehensions to streaming batches |
| 10 | [Testing](review/10_testing/README.md) | Assertions to integration |

## From data structures to interview practice

In level 04, you choose a collection. In level 05, you practice how to process it efficiently. In level 06, you apply those techniques to new problems. For example, [Read and write positions](interview_prep/05_algorithms/exercise_03_compact.py) teaches you to reuse space in a list. [Repair a playlist](interview_prep/06_leetcode_prep/exercise_03_repair_a_playlist.py) adds a rule for filling unused positions and links to the related LeetCode challenge.

The [practice map](interview_prep/06_leetcode_prep/README.md#practice-map) links every task to a simpler lesson and a follow-up challenge. Passing local checks advances your course progress. LeetCode submissions are separate and never required by the grader.

**Returning learners** · Type hints, callbacks, iteration and testing moved from levels 05–08 to 07–10. Interview prep moved from 09 to 06. Open the new paths and use the commands in the updated starters. To continue directly with type hints, run `python grader.py 07`.

## IntelliJ IDEA

Open the project folder and enable Python support in your IDE. Select an installed Python 3.12+ interpreter as the project or module SDK. Open [grader.py](grader.py) and run it for the dashboard. To grade First run, set the script parameters to `F01 01` in the run configuration, or use the terminal command above.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python command unavailable | Try the alternate launcher for your system. After installing Python, reopen the terminal and check the version. |
| No valid Python SDK | Select the Python interpreter for the module containing `grader.py`. To find its path, run `python -c "import sys; print(sys.executable)"` in a working terminal. |
| Cannot open grader.py | Open the terminal in the project root, one directory above the course folders. |
| No output when running a starter | Save your work and run the grader with the course and exercise numbers. |
| Missing attribute or unexpected argument | Compare the spelling and parameters in your file with the grading comment. |
| Input prompt or end-of-file error | In F01–F07 read only the requested lines. For function tasks, use the supplied arguments. |

## Sharing feedback

See [Contributing](CONTRIBUTING.md) for the pull request process and instructions for running the automated checks locally.

When reporting a problem, include your operating system, Python version, grading command, expected result and actual output. Remove private paths and personal data. Keep solutions in your own copy so others can practice from the original prompts.

## License

This project's original code, exercises and documentation are available under the [MIT License](LICENSE).
