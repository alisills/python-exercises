# C03 · Quiz Application

A study club wants a quiz that can be replayed with the same questions. Grade submitted answers and show which prompts deserve another try.

**Prerequisites** · Foundations through F10. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Each question is a two-string list [prompt, correct answer]. Answers are strings in question order. An empty submission is allowed. All result positions start at one.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    [
      [
        "Sky?",
        "Blue"
      ],
      [
        "2+2",
        "4"
      ],
      [
        "Day?",
        "Mon"
      ]
    ],
    [
      " blue ",
      "4"
    ]
  ],
  "result": {
    "percent": 66,
    "retry": [
      "Day?"
    ]
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `matches(answer, expected)`](exercise_01_matches.py) | Return a Boolean comparing both strings after stripping outer whitespace and casefolding. Keep internal spacing significant. | `python grader.py C03 01` |
| [02 · `grade_answers(questions, answers)`](exercise_02_grade_answers.py) | Return one Boolean per question using matches rules. Missing answers are wrong. Ignore extras. | `python grader.py C03 02` |
| [03 · `missed(results)`](exercise_03_missed.py) | Return the one-based positions of False results in ascending order. | `python grader.py C03 03` |
| [04 · `score(results)`](exercise_04_score.py) | Return a whole percentage rounded down. An empty quiz scores zero. | `python grader.py C03 04` |
| [05 · `play(questions, answers)`](exercise_05_play.py) | Return a dictionary with percent and retry. Include the original prompt text for every miss in order, including repeats. Use all earlier grading rules. | `python grader.py C03 05` |

## Try it yourself

Run `python grader.py C03` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C03 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add an interactive replay of missed questions.

[All capstones](../README.md)
