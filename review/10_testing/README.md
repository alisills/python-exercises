# Testing

[All courses](../../README.md) · [Previous course](../09_iteration_and_generators/README.md)

Write tests that catch bugs. In exercise 01 the grader passes a callable to `check`. In 02–10 it supplies a global callable named `target` when running your `unittest.TestCase` methods. Use the exact sample inputs below. Run these exercises through the grader so the callable is available.

Your tests must pass with the expected behavior and fail by assertion when the grader introduces each fault. An unexpected exception counts as an error. Fault numbers follow the order of the examples. For Test doubles, fault 3 sends a duplicate notification. For Temporary files, give the reader a file with `Zoë` on its own line.

Run `python grader.py 10` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write the tests in the spaces below the TODOs. The grader supplies the target and runs your tests. [How scoring works](../../README.md#how-scoring-works)

- 01–03 · Begin with plain assertions. From exercise 02, import unittest and put methods starting with test_ inside a unittest.TestCase subclass.
- 04–06 · Check exceptions, repeat cases and give each test independent state.
- 07–10 · Control files, notifications and time, then test a complete log-to-report workflow. A recording callable saves its arguments for inspection.

## 01 · Assertions

[exercise_01_login_assertions.py](exercise_01_login_assertions.py)

**Study** · [Plain assertions](https://docs.python.org/3.12/reference/simple_stmts.html#the-assert-statement)

**Graded task** · Use plain assertions in check(target) for target(message) with "FAILED PASSWORD", "Accepted password", "" (True, False, False).

Run `python grader.py 10 01`.

**I.** Define check(target) in this file. Inside it, write a plain assertion that target returns True for "FAILED PASSWORD".

**II.** Add a second plain assertion in check that "Accepted password" returns False.

**III.** Add a third assertion for the empty string expecting False.

**Self-check** · Each incorrect result should trigger an assertion failure.

## 02 · Unit tests

[exercise_02_calculator_unit_tests.py](exercise_02_calculator_unit_tests.py)

**Study** · [A first unittest suite](https://docs.python.org/3.12/library/unittest.html#basic-example)

**Graded task** · Test target(a, op, b) with (2,"+",3) and (2,"-",3) expecting 5 and -1. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 02`.

**I.** Create a unittest.TestCase subclass in this file. Add a test method for addition using the supplied global target.

**II.** In the addition test, assert that the arguments (2, "+", 3) produce 5.

**III.** Add a separate test method that asserts (2, "-", 3) produces -1. Use method names starting with test_.

## 03 · Boundary values

[exercise_03_pass_mark_boundaries.py](exercise_03_pass_mark_boundaries.py)

**Study** · [Choosing unit test cases](https://cs50.harvard.edu/python/notes/5/)

**Graded task** · Test target(score) at 59, 60, 61 expecting False, True, True. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 03`.

**I.** Create a unittest.TestCase subclass with a test method that asserts target returns False for the integer 59.

**II.** Add an assertion that the pass mark itself, 60, returns True.

**III.** Add an assertion that 61 returns True.

**Self-check** · All three boundary checks should catch incorrect results.

## 04 · Exception tests

[exercise_04_retry_exception_tests.py](exercise_04_retry_exception_tests.py)

**Study** · [Testing exceptions](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.assertRaises)

**Graded task** · Test target(limit) at 0 and -1 raising ValueError and 1 returning 1. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 04`.

**I.** Create a unittest.TestCase subclass. Use an exception assertion to verify that target raises ValueError for 0.

**II.** Check -1 separately so an exception from the first call cannot skip the second check.

**III.** Call target with 1 in a success test and assert the result is 1.

## 05 · Table driven tests

[exercise_05_login_subtests.py](exercise_05_login_subtests.py)

**Study** · [Subtests](https://docs.python.org/3.12/library/unittest.html#distinguishing-test-iterations-using-subtests)

**Graded task** · Use subTest for target(message) with "failed password", "FAILED PASSWORD", "Failed Password", "ok" (only last False). Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 05`.

**I.** In a unittest.TestCase test method, prepare four cases. Expect True for "failed password", "FAILED PASSWORD" and "Failed Password", and False for "ok".

**II.** Run each case in a subTest labeled with the input message. Use only the four specified strings.

**III.** Inside each subtest, call target with the message and assert the exact expected Boolean.

**Self-check** · The grader should confirm that your tests detect all four faults.

## 06 · Fixtures

[exercise_06_basket_fixtures.py](exercise_06_basket_fixtures.py)

**Study** · [Per-test fixtures](https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.setUp)

**Graded task** · Use setUp to create a fresh basket via target() with items list and add(item). Test empty and adding "a" in separate tests. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 06`.

**I.** In a unittest.TestCase subclass, implement setUp to call target() before every test and store the new basket on the test instance.

**II.** Write a test method asserting that the new basket's items list is empty.

**III.** Write a second test method that adds "a" once and asserts the items list is exactly ["a"]. Use the basket created by setUp.

## 07 · Temporary files

[exercise_07_temporary_log_files.py](exercise_07_temporary_log_files.py)

**Study** · [Temporary directories](https://docs.python.org/3.12/library/tempfile.html#tempfile.TemporaryDirectory)

**Graded task** · Test target(path) with pathlib paths for missing (FileNotFoundError), empty ([]) and UTF-8 file containing Zoë on one line (["Zoë"]). Use TemporaryDirectory. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 07`.

**I.** In a unittest.TestCase test, create a TemporaryDirectory and a pathlib.Path inside it. Assert that calling target on the missing path raises FileNotFoundError.

**II.** Create an empty file at that path. Assert that target returns an empty list.

**III.** Write a single UTF-8 line containing "Zoë" to the same file. Assert that target returns ["Zoë"]. Keep all checks inside the temporary directory's lifetime.

## 08 · Test doubles

[exercise_08_notification_test_double.py](exercise_08_notification_test_double.py)

**Study** · [Recording calls](https://docs.python.org/3.12/library/unittest.mock.html#unittest.mock.Mock)

**Graded task** · Test target(message, send) with "failed password" (send the message once) and "ok" (no call). Supply a recording callable. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 08`.

**I.** In a unittest.TestCase test, create a recording callable that accepts one message and stores every delivery in a list.

**II.** Pass "failed password" and the recorder to target. Assert the complete list is ["failed password"] so duplicate deliveries fail the test.

**III.** Use a fresh recorder with "ok". Assert that the delivery list stays empty.

## 09 · Clock control

[exercise_09_controlled_clock.py](exercise_09_controlled_clock.py)

**Study** · [Controlling callable results](https://docs.python.org/3.12/library/unittest.mock.html#calling)

**Graded task** · Test target(second, clock) for second 0 and zero-argument clocks returning 60 and 61 (True and False respectively). Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 09`.

**I.** In a unittest.TestCase test, create two zero-argument clock callables returning the fixed integer seconds 60 and 61 respectively.

**II.** Call target with event second 0 and the first clock callable. Assert True at the exact cutoff.

**III.** Call target with event second 0 and the second clock callable. Assert False one second past the cutoff. Keep both checks independent of real time.

## 10 · Project – integration

[exercise_10_log_report_integration.py](exercise_10_log_report_integration.py)

**Study** · [Reading a JSON document](https://docs.python.org/3.12/library/json.html#json.load)

**Graded task** · Test target(log_path, report_path) using temporary pathlib paths. UTF-8 log lines "A failed password" and "B failed password" should produce JSON object with A and B each 1. Empty log produces {}. Write unittest.TestCase methods in this file using the grader-provided global target.

Run `python grader.py 10 10`.

**I.** In a unittest.TestCase test, create temporary log and report paths using pathlib. Write two UTF-8 log lines in order, "A failed password" then "B failed password".

**II.** Call target with the log path followed by the report path. Parse the report as JSON and assert the complete object equals {"A": 1, "B": 1}.

**III.** Empty the input log and call target again. Read the new report and assert the parsed object is {}.

