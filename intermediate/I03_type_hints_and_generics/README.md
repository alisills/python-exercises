# I03 · Type hints and generics

[Intermediate](../README.md) · [Previous](../I02_object_oriented_programming/README.md) · [Next](../I04_advanced_functions/README.md)

## Describe and validate a typed event feed

A type annotation records the contract for a value. It does not reject invalid input at runtime. The grader reads resolved annotations and calls your functions. Use the stated built-in collection types and parameter order.

For a union, accept either listed type. For a generic, reuse a single type parameter to connect input and result. A protocol describes what an object can do. Use typing.get_type_hints locally if annotations are stored as strings.

Run `python grader.py I03` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Parameter annotations

[exercise_01_parameter_annotations.py](exercise_01_parameter_annotations.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#function-annotations) · `python grader.py I03 01`

A parameter annotation describes a caller's input.

Use the exact names below. Keep interactive calls under a main guard.

1. Define length(text) and annotate text as str and the result as int.
2. Return the number of characters including spaces.

**Self-check** · A space counts as one. Empty input gives zero.

## 02 · Boolean results

[exercise_02_boolean_results.py](exercise_02_boolean_results.py) · [Study](https://docs.python.org/3.12/library/typing.html) · `python grader.py I03 02`

A predicate needs a Boolean result even for boundary values.

Use the exact names below. Keep interactive calls under a main guard.

1. Define eligible(age) with int input and bool output.
2. Return True from age 18 and False below it.

**Self-check** · Check ages 17 and 18.

## 03 · List annotations

[exercise_03_list_annotations.py](exercise_03_list_annotations.py) · [Study](https://docs.python.org/3.12/library/typing.html) · `python grader.py I03 03`

A collection type describes the container and its elements.

Use the exact names below. Keep interactive calls under a main guard.

1. Annotate squares(values) with list[int] for input and output.
2. Return a new list of squared integers preserving order.

**Self-check** · Inputs -2 and 3 yield 4 and 9. Leave the input intact.

## 04 · Fixed tuples

[exercise_04_fixed_tuples.py](exercise_04_fixed_tuples.py) · [Study](https://docs.python.org/3.12/library/typing.html#annotating-tuples) · `python grader.py I03 04`

A fixed tuple can store a different type at each position.

Use the exact names below. Keep interactive calls under a main guard.

1. Define pair(label, count) with str and int parameters and a tuple[str, int] return annotation.
2. Return the label followed by the count in a tuple.

**Self-check** · For "red" and 3 expect ("red", 3).

## 05 · Nested dictionaries

[exercise_05_nested_dictionaries.py](exercise_05_nested_dictionaries.py) · [Study](https://docs.python.org/3.12/library/typing.html) · `python grader.py I03 05`

A dictionary annotation pairs a key type with a value type.

Use the exact names below. Keep interactive calls under a main guard.

1. Define sizes(groups) with dict[str, list[str]] input and dict[str, int] output.
2. Return each group name mapped to its number of entries, including empty groups.

**Self-check** · Two names under A and no names under B give A 2 and B 0.

## 06 · Optional search

[exercise_06_optional_search.py](exercise_06_optional_search.py) · [Study](https://docs.python.org/3.12/library/typing.html#typing.Optional) · `python grader.py I03 06`

An absent value is different from the integer zero.

Use the exact names below. Keep interactive calls under a main guard.

1. Annotate position(names, name) with list[str], str and a union of int and None as the result.
2. Return the first zero-based index or None when the name is missing.

**Self-check** · Check a match at index zero, repeated names and an empty input.

## 07 · Union inputs

[exercise_07_union_inputs.py](exercise_07_union_inputs.py) · [Study](https://docs.python.org/3.12/library/typing.html#typing.Union) · `python grader.py I03 07`

A union allows several input types while retaining one output type.

Use the exact names below. Keep interactive calls under a main guard.

1. Define label(value) accepting a union of int and str with return type str.
2. Return text with the prefix ID- followed by the supplied value. Preserve text leading zeros.

**Self-check** · Number 7 gives ID-7. Text 007 gives ID-007.

## 08 · Type aliases

[exercise_08_type_aliases.py](exercise_08_type_aliases.py) · [Study](https://docs.python.org/3.12/library/typing.html#type-aliases) · `python grader.py I03 08`

Aliases give repeated type shapes readable names.

Use the exact names below. Keep interactive calls under a main guard.

1. Define the type alias Coordinate for tuple[int, int]. Annotate swap(point) using Coordinate for both input and result.
2. Return the two coordinates in reverse order.

**Self-check** · Coordinates 2 and 5 become 5 and 2.

## 09 · Typed dictionaries

[exercise_09_typed_dictionaries.py](exercise_09_typed_dictionaries.py) · [Study](https://docs.python.org/3.12/library/typing.html#typing.TypedDict) · `python grader.py I03 09`

A TypedDict describes known field names. Required and optional keys describe presence.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Entry as a TypedDict with required source of type str and count of type int. Mark note as an optional str key.
2. Define describe(entry) annotated with Entry and str. Return the source followed by a colon and count without spaces.

**Self-check** · For source web and count 2 expect web:2 with or without a note.

## 10 · Iterable inputs

[exercise_10_iterable_inputs.py](exercise_10_iterable_inputs.py) · [Study](https://docs.python.org/3.12/library/typing.html) · `python grader.py I03 10`

An Iterable may be consumed only once. A caller can supply a generator.

Use the exact names below. Keep interactive calls under a main guard.

1. Use Iterable from collections.abc. Annotate total(items) with Iterable[int] and int.
2. Return the total without indexing or measuring the input.

**Self-check** · An iterator of 3 and 4 gives 7. An empty iterator gives 0.

## 11 · Callable annotations

[exercise_11_callable_annotations.py](exercise_11_callable_annotations.py) · [Study](https://docs.python.org/3.12/library/typing.html#annotating-callable-objects) · `python grader.py I03 11`

A Callable annotation describes a function's accepted arguments and result.

Use the exact names below. Keep interactive calls under a main guard.

1. Using collections.abc.Callable, annotate apply(text, transform) with str and Callable[[str], str] and return type str.
2. Pass the text to the supplied transform once and return its result.

**Self-check** · Check str.upper and str.strip separately.

## 12 · Generic functions

[exercise_12_generic_functions.py](exercise_12_generic_functions.py) · [Study](https://docs.python.org/3.12/library/typing.html#generics) · `python grader.py I03 12`

A generic result can preserve the type supplied by the caller.

Use the exact names below. Keep interactive calls under a main guard.

1. Define last(items) with a single type variable T. Annotate items as list[T] and the result as T.
2. Return the last element unchanged. Raise IndexError when empty.

**Self-check** · Try strings, numbers and an empty list.

## 13 · Generic classes

[exercise_13_generic_classes.py](exercise_13_generic_classes.py) · [Study](https://docs.python.org/3.12/library/typing.html#user-defined-generic-types) · `python grader.py I03 13`

An instance can store a value whose type is chosen by its caller.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Holder with one type parameter T. Annotate its value attribute at class level as T.
2. Accept the value at construction and implement get() with return annotation T.

**Self-check** · Check a Holder of numbers and one of text.

## 14 · Reader protocol

[exercise_14_reader_protocol.py](exercise_14_reader_protocol.py) · [Study](https://docs.python.org/3.12/library/typing.html#typing.Protocol) · `python grader.py I03 14`

A protocol describes the behavior a caller uses without prescribing an implementation.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Reader as a Protocol with read() annotated to return str.
2. Define lines(reader) annotated with Reader and int. Return the number of lines in the supplied text, excluding a trailing line break from the count.

**Self-check** · Two lines with a final newline still count as two.

## 15 · Project typed event feed

[exercise_15_project_typed_event_feed.py](exercise_15_project_typed_event_feed.py) · [Study](https://docs.python.org/3.12/library/typing.html#typing.TypedDict) · `python grader.py I03 15`

Annotations help callers but incoming dictionaries still need validation.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Event as a TypedDict with required source and message strings. Annotate summarize(events) with list[Event] and dict[str, int].
2. Count events by source. Raise ValueError for a missing field or a nonstring field. Return an empty dictionary for no events.

**Self-check** · Two events from A should count twice. Try a record without a message.
