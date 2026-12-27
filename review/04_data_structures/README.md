# Data structures

[All courses](../../README.md) · [Previous course](../03_object_oriented_programming/README.md) · [Next course](../../interview_prep/05_algorithms/README.md)

Choose a collection based on the behavior you need. Test duplicates, arrival order and changes to the original collection. Compare Grouping with Recent events using the same sequence of messages.

Run `python grader.py 04` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–04 · Start with ordered collections. Check the remaining contents after each removal.
- 05–08 · Use sets for membership and dictionaries for lookup, counting and grouping.
- 09–11 · Sort results, cap history and build an activity report from events.

## 01 · Lists

[exercise_01_rotate_playlist.py](exercise_01_rotate_playlist.py)

**Study** · [List operations](https://docs.python.org/3.12/tutorial/datastructures.html#more-on-lists)

**Graded task** · rotate(tracks) returns reordered list.

Run `python grader.py 04 01`.

**I.** Implement rotate for a list of song titles. Move the last title to the front by one position.

**II.** Return the resulting list with all other titles in their original order, including duplicates. Handle an empty list.

**III.** Assert that ["a", "a", "b"] gives ["b", "a", "a"], ["x"] gives ["x"] and [] gives [].

## 02 · Tuples

[exercise_02_coordinate_pairs.py](exercise_02_coordinate_pairs.py)

**Study** · [Tuples and unpacking](https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences)

**Graded task** · point(x,y) returns coordinate tuple.

Run `python grader.py 04 02`.

**I.** Implement point for two numeric coordinates in horizontal then vertical order.

**II.** Return a two-element tuple preserving the input order. Keep repeated coordinates.

**III.** Assert that inputs 2 and 3 give (2, 3), reversed inputs give (3, 2), and equal inputs give (2, 2).

## 03 · Stacks

[exercise_03_undo_edits.py](exercise_03_undo_edits.py)

**Study** · [Stacks](https://docs.python.org/3.12/tutorial/datastructures.html#using-lists-as-stacks)

**Graded task** · undo(edits) removes and returns last edit from list. Raise IndexError when empty.

Run `python grader.py 04 03`.

**I.** Implement undo for a list of edit labels ordered from oldest to newest. Remove the most recent edit from the supplied list.

**II.** Return the removed label. Raise IndexError if no edit remains.

**III.** Start with ["a", "b", "c"]. Verify two calls return "c" then "b" and leave ["a"]. Check the empty-list error.

## 04 · Queues

[exercise_04_queue_requests.py](exercise_04_queue_requests.py)

**Study** · [Queues](https://docs.python.org/3.12/tutorial/datastructures.html#using-lists-as-queues)

**Graded task** · serve(queue) removes and returns first request from deque. Raise IndexError when empty.

Run `python grader.py 04 04`.

**I.** Implement serve for a collections.deque of request labels in arrival order. Remove the oldest request from the supplied queue.

**II.** Return the removed label. Raise IndexError if the queue is empty.

**III.** Queue "a", "b", "c" in order. Verify two calls return "a" then "b" and leave only "c". Check the empty-queue error.

## 05 · Sets

[exercise_05_unique_visitors.py](exercise_05_unique_visitors.py)

**Study** · [Set operations](https://docs.python.org/3.12/tutorial/datastructures.html#sets)

**Graded task** · users(day1, day2) returns (all users set, shared users set).

Run `python grader.py 04 05`.

**I.** Implement users for two lists of usernames. Treat multiple visits by the same username on one day as a single visit.

**II.** Return a tuple of two sets. The first contains everyone seen on either day. The second contains only names seen on both days.

**III.** For ["a", "a", "b"] and ["b", "c"], assert all users are {"a", "b", "c"} and shared users are {"b"}. Verify empty inputs give two empty sets.

## 06 · Dictionaries

[exercise_06_user_roles.py](exercise_06_user_roles.py)

**Study** · [Dictionary lookup](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries)

**Graded task** · role(roles, name) returns role or None.

Run `python grader.py 04 06`.

**I.** Implement role for a dictionary mapping usernames to role strings and a name to look up.

**II.** Return the stored role for a known name, including "guest". Return None for an unknown name.

**III.** Check a known guest and an unknown name. Change the guest's stored role to "admin" and verify that the next lookup returns "admin".

## 07 · Word counts

[exercise_07_word_counts.py](exercise_07_word_counts.py)

**Study** · [Counting repeated values](https://docs.python.org/3.12/library/collections.html#collections.Counter)

**Graded task** · counts(text) returns dict. Ignore case and trailing commas and periods.

Run `python grader.py 04 07`.

**I.** Implement counts for whitespace-separated words. Ignore case and remove trailing periods and commas from each word.

**II.** Return a dictionary mapping lowercase words to their occurrence counts. Return an empty dictionary for empty text.

**III.** Assert that "Red, red blue." gives {"red": 2, "blue": 1}. Check empty text and a single repeated word.

## 08 · Grouping

[exercise_08_group_events_by_source.py](exercise_08_group_events_by_source.py)

**Study** · [Grouping values](https://docs.python.org/3.12/library/collections.html#collections.defaultdict)

**Graded task** · group(events) takes (source, message) pairs and returns dict of message lists.

Run `python grader.py 04 08`.

**I.** Implement group for a sequence of (source, message) pairs. Create one entry for each distinct source.

**II.** Return a dictionary mapping each source to all of its messages in arrival order, including repeats.

**III.** For [("a", "1"), ("b", "x"), ("a", "2")], verify {"a": ["1", "2"], "b": ["x"]}. Check that [] gives {}.

## 09 · Sorting

[exercise_09_rank_users.py](exercise_09_rank_users.py)

**Study** · [Sorting with multiple criteria](https://docs.python.org/3.12/howto/sorting.html#sort-stability-and-complex-sorts)

**Graded task** · rank(activity) returns names by descending count then ascending name. Preserve dict.

Run `python grader.py 04 09`.

**I.** Implement rank for a dictionary mapping names to activity counts. Order users from highest count to lowest.

**II.** Return a list of names. Break equal-count ties alphabetically and leave the original mapping and its order unchanged.

**III.** Assert that {"b": 2, "a": 2, "c": 4} gives ["c", "a", "b"]. Compare the input entries before and after. Check that {} gives [].

## 10 · Recent events

[exercise_10_recent_messages.py](exercise_10_recent_messages.py)

**Study** · [Bounded queues](https://docs.python.org/3.12/library/collections.html#collections.deque)

**Graded task** · recent(events) as in 04/08, keeping last three per source.

Run `python grader.py 04 10`.

**I.** Implement recent for a sequence of (source, message) pairs. Keep up to three most recent messages independently for each source.

**II.** Return a dictionary of message lists in oldest-to-newest order within each retained group. Preserve sources with fewer than three messages.

**III.** Send "1", "2", "3", "4" from "a" with "x" from "b" between the first two. Assert {"a": ["2", "3", "4"], "b": ["x"]}.

## 11 · Project – activity report

[exercise_11_activity_report.py](exercise_11_activity_report.py)

**Study** · [Project – activity report](https://docs.python.org/3.12/howto/sorting.html#key-functions)

Implement activity_report(events) for a sequence of (name, message) pairs.

Run `python grader.py 04 11`.

**I.** Count messages per name, including repeated messages.

**II.** Return a list of (name, count) tuples in descending count order. Break ties alphabetically.

**III.** Check names B, A, B for [("B", 2), ("A", 1)]. Verify an empty sequence gives [].

