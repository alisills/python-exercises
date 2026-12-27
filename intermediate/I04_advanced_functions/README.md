# I04 · Advanced functions

[Intermediate](../README.md) · [Previous](../I03_type_hints_and_generics/README.md) · [Next](../I05_iterators_and_generators/README.md)

## Combine injected decisions and reporting in a reusable processor

Functions can be assigned, passed into other functions and returned. Supplying a callable leaves the timing of the call to its receiver. A closure remembers a setting from an earlier call.

Use a list as a recording destination when testing callbacks. Check the number and order of calls. Give each closure separate state. A wrapper should forward the caller's arguments and preserve the result unless the task explicitly changes it.

Run `python grader.py I04` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Function values

[exercise_01_function_values.py](exercise_01_function_values.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py I04 01`

A function can be stored under another name without being called.

Use the exact names below. Keep interactive calls under a main guard.

1. Define select(name) that recognizes "upper" and "lower".
2. Return the corresponding callable for one text argument. Raise ValueError for an unknown name.

**Self-check** · Select both before calling either with Hi.

## 02 · Keyword only options

[exercise_02_keyword_only_options.py](exercise_02_keyword_only_options.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#special-parameters) · `python grader.py I04 02`

A keyword-only parameter makes the purpose of an option visible at a call site.

Use the exact names below. Keep interactive calls under a main guard.

1. Define format_name(name) with an additional keyword-only option uppercase defaulting to False.
2. Trim the name. Convert it to uppercase only when requested. Reject a second positional argument.

**Self-check** · A padded Jo normally gives Jo. With uppercase=True it gives JO.

## 03 · Variable arguments

[exercise_03_variable_arguments.py](exercise_03_variable_arguments.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#arbitrary-argument-lists) · `python grader.py I04 03`

A variable-length positional parameter collects arguments as a tuple.

Use the exact names below. Keep interactive calls under a main guard.

1. Define span accepting any number of positional integers.
2. Return the difference between largest and smallest. Return zero for fewer than two numbers.

**Self-check** · Inputs 6, 2 and 10 give 8.

## 04 · Keyword arguments

[exercise_04_keyword_arguments.py](exercise_04_keyword_arguments.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#keyword-arguments) · `python grader.py I04 04`

Extra keyword arguments can describe an event with a varying set of fields.

Use the exact names below. Keep interactive calls under a main guard.

1. Define event(source) accepting additional named fields.
2. Return a dictionary containing source and all extra fields. Preserve False, None and zero.

**Self-check** · With source A and code=0 expect both fields in the result.

## 05 · Predicates

[exercise_05_predicates.py](exercise_05_predicates.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html) · `python grader.py I04 05`

A predicate makes a decision for one value. A filtering function controls the iteration.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement keep(items, rule) for a list and a predicate.
2. Return a new list of items accepted by rule in their original order. Evaluate once per item.

**Self-check** · With a nonempty check, ["x","","y"] gives ["x","y"].

## 06 · Key functions

[exercise_06_key_functions.py](exercise_06_key_functions.py) · [Study](https://docs.python.org/3.12/howto/sorting.html#key-functions) · `python grader.py I04 06`

A sorting key describes one aspect of each item. Equal keys retain input order.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement ordered(items, key) for a list and a supplied key function.
2. Return a new ascending list without changing the input. Retain ties in arrival order.

**Self-check** · Sorting [bb,aa,x] by length places x first and keeps bb before aa.

## 07 · Progress callbacks

[exercise_07_progress_callbacks.py](exercise_07_progress_callbacks.py) · [Study](https://docs.python.org/3.12/library/typing.html#annotating-callable-objects) · `python grader.py I04 07`

A callback lets the caller choose what to do when work finishes.

Use the exact names below. Keep interactive calls under a main guard.

1. Define transform(items, fn, notify) to collect one result per item using fn.
2. Call notify once after each successful item with its one-based position. Return the result list. Propagate errors from fn.

**Self-check** · With three items, expect notifications 1, 2, 3. A failing item should not notify.

## 08 · Closures

[exercise_08_closures.py](exercise_08_closures.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#python-scopes-and-namespaces) · `python grader.py I04 08`

A returned function can remember the arguments from its creation.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement between(low, high) returning a predicate for one number.
2. Accept both endpoints and all numbers between them. Each predicate must keep its own limits.

**Self-check** · Create ranges 1 to 3 and 4 to 6. The first should accept 3 while the second rejects it.

## 09 · Stateful closures

[exercise_09_stateful_closures.py](exercise_09_stateful_closures.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html) · `python grader.py I04 09`

Successive calls to one closure can share private state. Separate closures should start fresh.

Use the exact names below. Keep interactive calls under a main guard.

1. Define sequence(start) returning a zero-argument callable.
2. Return start on the first call and advance by one on each subsequent call.

**Self-check** · Interleave two sequences beginning at 3 and 8. Expect 3, 8, 4 and 9.

## 10 · Partial application

[exercise_10_partial_application.py](exercise_10_partial_application.py) · [Study](https://docs.python.org/3.12/library/functools.html#functools.partial) · `python grader.py I04 10`

Partial application binds some arguments before a later call.

Use the exact names below. Keep interactive calls under a main guard.

1. Define scale(factor) returning a functools.partial object that accepts one number.
2. The returned callable multiplies its argument by the fixed factor.

**Self-check** · A scale of 3 applied to 4 gives 12. A scale of zero gives zero.

## 11 · Composition

[exercise_11_composition.py](exercise_11_composition.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html) · `python grader.py I04 11`

The output of one operation can become the input to the next.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement chain(steps) returning a callable for one value.
2. Apply the supplied list of functions from left to right each time. An empty list should leave the value unchanged.

**Self-check** · Trimming then measuring a padded Hi gives 2.

## 12 · Decorator basics

[exercise_12_decorator_basics.py](exercise_12_decorator_basics.py) · [Study](https://docs.python.org/3.12/library/functools.html#functools.wraps) · `python grader.py I04 12`

A decorator receives a function and returns a replacement callable.

Use the exact names below. Keep interactive calls under a main guard.

1. Define trimmed(fn) returning a wrapper that accepts the original positional and named arguments.
2. Return the original function's string result with outer spaces removed. Preserve its name and documentation.

**Self-check** · Decorate a function with a named parameter and inspect its name and result.

## 13 · Recording calls

[exercise_13_recording_calls.py](exercise_13_recording_calls.py) · [Study](https://docs.python.org/3.12/library/functools.html#functools.wraps) · `python grader.py I04 13`

A decorator factory accepts configuration before receiving a function.

Use the exact names below. Keep interactive calls under a main guard.

1. Define record(log) returning a decorator. The supplied log is a list.
2. Append the original function name before each call, even when it fails. Preserve return values, exceptions and arguments.

**Self-check** · Two successful calls and one failing call should create three entries.

## 14 · Dispatch table

[exercise_14_dispatch_table.py](exercise_14_dispatch_table.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#keyword-arguments) · `python grader.py I04 14`

A dictionary of functions lets callers add operations without editing the dispatcher.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement dispatch(operations, name, value). The mapping contains unary callables.
2. Invoke only the chosen operation and return its value. Raise KeyError for an absent name.

**Self-check** · Select a length operation from a mapping and verify unselected operations stay idle.

## 15 · Project review pipeline

[exercise_15_project_review_pipeline.py](exercise_15_project_review_pipeline.py) · [Study](https://docs.python.org/3.12/library/typing.html#annotating-callable-objects) · `python grader.py I04 15`

Project. Separate filtering, conversion and reporting so each policy can change independently.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement review(items, accept, convert, send) for a sequence and three supplied functions.
2. Visit items once. For each accepted item pass the converted value to send. Return the number sent and propagate callback errors.

**Self-check** · With nonempty input checks, uppercase conversion and a recording destination, ["x","","y"] sends X and Y once.
