# C11 · Authentication Log Analyzer

A fictional training lab wants to identify accounts with repeated failed sign-ins since their last success. Report current streaks separately from historical failures.

**Prerequisites** · Intermediate through I07 and practice with dictionaries and files. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Events are [second, account, outcome] lists ordered by nondecreasing nonnegative integer time. Outcome is fail or ok. Ties follow file order. Accounts are case-sensitive. Use only the supplied fictional data.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    [
      [
        0,
        "Jo",
        "fail"
      ],
      [
        3,
        "Jo",
        "ok"
      ],
      [
        8,
        "Jo",
        "fail"
      ],
      [
        9,
        "Bo",
        "fail"
      ],
      [
        10,
        "Jo",
        "fail"
      ]
    ],
    10,
    10,
    2
  ],
  "result": {
    "failures": {
      "Jo": 3,
      "Bo": 1
    },
    "streaks": {
      "Jo": 2,
      "Bo": 1
    },
    "flagged": [
      "Jo"
    ]
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `window(events, now, span)`](exercise_01_window.py) | Return events between now minus span and now inclusive, preserving order. Times and span are nonnegative. | `python grader.py C11 01` |
| [02 · `failures(events)`](exercise_02_failures.py) | Return counts of failures by account. Omit accounts with no failures. | `python grader.py C11 02` |
| [03 · `streaks(events)`](exercise_03_streaks.py) | Return current positive failure streaks per account. A success clears only that account. | `python grader.py C11 03` |
| [04 · `flagged(counts, threshold)`](exercise_04_flagged.py) | Return sorted account names whose supplied streak reaches the positive threshold. | `python grader.py C11 04` |
| [05 · `audit(events, now, span, threshold)`](exercise_05_audit.py) | Return failures, streaks and flagged in a dictionary calculated only within the inclusive window. Begin each window with empty streaks. | `python grader.py C11 05` |

## Try it yourself

Run `python grader.py C11` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C11 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Report the longest failure streak for each account.

[All capstones](../README.md)
