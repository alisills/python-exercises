# F01 · Getting started

[Phase 1](../README.md) · [Next](../F02_variables_and_types/README.md)

## Run a file and read the console

Your editor saves text in a .py file. Python runs that file from top to bottom. A line starting with # is a comment. The terminal is where you type commands, and the console shows what your program prints. Save before each run.

```python
print("A different message")
```

Text needs matching quotes. A blank line in your file does not print a blank line. Keep the first instruction at the left margin.

Work in the file linked below. Print only the requested lines. Start at the left edge of a blank line. Press Enter after typing an input.

[Study the concept](https://cs50.harvard.edu/python/notes/0/) · Run `python grader.py F01` from the repository root.

## Set up once

1. Install Python 3.12 or newer and open the project folder in your editor. Select that Python interpreter.
2. In the terminal, check `python --version`. Run `python grader.py F01` in the folder containing grader.py. Use `py` or `python3` instead if needed.
3. Open the first file, type under the TODOs and save. Run it with your editor or `python foundations/F01_getting_started/exercise_01_first_run.py`. Then run `python grader.py F01 01` for feedback.
4. If Python shows a syntax error, check the named file and line, including the line just above it. The grader checks your saved program. It cannot verify your editor settings.

### From the editor to the console

The editor is where the file lives. The console is where a running program reads and writes. Type Python instructions in the editor and commands beginning with `python` in the terminal. When an exercise says to edit an earlier line, change it instead of leaving two versions running.

For example, `print("Green")` displays Green once. The word print tells Python what to do. The parentheses enclose the information it uses, and the quotes mark literal text. With `print("A", "B", sep="-")`, the separator goes between the two values. The separate option end controls what follows the last value.

An input exercise can appear to pause without printing anything. This means it is waiting for you to type a line in the console. The grader supplies this line automatically.

## 01 · First run

[exercise_01_first_run.py](exercise_01_first_run.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 01`

An editor stores your program. Python executes the saved version. Use print with text inside quotes.

Print exactly the requested text. Use no input prompts.

1. Print the exact text Hello Python on one line.

**Self-check** · The console should show Hello Python once.

```text
output "Hello Python"
```

## 02 · Two lines

[exercise_02_two_lines.py](exercise_02_two_lines.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 02`

Python executes the first statement before the second.

Print exactly the requested text. Use no input prompts.

1. Print Start on its own line.
2. Print Finish on the next line.

**Self-check** · Expect Start and Finish on separate lines, with no extra labels.

```text
output "Start\nFinish"
```

## 03 · Comments

[exercise_03_comments.py](exercise_03_comments.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 03`

Comments let you leave notes that Python skips.

Print exactly the requested text. Use no input prompts.

1. Write a comment explaining that this is a practice run.
2. Print Ready once.
3. Add a print call for Draft, then comment out that call.

**Self-check** · Only Ready should appear.

```text
output "Ready"
```

## 04 · Case sensitive names

[exercise_04_case_sensitive_names.py](exercise_04_case_sensitive_names.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 04`

Python distinguishes capital and lowercase letters. An unknown name causes NameError.

Print exactly the requested text. Use no input prompts.

1. Print Check using the lowercase function name and a capital C in the message.

**Self-check** · Only Check should appear. A capital P in the function name causes NameError.

```text
output "Check"
```

## 05 · Matching quotes

[exercise_05_matching_quotes.py](exercise_05_matching_quotes.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 05`

A quote inside text can close the string early. Use a different outer quote or an escape.

Print exactly the requested text. Use no input prompts.

1. Print the exact phrase I'm ready with the apostrophe and no final punctuation.

**Self-check** · The apostrophe should appear once, without surrounding quotes.

```text
output "I'm ready"
```

## 06 · Indentation

[exercise_06_indentation.py](exercise_06_indentation.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 06`

Unexpected spaces before a top-level statement can prevent Python from starting.

Print exactly the requested text. Use no input prompts.

1. Print North at the left margin.
2. Print South on the next line at the same indentation.

**Self-check** · Expect North and South on separate lines. Leading spaces before a top-level call can cause IndentationError.

```text
output "North\nSouth"
```

## 07 · Separating fields

[exercise_07_separating_fields.py](exercise_07_separating_fields.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 07`

A print call accepts several values separated by commas. The sep option controls the text between them.

Print exactly the requested text. Use no input prompts.

1. Print red and blue as separate values in one call. Set the sep option to a single slash.

**Self-check** · Expect red/blue with no spaces.

```text
output "red/blue"
```

## 08 · Line endings

[exercise_08_line_endings.py](exercise_08_line_endings.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 08`

By default a print call starts a new line after the message. The end option can change that.

Print exactly the requested text. Use no input prompts.

1. Print Loading with the end option set to one space.
2. Print done in a second call.

**Self-check** · Expect Loading done on a single line.

```text
output "Loading done"
```

## 09 · Read a line

[exercise_09_read_a_line.py](exercise_09_read_a_line.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 09`

The input function reads a line of text. A call can supply its result directly to another call.

Print exactly the requested text. Use no input prompts.

1. Read a line with input without a prompt and print it unchanged.

**Self-check** · Type two words separated by two spaces, then press Enter. Both spaces should survive.

```text
Input ["Two  words"] -> output "Two  words"
Input ["004"] -> output "004"
```

## 10 · Console badge

[exercise_10_console_badge.py](exercise_10_console_badge.py) · [Study](https://cs50.harvard.edu/python/notes/0/) · `python grader.py F01 10`

Project. Combine fixed messages and one line of keyboard input. The grader will type a different name on each run.

Print exactly the requested text. Use no input prompts.

1. Print Visitor on its own line.
2. Read one name without a prompt and print it on the next line.
3. Print three dashes on the last line.

**Self-check** · Try a name with a space. The badge should have exactly three lines.

```text
Input ["Jo"] -> output "Visitor\nJo\n---"
Input ["Jo Lee"] -> output "Visitor\nJo Lee\n---"
```
