# C06 · Library Manager

A reading room lends individually numbered copies. Keep track of who has each copy and produce the available shelf list after a shift.

**Prerequisites** · Intermediate through I07. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

A catalog maps unique copy IDs to titles. Loans map borrowed IDs to reader names. Actions are [operation, copy ID, reader] lists with operation borrow or return. Use exact string matching. Every supplied loan belongs to the catalog.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. For Book, result shows the fields of the constructed object. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    {
      "B": "Sea",
      "A": "Sun",
      "C": "Sea"
    },
    {
      "A": "Jo"
    },
    [
      [
        "borrow",
        "B",
        "Bo"
      ],
      [
        "return",
        "A",
        "Jo"
      ]
    ]
  ],
  "result": {
    "loans": {
      "B": "Bo"
    },
    "available": [
      "C",
      "A"
    ]
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `Book(copy_id, title)`](exercise_01_book.py) | Create a dataclass named Book with public fields copy_id and title, both annotated as str. Equal field values must compare equal. | `python grader.py C06 01` |
| [02 · `borrow(catalog, loans, copy_id, reader)`](exercise_02_borrow.py) | Return updated loans as a new dictionary. Raise ValueError for an unknown or already borrowed copy. | `python grader.py C06 02` |
| [03 · `give_back(loans, copy_id, reader)`](exercise_03_give_back.py) | Return a new loan mapping without that copy. Raise ValueError if absent or held by a different reader. | `python grader.py C06 03` |
| [04 · `available(catalog, loans)`](exercise_04_available.py) | Return available copy IDs sorted by title then ID. | `python grader.py C06 04` |
| [05 · `run_library(catalog, loans, actions)`](exercise_05_run_library.py) | Apply actions in order and return a dictionary with loans and available. Raise ValueError for any illegal loan or return. | `python grader.py C06 05` |

## Try it yourself

Run `python grader.py C06` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C06 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a reservation queue for a borrowed copy.

[All capstones](../README.md)
