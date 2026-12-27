# F05 · Conditions and logic

[Phase 1](../README.md) · [Previous](../F04_strings_and_text/README.md) · [Next](../F06_loops_and_iteration/README.md)

## Make one decision for each input

Comparisons produce True or False. An if block runs when its condition is true. elif tries another condition and else handles the remaining cases. Use a colon after each branch heading and indent its body four spaces.

```python
is_empty = len("rain") == 0
```

Use == for equality. Only the first matching branch in an if chain runs. Test just below, at and above each boundary.

Read one input line per field, in the listed order. Use input() without a prompt. Convert numeric fields as indicated. Store the answer in a top-level variable named result. Print it to inspect it. The grader checks result directly with several inputs.

[Study the concept](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · Run `python grader.py F05` from the repository root.

### Trace a branch

The comparisons `<`, `<=`, `>`, `>=`, `==` and `!=` test order, equality and inequality. Combine conditions with and, or and not. For example, a ticket is eligible when it is paid and still valid. One false condition makes the combined test false.

```python
message = "closed"
if hour < 15:
    message = "open"
```

With hour equal to 14 the indented line runs. With 15 the default remains. An else block handles all remaining inputs. Align else and elif with if. Give each heading its own colon.

## 01 · Match numbers

[exercise_01_match_numbers.py](exercise_01_match_numbers.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 01`

Equality compares values and produces a Boolean.

Create result at the top level. Match the expected value and type.

1. Read two integers. Use input() once per line without a prompt.
2. Check whether both integers are equal. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["-2","-2"]. Check for True.

```text
lines ["3","3"] -> True
lines ["3","5"] -> False
```

## 02 · Different codes

[exercise_02_different_codes.py](exercise_02_different_codes.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 02`

An inequality check includes case and spaces.

Create result at the top level. Match the expected value and type.

1. Read two strings. Use input() once per line without a prompt.
2. Check whether the codes differ. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["x","x "]. Check for True.

```text
lines ["A","a"] -> True
lines ["x","x"] -> False
```

## 03 · Adult entry

[exercise_03_adult_entry.py](exercise_03_adult_entry.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 03`

An inclusive lower bound accepts its endpoint.

Create result at the top level. Match the expected value and type.

1. Read an integer age. Use input() once per line without a prompt.
2. Produce a Boolean indicating whether the age is at least 18. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "21". Check for True.

```text
lines ["17"] -> False
lines ["18"] -> True
```

## 04 · In range

[exercise_04_in_range.py](exercise_04_in_range.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 04`

Two comparisons can share the value in the middle.

Create result at the top level. Match the expected value and type.

1. Read an integer score. Use input() once per line without a prompt.
2. Check whether the score is between 0 and 100 inclusive. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "101". Check for False.

```text
lines ["-1"] -> False
lines ["0"] -> True
```

## 05 · Both required

[exercise_05_both_required.py](exercise_05_both_required.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 05`

Both conditions must hold for a logical and to succeed.

Create result at the top level. Match the expected value and type.

1. Read two strings representing permit and ticket. Use input() once per line without a prompt.
2. Return a Boolean that is true only when both fields equal "yes". Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["no","yes"]. Check for False.

```text
lines ["yes","yes"] -> True
lines ["yes","no"] -> False
```

## 06 · Either contact

[exercise_06_either_contact.py](exercise_06_either_contact.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 06`

A logical or needs at least one successful check. With strings alone it may produce a string.

Create result at the top level. Match the expected value and type.

1. Read two lines for email and phone. Use input() once per line without a prompt.
2. Check whether at least one field is nonempty. Use or and return a Boolean. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["","9"]. Check for True.

```text
lines ["",""] -> False
lines ["x",""] -> True
```

## 07 · Invert flag

[exercise_07_invert_flag.py](exercise_07_invert_flag.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 07`

The not operator reverses a truth value.

Create result at the top level. Match the expected value and type.

1. Read a string containing a status. Use input() once per line without a prompt.
2. Use not to check whether the status is different from "blocked". Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "open". Check for True.

```text
lines ["blocked"] -> False
lines ["pending"] -> True
```

## 08 · Contains alert

[exercise_08_contains_alert.py](exercise_08_contains_alert.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 08`

The in operator checks whether a sequence contains a value.

Create result at the top level. Match the expected value and type.

1. Read one message. Use input() once per line without a prompt.
2. Test whether "alert" occurs anywhere ignoring capitalization. Return a Boolean. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "preALERT". Check for True.

```text
lines ["Alert: log"] -> True
lines ["OK"] -> False
```

## 09 · First branch

[exercise_09_first_branch.py](exercise_09_first_branch.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 09`

An if statement can replace a default result for one case.

Create result at the top level. Match the expected value and type.

1. Read an integer stock count. Use input() once per line without a prompt.
2. Start with "available". Use an if statement to change it to "empty" when the count is zero. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "9". Check for "available".

```text
lines ["1"] -> "available"
lines ["0"] -> "empty"
```

## 10 · Pass mark

[exercise_10_pass_mark.py](exercise_10_pass_mark.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 10`

An else branch handles every value missed by the first condition.

Create result at the top level. Match the expected value and type.

1. Read an integer score. Use input() once per line without a prompt.
2. Use if and else to choose "pass" for 60 or more and "retry" otherwise. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "91". Check for "pass".

```text
lines ["59"] -> "retry"
lines ["60"] -> "pass"
```

## 11 · Positive negative zero

[exercise_11_positive_negative_zero.py](exercise_11_positive_negative_zero.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 11`

An elif branch tests another condition only after the earlier test fails.

Create result at the top level. Match the expected value and type.

1. Read an integer. Use input() once per line without a prompt.
2. Use three branches to assign "negative", "zero" or "positive" according to sign. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "3". Check for "positive".

```text
lines ["-2"] -> "negative"
lines ["0"] -> "zero"
```

## 12 · Shipping band

[exercise_12_shipping_band.py](exercise_12_shipping_band.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 12`

Test the cutoffs in order so one band cannot hide another.

Create result at the top level. Match the expected value and type.

1. Read a nonnegative integer parcel weight. Use input() once per line without a prompt.
2. Charge 3 for weights through 2, 6 above 2 through 5, and 10 above 5. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "6". Check for 10.

```text
lines ["2"] -> 3
lines ["3"] -> 6
```

## 13 · Validate then grade

[exercise_13_validate_then_grade.py](exercise_13_validate_then_grade.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 13`

Validation can decide whether a later group of conditions should run.

Create result at the top level. Match the expected value and type.

1. Read an integer score. Use input() once per line without a prompt.
2. Choose "invalid" outside 0 through 100. Otherwise choose "high" from 90, "pass" from 60 or "retry" below 60. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "90". Check for "high".

```text
lines ["-1"] -> "invalid"
lines ["101"] -> "invalid"
```

## 14 · Fallback name

[exercise_14_fallback_name.py](exercise_14_fallback_name.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 14`

An empty string acts as false in a condition. Whitespace alone is not empty until trimmed.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Use the trimmed name if nonempty. Otherwise assign "Guest". Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "   ". Check for "Guest".

```text
lines ["  Jo "] -> "Jo"
lines [""] -> "Guest"
```

## 15 · Project route alert

[exercise_15_project_route_alert.py](exercise_15_project_route_alert.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements) · `python grader.py F05 15`

Project. A priority rule can override a count threshold.

Create result at the top level. Match the expected value and type.

1. Read a severity string and an integer event count. Use input() once per line without a prompt.
2. Assign "urgent" for critical severity ignoring case or at least 10 events. Otherwise use "review" for 3 or more and "record" for fewer. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["low","2"]. Check for "record".

```text
lines ["Critical","1"] -> "urgent"
lines ["low","10"] -> "urgent"
```
