# Mastery assessments

The [course](../README.md) has 27 assessments with ten questions each. Start with F01 for Foundations and Intermediate or 01 for Review and Interview Prep. Finish all exercises in a level and score at least **80 points** on its assessment to open the next level in that path. Capstones are separate.

## How to submit

1. Run `python grader.py --mastery` to find the first available level in your path.
2. Complete its practice exercises. Run `python grader.py F01` to check the first level.
3. Open the ten question files in the matching folder here. Write your work under each TODO. For predictions, print your predicted output as literal text. For debugging, leave the commented example intact and write the corrected program below it.
4. Save the files and run the submission command in the table from the repository root. Submission rechecks the level's exercises. If any are incomplete or the entire assessment is blank, no score is saved.
5. Read the section scores and follow the recommended practice commands. Edit your answers and resubmit as often as needed. A lower score never takes away a previous pass.

| Questions | Section | Points each | Total |
| --- | --- | ---: | ---: |
| 01–02 | Predict output | 5 | 10 |
| 03–04 | Debugging | 10 | 20 |
| 05–08 | Independent coding | 10 | 40 |
| 09–10 | Practical problems | 15 | 30 |

A question earns its full points when every case passes. Blank, incorrect or timed-out questions earn zero. A score of 90 or higher is Mastered, 80–89 is Proficient, 70–79 is Needs Review and anything below 70 is Needs Practice. Only the first two outcomes pass.

Questions use the standard library. Print no prompts. For function questions, use the exact interface in the question. Keep module imports quiet. When testing a supplied target, exercise only the listed cases. Your assertions must accept correct behavior and raise AssertionError when any one result changes. Check expected exceptions explicitly.

## Find your level

| Level | First question | Submit |
| --- | --- | --- |
| F01 | [Comments](F01/question_01_comments.py) | `python grader.py F01 --assess` |
| F02 | [Copied values](F02/question_01_copied_values.py) | `python grader.py F02 --assess` |
| F03 | [Precedence](F03/question_01_precedence.py) | `python grader.py F03 --assess` |
| F04 | [Stride](F04/question_01_stride.py) | `python grader.py F04 --assess` |
| F05 | [Boolean order](F05/question_01_boolean_order.py) | `python grader.py F05 --assess` |
| F06 | [Range stops](F06/question_01_range_stops.py) | `python grader.py F06 --assess` |
| F07 | [Shared lists](F07/question_01_shared_lists.py) | `python grader.py F07 --assess` |
| F08 | [Default argument](F08/question_01_default_argument.py) | `python grader.py F08 --assess` |
| F09 | [Truthy text](F09/question_01_truthy_text.py) | `python grader.py F09 --assess` |
| F10 | [Line breaks](F10/question_01_line_breaks.py) | `python grader.py F10 --assess` |
| I01 | [Module aliases](I01/question_01_module_aliases.py) | `python grader.py I01 --assess` |
| I02 | [Instance updates](I02/question_01_instance_updates.py) | `python grader.py I02 --assess` |
| I03 | [Annotations](I03/question_01_annotations.py) | `python grader.py I03 --assess` |
| I04 | [Captured values](I04/question_01_captured_values.py) | `python grader.py I04 --assess` |
| I05 | [Consumption](I05/question_01_consumption.py) | `python grader.py I05 --assess` |
| I06 | [Assertion behavior](I06/question_01_assertion_behavior.py) | `python grader.py I06 --assess` |
| I07 | [Digit runs](I07/question_01_digit_runs.py) | `python grader.py I07 --assess` |
| 01 | [Comparison](01/question_01_comparison.py) | `python grader.py 01 --assess` |
| 02 | [Bounded splitting](02/question_01_bounded_splitting.py) | `python grader.py 02 --assess` |
| 03 | [Class attributes](03/question_01_class_attributes.py) | `python grader.py 03 --assess` |
| 04 | [Stack order](04/question_01_stack_order.py) | `python grader.py 04 --assess` |
| 05 | [Accumulated sums](05/question_01_accumulated_sums.py) | `python grader.py 05 --assess` |
| 06 | [Stock counts](06/question_01_stock_counts.py) | `python grader.py 06 --assess` |
| 07 | [Missing values](07/question_01_missing_values.py) | `python grader.py 07 --assess` |
| 08 | [Callable values](08/question_01_callable_values.py) | `python grader.py 08 --assess` |
| 09 | [Iterator state](09/question_01_iterator_state.py) | `python grader.py 09 --assess` |
| 10 | [Assertions](10/question_01_assertions.py) | `python grader.py 10 --assess` |

## Progress and privacy

Scores are stored locally in `.practice/mastery.json`. The dashboard shows the latest score, best score and attempt count. Exercise completion notices remain separate. Existing exercise files still count when you submit an assessment. Previous practice alone does not award an assessment score.

This is self-study. Files and grading cases are available offline. Work independently before inspecting any checks. The grader enforces advancement in its practice and assessment commands. You can still open local files. The `--all` maintenance command checks course exercises without recording any progress. Hints are available for practice exercises and capstones only. Only run files you trust.
