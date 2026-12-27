# F04 · Strings and text

[Phase 1](../README.md) · [Previous](../F03_operators_and_expressions/README.md) · [Next](../F05_conditions_and_logic/README.md)

## Clean, inspect and format text

A string is an ordered sequence of characters. Index zero is the first character. A slice includes its start and excludes its stop. String methods produce new values. Keep the result when you need the change.

```python
sample = "cloud".upper()
```

Preserve spaces unless asked to trim them. input() removes the line ending. An empty line is a valid input. Do not type the quotes shown around example text.

Read one input line per field, in the listed order. Use input() without a prompt. Convert numeric fields as indicated. Store the answer in a top-level variable named result. Print it to inspect it. The grader checks result directly with several inputs.

[Study the concept](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · Run `python grader.py F04` from the repository root.

### Trace a string

In `"cloud"`, positions 0, 1 and 2 hold c, l and o. The position -1 holds d. A slice such as `"cloud"[1:3]` gives lo. The item at position 3 is excluded. A single index outside the string raises an error, whereas a slice can safely run past the end.

A method belongs to a value. The dot selects the operation and the parentheses call it. For example, `"tea".startswith("t")` gives True. This is a Boolean, so do not put quotes around it. For formatting, `f"Lap {4:02d}"` produces Lap 04. The characters after the colon specify how the inserted number should appear.

## 01 · Character count

[exercise_01_character_count.py](exercise_01_character_count.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 01`

len counts characters, including spaces.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Count all characters in the line. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a b". Check for 3.

```text
lines ["hi!"] -> 3
lines [""] -> 0
```

## 02 · First character

[exercise_02_first_character.py](exercise_02_first_character.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 02`

The first position in a string is numbered zero.

Create result at the top level. Match the expected value and type.

1. Read a nonempty string. Use input() once per line without a prompt.
2. Extract the first character. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "007". Check for "0".

```text
lines ["April"] -> "A"
lines ["x"] -> "x"
```

## 03 · Last character

[exercise_03_last_character.py](exercise_03_last_character.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 03`

Negative indices count backward from the right, starting at -1.

Create result at the top level. Match the expected value and type.

1. Read a nonempty string. Use input() once per line without a prompt.
2. Extract the final character. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "road!". Check for "!".

```text
lines ["door"] -> "r"
lines ["2"] -> "2"
```

## 04 · Short code

[exercise_04_short_code.py](exercise_04_short_code.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 04`

A slice can end beyond the length of a string without raising an error.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Keep at most the first three characters. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "". Check for "".

```text
lines ["Boston"] -> "Bos"
lines ["Hi"] -> "Hi"
```

## 05 · Drop prefix

[exercise_05_drop_prefix.py](exercise_05_drop_prefix.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 05`

Leaving the end of a slice open keeps the rest of the text.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Remove the first two characters, even when the string is short. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "0123". Check for "23".

```text
lines ["ID491"] -> "491"
lines ["x"] -> ""
```

## 06 · Middle text

[exercise_06_middle_text.py](exercise_06_middle_text.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 06`

A negative stop position allows a slice to end before the last character.

Create result at the top level. Match the expected value and type.

1. Read a string with at least two characters. Use input() once per line without a prompt.
2. Remove exactly the first and last characters. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "  hi  ". Check for " hi ".

```text
lines ["[cat]"] -> "cat"
lines ["()"] -> ""
```

## 07 · Alternate letters

[exercise_07_alternate_letters.py](exercise_07_alternate_letters.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 07`

The third slice field controls the step between positions.

Create result at the top level. Match the expected value and type.

1. Read one string. Use input() once per line without a prompt.
2. Keep positions 0, 2, 4 and so on. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "12345". Check for "135".

```text
lines ["a1b2c3"] -> "abc"
lines ["ab"] -> "a"
```

## 08 · Reverse code

[exercise_08_reverse_code.py](exercise_08_reverse_code.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 08`

A negative slice step visits characters from right to left.

Create result at the top level. Match the expected value and type.

1. Read one string. Use input() once per line without a prompt.
2. Reverse the entire line, preserving spaces. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "A B". Check for "B A".

```text
lines ["cat"] -> "tac"
lines [""] -> ""
```

## 09 · Clean edges

[exercise_09_clean_edges.py](exercise_09_clean_edges.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 09`

strip removes surrounding whitespace while retaining internal spaces.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Trim whitespace at both ends. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input " a  b ". Check for "a  b".

```text
lines ["  Jo  "] -> "Jo"
lines ["   "] -> ""
```

## 10 · Lowercase name

[exercise_10_lowercase_name.py](exercise_10_lowercase_name.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 10`

Case conversion creates a new string. Digits and punctuation stay the same.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Convert all letters to lowercase. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input " X ". Check for " x ".

```text
lines ["ALi"] -> "ali"
lines ["ID_7"] -> "id_7"
```

## 11 · Upper badge

[exercise_11_upper_badge.py](exercise_11_upper_badge.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 11`

upper converts letters without removing whitespace.

Create result at the top level. Match the expected value and type.

1. Read a string. Use input() once per line without a prompt.
2. Trim the outer spaces and convert the remaining letters to uppercase. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a b". Check for "A B".

```text
lines ["  ab-c "] -> "AB-C"
lines ["q"] -> "Q"
```

## 12 · Replace spaces

[exercise_12_replace_spaces.py](exercise_12_replace_spaces.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 12`

replace can substitute every occurrence of the same text.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Replace each ordinary space with one underscore. Preserve repeated spaces as repeated underscores. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a  b". Check for "a__b".

```text
lines ["a b"] -> "a_b"
lines ["OK"] -> "OK"
```

## 13 · Count marks

[exercise_13_count_marks.py](exercise_13_count_marks.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 13`

Counting a character gives zero when it is absent.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Count the number of exclamation marks. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "!a!". Check for 2.

```text
lines ["Hi!!"] -> 2
lines ["none"] -> 0
```

## 14 · Find colon

[exercise_14_find_colon.py](exercise_14_find_colon.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 14`

find gives the first position of a match and -1 for an absent match.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Locate the first colon as an integer index. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "none". Check for -1.

```text
lines ["time:12"] -> 4
lines [":here"] -> 0
```

## 15 · Starts with error

[exercise_15_starts_with_error.py](exercise_15_starts_with_error.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 15`

A prefix check returns a Boolean and does not match inside a line.

Create result at the top level. Match the expected value and type.

1. Read one line of text. Use input() once per line without a prompt.
2. Return a Boolean indicating whether the line starts with ERROR exactly, including case. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "error". Check for False.

```text
lines ["ERROR 5"] -> True
lines ["no ERROR"] -> False
```

## 16 · Text extension

[exercise_16_text_extension.py](exercise_16_text_extension.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 16`

A suffix check looks at the end of a string. Normalize case before comparing.

Create result at the top level. Match the expected value and type.

1. Read a filename. Use input() once per line without a prompt.
2. Check whether the filename ends with .txt, ignoring case. Produce a Boolean. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a.txt". Check for True.

```text
lines ["a.TXT"] -> True
lines ["b.txt.bak"] -> False
```

## 17 · Join names

[exercise_17_join_names.py](exercise_17_join_names.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 17`

The plus operator joins strings but adds no separator automatically.

Create result at the top level. Match the expected value and type.

1. Read two text lines for given name and family name. Use input() once per line without a prompt.
2. Trim each input and join the names with exactly one space. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["Jo Ann","Lee"]. Check for "Jo Ann Lee".

```text
lines [" Ada","Lovelace "] -> "Ada Lovelace"
lines ["M","N"] -> "M N"
```

## 18 · Format badge

[exercise_18_format_badge.py](exercise_18_format_badge.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 18`

An f-string inserts a value inside text. A numeric format such as 04d uses at least four digits.

Create result at the top level. Match the expected value and type.

1. Read a text name and an integer ID. Use input() once per line without a prompt.
2. Build a badge with the name, a hyphen and the nonnegative ID padded to at least three digits. Use an f-string. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["Sam","0"]. Check for "Sam-000".

```text
lines ["Bo","7"] -> "Bo-007"
lines ["A","1234"] -> "A-1234"
```

## 19 · Format money

[exercise_19_format_money.py](exercise_19_format_money.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 19`

A fixed-point format such as .1f produces text with one digit after the decimal point.

Create result at the top level. Match the expected value and type.

1. Read a decimal amount. Use input() once per line without a prompt.
2. Use an f-string to display the amount with a dollar sign and exactly two decimal places. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "1.236". Check for "$1.24".

```text
lines ["4"] -> "$4.00"
lines ["2.5"] -> "$2.50"
```

## 20 · Project log label

[exercise_20_project_log_label.py](exercise_20_project_log_label.py) · [Study](https://docs.python.org/3.12/library/stdtypes.html#string-methods) · `python grader.py F04 20`

Project. Preserve the message content while standardizing the source.

Create result at the top level. Match the expected value and type.

1. Read two strings for source and message. Use input() once per line without a prompt.
2. Trim both fields. Use the uppercase source in square brackets, a single space, then the trimmed message. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines [" A ","B!"]. Check for "[A] B!".

```text
lines [" web "," Hi  Jo "] -> "[WEB] Hi  Jo"
lines ["Db","ok"] -> "[DB] ok"
```
