# I02 · Object-oriented programming

[Intermediate](../README.md) · [Previous](../I01_modules_and_packages/README.md) · [Next](../I03_type_hints_and_generics/README.md)

## Build a ticket queue with independent state, validation and a report

A class describes how to construct and use an object. Each instance can carry its own data. A constructor receives the new instance as self. An instance method uses that same reference to read or update it.

Start with two instances, change one and check the other. Use a class attribute only when all instances should see the same value. When composing objects, test the smaller object first. Most examples use positional constructor arguments in the exact order shown.

Run `python grader.py I02` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Create a class

[exercise_01_create_a_class.py](exercise_01_create_a_class.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#class-objects) · `python grader.py I02 01`

Each call to a class creates an instance with its own identity.

Use the exact names below. Keep interactive calls under a main guard.

1. Define a class named Device that can be created with no arguments.
2. Create two Device instances named desk and lab at module scope.

**Self-check** · Both should belong to Device but changing one must not change the other.

## 02 · Constructor arguments

[exercise_02_constructor_arguments.py](exercise_02_constructor_arguments.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 02`

A constructor initializes the attributes callers expect to find.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Device(name, room) for two strings.
2. Store the values as name and room on each new instance.

**Self-check** · Create two devices in different rooms and inspect both.

## 03 · Instance methods

[exercise_03_instance_methods.py](exercise_03_instance_methods.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#method-objects) · `python grader.py I02 03`

A bound method receives its instance automatically.

Use the exact names below. Keep interactive calls under a main guard.

1. Create Device(name, room) with name and room attributes.
2. Implement label() returning the name, one space and the room in parentheses.

**Self-check** · Device A in East displays A (East). Return the text without printing.

## 04 · Changing state

[exercise_04_changing_state.py](exercise_04_changing_state.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 04`

A method can update the object on which it was called.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Device(name, room) with the two attributes.
2. Implement move(room) to store the new room and return the previous room.

**Self-check** · Moving from A to B returns A. Moving again to C returns B.

## 05 · Defaults

[exercise_05_defaults.py](exercise_05_defaults.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 05`

Constructor defaults allow a caller to omit an ordinary starting value.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Counter(start=0) with a numeric value attribute.
2. Implement increment(step=1) to change value and return the updated value.

**Self-check** · Starting at 5 and adding 2 gives 7. Another default step gives 8.

## 06 · Independent lists

[exercise_06_independent_lists.py](exercise_06_independent_lists.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#class-and-instance-variables) · `python grader.py I02 06`

Mutable instance state belongs to the object that owns it.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement Playlist() with an empty tracks list.
2. Implement add(title) to append a string. Retain duplicates in order.

**Self-check** · Two playlists must start independently. Add the same title twice to just one.

## 07 · Protect a collection

[exercise_07_protect_a_collection.py](exercise_07_protect_a_collection.py) · [Study](https://docs.python.org/3.12/library/functions.html#property) · `python grader.py I02 07`

A property can expose an immutable view while the object keeps mutable storage.

Use the exact names below. Keep interactive calls under a main guard.

1. Implement Roster() and add(name) for names in arrival order.
2. Expose members as a read-only property returning a tuple. Earlier snapshots must not change.

**Self-check** · Save a snapshot, add another member and verify that the earlier tuple stays unchanged.

## 08 · Class attributes

[exercise_08_class_attributes.py](exercise_08_class_attributes.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#class-and-instance-variables) · `python grader.py I02 08`

Shared configuration can live on the class while individual readings stay on instances.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Reading(value) with a class attribute unit set to "ms".
2. Implement display() returning the number, a space and the current unit. Respect a changed class unit.

**Self-check** · A reading of 8 starts as 8 ms. A change to unit on the class affects existing readings.

## 09 · Validate construction

[exercise_09_validate_construction.py](exercise_09_validate_construction.py) · [Study](https://docs.python.org/3.12/library/enum.html) · `python grader.py I02 09`

Invalid arguments should fail before an object becomes usable.

Use the exact names below. Keep interactive calls under a main guard.

1. Create Limit(value) for an integer from 1 through 10 inclusive.
2. Store valid input as value. Raise ValueError outside the range.

**Self-check** · Try both endpoints, then 0 and 11.

## 10 · Computed properties

[exercise_10_computed_properties.py](exercise_10_computed_properties.py) · [Study](https://docs.python.org/3.12/library/functions.html#property) · `python grader.py I02 10`

A computed attribute reflects the current inputs without storing a duplicate total.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Line(price, quantity) with editable numeric fields.
2. Implement total as a read-only property giving the cost of all units.

**Self-check** · Three items at 4 cost 12. Changing quantity to 2 makes total 8.

## 11 · Property setters

[exercise_11_property_setters.py](exercise_11_property_setters.py) · [Study](https://docs.python.org/3.12/library/functions.html#property) · `python grader.py I02 11`

A setter can reject an update before changing existing state.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Gauge(value) with a writable value property for percentages.
2. Reject assignments below 0 or above 100 with ValueError during construction and later updates. Keep the last valid value.

**Self-check** · Start at 20, change to 100 and try 101. The last value must remain 100.

## 12 · Alternate constructors

[exercise_12_alternate_constructors.py](exercise_12_alternate_constructors.py) · [Study](https://docs.python.org/3.12/library/functions.html#classmethod) · `python grader.py I02 12`

A class method receives the class that was called and can create an instance of it.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Label(name, number) with those attributes.
2. Add a class method from_text(text) accepting a string such as East:7. Store name as text and number as int. Raise ValueError for missing separator or invalid number.

**Self-check** · South:12 should create a Label with number 12.

## 13 · Static methods

[exercise_13_static_methods.py](exercise_13_static_methods.py) · [Study](https://docs.python.org/3.12/library/functions.html#staticmethod) · `python grader.py I02 13`

An operation that uses no instance data can live on a class as a static method.

Use the exact names below. Keep interactive calls under a main guard.

1. Create Ticket with a static method valid(code) accepting a string.
2. Return True only for an uppercase T followed by exactly three ASCII digits.

**Self-check** · T042 is valid. T42, t042 and TABC are invalid.

## 14 · String representation

[exercise_14_string_representation.py](exercise_14_string_representation.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 14`

The str operation can provide a short human-readable description of an instance.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Ticket(number, title) with an integer and a string.
2. Implement __str__ to return a hash sign, number, one space and title.

**Self-check** · Number 7 with title Review appears as #7 Review.

## 15 · Value equality

[exercise_15_value_equality.py](exercise_15_value_equality.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 15`

Different instances can represent the same value.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Point(x, y) exposing integer coordinates.
2. Make two points compare equal only when both coordinates match. A plain tuple must not equal a Point.

**Self-check** · Compare two separate points at (2,3), then swap coordinates on one.

## 16 · Dataclass fields

[exercise_16_dataclass_fields.py](exercise_16_dataclass_fields.py) · [Study](https://docs.python.org/3.12/library/dataclasses.html) · `python grader.py I02 16`

A dataclass derives initialization and comparison from annotated fields.

Use the exact names below. Keep interactive calls under a main guard.

1. Create a dataclass named Event with source and message strings in that order.
2. Give it a third integer field priority defaulting to 1. Include all fields in equality.

**Self-check** · Changing priority alone must affect equality.

## 17 · Default factories

[exercise_17_default_factories.py](exercise_17_default_factories.py) · [Study](https://docs.python.org/3.12/library/dataclasses.html#default-factory-functions) · `python grader.py I02 17`

A field factory creates a fresh mutable default for each instance.

Use the exact names below. Keep interactive calls under a main guard.

1. Define a dataclass Team(name, members) with a string and a list of names.
2. Allow members to be omitted. Create a fresh empty list for each omitted value and accept an explicit list.

**Self-check** · Adding Jo to the first team must leave another empty.

## 18 · Immutable updates

[exercise_18_immutable_updates.py](exercise_18_immutable_updates.py) · [Study](https://docs.python.org/3.12/library/dataclasses.html#frozen-instances) · `python grader.py I02 18`

A frozen dataclass rejects assignments after construction.

Use the exact names below. Keep interactive calls under a main guard.

1. Create a frozen Position(x, y) dataclass with integer fields.
2. Implement shifted(dx, dy) to return a new position without changing the original.

**Self-check** · Moving (1,2) by (3,-1) produces (4,1). Direct assignment must fail.

## 19 · Enumerated states

[exercise_19_enumerated_states.py](exercise_19_enumerated_states.py) · [Study](https://docs.python.org/3.12/library/enum.html) · `python grader.py I02 19`

An enum gives a fixed set of choices distinct names and stored values.

Use the exact names below. Keep interactive calls under a main guard.

1. Define State as an enum with OPEN, ACTIVE and CLOSED whose values are lowercase versions of those names.
2. Implement parse_state(text) to trim whitespace, ignore case and return a State. Reject unknown values with ValueError.

**Self-check** · A padded Active becomes State.ACTIVE.

## 20 · Composition

[exercise_20_composition.py](exercise_20_composition.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 20`

An object can use other objects through their public methods.

Use the exact names below. Keep interactive calls under a main guard.

1. Create Item(price, count) with cost() returning the line cost.
2. Create Cart(items) with total() summing the cost of each supplied object. Support an empty cart.

**Self-check** · Two units at 4 and one at 3 total 11. An empty cart totals 0.

## 21 · Inheritance

[exercise_21_inheritance.py](exercise_21_inheritance.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#inheritance) · `python grader.py I02 21`

A subclass can specialize one behavior while sharing initialization.

Use the exact names below. Keep interactive calls under a main guard.

1. Create User(name) exposing name and a role() method returning "member".
2. Create Admin as a User subclass with role() returning "admin".

**Self-check** · An Admin named Jo keeps name Jo. A User still has the member role.

## 22 · Abstract interfaces

[exercise_22_abstract_interfaces.py](exercise_22_abstract_interfaces.py) · [Study](https://docs.python.org/3.12/library/abc.html) · `python grader.py I02 22`

An abstract class can require subclasses to supply an operation.

Use the exact names below. Keep interactive calls under a main guard.

1. Create an abstract Formatter with an abstract format(text) method.
2. Provide a concrete Upper subclass returning uppercase text through format.

**Self-check** · Constructing Formatter must raise TypeError. Upper formats Hi as HI.

## 23 · Polymorphism

[exercise_23_polymorphism.py](exercise_23_polymorphism.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html) · `python grader.py I02 23`

An operation can depend on an object's method without knowing its class.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Prefix(text) with format(message) returning the prefix immediately followed by the message.
2. Implement render(formatters, message) to return one formatted string per supplied formatter in input order.

**Self-check** · Try two different prefixes, a separate object with a format method and an empty list.

## 24 · Inject a reader

[exercise_24_inject_a_reader.py](exercise_24_inject_a_reader.py) · [Study](https://docs.python.org/3.12/tutorial/classes.html#method-objects) · `python grader.py I02 24`

Passing a reader into a constructor lets the same logic work with different data sources.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Summary(reader) for a callable returning a list of strings. Save it without reading yet.
2. Implement count() to get fresh data on every call and count nonblank lines. Allow file errors to propagate.

**Self-check** · A reader returning two lines then an empty list should give two different counts.

## 25 · Project ticket queue

[exercise_25_project_ticket_queue.py](exercise_25_project_ticket_queue.py) · [Study](https://docs.python.org/3.12/library/collections.html) · `python grader.py I02 25`

Project. Combine instance state, validation and a report callers can inspect.

Use the exact names below. Keep interactive calls under a main guard.

1. Define Queue() with add(code) accepting a unique nonblank string. Reject blank or duplicate active codes with ValueError. take() removes and returns the oldest code or None if empty.
2. Implement report() returning a dictionary with waiting for the number still queued and served for the total removed. Each queue has independent counts.

**Self-check** · Add A and B, then serve one. Expect A and a report with waiting 1 and served 1.
