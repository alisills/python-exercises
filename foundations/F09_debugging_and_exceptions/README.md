# F09 · Debugging and exceptions

[Phase 1](../README.md) · [Previous](../F08_functions_and_scope/README.md) · [Next](../F10_files_and_structured_data/README.md)

## Reproduce failures and handle specific errors

Read the final exception type and message first. Find the failing line in your own file, reproduce it with a small input and change one thing. A try block surrounds the operation that can fail. An except clause handles a particular error.

```python
raise ValueError("Invalid size")
```

Avoid broad catches. An expected error and a valid zero are different outcomes. When re-raising a different error, preserve the original cause if requested.

Define the named function in the starter. The grader calls it with arguments directly. Return the result and keep your personal checks under a main guard.

[Study the concept](https://docs.python.org/3.12/tutorial/errors.html) · Run `python grader.py F09` from the repository root.

### Debugging routine

1. Run one failing example directly. In the last traceback line, identify the exception type. Locate the line in your exercise above it.
2. Set a breakpoint on that line in your editor, or temporarily print the values and their types just before it. Re-run with the same input.
3. Correct one cause. Re-run the original failure, a nearby valid input and a boundary input. Remove diagnostic prints when finished.

Use a try block only around the operation that may fail. Place a matching except clause at the same indentation as try. A wrong type can trigger TypeError, invalid numeric text can trigger ValueError, and an absent dictionary key can trigger KeyError. A bare except can hide a different bug.

For a local exception check, call the function inside a try, accept only the requested exception, and fail the check in the else branch if no exception occurred. In a later module, [Testing](../../review/10_testing/README.md) introduces unittest assertions for this task.

## 01 · Fix name

[exercise_01_fix_name.py](exercise_01_fix_name.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 01`

A NameError can come from inconsistent spelling. Reproduce a typo in a scratch run and locate the highlighted name.

Implement fix_name(amount). Use the supplied arguments directly. Return values instead of printing answers.

1. Define fix_name(amount). Use one integer parameter. Read the traceback after deliberately misspelling its name once.
2. Correct the reference and return the amount increased by one.
3. Write an assertion under a main guard for this case. fix_name(-2) -> -1

```text
fix_name(3) -> 4
fix_name(0) -> 1
```

## 02 · Numeric sum

[exercise_02_numeric_sum.py](exercise_02_numeric_sum.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 02`

Adding text can silently join digits. Check the types before assuming arithmetic occurred.

Implement numeric_sum(left, right). Use the supplied arguments directly. Return values instead of printing answers.

1. Define numeric_sum(left, right). Accept two strings containing whole numbers.
2. Correct the joining bug by returning an integer sum. Preserve negative signs.
3. Write an assertion under a main guard for this case. numeric_sum("02", "5") -> 7

```text
numeric_sum("2", "3") -> 5
numeric_sum("-4", "1") -> -3
```

## 03 · Last valid

[exercise_03_last_valid.py](exercise_03_last_valid.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 03`

A list of length n has no item at position n. IndexError means a requested position does not exist.

Implement last_valid(items). Use the supplied arguments directly. Return values instead of printing answers.

1. Define last_valid(items). Accept a nonempty list of integers. Reproduce an out-of-range access privately and identify its line.
2. Return the last item for any valid length.
3. Write an assertion under a main guard for this case. last_valid([4, 5, 6]) -> 6

```text
last_valid([3, 8]) -> 8
last_valid([0]) -> 0
```

## 04 · Include end

[exercise_04_include_end.py](exercise_04_include_end.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 04`

Off-by-one bugs often produce a plausible output without raising an exception.

Implement include_end(n). Use the supplied arguments directly. Return values instead of printing answers.

1. Define include_end(n). Accept a nonnegative integer.
2. Return all integers from zero through n in order. Include the final endpoint.
3. Write an assertion under a main guard for this case. include_end(3) -> [0, 1, 2, 3]

```text
include_end(0) -> [0]
include_end(1) -> [0, 1]
```

## 05 · Nonempty

[exercise_05_nonempty.py](exercise_05_nonempty.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 05`

A branch without an explicit return can accidentally produce None.

Implement nonempty(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define nonempty(text). Accept one string.
2. Return a Boolean for every path. Text containing only whitespace is empty.
3. Write an assertion under a main guard for this case. nonempty("") -> False

```text
nonempty("x") -> True
nonempty(" ") -> False
```

## 06 · Safe ratio

[exercise_06_safe_ratio.py](exercise_06_safe_ratio.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 06`

A ZeroDivisionError occurs when the denominator is zero. Limit the protected operation to the division.

Implement safe_ratio(total, count). Use the supplied arguments directly. Return values instead of printing answers.

1. Define safe_ratio(total, count). Accept two integers. Use a try block and a specific ZeroDivisionError handler.
2. Return the quotient or None on division by zero. Preserve a valid zero quotient.
3. Write an assertion under a main guard for this case. safe_ratio(0, 2) -> 0

```text
safe_ratio(5, 2) -> 2.5
safe_ratio(9, 0) -> None
```

## 07 · Parse count

[exercise_07_parse_count.py](exercise_07_parse_count.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 07`

ValueError can signal a string that is unsuitable for integer conversion.

Implement parse_count(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define parse_count(text). Accept a text field. Attempt integer conversion in a try block.
2. Catch ValueError and return None for malformed text. Return valid integers as numbers.
3. Write an assertion under a main guard for this case. parse_count("0") -> 0

```text
parse_count(" 7 ") -> 7
parse_count("abc") -> None
```

## 08 · Read position

[exercise_08_read_position.py](exercise_08_read_position.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 08`

An IndexError handler can provide a fallback for a missing position.

Implement read_position(items, index). Use the supplied arguments directly. Return values instead of printing answers.

1. Define read_position(items, index). Accept a list of strings and an integer index. Use a try block.
2. Return the requested value or None on IndexError. Preserve valid negative indexing.
3. Write an assertion under a main guard for this case. read_position(["a"], 2) -> None

```text
read_position(["a", "b"], -1) -> "b"
read_position([], 0) -> None
```

## 09 · Get field

[exercise_09_get_field.py](exercise_09_get_field.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 09`

A missing key raises KeyError. A stored empty string is still a real value.

Implement get_field(record, key). Use the supplied arguments directly. Return values instead of printing answers.

1. Define get_field(record, key). Accept a dictionary and a string key. Use a try block to read the key.
2. Catch KeyError and return "missing" only if that key is absent.
3. Write an assertion under a main guard for this case. get_field({"a": ""}, "a") -> ""

```text
get_field({"a": "x"}, "a") -> "x"
get_field({}, "a") -> "missing"
```

## 10 · Positive limit

[exercise_10_positive_limit.py](exercise_10_positive_limit.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 10`

Raising an exception prevents invalid data from reaching later operations.

Implement positive_limit(limit). Use the supplied arguments directly. Return values instead of printing answers.

1. Define positive_limit(limit). Accept an integer.
2. Return positive values unchanged. Raise ValueError for zero or a negative integer.
3. Write a local test under a main guard that catches the expected exception. positive_limit(-1) -> raises ValueError

```text
positive_limit(2) -> 2
positive_limit(0) -> raises ValueError
```

## 11 · Require text

[exercise_11_require_text.py](exercise_11_require_text.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 11`

An incorrect type is different from an invalid value of the correct type.

Implement require_text(value). Use the supplied arguments directly. Return values instead of printing answers.

1. Define require_text(value). Accept an arbitrary value.
2. Raise TypeError for anything other than a string. Return strings unchanged, including empty text.
3. Write a local test under a main guard that catches the expected exception. require_text(5) -> raises TypeError

```text
require_text("abc") -> "abc"
require_text("") -> ""
```

## 12 · Validate name

[exercise_12_validate_name.py](exercise_12_validate_name.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 12`

A validator can distinguish malformed input from missing data.

Implement validate_name(value). Use the supplied arguments directly. Return values instead of printing answers.

1. Define validate_name(value). Accept a value that should be a nonblank name.
2. Raise TypeError for nonstrings and ValueError for whitespace-only strings. Return the trimmed name otherwise.
3. Write a local test under a main guard that catches the expected exception. validate_name("  ") -> raises ValueError

```text
validate_name(" Jo ") -> "Jo"
validate_name(None) -> raises TypeError
```

## 13 · Parse port

[exercise_13_parse_port.py](exercise_13_parse_port.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 13`

Validate a whole number only after conversion succeeds.

Implement parse_port(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define parse_port(text). Accept text representing a service port.
2. Return an integer from 1 through 65535 inclusive. Raise ValueError for malformed text and numbers outside that range.
3. Write a local test under a main guard that catches the expected exception. parse_port("abc") -> raises ValueError

```text
parse_port("1") -> 1
parse_port("65535") -> 65535
```

## 14 · Field status

[exercise_14_field_status.py](exercise_14_field_status.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 14`

Distinct handlers can preserve the reason a field could not be processed.

Implement field_status(record). Use the supplied arguments directly. Return values instead of printing answers.

1. Define field_status(record). Accept a dictionary. Try reading its count key and converting the text to an integer.
2. Return "missing" on KeyError, "invalid" on ValueError and "ok" after a valid conversion.
3. Write an assertion under a main guard for this case. field_status({"count": "0"}) -> "ok"

```text
field_status({}) -> "missing"
field_status({"count": "x"}) -> "invalid"
```

## 15 · Convert or default

[exercise_15_convert_or_default.py](exercise_15_convert_or_default.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 15`

The else block of a try statement runs only when the protected operation succeeds.

Implement convert_or_default(text, fallback). Use the supplied arguments directly. Return values instead of printing answers.

1. Define convert_or_default(text, fallback). Accept numeric text and an integer fallback. Try integer conversion.
2. Return fallback unchanged on ValueError. In the success path return the converted integer doubled.
3. Write an assertion under a main guard for this case. convert_or_default("0", 5) -> 0

```text
convert_or_default("4", 3) -> 8
convert_or_default("bad", 3) -> 3
```

## 16 · Strict amount

[exercise_16_strict_amount.py](exercise_16_strict_amount.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html#exception-chaining) · `python grader.py F09 16`

Exception chaining retains the cause behind a higher-level error. Use raise from when translating exceptions.

Implement strict_amount(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define strict_amount(text). Accept a string and try to convert it to an integer.
2. Return the integer on success. On conversion failure raise a new ValueError with the original ValueError as its explicit cause.
3. Write a local test under a main guard that catches the expected exception. strict_amount("NaN") -> raises ValueError

```text
strict_amount("9") -> 9
strict_amount("") -> raises ValueError
```

## 17 · Parse rows

[exercise_17_parse_rows.py](exercise_17_parse_rows.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 17`

A failure in one record need not discard valid records in the same batch.

Implement parse_rows(rows). Use the supplied arguments directly. Return values instead of printing answers.

1. Define parse_rows(rows). Accept a list of strings containing valid and invalid integer text.
2. Return valid integers in input order. Skip only conversion failures and keep zero.
3. Write an assertion under a main guard for this case. parse_rows(["", "-4"]) -> [-4]

```text
parse_rows(["1", "x", "0"]) -> [1, 0]
parse_rows([]) -> []
```

## 18 · First invalid

[exercise_18_first_invalid.py](exercise_18_first_invalid.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 18`

The position of a malformed record helps a caller diagnose the source.

Implement first_invalid(rows). Use the supplied arguments directly. Return values instead of printing answers.

1. Define first_invalid(rows). Accept a list of integer strings that may contain malformed entries.
2. Return the first invalid entry’s one-based row number. Return None if all entries are valid.
3. Write an assertion under a main guard for this case. first_invalid(["bad"]) -> 1

```text
first_invalid(["3", "x", "7"]) -> 2
first_invalid([]) -> None
```

## 19 · Range policy

[exercise_19_range_policy.py](exercise_19_range_policy.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 19`

A reversed interval is a configuration error. An out-of-range value is a normal comparison result.

Implement range_policy(low, high, value). Use the supplied arguments directly. Return values instead of printing answers.

1. Define range_policy(low, high, value). Accept integer endpoints and a test value.
2. Raise ValueError if low exceeds high. Otherwise return a Boolean for membership including both ends.
3. Write a local test under a main guard that catches the expected exception. range_policy(5, 2, 3) -> raises ValueError

```text
range_policy(2, 5, 2) -> True
range_policy(1, 1, 2) -> False
```

## 20 · Project import audit

[exercise_20_project_import_audit.py](exercise_20_project_import_audit.py) · [Study](https://docs.python.org/3.12/tutorial/errors.html) · `python grader.py F09 20`

Project. Preserve useful data and record rejected entries without hiding unrelated exceptions.

Implement audit(rows). Use the supplied arguments directly. Return values instead of printing answers.

1. Define audit(rows). Accept a list of text fields. A valid entry converts to a nonnegative integer.
2. Return a dictionary with values for valid integers in order and rejected for the one-based row numbers of malformed or negative entries.
3. Write an assertion under a main guard for this case. audit(["", "3"]) -> {"values": [3], "rejected": [1]}

```text
audit(["4", "bad", "-2", "0"]) -> {"values": [4, 0], "rejected": [2, 3]}
audit([]) -> {"values": [], "rejected": []}
```
