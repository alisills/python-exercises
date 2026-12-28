# C05 · Log File Analyzer

A fictional community site needs a daily health report. Keep useful messages, count malformed lines and identify services that logged errors.

**Prerequisites** · Foundations through F10. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

The input file contains UTF-8 text lines in source:level:message format. Strip outer whitespace from each field. Preserve source case and any extra colons in the message. Parsed events are lists [source, uppercase level, message].

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `text` describes initial UTF-8 file contents. Output paths start absent unless initial contents are shown. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "text": " web : Warn : delay: 3 \ndb:INFO:up\nbad\nweb:ERROR:down",
  "args": [],
  "result": {
    "counts": {
      "INFO": 1,
      "WARN": 1,
      "ERROR": 1
    },
    "error_sources": [
      "web"
    ],
    "rejected": 1
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `parse_line(line)`](exercise_01_parse_line.py) | Return a parsed event or None for missing or blank fields or a level outside INFO, WARN and ERROR. Accept any level capitalization. | `python grader.py C05 01` |
| [02 · `read_log(path)`](exercise_02_read_log.py) | Read UTF-8 and return all lines without line endings, preserving internal blank lines and spaces. Empty files give an empty list. | `python grader.py C05 02` |
| [03 · `level_counts(events)`](exercise_03_level_counts.py) | Return a dictionary of counts for all three uppercase levels including zeros. | `python grader.py C05 03` |
| [04 · `error_sources(events)`](exercise_04_error_sources.py) | Return distinct sources that logged ERROR in sorted order. | `python grader.py C05 04` |
| [05 · `analyze(path)`](exercise_05_analyze.py) | Read the file and return a dictionary with counts, error_sources and rejected (number of invalid lines including blanks). Leave the file unchanged. | `python grader.py C05 05` |

## Try it yourself

Run `python grader.py C05` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C05 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Write a separate text report showing the first warning per service.

[All capstones](../README.md)
