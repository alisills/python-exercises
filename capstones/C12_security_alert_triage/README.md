# C12 · Security Alert Triage

A simulated help desk can review only a few alerts per shift. Score fictional alerts consistently and give the next team a clear backlog.

**Prerequisites** · Intermediate through I07 and practice with dictionaries and files. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Alerts are lists [ID, severity, important, repeats]. IDs are distinct strings. Severity is low, medium or high. The important flag is Boolean and repeats is a nonnegative integer. Scores use a fictional classroom rubric.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    [
      [
        "K",
        "low",
        true,
        3
      ],
      [
        "A",
        "high",
        false,
        0
      ],
      [
        "X",
        "medium",
        true,
        8
      ]
    ],
    2
  ],
  "result": {
    "review": [
      "X",
      "K"
    ],
    "backlog": [
      "A"
    ]
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `priority(alert)`](exercise_01_priority.py) | Return a score. Base points are 1 for low, 2 for medium and 3 for high. Add two for important assets and one for at least three repeats. | `python grader.py C12 01` |
| [02 · `score_all(alerts)`](exercise_02_score_all.py) | Return [ID, score] pairs as lists in original order, using the priority rules. | `python grader.py C12 02` |
| [03 · `queue(scored)`](exercise_03_queue.py) | Return IDs ordered by descending score then ascending ID. | `python grader.py C12 03` |
| [04 · `allocate(ids, capacity)`](exercise_04_allocate.py) | For an ordered ID list and nonnegative capacity return a dictionary with review and backlog lists in the same order. Fill available slots from the front. | `python grader.py C12 04` |
| [05 · `triage(alerts, capacity)`](exercise_05_triage.py) | Score and order all alerts before allocating them. Return review and backlog ID lists in a dictionary. | `python grader.py C12 05` |

## Try it yourself

Run `python grader.py C12` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C12 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Produce a human-readable reason for each assigned priority.

[All capstones](../README.md)
