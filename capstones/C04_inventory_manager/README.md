# C04 · Inventory Manager

A school supply counter receives deliveries and issues supplies. Reconcile a shift and identify items to reorder without letting stock go negative.

**Prerequisites** · Foundations through F10. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Stock maps case-sensitive item names to nonnegative integer quantities. Movements are [item, signed integer change] lists. Prices are nonnegative integer cents keyed by item. Each final item has a price.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    {
      "Pen": 4,
      "Pad": 2
    },
    [
      [
        "Pen",
        -2
      ],
      [
        "Bag",
        3
      ],
      [
        "Pad",
        -2
      ]
    ],
    {
      "Pen": 10,
      "Pad": 25,
      "Bag": 50
    },
    2
  ],
  "result": {
    "stock": {
      "Pen": 2,
      "Pad": 0,
      "Bag": 3
    },
    "reorder": [
      "Pad",
      "Pen"
    ],
    "value_cents": 170
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `adjust(stock, item, change)`](exercise_01_adjust.py) | Return an updated copy. Start unknown items at zero and retain zero counts. Raise ValueError for a negative result. | `python grader.py C04 01` |
| [02 · `reconcile(stock, movements)`](exercise_02_reconcile.py) | Apply movements in order to a copy and return final stock. Raise ValueError as soon as any balance goes negative. | `python grader.py C04 02` |
| [03 · `reorder(stock, limit)`](exercise_03_reorder.py) | Return names with quantity at or below limit sorted by quantity then name. | `python grader.py C04 03` |
| [04 · `value_cents(stock, prices)`](exercise_04_value_cents.py) | Return the total stock value in cents. Ignore unrelated prices. Empty stock is worth zero. | `python grader.py C04 04` |
| [05 · `close_shift(stock, movements, prices, limit)`](exercise_05_close_shift.py) | Return stock, reorder and value_cents in one dictionary using final quantities. Reject the same invalid shifts as reconcile. | `python grader.py C04 05` |

## Try it yourself

Run `python grader.py C04` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C04 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Suggest reorder quantities up to a target level.

[All capstones](../README.md)
