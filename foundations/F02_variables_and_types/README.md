# F02 · Variables and types

[Phase 1](../README.md) · [Previous](../F01_getting_started/README.md) · [Next](../F03_operators_and_expressions/README.md)

## Store and update information

Assignment gives a value a name. The right side is evaluated first. Later statements can read that name. Text, integers, decimal numbers and Boolean values behave differently even when they look similar on screen.

```python
city = "Lima"
```

A name without quotes refers to a value you already created. input() pauses for one line and returns text, even when you type digits.

Create the named variables at the left margin. Print only the requested lines. Starting at exercise 11, use input() without a prompt.

[Study the concept](https://docs.python.org/3.12/tutorial/introduction.html) · Run `python grader.py F02` from the repository root.

### Names, values and conversions

Read assignment from right to left. In `copies = 6`, Python first evaluates the number 6, then binds the name copies to that value. A later assignment changes the binding. Names are case-sensitive. Choose names beginning with a letter and use underscores between words.

| Type | Example | Use |
| --- | --- | --- |
| str | `"042"` | Text, including meaningful leading zeros |
| int | `42` | Whole quantities |
| float | `4.2` | Numbers with a fractional part |
| bool | `False` | A yes or no state |
| NoneType | `None` | Absence of a value |

Use `int`, `float` or `str` to convert a value. For example, `int("06")` produces 6. Conversion creates a value, so keep it under a name if you need it again. In exercises 11–15 run once with the sample, then enter new values without editing the program.

## 01 · Text names

[exercise_01_text_names.py](exercise_01_text_names.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 01`

A variable lets you refer to text later without retyping it.

Create the named variables at the top level and print the requested output.

1. Create a variable called first_name with the text Alex.
2. Print the value through the variable.

**Self-check** · Check the console shows Alex with no surrounding quotes.

```text
output "Alex"
```

## 02 · Integers

[exercise_02_integers.py](exercise_02_integers.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 02`

An integer describes a whole quantity. Quoting digits turns them into text.

Create the named variables at the top level and print the requested output.

1. Store the whole number 12 in seats.
2. Print seats.

**Self-check** · Verify the displayed number is 12 and the grader recognizes an integer.

```text
output "12"
```

## 03 · Decimals

[exercise_03_decimals.py](exercise_03_decimals.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 03`

A decimal point creates a floating-point number. Display may omit a trailing zero.

Create the named variables at the top level and print the requested output.

1. Store the decimal number 2.75 in price.
2. Print price.

**Self-check** · Verify the console shows 2.75.

```text
output "2.75"
```

## 04 · Boolean flags

[exercise_04_boolean_flags.py](exercise_04_boolean_flags.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 04`

A Boolean stores a yes or no decision. Python spells these values True and False.

Create the named variables at the top level and print the requested output.

1. Give the variable available the Boolean value True.
2. Create sold_out with the opposite Boolean value.
3. Print available and sold_out in that order on one line separated by one space.

```text
output "True False"
```

## 05 · Numeric text

[exercise_05_numeric_text.py](exercise_05_numeric_text.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 05`

Identifiers can contain leading zeros that must remain part of the text.

Create the named variables at the top level and print the requested output.

1. Store the text 007 in badge.
2. Store the integer 7 in number.
3. Print badge followed by number with one space between them.

```text
output "007 7"
```

## 06 · No value

[exercise_06_no_value.py](exercise_06_no_value.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 06`

None represents an absent value. It is different from an empty string or zero.

Create the named variables at the top level and print the requested output.

1. Create middle_name with the value None.
2. Create nickname with an empty string.
3. Print only middle_name.

**Self-check** · Check that the console shows None.

```text
output "None"
```

## 07 · Reassignment

[exercise_07_reassignment.py](exercise_07_reassignment.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 07`

A later assignment changes what a name refers to.

Create the named variables at the top level and print the requested output.

1. Set status to the text draft and print it.
2. Reassign status to the text sent.
3. Print status again.

**Self-check** · Check that draft appears before sent.

```text
output "draft\nsent"
```

## 08 · Copy a value

[exercise_08_copy_a_value.py](exercise_08_copy_a_value.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 08`

Assigning one text variable to another preserves the value it had at that moment.

Create the named variables at the top level and print the requested output.

1. Store East in direction.
2. Assign the current value of direction to previous, then change direction to West.
3. Print previous followed by direction on one line.

**Self-check** · Expect East West.

```text
output "East West"
```

## 09 · Swap names

[exercise_09_swap_names.py](exercise_09_swap_names.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 09`

A temporary variable can keep a value safe while another name changes.

Create the named variables at the top level and print the requested output.

1. Create left with text A and right with text B.
2. Swap the two values using a temporary variable named saved that holds the original left value.
3. Print left then right on one line.

**Self-check** · Expect B A.

```text
output "B A"
```

## 10 · Inspect types

[exercise_10_inspect_types.py](exercise_10_inspect_types.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 10`

The type function reports the kind of value stored in a variable. A type object has a __name__ attribute.

Create the named variables at the top level and print the requested output.

1. Create quantity as the integer 8.
2. Use type to inspect quantity and store the type name as text in kind.
3. Print kind.

**Self-check** · Expect int rather than the full type description.

```text
output "int"
```

## 11 · Input text

[exercise_11_input_text.py](exercise_11_input_text.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 11`

Keyboard input always arrives as a string. Use input without a prompt.

Create the named variables at the top level and print the requested output.

1. Read one line and store the original text in code.
2. Keep leading zeros and all spaces.
3. Print code unchanged.

**Self-check** · Try 009 and verify all three digits remain.

```text
Input ["009"] -> output "009"
Input ["two words"] -> output "two words"
```

## 12 · Input integer

[exercise_12_input_integer.py](exercise_12_input_integer.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 12`

The int function converts a whole-number string to an integer.

Create the named variables at the top level and print the requested output.

1. Read one line containing a signed whole number.
2. Convert the text and store the integer in count.
3. Print count.

**Self-check** · Try 008 and check that only 8 appears.

```text
Input ["008"] -> output "8"
Input ["-4"] -> output "-4"
```

## 13 · Input decimal

[exercise_13_input_decimal.py](exercise_13_input_decimal.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 13`

The float function accepts decimal text and integer text.

Create the named variables at the top level and print the requested output.

1. Read one number as text.
2. Convert it to a float named weight.
3. Print weight.

**Self-check** · An input of 5 should display 5.0.

```text
Input ["5"] -> output "5.0"
Input ["2.75"] -> output "2.75"
```

## 14 · Build a label

[exercise_14_build_a_label.py](exercise_14_build_a_label.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 14`

The str function makes a text representation of a value. A plus sign joins two strings.

Create the named variables at the top level and print the requested output.

1. Read a whole number into an integer variable named room.
2. Create label by joining the text Room and a single space with the converted room number.
3. Print label.

**Self-check** · For 007 expect Room 7.

```text
Input ["007"] -> output "Room 7"
Input ["0"] -> output "Room 0"
```

## 15 · Visitor record

[exercise_15_visitor_record.py](exercise_15_visitor_record.py) · [Study](https://docs.python.org/3.12/tutorial/introduction.html) · `python grader.py F02 15`

Project. A visitor record contains several values with different types.

Create the named variables at the top level and print the requested output.

1. Read three separate lines in order. Store the name text in name and the converted integer age in age.
2. Store the third line as text in badge. Preserve leading zeros.
3. Print the three variables on one line in input order separated by spaces.

**Self-check** · Try Ada, 21 and 003 on separate lines.

```text
Input ["Ada","21","003"] -> output "Ada 21 003"
Input ["Bo Li","09","000"] -> output "Bo Li 9 000"
```
