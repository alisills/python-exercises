# Iteration and generators

[All courses](../../README.md) · [Previous course](../08_functions_and_callbacks/README.md) · [Next course](../10_testing/README.md)

Work from lists to single-pass iterators. Test how many inputs are consumed before the first result is available. For every login exercise, match `failed password` anywhere, ignoring case.

Run `python grader.py 09` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–04 · Build complete lists first. Separate what gets kept from how each item changes.
- 05–07 · Request one value at a time. An iterator remembers its position. A generator pauses after producing a value.
- 08–11 · Summarize values, filter by time and process a stream in batches.

## 01 · Comprehensions

[exercise_01_square_numbers.py](exercise_01_square_numbers.py)

**Study** · [List comprehensions](https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions)

**Graded task** · squares(n) returns list from 1 through n squared.

Run `python grader.py 09 01`.

**I.** Implement squares for a nonnegative integer n. Use a list comprehension to generate the square of each integer from 1 through n inclusive.

**II.** Return the squares in increasing input order. For zero repetitions return an empty list.

**III.** Assert that 5 gives [1, 4, 9, 16, 25], 1 gives [1] and 0 gives [].

## 02 · Filtering

[exercise_02_filter_blank_messages.py](exercise_02_filter_blank_messages.py)

**Study** · [Filtering in comprehensions](https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions)

**Graded task** · nonblank(messages) returns list preserving original nonblank text.

Run `python grader.py 09 02`.

**I.** Implement nonblank for a sequence of strings. Exclude empty messages and messages containing only whitespace.

**II.** Return a list of the original remaining strings in arrival order. Keep surrounding spaces on messages that contain text.

**III.** Verify that [" a ", " ", "", "b"] gives [" a ", "b"] and that [] gives [].

## 03 · Mapping

[exercise_03_extract_usernames.py](exercise_03_extract_usernames.py)

**Study** · [Reading dictionary fields](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries)

**Graded task** · names(records) returns lowercase username list. Skip missing username keys.

Run `python grader.py 09 03`.

**I.** Implement names for a sequence of dictionaries. Read the username string when present and skip records lacking that key.

**II.** Return a list of lowercase usernames in input order. Keep duplicate names.

**III.** Assert that [{"username": "Jo"}, {}, {"username": "JO"}] gives ["jo", "jo"]. Verify empty input gives [].

## 04 · Flattening

[exercise_04_flatten_daily_logs.py](exercise_04_flatten_daily_logs.py)

**Study** · [Nested comprehensions](https://docs.python.org/3.12/tutorial/datastructures.html#nested-list-comprehensions)

**Graded task** · flatten(days) returns list.

Run `python grader.py 09 04`.

**I.** Implement flatten for a sequence of daily message lists. Visit days in order and preserve the order within each day.

**II.** Return one list containing every message, including repeats. Skip empty days without inserting any placeholder.

**III.** Verify that [["a"], [], ["b", "c"]] gives ["a", "b", "c"]. Check that an empty sequence of days gives [].

## 05 · Iterators

[exercise_05_consume_iterator.py](exercise_05_consume_iterator.py)

**Study** · [Iterator exhaustion](https://docs.python.org/3.12/tutorial/classes.html#iterators)

**Graded task** · iterate(items) returns single-pass iterator.

Run `python grader.py 09 05`.

**I.** Implement iterate for a sequence of items. Return an iterator that delivers one original item at a time in order.

**II.** Support single-pass consumption. After the final item, requesting another item must raise StopIteration.

**III.** With [1, 2], request one item and verify 1. Collect the rest and verify [2]. Check exhaustion and confirm a fresh iterator starts again at 1.

## 06 · Generators

[exercise_06_generate_event_numbers.py](exercise_06_generate_event_numbers.py)

**Study** · [Generator functions](https://docs.python.org/3.12/tutorial/classes.html#generators)

**Graded task** · numbers(n) yields 1 through n as a generator.

Run `python grader.py 09 06`.

**I.** Implement numbers as a generator function for a nonnegative integer n. Produce consecutive integers starting at 1 and ending at n inclusive.

**II.** Generate values on demand without building a complete collection. Produce no values for zero.

**III.** Check that 3 yields 1, 2, 3 and that 0 yields nothing. Request just two values for 1000000 and verify 1 then 2.

## 07 · Early stopping

[exercise_07_find_first_failure.py](exercise_07_find_first_failure.py)

**Study** · [Requesting the next item](https://docs.python.org/3.12/library/functions.html#next)

**Graded task** · first_failure(messages) returns original matching line or None. Stop at first match.

Run `python grader.py 09 07`.

**I.** Implement first_failure for a single-pass sequence of messages. Find the first message containing "failed password" anywhere, ignoring case.

**II.** Return the original matching string immediately without reading another message. Return None if no message matches.

**III.** Verify that ["ok", "Failed Password", "later"] returns "Failed Password". Check that "later" remains available on the same iterator. Check an empty iterator gives None.

## 08 · Aggregation

[exercise_08_response_time_statistics.py](exercise_08_response_time_statistics.py)

**Study** · [Arithmetic means](https://docs.python.org/3.12/library/statistics.html#statistics.mean)

**Graded task** · stats(times) returns (min,max,mean). Raise ValueError on empty.

Run `python grader.py 09 08`.

**I.** Implement stats for a nonempty list of response times. Compute the minimum, maximum and arithmetic mean.

**II.** Return those three numbers in that order as a tuple. Preserve a fractional mean. Raise ValueError on an empty list.

**III.** Assert [1, 2, 6] gives (1, 6, 3) and [1, 2] gives (1, 2, 1.5). Verify the empty-input exception.

## 09 · Time windows

[exercise_09_count_recent_failures.py](exercise_09_count_recent_failures.py)

**Study** · [Comparisons](https://docs.python.org/3.12/library/stdtypes.html#comparisons)

**Graded task** · window(events, now) takes (second,source,message) triples. Return dict of positive failure counts in inclusive last 60 seconds.

Run `python grader.py 09 09`.

**I.** Implement window for (second, source, message) triples and an integer current second. Include events from 60 seconds before now through now, including both ends.

**II.** Count only messages containing "failed password" anywhere, ignoring case. Return a dictionary of counts by source. Exclude future events and zero counts.

**III.** Use failures from "a" at 0 and 60 and "b" at 61. Verify {"a": 2} at 60 and {"a": 1, "b": 1} at 61. Add a success and verify no change.

## 10 · Log pipeline

[exercise_10_stream_failed_sources.py](exercise_10_stream_failed_sources.py)

**Study** · [Lazy transformations](https://docs.python.org/3.12/tutorial/classes.html#generator-expressions)

**Graded task** · sources(lines) returns lazy iterator of matching sources from "source message" lines, retaining repeats.

Run `python grader.py 09 10`.

**I.** Implement sources for an iterator of lines containing a source token, a space and a message. Check the message for "failed password" anywhere, ignoring case.

**II.** Return an iterator that produces the source of each matching line as needed. Preserve repeats and stop reading as soon as each result is available.

**III.** Check that ["A ok", "B FAILED PASSWORD", "B failed password"] produces "B" twice. Request only the first result and verify the final line remains unread.

## 11 · Project – batch a stream

[exercise_11_stream_batches.py](exercise_11_stream_batches.py)

**Study** · [Project – batch a stream](https://docs.python.org/3.12/tutorial/classes.html#generators)

Implement batches(items, size) as a generator for a single-pass input and a positive batch size.

Run `python grader.py 09 11`.

**I.** Yield lists containing up to size items, preserving order. Produce each full batch before reading more input.

**II.** Yield a final short list only when there are items left. Empty input should yield nothing.

**III.** Check [1, 2, 3] and size 2 for [[1, 2], [3]]. Read one batch from a longer iterator and verify the next item is still available.

