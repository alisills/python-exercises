# F10 · Files and structured data

[Phase 1](../README.md) · [Previous](../F09_debugging_and_exceptions/README.md) · [Continue with Developers](../../review/02_developers/README.md)

## Process text, CSV and JSON

A pathlib.Path points to a location. Read text explicitly as UTF-8. Use the csv module for quoted fields and json for structured values. Work only with the paths passed into your functions. The final project combines reading, validation and reporting.

```python
from pathlib import Path
example = Path("sandbox.txt")
```

Use a disposable practice directory. A missing file differs from an empty one. Decode JSON before comparing its contents. The grader supplies temporary paths for every case.

The grader supplies a fresh temporary pathlib.Path for each test. Use UTF-8. Leave the supplied source untouched unless the task asks you to write it. Use only the paths passed as arguments.

[Study the concept](https://docs.python.org/3.12/tutorial/inputoutput.html#reading-and-writing-files) · Run `python grader.py F10` from the repository root.

### Safe file practice

For local checks, import TemporaryDirectory from tempfile and Path from pathlib. Enter a temporary directory context, build a path inside it, create the sample and call your function before leaving the context. Keep practice work away from real documents.

```python
with TemporaryDirectory() as folder:
    demo = Path(folder) / "demo.txt"
    demo.write_text("blue", encoding="utf-8")
```

For simple text, Path provides read_text and write_text. For appending, open the path in mode a under a with block. Open CSV files with newline="" and encoding="utf-8". A DictReader uses column headers as keys. JSON load and dump work with file objects, while loads and dumps use strings. For a missing file example, create only a path and leave the file absent. A report must replace any previous contents.

[Temporary folders](https://docs.python.org/3.12/library/tempfile.html#tempfile.TemporaryDirectory) · [Paths](https://docs.python.org/3.12/library/pathlib.html) · [CSV](https://docs.python.org/3.12/library/csv.html) · [JSON](https://docs.python.org/3.12/library/json.html)

## 01 · File name

[exercise_01_file_name.py](exercise_01_file_name.py) · [Study](https://docs.python.org/3.12/library/pathlib.html) · `python grader.py F10 01`

A Path represents a file location. Its name includes the extension.

Implement file_name(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define file_name(path). Inspect the path itself without opening the file.
2. Read the final name of the supplied path even if the file does not exist. Return just that name.
3. Write a local test using a temporary path for this case: notes.md "hi" -> expected "notes.md"

```text
sample.txt "" -> expected "sample.txt"
report.csv missing -> expected "report.csv"
```

## 02 · Read text

[exercise_02_read_text.py](exercise_02_read_text.py) · [Study](https://docs.python.org/3.12/library/pathlib.html) · `python grader.py F10 02`

UTF-8 preserves accented characters. Reading a whole file preserves its final newline.

Implement read_text(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define read_text(path). Read from the supplied path without changing it.
2. Return the complete text of the given file unchanged.
3. Write a local test using a temporary path for this case: source "two  words" -> expected "two  words"

```text
source "Zoë\n" -> expected "Zoë\n"
source "" -> expected ""
```

## 03 · Lines

[exercise_03_lines.py](exercise_03_lines.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 03`

Splitting text into lines removes line endings while preserving internal blank lines.

Implement lines(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define lines(path). Read from the supplied path without changing it.
2. Return a list of lines without their line endings. A single final newline should not create an extra line.
3. Write a local test using a temporary path for this case: source "a\n\nb" -> expected ["a","","b"]

```text
source "a\nb\n" -> expected ["a","b"]
source "" -> expected []
```

## 04 · First line

[exercise_04_first_line.py](exercise_04_first_line.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 04`

A blank first line differs from a file containing no lines.

Implement first_line(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define first_line(path). Read from the supplied path without changing it.
2. Return the first line without its line ending, or None for an empty file. Preserve surrounding spaces.
3. Write a local test using a temporary path for this case: source "\nnext" -> expected ""

```text
source " data \nend" -> expected " data "
source "" -> expected null
```

## 05 · Count records

[exercise_05_count_records.py](exercise_05_count_records.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 05`

A physical line may contain only whitespace. A record must contain at least one visible character.

Implement count_records(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define count_records(path). Read from the supplied path without changing it.
2. Return the number of nonblank lines.
3. Write a local test using a temporary path for this case: source "\n\t\n" -> expected 0

```text
source "one\n \ntwo" -> expected 2
source "" -> expected 0
```

## 06 · Read optional

[exercise_06_read_optional.py](exercise_06_read_optional.py) · [Study](https://docs.python.org/3.12/library/pathlib.html) · `python grader.py F10 06`

A missing file raises FileNotFoundError. An empty file exists and contains empty text.

Implement read_optional(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define read_optional(path). Read from the supplied path without changing it.
2. Return the full file text when present and None for a missing path. Handle only FileNotFoundError.
3. Write a local test using a temporary path for this case: source "Z\n" -> expected "Z\n"

```text
source missing -> expected null
source "" -> expected ""
```

## 07 · Save note

[exercise_07_save_note.py](exercise_07_save_note.py) · [Study](https://docs.python.org/3.12/library/pathlib.html) · `python grader.py F10 07`

Writing text can replace a file or create one. Choose the exact line ending requested.

Implement save_note(path, note). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define save_note(path, note). Write only to the supplied path.
2. Write the supplied one-line note followed by exactly one newline to path. Replace existing text.
3. Write a local test using a temporary path for this case: source "old\n" with [""] -> after "\n"

```text
source "old" with ["Ada"] -> after "Ada\n"
source missing with ["Zoë"] -> after "Zoë\n"
```

## 08 · Append note

[exercise_08_append_note.py](exercise_08_append_note.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 08`

Append mode keeps earlier text. A new file may need to be created.

Implement append_note(path, note). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define append_note(path, note). Write only to the supplied path.
2. Append the one-line note and a newline to path. Existing nonempty text already ends in a newline.
3. Write a local test using a temporary path for this case: source missing with ["é"] -> after "é\n"

```text
source "one\n" with ["two"] -> after "one\ntwo\n"
source "" with ["x"] -> after "x\n"
```

## 09 · Save lines

[exercise_09_save_lines.py](exercise_09_save_lines.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 09`

A list of records needs a defined on-disk format. No rows means no line endings.

Implement save_lines(path, rows). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define save_lines(path, rows). Write only to the supplied path.
2. Replace the file with the supplied list of strings. End each row with a newline, including the last one.
3. Write a local test using a temporary path for this case: source missing with [["","Z"]] -> after "\nZ\n"

```text
source "old" with [["a","b"]] -> after "a\nb\n"
source "old" with [[]] -> after ""
```

## 10 · Word totals

[exercise_10_word_totals.py](exercise_10_word_totals.py) · [Study](https://docs.python.org/3.12/tutorial/inputoutput.html) · `python grader.py F10 10`

Counting the same word across multiple lines requires a single shared collection of counts.

Implement word_totals(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define word_totals(path). Read from the supplied path without changing it.
2. Split on whitespace, ignore capitalization and keep punctuation. Return a dictionary of word counts.
3. Write a local test using a temporary path for this case: source "Hi HI!" -> expected {"hi":1,"hi!":1}

```text
source "Red blue\nRED" -> expected {"red":2,"blue":1}
source "" -> expected {}
```

## 11 · Load profile

[exercise_11_load_profile.py](exercise_11_load_profile.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 11`

A JSON object decodes to a dictionary. JSON numbers and strings retain different types.

Implement load_profile(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define load_profile(path). Read from the supplied path without changing it.
2. Read one valid JSON object. Return its name field or None if the key is absent.
3. Write a local test using a temporary path for this case: source "{\"name\":\"\"}" -> expected ""

```text
source "{\"name\":\"Jo\",\"id\":7}" -> expected "Jo"
source "{}" -> expected null
```

## 12 · Active names

[exercise_12_active_names.py](exercise_12_active_names.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 12`

An array of JSON objects becomes a list of dictionaries. A JSON Boolean becomes a Python Boolean.

Implement active_names(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define active_names(path). Read from the supplied path without changing it.
2. Return names in file order from records whose active field is true. Missing active means inactive. All records have a name.
3. Write a local test using a temporary path for this case: source "[{\"name\":\"Jo\"}]" -> expected []

```text
source "[{\"name\":\"A\",\"active\":true},{\"name\":\"B\",\"active\":false}]" -> expected ["A"]
source "[]" -> expected []
```

## 13 · Load settings

[exercise_13_load_settings.py](exercise_13_load_settings.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 13`

Invalid JSON syntax differs from a valid JSON value with the wrong shape.

Implement load_settings(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define load_settings(path). Read from the supplied path without changing it.
2. Return a decoded dictionary. Raise ValueError for malformed JSON or any top-level value other than an object.
3. Write a local test using a temporary path for this case: source "{" -> raises ValueError

```text
source "{\"n\":2}" -> expected {"n":2}
source "[1]" -> raises ValueError
```

## 14 · Write summary

[exercise_14_write_summary.py](exercise_14_write_summary.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 14`

Reading a source and writing a report require separate paths. The grader compares parsed JSON, so spacing and key order are flexible.

Implement write_summary(path, report_path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define write_summary(path, report_path). Keep the input file unchanged.
2. Read a JSON array of integers. Replace the report with a JSON object containing count and total.
3. Write a local test using a temporary path for this case: source "[-2,1]" -> report {"count":2,"total":-1}

```text
source "[1,3,5]" -> report {"count":3,"total":9}
source "[]" -> report {"count":0,"total":0}
```

## 15 · Csv names

[exercise_15_csv_names.py](exercise_15_csv_names.py) · [Study](https://docs.python.org/3.12/library/csv.html) · `python grader.py F10 15`

CSV allows commas inside quoted fields. Use the standard csv module to respect quoting and a header.

Implement csv_names(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define csv_names(path). Read from the supplied path without changing it.
2. Read a CSV file with name and team headers. Return every name in file order. An empty file gives an empty list.
3. Write a local test using a temporary path for this case: source "" -> expected []

```text
source "name,team\n\"Lee, Jo\",A\nBo,B\n" -> expected ["Lee, Jo","Bo"]
source "name,team\n" -> expected []
```

## 16 · Csv total

[exercise_16_csv_total.py](exercise_16_csv_total.py) · [Study](https://docs.python.org/3.12/library/csv.html) · `python grader.py F10 16`

CSV fields arrive as strings. Convert a number before using it in a calculation.

Implement csv_total(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define csv_total(path). Read from the supplied path without changing it.
2. Read a CSV with item and units headers. Return the sum of integer units. A header alone gives zero.
3. Write a local test using a temporary path for this case: source "item,units\n\"tea, green\",4\n" -> expected 4

```text
source "item,units\na,2\nb,3\n" -> expected 5
source "item,units\n" -> expected 0
```

## 17 · Group sales

[exercise_17_group_sales.py](exercise_17_group_sales.py) · [Study](https://docs.python.org/3.12/library/csv.html) · `python grader.py F10 17`

A running total per group can span nonadjacent rows.

Implement group_sales(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define group_sales(path). Read from the supplied path without changing it.
2. Read CSV with team and units headers. Return a dictionary of total integer units for each team.
3. Write a local test using a temporary path for this case: source "team,units\nX,0\n" -> expected {"X":0}

```text
source "team,units\nA,2\nB,1\nA,4\n" -> expected {"A":6,"B":1}
source "team,units\n" -> expected {}
```

## 18 · Read events

[exercise_18_read_events.py](exercise_18_read_events.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 18`

In newline-delimited JSON, each nonblank line is a separate document.

Implement read_events(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define read_events(path). Read from the supplied path without changing it.
2. Read a UTF-8 file with one JSON object per nonblank line. Return all decoded objects in order. Raise ValueError for a malformed line or non-object.
3. Write a local test using a temporary path for this case: source "oops" -> raises ValueError

```text
source "{\"a\":1}\n\n{\"b\":2}\n" -> expected [{"a":1},{"b":2}]
source "" -> expected []
```

## 19 · Source counts

[exercise_19_source_counts.py](exercise_19_source_counts.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py F10 19`

Filtering before counting avoids creating entries that have no matching events.

Implement source_counts(path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define source_counts(path). Read from the supplied path without changing it.
2. Read a JSON list of records with source and status strings. Count status "failed" ignoring case. Return a dictionary of positive counts by exact source.
3. Write a local test using a temporary path for this case: source "[{\"source\":\"a\",\"status\":\"failed\"},{\"source\":\"a\",\"status\":\"Failed\"}]" -> expected {"a":2}

```text
source "[{\"source\":\"db\",\"status\":\"FAILED\"},{\"source\":\"ui\",\"status\":\"ok\"}]" -> expected {"db":1}
source "[]" -> expected {}
```

## 20 · Project event report

[exercise_20_project_event_report.py](exercise_20_project_event_report.py) · [Study](https://docs.python.org/3.12/library/csv.html) · `python grader.py F10 20`

Project. Read events, validate rows, group failures and save a report. Build smaller helpers if useful.

Implement event_report(path, report_path). Use pathlib.Path arguments and UTF-8. Examples use JSON notation (null means Python None).

1. Define event_report(path, report_path). Keep the input file unchanged.
2. Read CSV with source,status headers. Trim both fields. Accept a nonempty source and status ok or failed ignoring case. Replace the JSON report with valid (count of accepted rows), rejected (count of invalid rows) and failures (positive failure counts by exact trimmed source).
3. Write a local test using a temporary path for this case: source "source,status\n\"north,west\",failed\n" -> report {"valid":1,"rejected":0,"failures":{"north,west":1}}

```text
source "source,status\nweb,Failed\ndb,ok\n,failed\n" -> report {"valid":2,"rejected":1,"failures":{"web":1}}
source "source,status\n" -> report {"valid":0,"rejected":0,"failures":{}}
```
