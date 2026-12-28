# C14 · Security Event Correlator

A training team studies fictional account recovery. Link an acceptance to the most recent denial for that account and highlight short intervals for review.

**Prerequisites** · Intermediate through I07 and practice with dictionaries and files. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Events are [second, account, outcome] lists with integer times and outcome denied or accepted. Account names are case-sensitive. Equal timestamps follow input order. A link is [account, denial second, acceptance second]. A linked pair is a review cue only.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    [
      [
        7,
        "A",
        "accepted"
      ],
      [
        5,
        "B",
        "accepted"
      ],
      [
        3,
        "A",
        "accepted"
      ],
      [
        2,
        "A",
        "denied"
      ],
      [
        1,
        "B",
        "denied"
      ],
      [
        0,
        "A",
        "denied"
      ]
    ],
    1
  ],
  "result": [
    [
      "A",
      2,
      3
    ]
  ]
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `chronological(events)`](exercise_01_chronological.py) | Return a list ordered by increasing second. Preserve input order within each second. | `python grader.py C14 01` |
| [02 · `group_events(events)`](exercise_02_group_events.py) | Group events by account into a dictionary of lists of complete events in encounter order. Empty input gives an empty mapping. | `python grader.py C14 02` |
| [03 · `link(events)`](exercise_03_link.py) | For chronological events return links in acceptance order. A denial replaces that account's pending denial. Acceptance consumes it once. Ignore acceptance without a pending denial. | `python grader.py C14 03` |
| [04 · `recent(links, span)`](exercise_04_recent.py) | Keep links whose elapsed time is at most the nonnegative span, preserving order. Return a list. | `python grader.py C14 04` |
| [05 · `correlate(events, span)`](exercise_05_correlate.py) | Put unsorted events in chronological order, link them and return recent links in acceptance order. Use the same tie and consumption rules. | `python grader.py C14 05` |

## Try it yourself

Run `python grader.py C14` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C14 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Group the links by account and report the shortest interval for each.

[All capstones](../README.md)
