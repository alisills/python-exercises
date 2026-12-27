# Type hints and generics

[All courses](../../README.md) · [Previous course](../../interview_prep/06_leetcode_prep/README.md) · [Next course](../08_functions_and_callbacks/README.md)

Annotate the inputs and return types of each operation. Some checks inspect annotations at runtime, so use the types named below. A passing run covers selected examples and annotations. It does not perform static type checking. Login checks look for `failed password` anywhere, ignoring case.

Run `python grader.py 07` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–04 · Add annotations to familiar functions. A parameter annotation describes accepted input and a return annotation describes the result.
- 05–08 · Name reusable types, describe records and carry a type from input to result.
- 09–11 · Describe a reader by its operations, validate records and produce a typed summary.

## 01 · Annotations

[exercise_01_annotate_login_classifier.py](exercise_01_annotate_login_classifier.py)

**Study** · [Function annotations](https://docs.python.org/3.12/tutorial/controlflow.html#function-annotations)

**Graded task** · Annotate is_failed_login(message) with str and bool. Use 02/01 behavior.

Run `python grader.py 07 01`.

**I.** Define is_failed_login with a str parameter named message and a bool return annotation.

**II.** Match the phrase "failed password" anywhere in the message, ignoring case. Return False for a partial phrase or empty input.

**III.** Assert True for "Log: FAILED PASSWORD" and False for "Accepted password" and "". Check the parameter and return annotations with typing.get_type_hints.

## 02 · Collection types

[exercise_02_type_score_collections.py](exercise_02_type_score_collections.py)

**Study** · [Describing nested types](https://docs.python.org/3.12/library/typing.html#type-aliases)

**Graded task** · Annotate scores(data, name) with dict[str, list[int]], str and list[int] or None (union). Return None for missing.

Run `python grader.py 07 02`.

**I.** Implement scores with data annotated as dict[str, list[int]] and name as str. Annotate the result as a union of list[int] and None.

**II.** Return the named user's list, including an empty list. Return None only when the name is absent.

**III.** Use data {"Jo": [8, 10], "Lee": []}. Assert [8, 10] for "Jo", [] for "Lee" and None for "Bo".

## 03 · Optional values

[exercise_03_optional_search_result.py](exercise_03_optional_search_result.py)

**Study** · [Optional results](https://docs.python.org/3.12/library/typing.html#typing.Optional)

**Graded task** · Annotate find(words, target) with list[str], str and int or None (union). Return first index.

Run `python grader.py 07 03`.

**I.** Implement find with words annotated as list[str] and target as str. Annotate the result as a union of int and None.

**II.** Return the zero-based position of the first exact match. Return None if the word is absent.

**III.** In ["a", "b", "a"], verify that "a" gives 0 and "b" gives 1. Check that searching an empty list gives None.

## 04 · Unions

[exercise_04_identifier_union.py](exercise_04_identifier_union.py)

**Study** · [Union types](https://docs.python.org/3.12/library/typing.html#typing.Union)

**Graded task** · Annotate identifier(value) with str or int (union) and return str preserving zeros.

Run `python grader.py 07 04`.

**I.** Implement identifier with value annotated as a union of str and int. Annotate the return type as str.

**II.** Preserve text exactly, including leading zeros. Convert integer identifiers to their decimal text representation.

**III.** Check that "007" stays "007" and that 7 becomes "7". Assert that both results are strings.

## 05 · Type aliases

[exercise_05_coordinate_type_aliases.py](exercise_05_coordinate_type_aliases.py)

**Study** · [Type aliases](https://docs.python.org/3.12/library/typing.html#type-aliases)

**Graded task** · Define Point alias for tuple[int,int] and Route alias for list[Point].

Run `python grader.py 07 05`.

**I.** Define Point as a type alias describing a two-element tuple of integers in x, y order.

**II.** Define Route as a type alias for a list whose elements use the Point alias.

**III.** Create a Route containing (1, 2) and (3, 4). Assert that it has two points and that the second point is (3, 4).

## 06 · Typed dictionaries

[exercise_06_typed_alerts.py](exercise_06_typed_alerts.py)

**Study** · [Typed dictionaries](https://docs.python.org/3.12/library/typing.html#typing.TypedDict)

**Graded task** · Alert TypedDict with required source (str), count (int), optional notes (str).

Run `python grader.py 07 06`.

**I.** Define Alert as a TypedDict with required fields source of type str and count of type int.

**II.** Declare notes as an optional key containing a string. An alert without notes must still be valid.

**III.** Create alerts with and without notes. Assert that the required key set is {"source", "count"} and the optional key set is {"notes"} using the TypedDict metadata.

## 07 · Generic functions

[exercise_07_generic_first_item.py](exercise_07_generic_first_item.py)

**Study** · [Generic functions](https://docs.python.org/3.12/library/typing.html#generics)

**Graded task** · Annotate generic first(items) taking list of T and returning T. Raise IndexError on empty.

Run `python grader.py 07 07`.

**I.** Implement first with a single type variable shared by the list element annotation and the return annotation.

**II.** Return the first element unchanged. Raise IndexError for an empty list.

**III.** Check that [3, 4] gives the integer 3 and ["a", "b"] gives the string "a". Verify the empty-list exception.

## 08 · Generic containers

[exercise_08_generic_box.py](exercise_08_generic_box.py)

**Study** · [Generic classes](https://docs.python.org/3.12/library/typing.html#user-defined-generic-types)

**Graded task** · Generic Box with one type parameter T and class annotation value of type T. Box(value) exposes value.

Run `python grader.py 07 08`.

**I.** Define a generic Box with one type parameter T. Declare the value attribute at class level with type T.

**II.** Make the constructor accept one value and store it on the instance without conversion.

**III.** Create an integer box containing 2 and a dictionary box containing {"source": "A"}. Assert that each value retains its original type and contents.

## 09 · Protocols

[exercise_09_reader_protocol.py](exercise_09_reader_protocol.py)

**Study** · [Structural typing](https://docs.python.org/3.12/library/typing.html#typing.Protocol)

**Graded task** · Reader Protocol with read() returning list[str]. Annotate count(reader) with Reader and int. Count failed passwords.

Run `python grader.py 07 09`.

**I.** Define Reader as a Protocol with a read() method returning list[str]. Annotate count with a Reader parameter and an int result.

**II.** Implement count to read messages and count lines containing "failed password" anywhere, ignoring case.

**III.** Create an in-memory reader with two matching messages and one success. Assert a result of 2. Verify that a reader returning [] gives 0.

## 10 · Type review

[exercise_10_annotate_log_summary.py](exercise_10_annotate_log_summary.py)

**Study** · [Runtime limits of annotations](https://docs.python.org/3.12/library/typing.html)

**Graded task** · Annotate summary(records) with list[dict[str,str]] and dict[str,int]. Count failures by source using source and message fields. Raise ValueError for missing fields.

Run `python grader.py 07 10`.

**I.** Implement summary with records annotated as list[dict[str, str]] and a dict[str, int] result. Raise ValueError for any record missing source or message.

**II.** Count messages containing "failed password" ignoring case. Return counts keyed by source and omit sources with no matching messages.

**III.** Check a success from "A" and two failures from "B" for {"B": 2}. Verify that a record missing either required field raises ValueError.

## 11 · Project – typed score totals

[exercise_11_typed_totals.py](exercise_11_typed_totals.py)

**Study** · [Project – typed score totals](https://docs.python.org/3.12/library/typing.html)

Implement totals(data) with input annotation dict[str, list[int]] and return annotation dict[str, int].

Run `python grader.py 07 11`.

**I.** Give each student in the input an entry in a new dictionary.

**II.** Store the sum of each student's scores, using zero for an empty score list. Keep the original lists intact.

**III.** Check {"Jo": [2, 5], "Bo": []} for {"Jo": 7, "Bo": 0}. Verify both annotations.

