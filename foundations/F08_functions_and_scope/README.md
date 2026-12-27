# F08 · Functions and scope

[Phase 1](../README.md) · [Previous](../F07_collections/README.md) · [Next](../F09_debugging_and_exceptions/README.md)

## Build reusable operations

A function definition names a block of work. A call runs it with arguments, which become local parameter values. return hands a result back to the caller. From now on the grader supplies arguments directly.

```python
answer = len("cloud")
```

A function body is indented. A return ends the call immediately. Printing alone leaves the caller with None. Keep test calls outside the function.

Define the named function in the starter. The grader calls it with arguments directly. Return the result and keep your personal checks under a main guard.

[Study the concept](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · Run `python grader.py F08` from the repository root.

### From a script to a function

The previous modules ran instructions immediately. Here the caller controls when your work runs. Begin a definition with def, the required name, parentheses for parameters and a colon. Indent the body. A local name created inside the body belongs to that call. Repeated calls should not depend on left-over state.

For example, if `length` holds 3, the check `assert length == 3` succeeds silently. A false comparison raises AssertionError. You can use a main guard to run checks when opening the file directly and skip them when the grader imports your function.

```python
if __name__ == "__main__":
    assert len("rain") == 4
```

Replace the check with one using your own function. Pass arguments without input prompts. A default parameter is used only when the caller leaves it out. A keyword argument names the parameter it supplies.

## 01 · Welcome

[exercise_01_welcome.py](exercise_01_welcome.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 01`

A function definition names a reusable operation. Calling it runs the indented body.

Implement welcome(). Use the supplied arguments directly. Return values instead of printing answers.

1. Define welcome(). It takes no arguments.
2. Return the text Welcome aboard every time it is called.
3. Under a main guard, call welcome twice and assert that both calls return the same text.

```text
welcome() -> "Welcome aboard"
```

## 02 · Echo

[exercise_02_echo.py](exercise_02_echo.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 02`

A parameter receives the argument supplied by the caller.

Implement echo(value). Use the supplied arguments directly. Return values instead of printing answers.

1. Define echo(value). Accept a single string or integer.
2. Return that input unchanged, keeping its type.
3. Write an assertion under a main guard for this case. echo("07") -> "07"

```text
echo("hi") -> "hi"
echo(0) -> 0
```

## 03 · Double amount

[exercise_03_double_amount.py](exercise_03_double_amount.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 03`

A return value lets another piece of code use the result later.

Implement double_amount(amount). Use the supplied arguments directly. Return values instead of printing answers.

1. Define double_amount(amount). Accept an integer.
2. Return twice the input. Handle negatives and zero.
3. Write an assertion under a main guard for this case. double_amount(0) -> 0

```text
double_amount(5) -> 10
double_amount(-2) -> -4
```

## 04 · Difference

[exercise_04_difference.py](exercise_04_difference.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 04`

Positional arguments are bound from left to right.

Implement difference(start, end). Use the supplied arguments directly. Return values instead of printing answers.

1. Define difference(start, end). Accept two integer readings.
2. Return the signed change from start to end.
3. Write an assertion under a main guard for this case. difference(4, 4) -> 0

```text
difference(3, 8) -> 5
difference(9, 2) -> -7
```

## 05 · Price total

[exercise_05_price_total.py](exercise_05_price_total.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 05`

Keyword arguments bind by name. Their order at the call site can vary.

Implement price_total(price, count). Use the supplied arguments directly. Return values instead of printing answers.

1. Define price_total(price, count). Accept a decimal price and an integer count.
2. Return the total cost. Permit positional and named arguments.
3. Write an assertion under a main guard for this case. price_total(3, 0) -> 0

```text
price_total(2.5, 2) -> 5
price_total(count=3, price=2) -> 6
```

## 06 · Greeting

[exercise_06_greeting.py](exercise_06_greeting.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 06`

A default is used when the caller omits an argument.

Implement greeting(name, title=""). Use the supplied arguments directly. Return values instead of printing answers.

1. Define greeting(name, title=""). Accept a required name and an optional title.
2. Return a greeting beginning with Hello and one space. Insert the title and another space before the name only if the title is nonempty.
3. Write an assertion under a main guard for this case. greeting("Bo", title="") -> "Hello Bo"

```text
greeting("Ada") -> "Hello Ada"
greeting("Ada", "Dr") -> "Hello Dr Ada"
```

## 07 · Repeat label

[exercise_07_repeat_label.py](exercise_07_repeat_label.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 07`

A caller can override a default count, including with zero.

Implement repeat_label(label, times=2). Use the supplied arguments directly. Return values instead of printing answers.

1. Define repeat_label(label, times=2). Accept text and a nonnegative integer.
2. Return the label repeated the requested number of times without a separator.
3. Write an assertion under a main guard for this case. repeat_label("x", 0) -> ""

```text
repeat_label("ha") -> "haha"
repeat_label("go", 3) -> "gogogo"
```

## 08 · Is positive

[exercise_08_is_positive.py](exercise_08_is_positive.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 08`

A predicate answers a yes or no question with a Boolean.

Implement is_positive(number). Use the supplied arguments directly. Return values instead of printing answers.

1. Define is_positive(number). Accept an integer.
2. Return True only for values strictly greater than zero.
3. Write an assertion under a main guard for this case. is_positive(-1) -> False

```text
is_positive(5) -> True
is_positive(0) -> False
```

## 09 · First word

[exercise_09_first_word.py](exercise_09_first_word.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 09`

An early return lets a function finish before reaching the normal case.

Implement first_word(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define first_word(text). Accept a single string.
2. Return the first whitespace-separated word or None when the text contains no words.
3. Write an assertion under a main guard for this case. first_word("   ") -> None

```text
first_word("  hi Jo") -> "hi"
first_word("") -> None
```

## 10 · Adjust

[exercise_10_adjust.py](exercise_10_adjust.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 10`

A function call has its own local variables. Do not depend on earlier calls.

Implement adjust(value, delta). Use the supplied arguments directly. Return values instead of printing answers.

1. Define adjust(value, delta). Accept two integers. Use a local value to hold the adjusted amount.
2. Return the starting amount plus the signed change. Test with different starting amounts.
3. Write an assertion under a main guard for this case. adjust(2, 0) -> 2

```text
adjust(2, 3) -> 5
adjust(9, -2) -> 7
```

## 11 · Normalize

[exercise_11_normalize.py](exercise_11_normalize.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 11`

One small function can serve as a building block for other operations.

Implement normalize(text). Use the supplied arguments directly. Return values instead of printing answers.

1. Define normalize(text). Accept a single name string.
2. Return the trimmed lowercase name while preserving internal spacing.
3. Write an assertion under a main guard for this case. normalize("  ") -> ""

```text
normalize(" A Li ") -> "a li"
normalize("Bo") -> "bo"
```

## 12 · Same name

[exercise_12_same_name.py](exercise_12_same_name.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 12`

A helper can apply one consistent rule to several values.

Implement same_name(left, right). Use the supplied arguments directly. Return values instead of printing answers.

1. Define same_name(left, right). Also define a helper called normalize in this file to trim and lowercase text.
2. Use the helper on both names and return a Boolean indicating whether the cleaned values match.
3. Write an assertion under a main guard for this case. same_name("A B", "A  B") -> False

```text
same_name(" A ", "a") -> True
same_name("Jo", "Bo") -> False
```

## 13 · Total cost

[exercise_13_total_cost.py](exercise_13_total_cost.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 13`

A function can receive a whole collection in one argument.

Implement total_cost(prices). Use the supplied arguments directly. Return values instead of printing answers.

1. Define total_cost(prices). Accept a list of integer prices.
2. Return their total without removing any entries. An empty list costs zero.
3. Write an assertion under a main guard for this case. total_cost([3, 3, 1]) -> 7

```text
total_cost([2, 4]) -> 6
total_cost([]) -> 0
```

## 14 · Add copy

[exercise_14_add_copy.py](exercise_14_add_copy.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 14`

Lists can be shared between caller and function. A new list keeps the original unchanged.

Implement add_copy(items, item). Use the supplied arguments directly. Return values instead of printing answers.

1. Define add_copy(items, item). Accept a list of strings and a new string.
2. Return a new list ending with item. Leave the supplied list unchanged.
3. Write an assertion under a main guard for this case. add_copy(["a"], "a") -> ["a", "a"]

```text
add_copy(["a"], "b") -> ["a", "b"]
add_copy([], "x") -> ["x"]
```

## 15 · Collect

[exercise_15_collect.py](exercise_15_collect.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 15`

A mutable default can accidentally retain earlier changes. None can represent an omitted list.

Implement collect(item, existing=None). Use the supplied arguments directly. Return values instead of printing answers.

1. Define collect(item, existing=None). Accept a string and an optional list of strings.
2. Return a new list with the item at the end. Start from an empty list when omitted. Verify two consecutive calls are independent.
3. Write an assertion under a main guard for this case. collect("c") -> ["c"]

```text
collect("a") -> ["a"]
collect("b", ["x"]) -> ["x", "b"]
```

## 16 · Describe

[exercise_16_describe.py](exercise_16_describe.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 16`

A dictionary can carry several named results back to a caller.

Implement describe(numbers). Use the supplied arguments directly. Return values instead of printing answers.

1. Define describe(numbers). Accept a list of integers.
2. Return a dictionary containing count and total for the entries.
3. Write an assertion under a main guard for this case. describe([-1, 0]) -> {"count": 2, "total": -1}

```text
describe([3, 2]) -> {"count": 2, "total": 5}
describe([]) -> {"count": 0, "total": 0}
```

## 17 · Find position

[exercise_17_find_position.py](exercise_17_find_position.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 17`

Position zero is a successful match. None can distinguish a missing item.

Implement find_position(items, target). Use the supplied arguments directly. Return values instead of printing answers.

1. Define find_position(items, target). Accept a list of names and a target name.
2. Return the index of the first exact match or None when absent.
3. Write an assertion under a main guard for this case. find_position(["B", "A"], "A") -> 1

```text
find_position(["A", "A"], "A") -> 0
find_position([], "X") -> None
```

## 18 · Clamp

[exercise_18_clamp.py](exercise_18_clamp.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 18`

Boundary cases reveal off-by-one errors.

Implement clamp(value, low, high). Use the supplied arguments directly. Return values instead of printing answers.

1. Define clamp(value, low, high). Accept three integers. Assume low is at most high.
2. Return the nearest bound for a value outside the interval and the original value otherwise.
3. Write an assertion under a main guard for this case. clamp(5, 0, 5) -> 5

```text
clamp(-2, 0, 5) -> 0
clamp(9, 0, 5) -> 5
```

## 19 · Count open

[exercise_19_count_open.py](exercise_19_count_open.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 19`

A function can hide the details of a record format from its callers.

Implement count_open(records). Use the supplied arguments directly. Return values instead of printing answers.

1. Define count_open(records). Accept a list of dictionaries. Each contains a status string.
2. Return the number whose status is open, ignoring case and surrounding whitespace.
3. Write an assertion under a main guard for this case. count_open([{"status": " OPEN "}, {"status": "open"}]) -> 2

```text
count_open([{"status": "Open"}, {"status": "done"}]) -> 1
count_open([]) -> 0
```

## 20 · Project checkout

[exercise_20_project_checkout.py](exercise_20_project_checkout.py) · [Study](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) · `python grader.py F08 20`

Project. Combine smaller operations behind one public function.

Implement receipt(prices, discount=0). Use the supplied arguments directly. Return values instead of printing answers.

1. Define receipt(prices, discount=0). Accept a list of nonnegative integer prices and an optional flat integer discount. Define a subtotal helper in the same file.
2. Return a dictionary with subtotal and due. Apply the discount once and never allow due below zero.
3. Write an assertion under a main guard for this case. receipt([2], discount=5) -> {"subtotal": 2, "due": 0}

```text
receipt([4, 6], 3) -> {"subtotal": 10, "due": 7}
receipt([]) -> {"subtotal": 0, "due": 0}
```
