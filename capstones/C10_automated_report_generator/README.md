# C10 · Automated Report Generator

A community garden receives harvest logs from several plots. Turn a stream of measurements into a repeatable weekly report.

**Prerequisites** · Intermediate through I07. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Records are two-item lists [plot, kilograms] with nonempty text labels and nonnegative integers. Source lines contain a plot, a comma and a whole number. There are no embedded commas or malformed nonblank lines. Preserve label case.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `write` describes the expected JSON file after the call. Output paths start absent unless initial contents are shown. A list stands in for an iterator in the examples. For lazy results, result shows the yielded items. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "write": {
    "total": 10,
    "groups": [
      [
        "Z",
        7
      ],
      [
        "A",
        3
      ]
    ]
  },
  "args": [
    [
      "Z,2",
      "",
      "A,3",
      " Z,5 "
    ],
    3
  ],
  "result": {
    "total": 10,
    "groups": [
      [
        "Z",
        7
      ],
      [
        "A",
        3
      ]
    ]
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `records(lines)`](exercise_01_records.py) | Yield records lazily from a single-pass iterator of lines. Skip blank lines and strip both fields. Convert weight to int. | `python grader.py C10 01` |
| [02 · `totals(rows)`](exercise_02_totals.py) | Consume a single-pass iterator of records and return a mapping of total weight by plot. Retain plots with zero total. | `python grader.py C10 02` |
| [03 · `leaders(groups, limit)`](exercise_03_leaders.py) | Return at most limit [plot, total] lists, largest weight first then ascending name. Limit is nonnegative. | `python grader.py C10 03` |
| [04 · `report(rows, limit)`](exercise_04_report.py) | Return total (weight across every record) and groups (the leaders list) as a dictionary. Input rows are a list. | `python grader.py C10 04` |
| [05 · `publish(path, lines, limit)`](exercise_05_publish.py) | Consume a single-pass iterator of source lines. Replace or create the UTF-8 JSON report at path and return the same dictionary. Empty input gives total zero and groups []. | `python grader.py C10 05` |

## Try it yourself

Run `python grader.py C10` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C10 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add an optional plain-text rendering and a regression test for tied totals.

[All capstones](../README.md)
