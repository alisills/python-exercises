# F03 · Operators and expressions

[Phase 1](../README.md) · [Previous](../F02_variables_and_types/README.md) · [Next](../F04_strings_and_text/README.md)

## Calculate with runtime inputs

Read one line per input. Convert number text before doing arithmetic. A single equals sign stores a result. Parentheses group the part you want evaluated first. Use the same calculation for every test case.

```python
distance = int(input())
```

Division with / produces a float. Floor division with // rounds down. The percent operator gives the remainder. A decimal input needs float rather than int.

Read one input line per field, in the listed order. Use input() without a prompt. Convert numeric fields as indicated. Store the answer in a top-level variable named result. Print it to inspect it. The grader checks result directly with several inputs.

[Study the concept](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · Run `python grader.py F03` from the repository root.

### Operator reference

| Symbol | Meaning | Example result |
| --- | --- | --- |
| `+`, `-`, `*` | Add, subtract, multiply | `4 + 2 * 3` gives 10 |
| `/` | Divide | `7 / 2` gives 3.5 |
| `//`, `%` | Floor quotient, remainder | `7 // 2` gives 3 and `7 % 2` gives 1 |
| `**` | Raise to a power | `2 ** 3` gives 8 |
| `+=` | Increase an existing value | If points starts at 4, `points += 3` leaves 7 |

A common mistake is forgetting to convert a line of text. The expression `"4" + "2"` joins two pieces of text and produces `"42"`. Numeric addition gives 6. For a second input, read a second line. Rounding is unnecessary unless the task asks for it.

## 01 · Total stock

[exercise_01_total_stock.py](exercise_01_total_stock.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 01`

Addition combines quantities measured in the same units.

Create result at the top level. Numeric results are checked by value.

1. Read two integers for morning and afternoon deliveries. Use input() once per line without a prompt.
2. Calculate the total units delivered. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["11","2"]. Check for 13.

```text
lines ["3","7"] -> 10
lines ["0","8"] -> 8
```

## 02 · Remaining credit

[exercise_02_remaining_credit.py](exercise_02_remaining_credit.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 02`

Subtraction depends on operand order. A negative balance is allowed.

Create result at the top level. Numeric results are checked by value.

1. Read two integers for starting credit and the charge. Use input() once per line without a prompt.
2. Subtract the charge from the starting credit. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["7","7"]. Check for 0.

```text
lines ["10","4"] -> 6
lines ["2","5"] -> -3
```

## 03 · Box capacity

[exercise_03_box_capacity.py](exercise_03_box_capacity.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 03`

Multiplication represents equal groups.

Create result at the top level. Numeric results are checked by value.

1. Read two integers for boxes and items per box. Use input() once per line without a prompt.
2. Calculate the total capacity. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["5","8"]. Check for 40.

```text
lines ["4","3"] -> 12
lines ["9","0"] -> 0
```

## 04 · Shared bill

[exercise_04_shared_bill.py](exercise_04_shared_bill.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 04`

Ordinary division keeps fractional shares.

Create result at the top level. Numeric results are checked by value.

1. Read a decimal bill and a positive integer guest count. Use input() once per line without a prompt.
2. Calculate the cost per guest without rounding. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["12","3"]. Check for 4.

```text
lines ["9","2"] -> 4.5
lines ["2","3"] -> 0.6666666666666666
```

## 05 · Full trays

[exercise_05_full_trays.py](exercise_05_full_trays.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 05`

Floor division counts complete groups for nonnegative quantities.

Create result at the top level. Numeric results are checked by value.

1. Read two integers for item count and positive tray size. Use input() once per line without a prompt.
2. Calculate the number of completely filled trays. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["12","4"]. Check for 3.

```text
lines ["17","5"] -> 3
lines ["3","6"] -> 0
```

## 06 · Loose items

[exercise_06_loose_items.py](exercise_06_loose_items.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 06`

The remainder tells you what cannot fill another group.

Create result at the top level. Numeric results are checked by value.

1. Read a nonnegative item count and positive pack size as integers. Use input() once per line without a prompt.
2. Calculate how many items are left outside full packs. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["12","4"]. Check for 0.

```text
lines ["17","5"] -> 2
lines ["3","6"] -> 3
```

## 07 · Square tiles

[exercise_07_square_tiles.py](exercise_07_square_tiles.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 07`

The exponent operator ** raises a number to a power.

Create result at the top level. Numeric results are checked by value.

1. Read an integer side length. Use input() once per line without a prompt.
2. Use exponentiation to calculate the square area. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "9". Check for 81.

```text
lines ["4"] -> 16
lines ["0"] -> 0
```

## 08 · Round trip

[exercise_08_round_trip.py](exercise_08_round_trip.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 08`

Multiplication happens before addition unless parentheses change the grouping.

Create result at the top level. Numeric results are checked by value.

1. Read integer distances for two consecutive legs. Use input() once per line without a prompt.
2. Find the total distance for both legs and the return by the same route. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["0","4"]. Check for 8.

```text
lines ["2","3"] -> 10
lines ["8","1"] -> 18
```

## 09 · Unit price

[exercise_09_unit_price.py](exercise_09_unit_price.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 09`

Do the arithmetic with numeric values. Directly adding strings joins their characters.

Create result at the top level. Numeric results are checked by value.

1. Read a decimal subtotal and a positive integer quantity. Use input() once per line without a prompt.
2. Find the unit cost after a flat discount of 2 on the entire subtotal. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["2","1"]. Check for 0.

```text
lines ["12","4"] -> 2.5
lines ["5","2"] -> 1.5
```

## 10 · Clock hours

[exercise_10_clock_hours.py](exercise_10_clock_hours.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 10`

A 24-hour clock cycles back to zero after 23.

Create result at the top level. Numeric results are checked by value.

1. Read integer starting hour and hours to advance. Use input() once per line without a prompt.
2. Compute the new hour in the range 0 through 23. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["0","24"]. Check for 0.

```text
lines ["23","3"] -> 2
lines ["12","48"] -> 12
```

## 11 · Signed difference

[exercise_11_signed_difference.py](exercise_11_signed_difference.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 11`

The built-in abs reports the distance from zero.

Create result at the top level. Numeric results are checked by value.

1. Read two integer readings. Use input() once per line without a prompt.
2. Find the nonnegative distance between the readings. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["8","8"]. Check for 0.

```text
lines ["2","7"] -> 5
lines ["-4","2"] -> 6
```

## 12 · Update balance

[exercise_12_update_balance.py](exercise_12_update_balance.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 12`

An augmented assignment updates an existing variable from its old value.

Create result at the top level. Numeric results are checked by value.

1. Read two integers for balance and adjustment. Use input() once per line without a prompt.
2. Use augmented assignment to apply the signed adjustment to the balance. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["9","-9"]. Check for 0.

```text
lines ["40","-8"] -> 32
lines ["2","5"] -> 7
```

## 13 · Mean temperature

[exercise_13_mean_temperature.py](exercise_13_mean_temperature.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 13`

An arithmetic mean weights all readings equally. Keep negative signs.

Create result at the top level. Numeric results are checked by value.

1. Read three decimal temperatures. Use input() once per line without a prompt.
2. Calculate the mean without rounding. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["3","4","5"]. Check for 4.

```text
lines ["1","2","6"] -> 3
lines ["-6","0","3"] -> -1
```

## 14 · Discounted price

[exercise_14_discounted_price.py](exercise_14_discounted_price.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 14`

A percentage describes a fraction out of 100. The amount saved differs from the final cost.

Create result at the top level. Numeric results are checked by value.

1. Read two decimal numbers for price and percentage discount. Use input() once per line without a prompt.
2. Compute the price after discount without rounding. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["30","15"]. Check for 25.5.

```text
lines ["80","25"] -> 60
lines ["10","0"] -> 10
```

## 15 · Project ticket counter

[exercise_15_project_ticket_counter.py](exercise_15_project_ticket_counter.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html#numbers) · `python grader.py F03 15`

Project. Combine rates, counts and a fixed charge in a single checkout.

Create result at the top level. Numeric results are checked by value.

1. Read three integers for adults, children and cash paid. Use input() once per line without a prompt.
2. Adult tickets cost 12 each and child tickets 5. Charge 2 once per order. Calculate change, allowing negative results. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["0","3","17"]. Check for 0.

```text
lines ["2","1","40"] -> 9
lines ["1","0","10"] -> -4
```
