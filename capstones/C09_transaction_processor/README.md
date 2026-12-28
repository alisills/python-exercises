# C09 · Transaction Processor

A fictional game arcade transfers points between player accounts. Replay requests in order, avoid duplicate charges and report rejected transfers.

**Prerequisites** · Intermediate through I07. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Balances map known account names to nonnegative integer points. Requests are [ID, sender, recipient, amount] lists. The first three entries are nonempty strings. IDs and accounts are case-sensitive. An invalid transfer has unknown or identical accounts, a nonpositive or non-integer amount (including Boolean), or insufficient points.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `read` describes the initial JSON file. `write` describes the expected JSON file after the call. Output paths start absent unless initial contents are shown. A list stands in for an iterator in the examples. For lazy results, result shows the yielded items. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "read": {
    "a": 100,
    "b": 5
  },
  "write": {
    "a": 70,
    "b": 35
  },
  "args": [
    [
      [
        "t1",
        "a",
        "b",
        40
      ],
      [
        "t2",
        "b",
        "a",
        10
      ]
    ]
  ],
  "result": {
    "balances": {
      "a": 70,
      "b": 35
    },
    "rejected": []
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `valid_transfer(balances, request)`](exercise_01_valid_transfer.py) | Return a Boolean using all transfer rules. A sender may spend their entire balance. | `python grader.py C09 01` |
| [02 · `transfer(balances, request)`](exercise_02_transfer.py) | Return a new balance mapping for one valid transfer. Raise ValueError for invalid transfers. | `python grader.py C09 02` |
| [03 · `unique_requests(requests)`](exercise_03_unique_requests.py) | Yield the first request per ID in input order from a single-pass iterator. Return a lazy iterator. Ignore later copies even with different amounts. | `python grader.py C09 03` |
| [04 · `process(balances, requests)`](exercise_04_process.py) | Process first occurrences only. Skip invalid transfers and return a dictionary with balances and rejected (invalid IDs in encounter order). Even rejected IDs are consumed. | `python grader.py C09 04` |
| [05 · `settle(path, requests)`](exercise_05_settle.py) | Read an existing UTF-8 JSON balance mapping. Process the batch, replace the file with final balances only and return the full process report. | `python grader.py C09 05` |

## Try it yourself

Run `python grader.py C09` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C09 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a receipt listing opening and closing points per player.

[All capstones](../README.md)
