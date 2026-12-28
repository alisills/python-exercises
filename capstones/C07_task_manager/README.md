# C07 · Task Manager

A club secretary keeps a shared checklist between meetings. Save new tasks, finish old ones and return an ordered agenda.

**Prerequisites** · Intermediate through I07. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Tasks are dictionaries with a unique positive integer id, a nonblank title string and a Boolean done flag. Lists preserve creation order. Commands are [add, title] or [finish, id] lists with string operation names. File paths hold UTF-8 JSON task lists.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `read` describes the initial JSON file. `write` describes the expected JSON file after the call. Output paths start absent unless initial contents are shown. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "read": [
    {
      "id": 2,
      "title": "Call",
      "done": false
    },
    {
      "id": 5,
      "title": "Buy",
      "done": true
    }
  ],
  "write": [
    {
      "id": 2,
      "title": "Call",
      "done": true
    },
    {
      "id": 5,
      "title": "Buy",
      "done": true
    },
    {
      "id": 6,
      "title": "Read",
      "done": false
    }
  ],
  "args": [
    [
      [
        "add",
        " Read "
      ],
      [
        "finish",
        2
      ]
    ]
  ],
  "result": [
    "Read"
  ]
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `add_task(tasks, title)`](exercise_01_add_task.py) | Return a new list with one unfinished task. Strip the supplied title and reject blank text with ValueError. Use one more than the largest ID or start at one. | `python grader.py C07 01` |
| [02 · `finish(tasks, task_id)`](exercise_02_finish.py) | Return tasks with the matching ID marked done. Repeating completion is allowed. Raise ValueError for an unknown ID. | `python grader.py C07 02` |
| [03 · `agenda(tasks)`](exercise_03_agenda.py) | Return a list of unfinished titles in creation order. Annotate tasks as list[dict] and the return as list[str]. | `python grader.py C07 03` |
| [04 · `load_tasks(path)`](exercise_04_load_tasks.py) | Return the decoded list. For a missing file return an empty list without creating a file. Assume existing JSON is valid. | `python grader.py C07 04` |
| [05 · `meeting(path, commands)`](exercise_05_meeting.py) | Load the list, apply commands in order, replace the file and return the agenda. Raise ValueError on invalid titles or IDs without saving any changes. | `python grader.py C07 05` |

## Try it yourself

Run `python grader.py C07` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C07 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a separate module for exporting unfinished tasks as text.

[All capstones](../README.md)
