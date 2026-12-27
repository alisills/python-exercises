# I07 · Regular expressions

[Intermediate](../README.md) · [Previous](../I06_automated_testing/README.md) · [Next · Interview practice](../../interview_prep/README.md)

## Parse synthetic application records and summarize the events that match the specified format

The re module describes text patterns. Search looks for a match anywhere. Full matching requires the whole string to fit. A raw string keeps backslashes available for the pattern. Capturing groups let you return only the relevant fields.

Import re and use it in every exercise. Try a normal match, a near miss and an empty string. All digit and letter requirements mean ASCII unless the task says otherwise. For log examples, use fictional data only.

Run `python grader.py I07` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Find a label

[exercise_01_find_a_label.py](exercise_01_find_a_label.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 01`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define has_cat(text). Search for lowercase cat anywhere.
2. Return a boolean even for a partial word.

**Self-check** · has_cat("scatter") should return True.

## 02 · Exact code

[exercise_02_exact_code.py](exercise_02_exact_code.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 02`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define valid(text). Match exactly two uppercase letters and three digits.
2. Return a boolean. Reject extra text.

**Self-check** · valid("AB012") should return True.

## 03 · First number

[exercise_03_first_number.py](exercise_03_first_number.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 03`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define number(text). Search for the first uninterrupted run of digits.
2. Return its text or None when absent.

**Self-check** · number("a02b3") should return "02".

## 04 · Collect numbers

[exercise_04_collect_numbers.py](exercise_04_collect_numbers.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 04`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define numbers(text). Find all runs of digits.
2. Return a list of strings in order.

**Self-check** · numbers("01 3.4") should return ["01","3","4"].

## 05 · Whole words

[exercise_05_whole_words.py](exercise_05_whole_words.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 05`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define alerts(text). Count whole occurrences of alert ignoring case.
2. Return an integer. Letters, digits and underscores belong to words.

**Self-check** · alerts("Alert! alert") should return 2.

## 06 · Split fields

[exercise_06_split_fields.py](exercise_06_split_fields.py) · [Study](https://docs.python.org/3.12/howto/regex.html) · `python grader.py I07 06`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define fields(text). Split on runs of commas or whitespace.
2. Return nonempty fields in order as a list.

**Self-check** · fields("a, b,,c ") should return ["a","b","c"].

## 07 · Normalize spaces

[exercise_07_normalize_spaces.py](exercise_07_normalize_spaces.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 07`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define normalize(text). Replace each run of whitespace with one space.
2. Strip both ends and return the text.

**Self-check** · normalize(" a   b ") should return "a b".

## 08 · Literal dots

[exercise_08_literal_dots.py](exercise_08_literal_dots.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 08`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define version(text). Match the entire string as digits, a literal dot, then digits.
2. Return a boolean. Both digit groups must be nonempty.

**Self-check** · version("10.03") should return True.

## 09 · Optional prefix

[exercise_09_optional_prefix.py](exercise_09_optional_prefix.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 09`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define ticket(text). Accept digits optionally preceded by uppercase ID- only.
2. Return just the digits as text or None for an invalid whole string.

**Self-check** · ticket("ID-04") should return "04".

## 10 · Capture names

[exercise_10_capture_names.py](exercise_10_capture_names.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 10`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define person(text). Match two runs of letters separated by a single comma.
2. Reverse them into a space-separated string or return None for an invalid whole string.

**Self-check** · person("Lee,Jo") should return "Jo Lee".

## 11 · Extract brackets

[exercise_11_extract_brackets.py](exercise_11_extract_brackets.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 11`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define tags(text). Find nonempty spans enclosed in square brackets.
2. Return inner strings in order. A span cannot contain brackets.

**Self-check** · tags("[a][b c]") should return ["a","b c"].

## 12 · Redact numbers

[exercise_12_redact_numbers.py](exercise_12_redact_numbers.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 12`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define mask(text). Replace each run of four or more digits with a single star.
2. Return all other characters unchanged.

**Self-check** · mask("x12345 123") should return "x* 123".

## 13 · Repeated words

[exercise_13_repeated_words.py](exercise_13_repeated_words.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 13`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define repeated(text). Find two identical whole words separated by whitespace using a backreference.
2. Return the first repeated word or None. Words contain only letters. Compare case sensitively.

**Self-check** · repeated("go go now") should return "go".

## 14 · Parse a record

[exercise_14_parse_a_record.py](exercise_14_parse_a_record.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 14`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define parse(text). Match a whole line of INFO or WARN, one space, then a nonempty lowercase name.
2. Return a tuple of level and name or None for invalid input.

**Self-check** · parse("WARN alpha") should return ("WARN","alpha").

## 15 · Summarize records

[exercise_15_summarize_records.py](exercise_15_summarize_records.py) · [Study](https://docs.python.org/3.12/library/re.html) · `python grader.py I07 15`

Use the re module. Letters and digits in these patterns are ASCII.

Use the exact names below. Keep interactive calls under a main guard.

1. Import re and define summary(lines). Process a list of lines matching exactly INFO or WARN, one space and a lowercase name of one or more letters.
2. Ignore other lines. Return counts keyed by level, omitting absent levels.

**Self-check** · summary(["INFO a","WARN b","INFO b","WARN  a"]) should return {"INFO":2,"WARN":1}.
