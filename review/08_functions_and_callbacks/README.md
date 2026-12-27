# Functions and callbacks

[All courses](../../README.md) · [Previous course](../07_type_hints_and_generics/README.md) · [Next course](../09_iteration_and_generators/README.md)

Pass functions to other functions. Use assertions to check when a function is called and what the caller receives. For login checks, match `failed password` anywhere, ignoring case.

Run `python grader.py 08` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–04 · Start by choosing a function. A function can be passed around as a value and called later.
- 05–08 · Supply a callback, retain a setting and combine decisions.
- 09–11 · Choose operations by name, report matches and connect three callbacks in a delivery project.

## 01 · Function values

[exercise_01_select_formatter.py](exercise_01_select_formatter.py)

**Study** · [Functions as values](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

**Graded task** · select(name) returns callable for upper or lower.

Run `python grader.py 08 01`.

**I.** Implement select for the names "upper" and "lower". Return a function that takes one string and produces the requested case.

**II.** Keep selection silent and defer converting text until the returned function is called.

**III.** Select both functions before calling either one. Verify that "Hi" produces "HI" with the first and "hi" with the second.

## 02 · Predicates

[exercise_02_message_predicates.py](exercise_02_message_predicates.py)

**Study** · [Truth values](https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing)

**Graded task** · blank(text) and is_failed_login(message) return bool. Whitespace is blank.

Run `python grader.py 08 02`.

**I.** Implement blank for a single string. Return True for empty or whitespace-only text and False for any visible text.

**II.** Implement is_failed_login for one message. Return a Boolean indicating whether "failed password" occurs anywhere, ignoring case.

**III.** Check blank with "", "  " and " x " for True, True and False. Check the login function with "FAILED PASSWORD" and "Accepted password" for True and False.

## 03 · Transformations

[exercise_03_normalize_usernames.py](exercise_03_normalize_usernames.py)

**Study** · [Case conversion](https://docs.python.org/3.12/library/stdtypes.html#string-methods)

**Graded task** · normalize(name) returns lowercase text.

Run `python grader.py 08 03`.

**I.** Implement normalize for a username string. Return a lowercase string.

**II.** Keep digits, punctuation and existing spaces unchanged. Preserve empty input as an empty string.

**III.** Assert that "Alice" and "ALICE" both give "alice". Check that "Jo_7" gives "jo_7" and "" stays empty.

## 04 · Sort keys

[exercise_04_sort_filenames.py](exercise_04_sort_filenames.py)

**Study** · [Sort keys](https://docs.python.org/3.12/howto/sorting.html#key-functions)

**Graded task** · by_length(names) returns list in ascending length order.

Run `python grader.py 08 04`.

**I.** Implement by_length for a list of filename strings. Return a list ordered from shortest to longest.

**II.** Preserve the input order of filenames with equal lengths. Keep repeated names.

**III.** Assert that ["zz", "ab", "x"] gives ["x", "zz", "ab"]. Verify [] gives [] and repeated names survive.

## 05 · Callbacks

[exercise_05_progress_callbacks.py](exercise_05_progress_callbacks.py)

**Study** · [Callable arguments](https://docs.python.org/3.12/library/typing.html#annotating-callable-objects)

**Graded task** · process(items, notify) calls notify with one-based progress counts.

Run `python grader.py 08 05`.

**I.** Implement process for a sequence of items and a callback accepting one integer. Visit every item in order.

**II.** Call notify once after each item with the total number processed so far, starting at 1. Do not notify for empty input.

**III.** Supply a recording callback. Verify that three items produce [1, 2, 3] and an empty sequence produces no updates.

## 06 · Closures

[exercise_06_minimum_length_closure.py](exercise_06_minimum_length_closure.py)

**Study** · [Enclosing scopes](https://docs.python.org/3.12/tutorial/classes.html#python-scopes-and-namespaces)

**Graded task** · minimum(n) returns predicate accepting strings of length at least n.

Run `python grader.py 08 06`.

**I.** Implement minimum for a nonnegative length. Return a function that accepts one string and returns a Boolean.

**II.** Make each returned function remember its own threshold. Accept strings whose length equals or exceeds that threshold.

**III.** Create checks for lengths 3 and 5 before using either one. Verify "abcd" passes only the first and "abc" passes the first exactly at its boundary.

## 07 · Composition

[exercise_07_compose_text_cleanup.py](exercise_07_compose_text_cleanup.py)

**Study** · [Text transformations](https://docs.python.org/3.12/library/stdtypes.html#string-methods)

**Graded task** · clean(text) trims and lowercases.

Run `python grader.py 08 07`.

**I.** Implement clean for a text string. Remove whitespace from both ends without changing internal spacing.

**II.** Return the cleaned text in lowercase. Applying the operation again should leave the result unchanged.

**III.** Check that "  Jo  LEE " gives "jo  lee". Run clean on that result again and assert equality. Check whitespace-only input gives "".

## 08 · Combined rules

[exercise_08_combine_login_rules.py](exercise_08_combine_login_rules.py)

**Study** · [Boolean operations](https://docs.python.org/3.12/library/stdtypes.html#boolean-operations-and-or-not)

**Graded task** · matches(source, message, known) returns bool. known is a set of sources.

Run `python grader.py 08 08`.

**I.** Implement matches for a source string, a message string and a set of known sources. Match source names exactly.

**II.** Return True only for a known source with "failed password" anywhere in the message, ignoring case. Return False otherwise.

**III.** With {"a"} known, test both "a" and "b" against "FAILED PASSWORD" and "ok". Assert that only the first source paired with the failure passes.

## 09 · Dispatch

[exercise_09_dispatch_calculations.py](exercise_09_dispatch_calculations.py)

**Study** · [Lookup by key](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries)

**Graded task** · dispatch(name, a, b) supports add and subtract. Raise ValueError otherwise.

Run `python grader.py 08 09`.

**I.** Implement dispatch for an operation name and two numbers. Support "add" and "subtract" by selecting the corresponding calculation.

**II.** Return the numeric result in the supplied operand order. Raise ValueError for any other operation name.

**III.** Check "add" and "subtract" with 2 and 4 for 6 and -2 respectively. Verify "multiply" raises ValueError.

## 10 · Event processor

[exercise_10_process_matching_events.py](exercise_10_process_matching_events.py)

**Study** · [Functions as arguments](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

**Graded task** · process(messages, rule, report) calls report with each matching message.

Run `python grader.py 08 10`.

**I.** Implement process for messages and two callables. Call rule on each message to obtain a Boolean decision.

**II.** Pass each matching message unchanged to report once, in arrival order. Skip nonmatches and keep display outside process.

**III.** Capture reported messages in a list. For ["X", "", "y"], verify a nonempty rule reports ["X", "y"] and an uppercase rule reports ["X"].

## 11 · Project – notification pipeline

[exercise_11_notification_pipeline.py](exercise_11_notification_pipeline.py)

**Study** · [Project – notification pipeline](https://docs.python.org/3.12/library/typing.html#annotating-callable-objects)

Implement deliver(messages, rule, transform, send) using three supplied functions.

Run `python grader.py 08 11`.

**I.** Use rule to select matching messages in input order.

**II.** For each match, pass its transformed value to send once. Return the number sent.

**III.** Try ["a", "", "b"] with a nonempty rule, uppercase transformation and recording sender. Verify ["A", "B"] and return value 2.

