# Contributing to Python Exercises

Found an unclear prompt, a broken link or a grading mismatch? Open an issue with the course and exercise numbers, operating system, Python version, command, expected behavior and actual result. Remove personal paths and use fictional data. Avoid posting a complete solution.

## Propose a change

1. Fork the project and create a branch for one change. Keep your practice answers in a separate branch or copy.
2. For an exercise change, compare the starter's grading comment with its course README and the checks in [tests/beginners.py](tests/beginners.py) or [tests/check.py](tests/check.py). Course 10 also uses [tests/challenges.py](tests/challenges.py).
3. Keep shared starter files comment-only. Use the standard library and support Python 3.12 and newer. Add a regression check for a grader bug.
4. Run both commands below from the repository root after reviewing the code you will execute.
5. Open a pull request describing the learner-facing change and the checks you ran. Include only material you have permission to share. Leave out IDE settings, real logs and credentials.

## Writing optional hints

Read the starter and its grading checks together. Edit the UTF-8 file at `hints/<track>/<level>.json`, such as [Review 01](hints/review/01.json). Use the complete starter filename without `.py` as the key. Keep three distinct, nonempty strings in order.

1. **Concept** recalls one idea the learner can apply.
2. **Direction** points to a decision, operation or useful question.
3. **Breakdown** walks through smaller reasoning steps or an edge case without giving a complete solution.

Each tier appears alone. Check that it makes sense independently and respects the exercise's input, output and mutation rules. Preview each tier with `python grader.py 01 01 --hint 1`, changing the identifiers and tier as needed. Keep hints separate from starter files.

## Local checks

```sh
python -m unittest discover -s tests -v
python grader.py --all
```

The [workflow](.github/workflows/course.yml) runs these commands on Linux with Python 3.12, 3.13 and 3.14. An untouched copy has 180 Foundations exercises, 122 Intermediate exercises and 142 original exercises, all unstarted. This is a valid starting state. To debug one exercise locally, supply both identifiers, for example `python grader.py F01 01`. A single unstarted exercise returns a nonzero exit status.

For [Phase 1](foundations/README.md), keep the starter, module guide and matching JSON cases under `tests/foundations/` synchronized. [The foundations checker](tests/foundation.py) supplies input lines, function arguments and disposable files.

For [Intermediate](intermediate/README.md), update the matching checks in `tests/phase_two/` and the module guide together.

For [algorithms](interview_prep/05_algorithms/README.md), update [the algorithm checks](tests/algorithms.py) alongside the starter. For [interview prep](interview_prep/06_leetcode_prep/README.md), keep each exercise original. Link to the related LeetCode problem and describe the transferable skill in your own words. Update [the prep checks](tests/interview.py) and the practice map together.
