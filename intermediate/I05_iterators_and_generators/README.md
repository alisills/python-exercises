# I05 · Iterators and generators

[Intermediate](../README.md) · [Previous](../I04_advanced_functions/README.md) · [Next](../I06_automated_testing/README.md)

## Build a bounded stream of matching events

An iterable can produce an iterator. An iterator remembers where it stopped and signals exhaustion with StopIteration. A generator function pauses at yield. Its body starts when a caller requests a value.

Try each transformation with a single-pass iterator. Request the first result before collecting the rest. Avoid converting the entire input to a list when only a prefix is needed. An empty stream should end cleanly.

Run `python grader.py I05` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · First item

[exercise_01_first_item.py](exercise_01_first_item.py) · [Study](https://docs.python.org/3.12/library/functions.html) · `python grader.py I05 01`

An iterator can supply values one at a time without knowing its length.

Use the exact names below. Keep interactive calls under a main guard.

1. Define first(items). Return the first item or None for empty input.
2. Stop immediately after the first item.

**Self-check** · For arguments iter([0,2]) expect 0.

## 02 · Read a prefix

[exercise_02_read_a_prefix.py](exercise_02_read_a_prefix.py) · [Study](https://docs.python.org/3.12/library/functions.html) · `python grader.py I05 02`

An iterator can supply values one at a time without knowing its length.

Use the exact names below. Keep interactive calls under a main guard.

1. Define take(items, n). Return a list of up to n items.
2. Read no further than n. Zero gives an empty list.

**Self-check** · For arguments iter([4]),2 expect [4].

## 03 · Countdown

[exercise_03_countdown.py](exercise_03_countdown.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 03`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define countdown(n) as a generator function. Yield integers from n down to 1 inclusive.
2. Yield nothing for zero or negative n.

**Self-check** · For arguments 3 expect [3,2,1] after collecting the results.

## 04 · Square stream

[exercise_04_square_stream.py](exercise_04_square_stream.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 04`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define squares(items) as a generator function. Yield each number squared.
2. Keep input order and duplicates.

**Self-check** · For arguments iter([-2,2,0]) expect [4,4,0] after collecting the results.

## 05 · Clean lines

[exercise_05_clean_lines.py](exercise_05_clean_lines.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 05`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define clean(lines) as a generator function. Yield each stripped line.
2. Skip lines that become empty.

**Self-check** · For arguments iter([" a "," ","b"]) expect ["a","b"] after collecting the results.

## 06 · Number rows

[exercise_06_number_rows.py](exercise_06_number_rows.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 06`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define numbered(items) as a generator function. Yield pairs of position and value.
2. Start positions at one, including for blank values.

**Self-check** · For arguments iter(["","x"]) expect [(1,""),(2,"x")] after collecting the results.

## 07 · Running balance

[exercise_07_running_balance.py](exercise_07_running_balance.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 07`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define balances(items, start) as a generator function. Yield the balance after each signed change.
2. Use start as the initial balance without emitting it.

**Self-check** · For arguments iter([2,-4]),1 expect [3,-1] after collecting the results.

## 08 · Join streams

[exercise_08_join_streams.py](exercise_08_join_streams.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 08`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define flatten(groups) as a generator function. Yield values from each inner iterable in turn.
2. Skip empty groups and flatten only one level.

**Self-check** · For arguments iter([[1],[],[2,3]]) expect [1,2,3] after collecting the results.

## 09 · Adjacent readings

[exercise_09_adjacent_readings.py](exercise_09_adjacent_readings.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 09`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define pairs(items) as a generator function. Yield overlapping pairs of consecutive readings.
2. Produce nothing for fewer than two readings.

**Self-check** · For arguments iter([1,3,2]) expect [(1,3),(3,2)] after collecting the results.

## 10 · Distinct events

[exercise_10_distinct_events.py](exercise_10_distinct_events.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 10`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define unique(items) as a generator function. Yield the first occurrence of each string.
2. Compare case sensitively across the entire input.

**Self-check** · For arguments iter(["A","a","A"]) expect ["A","a"] after collecting the results.

## 11 · Stop marker

[exercise_11_stop_marker.py](exercise_11_stop_marker.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 11`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define before(items, marker) as a generator function. Yield values preceding the first marker.
2. Exclude the marker and stop there. With no marker yield everything.

**Self-check** · For arguments iter([1,0,2]),0 expect [1] after collecting the results.

## 12 · Chunk records

[exercise_12_chunk_records.py](exercise_12_chunk_records.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 12`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define chunks(items, size) as a generator function. Yield lists of size items each for positive size.
2. Include any shorter final list. Never yield an empty list.

**Self-check** · For arguments iter([1,2,3]),2 expect [[1,2],[3]] after collecting the results.

## 13 · Cumulative peaks

[exercise_13_cumulative_peaks.py](exercise_13_cumulative_peaks.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 13`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define peaks(items) as a generator function. Yield the first number and each new record high.
2. Exclude ties and handle negative numbers.

**Self-check** · For arguments iter([-3,-4,-3,-1]) expect [-3,-1] after collecting the results.

## 14 · Sliding triples

[exercise_14_sliding_triples.py](exercise_14_sliding_triples.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 14`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define windows(items) as a generator function. Yield overlapping tuples of three consecutive items.
2. Drop incomplete windows at the end.

**Self-check** · For arguments iter([1,2,3,4]) expect [(1,2,3),(2,3,4)] after collecting the results.

## 15 · Limit matches

[exercise_15_limit_matches.py](exercise_15_limit_matches.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#generators) · `python grader.py I05 15`

A generator pauses at each yield. Use a single pass over the input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define matches(items, rule, limit) as a generator function. Yield up to limit items accepted by rule in order.
2. Stop as soon as the limit is reached. For zero do not read input.

**Self-check** · For arguments iter([0,2,3]),bool,1 expect [2] after collecting the results.
