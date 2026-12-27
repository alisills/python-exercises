# Developers

[All courses](../../README.md) · [Previous course](../01_beginners/README.md) · [Next course](../03_object_oriented_programming/README.md)

Turn small calculations into reusable functions, then read a log and save a report. For Modules, create a separate arithmetic module in this directory. In the file exercises the grader supplies `pathlib.Path` objects. Use the supplied paths so the tests can work with temporary files.

Run `python grader.py 02` from the folder containing [grader.py](../../grader.py) to check this course. For individual feedback, use the command beside each file. Print values to inspect them during grading. Keep keyboard input under a main guard.

Write code under each TODO. Put your local checks under a main guard so they run only when you execute the file directly. The grader runs its own checks. [How scoring works](../../README.md#how-scoring-works)

- 01–03 · Match text, build a dictionary and reject invalid scores.
- 04–07 · Reuse your calculator, handle optional arguments and parse messages. A module is a file you can import.
- 08–14 · Work with dates, decimal amounts, exceptions and files. Test the message counter on a list before connecting it to a file.

## 01 · Matching text

[exercise_01_detect_failed_logins.py](exercise_01_detect_failed_logins.py)

**Study** · [Matching text](https://docs.python.org/3.12/library/stdtypes.html#string-methods)

Implement is_failed_login(message) for a single string. Return a Boolean.

Run `python grader.py 02 01`.

**I.** Normalize the message for case-insensitive comparison.

**II.** Return True if "failed password" occurs anywhere in it. Return False for everything else.

**III.** Check "log: Failed Password" for True, then "Accepted password" and "" for False.

## 02 · Dictionaries

[exercise_02_create_log_record.py](exercise_02_create_log_record.py)

**Study** · [Dictionaries](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries)

Implement record(source, message) for two strings. A dictionary stores values under named keys.

Run `python grader.py 02 02`.

**I.** Create a dictionary with the keys "source" and "message".

**II.** Return the dictionary with each supplied value under its matching key.

**III.** Check that inputs "A" and "ok" give {"source": "A", "message": "ok"}. Check an empty message too.

## 03 · Raising an exception

[exercise_03_validate_a_score.py](exercise_03_validate_a_score.py)

**Study** · [Raising an exception](https://docs.python.org/3.12/tutorial/errors.html#raising-exceptions)

Implement validate(score) for an integer percentage. ValueError signals an invalid value.

Run `python grader.py 02 03`.

**I.** Return the supplied number when it is between 0 and 100 inclusive.

**II.** Raise ValueError when the number falls outside that interval.

**III.** Verify that 0 and 100 succeed. Catch ValueError separately for -1 and 101.

## 04 · Nested loops

[exercise_04_draw_star_triangle.py](exercise_04_draw_star_triangle.py)

**Study** · [Looping over sequences](https://docs.python.org/3.12/tutorial/controlflow.html#for-statements)

**Graded task** · triangle(height) returns a list of star strings.

Run `python grader.py 02 04`.

**I.** Implement triangle for a nonnegative height. Build a list of rows, starting with one star and adding one star to each subsequent row.

**II.** Return the rows as strings of \* characters without spaces or line breaks. Height zero produces an empty list.

**III.** Assert that height 3 gives ["\*", "\*\*", "\*\*\*"], height 1 gives ["\*"] and height 0 gives [].

## 05 · Modules

[exercise_05_calculator_modules.py](exercise_05_calculator_modules.py)

**Study** · [Importing versus running a module](https://docs.python.org/3.12/tutorial/modules.html#executing-modules-as-scripts)

**Graded task** · Expose calculate(a, op, b) as in 01/20 from an imported arithmetic module. Keep CLI under main guard.

Run `python grader.py 02 05`.

**I.** Create arithmetic.py beside this starter. In it, implement calculate(a, op, b) for +, -, \* and / with the same behavior as the beginner calculator.

**II.** Import calculate into this starter so callers can access it directly. Put prompts for two numbers and an operator and the result display under a main guard.

**Self-check** · Run the starter with 3 divided by 2 and expect 1.5. The grader should be able to import the starter without requesting input.

## 06 · Arguments

[exercise_06_greet_users.py](exercise_06_greet_users.py)

**Study** · [Keyword arguments](https://docs.python.org/3.12/tutorial/controlflow.html#keyword-arguments)

**Graded task** · greet(name, title="", punctuation="!") returns "Hello, Dr Ada!" for Ada with title Dr.

Run `python grader.py 02 06`.

**I.** Implement greet with a required name, an optional title and optional final punctuation. Use the defaults shown above.

**II.** Begin with "Hello, " and include one space between a supplied title and the name. Attach the punctuation directly to the name.

**III.** Assert that "Ada" alone gives "Hello, Ada!" and that "Bo" with title "Mr" and punctuation "." gives "Hello, Mr Bo."

## 07 · Text processing

[exercise_07_parse_log_lines.py](exercise_07_parse_log_lines.py)

**Study** · [Splitting text](https://docs.python.org/3.12/library/stdtypes.html#str.split)

**Graded task** · parse(line) returns (timestamp, user, message). Raise ValueError for fewer than three fields.

Run `python grader.py 02 07`.

**I.** Implement parse for a log line whose first two whitespace-separated fields are the timestamp and username. Keep both as text.

**II.** Return those fields and the remaining message as a tuple. Preserve spaces inside the message. Raise ValueError if any field is missing.

**III.** Check that "12:00 Jo hi  there" gives ("12:00", "Jo", "hi  there"). Verify that "12:00 Jo" raises ValueError.

## 08 · Dates

[exercise_08_elapsed_seconds.py](exercise_08_elapsed_seconds.py)

**Study** · [Date and time objects](https://docs.python.org/3.12/library/datetime.html#datetime-objects)

**Graded task** · elapsed(start, end) takes ISO datetime strings and returns seconds.

Run `python grader.py 02 08`.

**I.** Implement elapsed for two ISO date or date-time strings. Treat a date without a time as midnight.

**II.** Return the elapsed seconds from start to end, including any whole days crossed.

**III.** Check 2025-01-01T23:59:58 to 2025-01-02T00:00:02 for 4 seconds. Check 2025-01-01 to 2025-01-02 for 86400 seconds.

## 09 · Decimal arithmetic

[exercise_09_decimal_prices.py](exercise_09_decimal_prices.py)

**Study** · [Decimal arithmetic](https://docs.python.org/3.12/library/decimal.html)

**Graded task** · cost(price_text, quantity) returns Decimal with cents.

Run `python grader.py 02 09`.

**I.** Implement cost for a decimal price string and an integer quantity. Use decimal.Decimal for monetary arithmetic.

**II.** Return the total as a Decimal with two fractional digits, including trailing zeros.

**III.** Check that three items at "0.10" produce a Decimal displayed as 0.30. Check that four at "1.25" give 5.00.

## 10 · Exceptions

[exercise_10_validate_retry_limit.py](exercise_10_validate_retry_limit.py)

**Study** · [Exception chaining](https://docs.python.org/3.12/tutorial/errors.html#exception-chaining)

**Graded task** · parse_limit(text) returns int. Define MalformedLimit(ValueError) chained from ValueError and OutOfRange(ValueError).

Run `python grader.py 02 10`.

**I.** Define MalformedLimit and OutOfRange as separate ValueError subclasses. Implement parse_limit for text representing an integer.

**II.** Return integers 1 through 5 inclusive. Raise MalformedLimit for invalid text with the conversion error as its cause. Raise OutOfRange for other integers.

**III.** Verify that "1" and "5" succeed, "0" and "6" raise OutOfRange, and blank text raises MalformedLimit with a ValueError cause.

## 11 · File reading

[exercise_11_read_log_file.py](exercise_11_read_log_file.py)

**Study** · [Text files and encodings](https://docs.python.org/3.12/tutorial/inputoutput.html#reading-and-writing-files)

**Graded task** · read_log(path) returns list of UTF-8 lines without newlines. Propagate FileNotFoundError.

Run `python grader.py 02 11`.

**I.** Implement read_log for a pathlib.Path. Open the supplied file as UTF-8 and read messages in file order.

**II.** Return one string per line without line endings. Return [] for an empty file and allow FileNotFoundError to reach the caller for a missing file.

**III.** Create a temporary file with Zoë and B on separate lines. Assert the result is ["Zoë", "B"]. Check empty and missing paths separately.

## 12 · File writing

[exercise_12_save_json_report.py](exercise_12_save_json_report.py)

**Study** · [JSON files](https://docs.python.org/3.12/library/json.html#basic-usage)

**Graded task** · save(path, counts) replaces file with JSON object.

Run `python grader.py 02 12`.

**I.** Implement save for a pathlib.Path and a dictionary of source names mapped to integer counts.

**II.** Write one UTF-8 JSON object to the supplied path. Replace any previous contents, including when the new dictionary is empty.

**III.** Save {"A": 2}, then {"B": 3}, then {} to the same temporary path. Read and parse the file after each save and compare with the latest dictionary.

## 13 · Log summary

[exercise_13_count_failed_logins.py](exercise_13_count_failed_logins.py)

**Study** · [Function inputs and results](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

**Graded task** · count_failures(messages) returns number containing "failed password" ignoring case.

Run `python grader.py 02 13`.

**I.** Implement count_failures for an in-memory collection of message strings. Match "failed password" anywhere, ignoring case.

**II.** Return the number of matching messages. Count each message at most once and keep file access outside the function.

**III.** Assert that ["FAILED PASSWORD", "Accepted password", "failed password for Jo"] gives 2 and [] gives 0.

## 14 · Project – log file summary

[exercise_14_log_file_summary.py](exercise_14_log_file_summary.py)

**Study** · [Project – log file summary](https://docs.python.org/3.12/tutorial/inputoutput.html#reading-and-writing-files)

Implement summarize(path) for a pathlib.Path pointing to a UTF-8 file with one message per line.

Run `python grader.py 02 14`.

**I.** Read the lines from the supplied file and count all messages, including successful ones.

**II.** Return a dictionary with keys "total" and "failed". Count "failed password" anywhere ignoring case, once per matching line.

**III.** Check a two-line file with one failure for {"total": 2, "failed": 1}. Check an empty file for both counts zero.

