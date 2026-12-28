# C01 · Personal Expense Tracker

A commuter wants to replace a weekly spending ledger and see where the money went. Build a Python application that accepts a batch of purchases, stores them in a spreadsheet-friendly file and reports totals by category. A bad purchase must never wipe out the previous week.

**Prerequisites** · [Foundations through F10](../../foundations/README.md). Use Python 3.12+ and the standard library. Work in the five starter files below. Keep each public function importable. Choose your own helpers and internal design.

## What goes in and what comes out

Each expense is a dictionary with exactly three keys. Here is the second purchase from [sample.csv](sample.csv).

```json
{"category": "Food", "description": "Café, lunch", "cents": 825}
```

Use integer cents throughout. All paths are pathlib.Path objects with an existing parent. Keep input lists and dictionaries unchanged. Preserve original text including capitalization and surrounding spaces. Return results to the caller. Keep prompts, printing and local checks out of imports.

For all three sample purchases, the expected report is

```json
{"total_cents": 1375, "by_category": {"Travel": 550, "Food": 825}}
```

## Acceptance criteria

Run `python grader.py C01` from the project root for the dashboard. The first four milestones can be tested independently with prepared inputs. Each command below focuses feedback on one milestone.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · Validate](exercise_01_validate_expenses.py) · `is_valid(expense)` | Return True or False for a dictionary. Reject missing or extra keys, non-string or blank category or description, and cents that are zero, negative, Boolean or any type other than int. | `python grader.py C01 01` |
| [02 · Save](exercise_02_save_expenses.py) · `save_expenses(path, expenses)` | Create or replace a UTF-8 CSV using valid records. Write the header category,description,cents in that order, even for an empty list. Preserve order and duplicates. Return value is ignored. | `python grader.py C01 02` |
| [03 · Load](exercise_03_load_expenses.py) · `load_expenses(path)` | Read a valid ledger without changing it. Return a list in file order with integer cents. A header alone gives an empty list. Let FileNotFoundError propagate for a missing path. | `python grader.py C01 03` |
| [04 · Summarize](exercise_04_summarize_expenses.py) · `summarize(expenses)` | Return the two report fields above for valid records. Count repeats and group by exact category. Empty input yields zero and an empty category dictionary. | `python grader.py C01 04` |
| [05 · Integrate](exercise_05_build_tracker.py) · `track(path, expenses)` | Combine the earlier milestones. Reject a batch containing any invalid record with ValueError before creating or changing a file. Otherwise replace the ledger, reload it and return its summary. An empty list is a valid replacement. | `python grader.py C01 05` |

Import sibling modules by their filenames without the .py extension. The grader checks observable behavior using temporary files. It does not inspect which helpers you call. No interactive menu is required.

## Try it yourself

Use fictional purchases and a temporary output path. Compare your report with the example, then try replacing it with a batch whose last purchase costs zero. Verify that the saved bytes have not changed. Keep the sample file intact.

For help, try `python grader.py C01 05 --hint 1`. Change the final number to 2 for direction or 3 for a breakdown. A hint never runs your application.

**Optional extension** · Build a terminal menu around your working functions and display amounts in dollars and cents. Keep it separate from the graded interfaces.
