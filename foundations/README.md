# Phase 1 · Python foundations

[Project home](../README.md) · [First lesson](F01_getting_started/README.md) · [First starter](F01_getting_started/exercise_01_first_run.py) · [Next · Intermediate Python](../intermediate/README.md)

The 180 exercises build from running a saved file to producing a report from imperfect event data. Each module starts with a short explanation and an example. Its numbered files include study links, examples, coding tasks and the grading command. All grading uses the standard library and runs locally.

| Module | Exercises | Skill |
| --- | ---: | --- |
| [F01 · Getting started](F01_getting_started/README.md) | 10 | Run a file and read the console |
| [F02 · Variables and types](F02_variables_and_types/README.md) | 15 | Store and update information |
| [F03 · Operators and expressions](F03_operators_and_expressions/README.md) | 15 | Calculate with runtime inputs |
| [F04 · Strings and text](F04_strings_and_text/README.md) | 20 | Clean, inspect and format text |
| [F05 · Conditions and logic](F05_conditions_and_logic/README.md) | 15 | Make one decision for each input |
| [F06 · Loops and iteration](F06_loops_and_iteration/README.md) | 20 | Repeat work and accumulate results |
| [F07 · Collections](F07_collections/README.md) | 25 | Choose and transform containers |
| [F08 · Functions and scope](F08_functions_and_scope/README.md) | 20 | Build reusable operations |
| [F09 · Debugging and exceptions](F09_debugging_and_exceptions/README.md) | 20 | Reproduce failures and handle specific errors |
| [F10 · Files and structured data](F10_files_and_structured_data/README.md) | 20 | Process text, CSV and JSON |

## One exercise at a time

1. Read the introduction to the module. Start a new file only by opening the next supplied starter. Keep its name unchanged.
2. Write code under each **TODO**. A **Self-check** tells you what to try or look for when you run the file. Leave it as a comment. Some exercises need only one TODO.
3. Run the file directly to practice. For instance, from the project root use `python foundations/F01_getting_started/exercise_01_first_run.py`.
4. Save and run the printed grading command, such as `python grader.py F01 01`. Your editor may refer to the terminal as the console. If a check fails, try exactly the input shown, then change one thing at a time.
5. Run `python grader.py` to resume the most recently saved exercise containing code. Complete the level and pass its [mastery assessment](../assessments/README.md) with 80% or higher before advancing. After F10, continue with [Intermediate](../intermediate/README.md).

## How to read the examples

- **F01–F02** · An output such as `"North\nSouth"` means two printed lines. The outer quotes show where the text starts and ends. Do not print them. For input examples, press Enter after each item.
- **F03–F07** · In `lines ["8","3"]`, type 8, press Enter, then type 3 and press Enter. An empty string means press Enter immediately. The grader repeats the saved script with fresh inputs. Store the computed answer in `result` outside a function. Print it to compare with the expected result after the arrow.
- **F08–F09** · The grader calls a function. The part before the arrow shows a call and the part after it shows the expected return value or exception. You will learn to write your own checks in the [functions guide](F08_functions_and_scope/README.md).
- **F10** · The grader supplies temporary paths. In a file example, `\n` represents a line break. Quoted JSON text may use `\"` to show a quote inside a string. Use the decoded text when creating your own practice files.

## Independent checkpoints

After each pair of modules, close the earlier starters and make a small variation in your own local scratch file. For a first attempt, use only the course guide and linked documentation. Then use a tutor or AI to review your test cases. If a suggestion changes the behavior, add a failing case before changing your implementation.

| After | Build independently | Check |
| --- | --- | --- |
| F02 | A parcel label with a destination, item count and tracking code | A tracking code of 0012 retains its zeros |
| F04 | A receipt from a trimmed product name, count and unit cost | Three items at 1.50 display a total of 4.50 |
| F06 | A counter of completed runs of S in a status string | SSFSSS has two runs, including the last one |
| F08 | A reusable function grouping books by author | Repeated authors keep all titles in input order |
| F10 | A second report grouping accepted events by status | Reconcile accepted and rejected rows with the input count |

These extra checkpoints are ungraded. Local grading checks selected inputs and some syntax. It cannot verify your editor setup, independence, every local assertion, or how you debugged a problem.
