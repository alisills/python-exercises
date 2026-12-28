# C02 · Contact Manager

A volunteer coordinator needs an offline address book. Apply a batch of changes, save the updated directory and find people by part of their name.

**Prerequisites** · Foundations through F10. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

A directory maps unique names to phone strings. Names are case-sensitive keys. Phone numbers contain only ASCII digits and may start with zero. All names supplied are nonblank. Changes are lists of [name, phone] pairs. A null phone requests deletion.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `read` describes the initial JSON file. `write` describes the expected JSON file after the call. Output paths start absent unless initial contents are shown. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "read": {
    "Ada": "012",
    "Bo": "99"
  },
  "write": {
    "Ada": "034",
    "Kim": "5"
  },
  "args": [
    [
      [
        "Ada",
        "034"
      ],
      [
        "Bo",
        null
      ],
      [
        "Kim",
        "5"
      ]
    ],
    "ad"
  ],
  "result": [
    "Ada"
  ]
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `valid_phone(phone)`](exercise_01_valid_phone.py) | Return a Boolean accepting only nonempty strings of ASCII digits. Reject spaces, signs and all other types. | `python grader.py C02 01` |
| [02 · `update(book, changes)`](exercise_02_update.py) | Return a new directory after applying changes in order. Insert or replace numbers, ignore absent deletions and raise ValueError for any invalid non-null phone. | `python grader.py C02 02` |
| [03 · `search(book, query)`](exercise_03_search.py) | Return matching names sorted in Python string order. Match any substring using casefold on both sides. Empty query matches all. | `python grader.py C02 03` |
| [04 · `save_book(path, book)`](exercise_04_save_book.py) | Replace or create the UTF-8 JSON file with the supplied directory. Return value ignored. | `python grader.py C02 04` |
| [05 · `manage(path, changes, query)`](exercise_05_manage.py) | Read the UTF-8 JSON directory or start empty if absent. Apply the batch, replace the file and return matching names. On invalid phone raise ValueError and leave storage untouched. | `python grader.py C02 05` |

## Try it yourself

Run `python grader.py C02` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C02 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a CSV export that preserves leading zeros.

[All capstones](../README.md)
