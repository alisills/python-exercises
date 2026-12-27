# Beginners

[All courses](../../README.md) · [Next course](../02_developers/README.md)

Start with three values. In the first two exercises, the grader reads the variables you create. You do not need functions, tests or printing yet. Each file starts fresh, so define its variables in that file.

Run `python grader.py 01` from the project root. Use the command beside an exercise for detailed feedback. **Your output** shows your print statements. A silent exercise can still pass.

- **01–04** · Store values, display them and format a greeting.
- **05–10** · Calculate totals, compare values and make choices.
- **11–15** · Repeat work and organize values in lists and tuples.
- **16–20** · Define functions, check results and build a calculator.

## 01 · Creating variables

[exercise_01_creating_variables.py](exercise_01_creating_variables.py)

**Study** · [Creating variables](https://cs50.harvard.edu/python/notes/0/)

Use three assignments. A variable stores a value under a name. Text goes in quotes.

Run `python grader.py 01 01`.

**I.** Create first_name and give it the text "Alex".

**II.** Create age and give it the whole number 25 without quotes.

**III.** Create is_student and give it the Boolean True with a capital T and no quotes.

## 02 · Basic data types

[exercise_02_basic_types.py](exercise_02_basic_types.py)

**Study** · [Basic data types](https://docs.python.org/3.12/tutorial/introduction.html#numbers)

Use a whole number, a decimal number and a string. The grader checks both type and value.

Run `python grader.py 01 02`.

**I.** Store the integer 3 in quantity.

**II.** Store the decimal number 4.50 in price.

**III.** Store the text "003" in product_code, keeping both leading zeros.

## 03 · Printing values

[exercise_03_printing_values.py](exercise_03_printing_values.py)

**Study** · [Printing values](https://cs50.harvard.edu/python/notes/0/)

Use print to display a value in the console. Each call normally starts a new line.

Run `python grader.py 01 03`.

**I.** Store the text "Alex" in first_name and the number 25 in age.

**II.** Print the value of first_name on the first line, without a label or quotation marks.

**III.** Print the value of age on the second line.

**Self-check** · Expect exactly two lines.

## 04 · String formatting

[exercise_04_format_a_greeting.py](exercise_04_format_a_greeting.py)

**Study** · [String formatting](https://docs.python.org/3.12/tutorial/inputoutput.html#formatted-string-literals)

An f-string inserts the value of a variable into text. Match spaces and punctuation exactly.

Run `python grader.py 01 04`.

**I.** Store the text "Alex" in first_name.

**II.** Use an f-string that includes first_name to store "Hello, Alex!" in greeting.

**III.** Print greeting once. The only output should be Hello, Alex!

## 05 · Arithmetic operators

[exercise_05_split_tickets.py](exercise_05_split_tickets.py)

**Study** · [Arithmetic operators](https://docs.python.org/3.12/tutorial/introduction.html#numbers)

Use arithmetic to share whole tickets equally without splitting a ticket.

Run `python grader.py 01 05`.

**I.** Store the integers 17 and 5 in tickets and people respectively.

**II.** Calculate and store the number of whole tickets each person receives in share.

**III.** Calculate the unused tickets in leftover. Expect share to be 3 and leftover to be 2.

## 06 · Type conversion

[exercise_06_calculate_receipt.py](exercise_06_calculate_receipt.py)

**Study** · [Type conversion](https://docs.python.org/3.12/library/functions.html#float)

A receipt supplies both numbers as text. Convert them before calculating.

Run `python grader.py 01 06`.

**I.** Set quantity_text to "3" and price_text to "2.50".

**II.** Convert the strings to an integer named quantity and a float named price.

**III.** Calculate total from the converted values. Expect the number 7.5.

## 07 · Comparison operators

[exercise_07_compare_scores.py](exercise_07_compare_scores.py)

**Study** · [Comparison operators](https://docs.python.org/3.12/library/stdtypes.html#comparisons)

Comparisons produce Boolean values. Use a score exactly on the pass mark.

Run `python grader.py 01 07`.

**I.** Set score to 60 and pass_mark to 60.

**II.** Compare them and store whether the score is strictly above the mark in higher.

**III.** Store whether the score equals the mark in equal. Expect higher to be False and equal to be True.

## 08 · Boolean logic

[exercise_08_check_access.py](exercise_08_check_access.py)

**Study** · [Boolean logic](https://docs.python.org/3.12/library/stdtypes.html#boolean-operations-and-or-not)

Access requires a valid badge and a valid ticket. A backup entrance accepts either.

Run `python grader.py 01 08`.

**I.** Set has_badge to True and has_ticket to False.

**II.** Combine both values with a Boolean operator to store the main entrance decision in main_access.

**III.** Store the backup decision in backup_access. Expect main_access to be False and backup_access to be True.

## 09 · If and else

[exercise_09_choose_result.py](exercise_09_choose_result.py)

**Study** · [If and else](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements)

Select one text result with an if and an else. No function is needed.

Run `python grader.py 01 09`.

**I.** Set score to the integer 59.

**II.** Use a branch to store "pass" in result when score is at least 60.

**III.** In the other branch store "retry" in result. Check that 59 gives "retry". Try 60, then restore 59 for grading.

## 10 · Multiple conditions

[exercise_10_classify_scores.py](exercise_10_classify_scores.py)

**Study** · [Multiple conditions](https://docs.python.org/3.12/tutorial/controlflow.html#if-statements)

Use if, elif and else to select one label. Assume scores from 0 through 100.

Run `python grader.py 01 10`.

**I.** Set score to 90. Assign "distinction" to label for scores of 90 or higher.

**II.** Assign "pass" for 60 through 89 and "retry" for lower scores.

**III.** Print label once. Try 59, 60 and 89, then restore 90. The final output should be distinction.

## 11 · While loops

[exercise_11_count_down.py](exercise_11_count_down.py)

**Study** · [While loops](https://docs.python.org/3.12/tutorial/controlflow.html)

A while loop repeats as long as its condition is true. Stop at zero.

Run `python grader.py 01 11`.

**I.** Start remaining at 3.

**II.** Use a while loop to print the current positive value once per line.

**III.** Decrease remaining after each print. Expect lines 3, 2, 1 and a final remaining value of 0.

## 12 · For loops

[exercise_12_sum_multiples.py](exercise_12_sum_multiples.py)

**Study** · [For loops](https://docs.python.org/3.12/tutorial/controlflow.html#the-range-function)

Use a for loop to process the first five positive multiples of three.

Run `python grader.py 01 12`.

**I.** Initialize total to zero before the loop.

**II.** Use a for loop to add each of 3, 6, 9, 12 and 15 to total exactly once.

**III.** Print total once after the loop. Expect 45.

## 13 · Lists

[exercise_13_daily_visits.py](exercise_13_daily_visits.py)

**Study** · [Lists](https://docs.python.org/3.12/tutorial/introduction.html#lists)

A list stores values in order. Position zero refers to the first item.

Run `python grader.py 01 13`.

**I.** Create visits containing the integers 2, 0 and 5 in that order.

**II.** Read the first item into first_day.

**III.** Read the final item into last_day. Expect 2 and 5 respectively.

## 14 · List operations

[exercise_14_track_visits.py](exercise_14_track_visits.py)

**Study** · [List operations](https://docs.python.org/3.12/tutorial/datastructures.html#more-on-lists)

Extend a list and summarize its values. Use the built-in sum and max operations.

Run `python grader.py 01 14`.

**I.** Start visits with [2, 0, 5] and append the integer 3.

**II.** Store the total number of visits in total.

**III.** Store the largest daily count in peak. Expect [2, 0, 5, 3], total 10 and peak 5.

## 15 · Tuples

[exercise_15_coordinate_tuple.py](exercise_15_coordinate_tuple.py)

**Study** · [Tuples](https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences)

A tuple stores an ordered group of values. Unpacking assigns its parts to separate names.

Run `python grader.py 01 15`.

**I.** Create a tuple named point with coordinates 4 and 7 in that order.

**II.** Unpack point into variables named x and y.

**III.** Print x and y together separated by one space. Expect the single line 4 7.

## 16 · Defining functions

[exercise_16_define_a_function.py](exercise_16_define_a_function.py)

**Study** · [Defining functions](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

A function groups instructions under a name. Its indented body runs when it is called.

Run `python grader.py 01 16`.

**I.** Define a function named welcome with no parameters.

**II.** Inside welcome, print the single line Welcome! with a capital W.

**III.** Call welcome once outside its body. The grader checks the call and then tries the function separately.

## 17 · Parameters and arguments

[exercise_17_greet_by_name.py](exercise_17_greet_by_name.py)

**Study** · [Parameters and arguments](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

A parameter lets the same function work with different names.

Run `python grader.py 01 17`.

**I.** Define greet with one parameter named name.

**II.** Make the function print Hello followed by a space and the supplied name, with no punctuation.

**III.** Call greet once with "Alex". Expect Hello Alex. The grader will also call greet with "Jo".

## 18 · Return values

[exercise_18_check_even_numbers.py](exercise_18_check_even_numbers.py)

**Study** · [Return values](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

Return a Boolean to the caller. A return value can be stored or printed later.

Run `python grader.py 01 18`.

**I.** Define is_even with one integer parameter named number.

**II.** Return True for numbers divisible by two and False otherwise. Include zero and negative numbers.

**III.** Call the function with 7 and store the returned value in result. Expect False. The grader also tries 0 and -4.

## 19 · Assertions

[exercise_19_age_next_year.py](exercise_19_age_next_year.py)

**Study** · [Assertions](https://docs.python.org/3.12/reference/simple_stmts.html#the-assert-statement)

An assertion checks a condition and raises an error if it is false. Passing assertions are silent.

Run `python grader.py 01 19`.

**I.** Define next_year(age) to return the age one year later as an integer.

**II.** Write an assertion checking that calling next_year with 19 returns 20.

**III.** Write another assertion checking that calling it with 0 returns 1. Use both calls directly inside the assertions.

## 20 · Project – calculator

[exercise_20_basic_calculator.py](exercise_20_basic_calculator.py)

**Study** · [Project – calculator](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions)

Combine parameters, branches and return values. Handle only the four operations and nonzero divisors in this project.

Run `python grader.py 01 20`.

**I.** Define calculate(a, op, b) for two numbers and a symbol string. Return the sum for "+" and the first number minus the second for "-".

**II.** Add multiplication for "\*" and ordinary division for "/". Return the numeric result for each operation.

**III.** Write assertions for all four operations. With inputs 3 and 2, expect 5, 1, 6 and 1.5 in the order above.

