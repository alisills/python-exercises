# C15 · Mini SIEM

A fictional security operations team needs a daily summary from several services. Build a small offline security information and event management (SIEM) report that accounts for malformed entries and flags high failure counts.

**Prerequisites** · Intermediate through I07 and practice with dictionaries and files. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Each input line contains exactly two comma-separated fields without quoting. Strip each field and lowercase both. Source must be nonempty. Outcome must be ok or fail. A normalized event is a two-string list [source, outcome]. Only supplied fictional lines are in scope.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `write` describes the expected JSON file after the call. Output paths start absent unless initial contents are shown. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "write": {
    "sources": {
      "web": {
        "ok": 1,
        "fail": 2
      },
      "db": {
        "ok": 1,
        "fail": 1
      }
    },
    "alerts": [
      "web"
    ],
    "rejected": 1
  },
  "args": [
    [
      " Web, fail ",
      "db,ok",
      "bad",
      "web,fail",
      "DB,FAIL",
      "web,ok"
    ],
    2
  ],
  "result": {
    "sources": {
      "web": {
        "ok": 1,
        "fail": 2
      },
      "db": {
        "ok": 1,
        "fail": 1
      }
    },
    "alerts": [
      "web"
    ],
    "rejected": 1
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `normalize(line)`](exercise_01_normalize.py) | Return a normalized event or None if the line violates any input rule. | `python grader.py C15 01` |
| [02 · `ingest(lines)`](exercise_02_ingest.py) | Consume a single-pass iterator of lines. Return a dictionary with events (valid normalized events in order) and rejected (number of invalid lines). | `python grader.py C15 02` |
| [03 · `aggregate(events)`](exercise_03_aggregate.py) | Return a mapping from source to a dictionary with integer ok and fail counts. Include both fields even when one is zero. | `python grader.py C15 03` |
| [04 · `alerts(sources, threshold)`](exercise_04_alerts.py) | Return sources with fail at least the positive threshold, ordered by descending failure count then ascending source. | `python grader.py C15 04` |
| [05 · `publish(path, lines, threshold)`](exercise_05_publish.py) | Consume a single-pass iterator of raw lines. Return sources, alerts and rejected as one dictionary and replace or create the UTF-8 JSON file with that report. | `python grader.py C15 05` |

## Try it yourself

Run `python grader.py C15` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C15 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a second report showing each source's share of accepted events.

[All capstones](../README.md)
