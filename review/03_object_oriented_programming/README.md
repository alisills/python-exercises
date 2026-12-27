# Object oriented programming

[All courses](../../README.md) · [Previous course](../02_developers/README.md) · [Next course](../04_data_structures/README.md)

Model objects that own their state and services that accept collaborators. When testing a basket or a book, create two instances and assert that a change to one leaves the other unchanged. For the service exercise, a failed login contains `failed password` anywhere in the message, ignoring case.

Run `python grader.py 03` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–03 · Start with one object. A class describes its instances. A constructor sets up each instance’s initial data.
- 04–07 · Reject invalid values, define named choices and combine objects.
- 08–11 · Give objects the same operation, accept a reader and build a monitor that remembers counts between calls.

## 01 · Classes

[exercise_01_book_instances.py](exercise_01_book_instances.py)

**Study** · [Creating instances](https://docs.python.org/3.12/tutorial/classes.html#class-objects)

**Graded task** · Book(title, author) exposes title and author.

Run `python grader.py 03 01`.

**I.** Define Book with a constructor accepting a title and an author, both strings.

**II.** Expose title and author on each instance. Keep the values of one book independent of other books.

**III.** Create Book("A", "Jo") and Book("B", "Lee"). Assert that each still exposes its original title and author after both are created.

## 02 · Data classes

[exercise_02_log_event_dataclass.py](exercise_02_log_event_dataclass.py)

**Study** · [Generated data class methods](https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass)

**Graded task** · Event(timestamp, source, message) dataclass compares all fields.

Run `python grader.py 03 02`.

**I.** Create Event as a dataclass with an integer timestamp followed by source and message strings.

**II.** Include all three fields in equality comparisons. Two separately created events with equal fields should compare equal.

**III.** Compare two events with (1, "a", "x") for equality. Check that changing only the source to "b" makes them unequal.

## 03 · Immutability

[exercise_03_immutable_coordinates.py](exercise_03_immutable_coordinates.py)

**Study** · [Frozen instances](https://docs.python.org/3.12/library/dataclasses.html#frozen-instances)

**Graded task** · Point(x,y).move(dx,dy) returns new immutable Point with x,y attributes.

Run `python grader.py 03 03`.

**I.** Create Point with read-only numeric attributes x and y. Reject attempts to assign new coordinates after creation.

**II.** Implement move(dx, dy) to return a separate Point displaced by the supplied horizontal and vertical offsets.

**III.** Start at (1, 2) and move by (3, -1). Check the new coordinates (4, 1), the original coordinates (1, 2) and an AttributeError when assigning x.

## 04 · Validation

[exercise_04_retry_policy.py](exercise_04_retry_policy.py)

**Study** · [Custom exceptions](https://docs.python.org/3.12/tutorial/errors.html#user-defined-exceptions)

**Graded task** · RetryPolicy(limit) exposes limit. Define InvalidLimit(ValueError).

Run `python grader.py 03 04`.

**I.** Define InvalidLimit as a subclass of ValueError. Create RetryPolicy with an integer limit.

**II.** Store a positive limit on the instance. Raise InvalidLimit during construction for zero or negative limits.

**III.** Assert that a policy created with 1 exposes limit 1. Check that 0 and -1 each raise InvalidLimit.

## 05 · Enums

[exercise_05_alert_levels.py](exercise_05_alert_levels.py)

**Study** · [Enumeration members](https://docs.python.org/3.12/library/enum.html#enum.Enum)

**Graded task** · Level enum with LOW, MEDIUM, HIGH and title-case string values.

Run `python grader.py 03 05`.

**I.** Define Level as an Enum with exactly three members named LOW, MEDIUM and HIGH.

**II.** Give the members the string values "Low", "Medium" and "High" respectively. Support lookup by those values.

**III.** Verify that looking up "Medium" gives Level.MEDIUM. Check all three values and verify that "Other" raises ValueError.

## 06 · Instance state

[exercise_06_shopping_baskets.py](exercise_06_shopping_baskets.py)

**Study** · [Shared and instance state](https://docs.python.org/3.12/tutorial/classes.html#class-and-instance-variables)

**Graded task** · Basket() exposes items list and add(item).

Run `python grader.py 03 06`.

**I.** Implement Basket with an empty items list for each new instance.

**II.** Implement add(item) to append one item to the receiving basket. Keep existing items in order.

**III.** Create two baskets and add "x" to only the first. Assert that the first contains ["x"] and the second still contains [].

## 07 · Composition

[exercise_07_order_totals.py](exercise_07_order_totals.py)

**Study** · [Calling methods on objects](https://docs.python.org/3.12/tutorial/classes.html#method-objects)

**Graded task** · Item(price, quantity).subtotal() and Order(items).total() return numbers.

Run `python grader.py 03 07`.

**I.** Implement Item with a numeric price and integer quantity. Make subtotal() return the cost for that quantity.

**II.** Implement Order for a list of Item objects. Make total() combine their subtotals and return zero for an empty order.

**III.** Check that two units at 4 have subtotal 8. Add one unit at 3 to the order and verify total 11. Check an empty order.

## 08 · Polymorphism

[exercise_08_event_formatters.py](exercise_08_event_formatters.py)

**Study** · [Objects with compatible methods](https://docs.python.org/3.12/tutorial/classes.html#random-remarks)

**Graded task** · Plain() and Json() expose format(event) for dict with source and message. Plain returns "source: message".

Run `python grader.py 03 08`.

**I.** Implement Plain.format for a dictionary with source and message strings. Return the source, a colon, one space and the message.

**II.** Implement Json.format with the same input. Return a JSON string containing both original fields and their values.

**III.** For source "A" and message "hi", assert the plain result is "A: hi". Decode the JSON result and compare it with the input dictionary.

## 09 · Service boundaries

[exercise_09_login_counting_service.py](exercise_09_login_counting_service.py)

**Study** · [Methods as callable values](https://docs.python.org/3.12/tutorial/classes.html#method-objects)

**Graded task** · Service(reader).count() calls zero-argument reader for messages. Propagate file errors.

Run `python grader.py 03 09`.

**I.** Implement Service with a reader callable that takes no arguments and supplies a collection of message strings.

**II.** Make count() obtain the messages and return how many contain "failed password" anywhere, ignoring case. Let file errors propagate.

**III.** Supply a reader returning ["FAILED PASSWORD", "Accepted password"] and assert a count of 1. Verify that a reader raising FileNotFoundError passes that error to the caller.

## 10 · Alert rule

[exercise_10_alert_threshold.py](exercise_10_alert_threshold.py)

**Study** · [Instance attributes](https://docs.python.org/3.12/tutorial/classes.html#instance-objects)

**Graded task** · Rule(limit).flags(count) returns bool at or above limit.

Run `python grader.py 03 10`.

**I.** Create Rule with an integer limit stored separately for each instance.

**II.** Implement flags(count) to return True when the count reaches or exceeds that instance's limit and False below it.

**III.** Check counts 2, 3 and 4 against limit 3 for False, True and True. Verify that count 4 stays below limit 5.

## 11 · Project – login monitor

[exercise_11_login_monitor.py](exercise_11_login_monitor.py)

**Study** · [Project – login monitor](https://docs.python.org/3.12/tutorial/classes.html#instance-objects)

Create Monitor(limit) with independent failure counts for each source.

Run `python grader.py 03 11`.

**I.** Implement add(source, message) to count messages containing "failed password" anywhere, ignoring case.

**II.** Implement flagged(source) to return a Boolean for whether that source has reached the positive limit.

**III.** With limit 2, send one failure to A and one to B. Neither is flagged. Send another failure to A and check only A is flagged.

