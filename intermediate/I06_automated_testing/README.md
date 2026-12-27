# I06 · Automated testing

[Intermediate](../README.md) · [Previous](../I05_iterators_and_generators/README.md) · [Next](../I07_regular_expressions/README.md)

## Test a batch report with nested results and failure cases

A useful test passes for correct behavior and fails when a required result changes. The grader supplies a callable named target. It runs your suite against expected behavior and again with one deliberately faulty case at a time.

Use only the specified arguments. Do not import or implement target. For 01–03 define check(target) using plain assertions. From 04 onward import unittest and define a TestCase subclass with methods starting with test_. The grader injects target as a global callable. Do not call unittest.main(). An assertion failure must detect the fault. Errors and skipped tests do not count.

Run `python grader.py I06` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Double values

[exercise_01_double_values.py](exercise_01_double_values.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 01`

Use equality assertions for positive and zero inputs.

Write check(target) with plain assertions. The grader passes in target.

1. Write a test for this case. target(3) returns 6.
2. Add assertions for the remaining behavior. target(0) returns 0.

**Self-check** · Each assertion should fail if its expected result changes.

## 02 · Strip names

[exercise_02_strip_names.py](exercise_02_strip_names.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 02`

Compare exact strings including interior spaces.

Write check(target) with plain assertions. The grader passes in target.

1. Write a test for this case. target(" A B ") returns "A B".
2. Add assertions for the remaining behavior. target(" ") returns "".

**Self-check** · Each assertion should fail if its expected result changes.

## 03 · Check readiness

[exercise_03_check_readiness.py](exercise_03_check_readiness.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 03`

Use identity checks for booleans.

Write check(target) with plain assertions. The grader passes in target.

1. Write a test for this case. target(1) returns True.
2. Add assertions for the remaining behavior. target(0) returns False.

**Self-check** · Each assertion should fail if its expected result changes.

## 04 · Count entries

[exercise_04_count_entries.py](exercise_04_count_entries.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 04`

Use assertEqual on list lengths returned by target.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target([1,1]) returns 2.
2. Add assertions for the remaining behavior. target([]) returns 0.

**Self-check** · Each assertion should fail if its expected result changes.

## 05 · Preserve order

[exercise_05_preserve_order.py](exercise_05_preserve_order.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 05`

Compare entire lists to check order and duplicates.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("aba") returns ["a","b","a"].
2. Add assertions for the remaining behavior. target("") returns [].

**Self-check** · Each assertion should fail if its expected result changes.

## 06 · Find an index

[exercise_06_find_an_index.py](exercise_06_find_an_index.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 06`

Use assertIsNone for missing results and assertEqual for index zero.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("ab") returns 0.
2. Add assertions for the remaining behavior. target("bb") returns None.

**Self-check** · Each assertion should fail if its expected result changes.

## 07 · Check threshold

[exercise_07_check_threshold.py](exercise_07_check_threshold.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 07`

Compare just below and exactly at the inclusive limit.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(9) returns False.
2. Add assertions for the remaining behavior. target(10) returns True.

**Self-check** · Each assertion should fail if its expected result changes.

## 08 · Check upper bound

[exercise_08_check_upper_bound.py](exercise_08_check_upper_bound.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 08`

Test the last valid value and the first excluded value.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(99) returns True.
2. Add assertions for the remaining behavior. target(100) returns False.

**Self-check** · Each assertion should fail if its expected result changes.

## 09 · Convert digits

[exercise_09_convert_digits.py](exercise_09_convert_digits.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 09`

Use assertRaises around the invalid call.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("07") returns 7.
2. Add assertions for the remaining behavior. target("bad") raises ValueError.

**Self-check** · Each assertion should fail if its expected result changes.

## 10 · Reject wrong types

[exercise_10_reject_wrong_types.py](exercise_10_reject_wrong_types.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 10`

Separate a type error from a valid empty input.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(None) raises TypeError.
2. Add assertions for the remaining behavior. target("") returns 0.

**Self-check** · Each assertion should fail if its expected result changes.

## 11 · Missing field

[exercise_11_missing_field.py](exercise_11_missing_field.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 11`

Test a missing key separately from a present zero.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target({"id":0}) returns 0.
2. Add assertions for the remaining behavior. target({}) raises KeyError.

**Self-check** · Each assertion should fail if its expected result changes.

## 12 · Split labels

[exercise_12_split_labels.py](exercise_12_split_labels.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 12`

Compare tuples including an empty second field.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("x:y") returns ("x","y").
2. Add assertions for the remaining behavior. target("x:") returns ("x","").

**Self-check** · Each assertion should fail if its expected result changes.

## 13 · Unique letters

[exercise_13_unique_letters.py](exercise_13_unique_letters.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 13`

Use set equality to ignore order.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("aba") returns {"a","b"}.
2. Add assertions for the remaining behavior. target("") returns set().

**Self-check** · Each assertion should fail if its expected result changes.

## 14 · Frequency table

[exercise_14_frequency_table.py](exercise_14_frequency_table.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 14`

Compare the full dictionary including counts.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("aba") returns {"a":2,"b":1}.
2. Add assertions for the remaining behavior. target("") returns {}.

**Self-check** · Each assertion should fail if its expected result changes.

## 15 · Signed offsets

[exercise_15_signed_offsets.py](exercise_15_signed_offsets.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 15`

Use a table of cases with subTest to identify each input.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(-1) returns 9.
2. Add assertions for the remaining behavior. target(0) returns 10. target(1) returns 11.

**Self-check** · Each assertion should fail if its expected result changes.

## 16 · Validate range

[exercise_16_validate_range.py](exercise_16_validate_range.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 16`

Check both valid endpoints and invalid values with subTest.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(0) returns 0.
2. Add assertions for the remaining behavior. target(5) returns 5. target(-1) raises ValueError. target(6) raises ValueError.

**Self-check** · Each assertion should fail if its expected result changes.

## 17 · Group labels

[exercise_17_group_labels.py](exercise_17_group_labels.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 17`

Check nested lists inside a mapping.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(["a","ab"]) returns {"a":["a","ab"]}.
2. Add assertions for the remaining behavior. target([]) returns {}.

**Self-check** · Each assertion should fail if its expected result changes.

## 18 · Format fractions

[exercise_18_format_fractions.py](exercise_18_format_fractions.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 18`

Compare formatted strings including trailing zeros.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(0.5) returns "0.50".
2. Add assertions for the remaining behavior. target(1) returns "1.00".

**Self-check** · Each assertion should fail if its expected result changes.

## 19 · Choose defaults

[exercise_19_choose_defaults.py](exercise_19_choose_defaults.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 19`

Distinguish an empty label from missing data.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("") returns "".
2. Add assertions for the remaining behavior. target(None) returns "guest".

**Self-check** · Each assertion should fail if its expected result changes.

## 20 · Parse a row

[exercise_20_parse_a_row.py](exercise_20_parse_a_row.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 20`

Combine result checks and validation checks.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target("A,2") returns ("A",2).
2. Add assertions for the remaining behavior. target("A") raises ValueError. target(None) raises TypeError.

**Self-check** · Each assertion should fail if its expected result changes.

## 21 · Compare batches

[exercise_21_compare_batches.py](exercise_21_compare_batches.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 21`

Build the nonempty sample in setUp for reuse.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target([2,3]) returns {"sum":5,"count":2}.
2. Add assertions for the remaining behavior. target([]) returns {"sum":0,"count":0}.

**Self-check** · Each assertion should fail if its expected result changes.

## 22 · Filter blanks

[exercise_22_filter_blanks.py](exercise_22_filter_blanks.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 22`

Check the order of retained elements and an all-blank batch.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(["","z","a"]) returns ["z","a"].
2. Add assertions for the remaining behavior. target([""]) returns [].

**Self-check** · Each assertion should fail if its expected result changes.

## 23 · Summarize errors

[exercise_23_summarize_errors.py](exercise_23_summarize_errors.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 23`

Test a mixed batch and a clean batch.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(["ok","bad"]) returns {"errors":[1]}.
2. Add assertions for the remaining behavior. target(["ok"]) returns {"errors":[]}.

**Self-check** · Each assertion should fail if its expected result changes.

## 24 · Read settings

[exercise_24_read_settings.py](exercise_24_read_settings.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 24`

Verify the exact exception class for each invalid setting.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target({}) raises KeyError.
2. Add assertions for the remaining behavior. target({"size":0}) raises ValueError. target({"size":3}) returns 3.

**Self-check** · Each assertion should fail if its expected result changes.

## 25 · Batch report

[exercise_25_batch_report.py](exercise_25_batch_report.py) · [Study](https://docs.python.org/3.12/library/unittest.html) · `python grader.py I06 25`

Compare full nested results and cover a rejected batch.

Write unittest.TestCase methods named test_... using the grader-provided global target.

1. Write a test for this case. target(["a","a"]) returns {"counts":{"a":2}}.
2. Add assertions for the remaining behavior. target([]) returns {"counts":{}}. target(None) raises TypeError.

**Self-check** · Each assertion should fail if its expected result changes.
