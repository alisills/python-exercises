# F06 · Loops and iteration

[Phase 1](../README.md) · [Previous](../F05_conditions_and_logic/README.md) · [Next](../F07_collections/README.md)

## Repeat work and accumulate results

A for loop visits values in order. A while loop repeats while a condition remains true. Start counters before the loop. Update them inside and keep final reporting outside. range stops before its upper endpoint.

```python
for color in ("red", "blue"):
    print(color)
```

The indented lines repeat. A while loop needs a way to finish. break exits the loop and continue skips to the next iteration.

Read one input line per field, in the listed order. Use input() without a prompt. Convert numeric fields as indicated. Store the answer in a top-level variable named result. Print it to inspect it. The grader checks result directly with several inputs.

[Study the concept](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · Run `python grader.py F06` from the repository root.

### Trace one loop

For a running count, distinguish the value before the loop, the update on each visit and the final result. With a count starting at zero and three matching items, its successive values are 1, 2 and 3. Initializing inside the loop would erase earlier work.

```python
remaining = 8
while remaining > 0:
    remaining -= 2
```

Here the values after updates are 6, 4, 2 and 0. A nested loop runs one whole inner sequence per outer visit. Two outer visits with three inner visits each produce six updates. Use `range(2, 9, 3)` to visit 2, 5 and 8. The terminal value 9 is excluded.

## 01 · Repeat a mark

[exercise_01_repeat_a_mark.py](exercise_01_repeat_a_mark.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 01`

Each iteration of a while loop must move closer to stopping. Start with an empty string.

Create result at the top level. Match the expected value and type.

1. Read a nonnegative integer n. Use input() once per line without a prompt.
2. Use a while loop to build n plus signs. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "0". Check for "".

```text
lines ["3"] -> "+++"
lines ["1"] -> "+"
```

## 02 · Count down

[exercise_02_count_down.py](exercise_02_count_down.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 02`

The condition is checked before each iteration, so the body may run zero times.

Create result at the top level. Match the expected value and type.

1. Read an integer from 0 to 9. Use input() once per line without a prompt.
2. Use a while loop to build a string of digits from the input down to 1 without spaces. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "5". Check for "54321".

```text
lines ["3"] -> "321"
lines ["0"] -> ""
```

## 03 · Double until

[exercise_03_double_until.py](exercise_03_double_until.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 03`

A changing value and an iteration counter have different roles.

Create result at the top level. Match the expected value and type.

1. Read a positive integer target. Use input() once per line without a prompt.
2. Start at 1 and repeatedly double until reaching or exceeding the target. Return the number of doublings. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "9". Check for 4.

```text
lines ["1"] -> 0
lines ["8"] -> 3
```

## 04 · Visit letters

[exercise_04_visit_letters.py](exercise_04_visit_letters.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 04`

A for loop over text visits one character at a time.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Use a for loop to append a period after every character, including the last. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "Z". Check for "Z.".

```text
lines ["ab"] -> "a.b."
lines [""] -> ""
```

## 05 · Range numbers

[exercise_05_range_numbers.py](exercise_05_range_numbers.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 05`

range begins at zero unless a different start is supplied.

Create result at the top level. Match the expected value and type.

1. Read an integer from 0 to 9. Use input() once per line without a prompt.
2. Use a for loop and range to build the digits from 0 up to but excluding the input, without separators. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "0". Check for "".

```text
lines ["4"] -> "0123"
lines ["1"] -> "0"
```

## 06 · Running total

[exercise_06_running_total.py](exercise_06_running_total.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 06`

An accumulator retains a running answer across iterations.

Create result at the top level. Match the expected value and type.

1. Read a nonnegative integer n. Use input() once per line without a prompt.
2. Use a for loop to add all integers from 1 through n inclusive. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "5". Check for 15.

```text
lines ["3"] -> 6
lines ["0"] -> 0
```

## 07 · Even total

[exercise_07_even_total.py](exercise_07_even_total.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 07`

A range can have a step greater than one.

Create result at the top level. Match the expected value and type.

1. Read a nonnegative integer n. Use input() once per line without a prompt.
2. Use a loop to total the positive even numbers through n inclusive. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "7". Check for 12.

```text
lines ["6"] -> 12
lines ["1"] -> 0
```

## 08 · Factorial

[exercise_08_factorial.py](exercise_08_factorial.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 08`

A product starts at one because multiplying by one preserves a value.

Create result at the top level. Match the expected value and type.

1. Read a nonnegative integer up to 10. Use input() once per line without a prompt.
2. Multiply all integers from 1 through the input using a loop. Zero factors give 1. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "6". Check for 720.

```text
lines ["0"] -> 1
lines ["4"] -> 24
```

## 09 · Count vowels

[exercise_09_count_vowels.py](exercise_09_count_vowels.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 09`

A counter changes only when the item meets a condition.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Loop through the text and count a, e, i, o and u ignoring case. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "EOu". Check for 3.

```text
lines ["Ada"] -> 2
lines ["rhythm"] -> 0
```

## 10 · Keep digits

[exercise_10_keep_digits.py](exercise_10_keep_digits.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 10`

The isdigit method can test an individual character.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Use a loop to collect only the digits in original order as a string. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "1-2". Check for "12".

```text
lines ["a01b"] -> "01"
lines ["none"] -> ""
```

## 11 · Until marker

[exercise_11_until_marker.py](exercise_11_until_marker.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 11`

break exits the nearest loop immediately.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Use break to keep the characters before the first hash sign. Keep the entire string when the marker is absent. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "abc". Check for "abc".

```text
lines ["ok#x"] -> "ok"
lines ["#"] -> ""
```

## 12 · Skip spaces

[exercise_12_skip_spaces.py](exercise_12_skip_spaces.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 12`

continue skips the rest of the current iteration.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Use continue to omit ordinary spaces and keep every other character. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a_b". Check for "a_b".

```text
lines ["a b"] -> "ab"
lines ["  "] -> ""
```

## 13 · First digit

[exercise_13_first_digit.py](exercise_13_first_digit.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 13`

An early exit can prevent later matches from replacing the first one.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Find the first digit using break. Store it as text or store None if absent. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "0". Check for "0".

```text
lines ["x3x9"] -> "3"
lines ["no"] -> None
```

## 14 · Index total

[exercise_14_index_total.py](exercise_14_index_total.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 14`

Looping over positions lets you use both a character and its location.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Sum the zero-based positions of all uppercase X characters using a loop. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "aXbX". Check for 4.

```text
lines ["aXX"] -> 3
lines ["X"] -> 0
```

## 15 · Sum digits

[exercise_15_sum_digits.py](exercise_15_sum_digits.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 15`

Individual digits read from text must be converted before addition.

Create result at the top level. Match the expected value and type.

1. Read a string of decimal digits. Use input() once per line without a prompt.
2. Use a loop to sum the numeric values of the digits. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "999". Check for 27.

```text
lines ["123"] -> 6
lines ["007"] -> 7
```

## 16 · Longest streak

[exercise_16_longest_streak.py](exercise_16_longest_streak.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 16`

Keep a current streak and a best streak separately. A nonmatch ends only the current streak.

Create result at the top level. Match the expected value and type.

1. Read a string made of Y and N. Use input() once per line without a prompt.
2. Find the longest uninterrupted run of Y characters. Return its length or zero. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "YYNY". Check for 2.

```text
lines ["YYNYYY"] -> 3
lines ["NN"] -> 0
```

## 17 · Nested visits

[exercise_17_nested_visits.py](exercise_17_nested_visits.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 17`

An inner loop begins again for every visit of the outer loop.

Create result at the top level. Match the expected value and type.

1. Read two nonnegative integers for rows and columns. Use input() once per line without a prompt.
2. Use nested loops to count all cells in the grid, one visit per cell. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["3","1"]. Check for 3.

```text
lines ["2","3"] -> 6
lines ["0","4"] -> 0
```

## 18 · Checker cells

[exercise_18_checker_cells.py](exercise_18_checker_cells.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 18`

A pair of zero-based coordinates identifies one grid cell.

Create result at the top level. Match the expected value and type.

1. Read two nonnegative integers for rows and columns. Use input() once per line without a prompt.
2. Use nested loops to count cells whose row plus column is even. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["0","2"]. Check for 0.

```text
lines ["2","3"] -> 3
lines ["3","3"] -> 5
```

## 19 · Multiplication row

[exercise_19_multiplication_row.py](exercise_19_multiplication_row.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 19`

Build output in stages and avoid leaving a separator after the last entry.

Create result at the top level. Match the expected value and type.

1. Read an integer factor and a positive integer length. Use input() once per line without a prompt.
2. Use a loop to create a string of the first length multiples of factor separated by single spaces. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["0","2"]. Check for "0 0".

```text
lines ["3","4"] -> "3 6 9 12"
lines ["5","1"] -> "5"
```

## 20 · Project event stream

[exercise_20_project_event_stream.py](exercise_20_project_event_stream.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements) · `python grader.py F06 20`

Project. Each F represents a failure and each S represents a success.

Create result at the top level. Match the expected value and type.

1. Read a string containing F, S and a possible stop marker #. Use input() once per line without a prompt.
2. Stop at the first # with break. Count runs of at least two consecutive failures before it. Count each run once. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "SFS". Check for 0.

```text
lines ["FFSFFF#FF"] -> 2
lines ["F#FF"] -> 0
```
