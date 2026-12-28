"""Run trusted local exercises in fresh Python processes."""
import argparse
import ast
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import mastery

ROOT = Path(__file__).resolve().parent
FOUNDATIONS = sorted(page.parent for page in (ROOT / "foundations").glob("F[0-9][0-9]_*/README.md"))
FOUNDATION_SIZES = (10, 15, 15, 20, 15, 20, 25, 20, 20, 20)
INTERMEDIATE = sorted(page.parent for page in (ROOT / "intermediate").glob("I[0-9][0-9]_*/README.md"))
INTERMEDIATE_SIZES = (10, 25, 15, 15, 15, 25, 17)
CAPSTONES = sorted(page.parent for page in (ROOT / "capstones").glob("C[0-9][0-9]_*/README.md"))
MILESTONES_PER_PROJECT = 5
COURSES = sorted((page.parent for group in ("review", "interview_prep")
                  for page in (ROOT / group).glob("[0-9][0-9]_*/README.md")), key=lambda p: p.name)
LEVEL_SIZES = (20, 14, 11, 11, 19, 24, 11, 11, 11, 10)
PREP = ROOT / "interview_prep" / "06_leetcode_prep"
HISTORY = ROOT / ".practice" / "completion.json"
HINTS = ROOT / "hints"
HINT_LEVELS = ("Concept", "Direction", "Breakdown")


def level_id(folder):
    return folder.name.split("_", 1)[0]


def level_size(code):
    if code.startswith("C"):
        return MILESTONES_PER_PROJECT
    if code.startswith("F"):
        return FOUNDATION_SIZES[int(code[1:])-1]
    if code.startswith("I"):
        return INTERMEDIATE_SIZES[int(code[1:])-1]
    return LEVEL_SIZES[int(code)-1]


def latest_attempt(folders):
    """Find the most recently saved exercise containing code, even if it has a syntax error."""
    candidates = []
    for folder in folders:
        for path in folder.glob("exercise_[0-9][0-9]_*.py"):
            try:
                candidates.append((path.stat().st_mtime_ns, path))
            except OSError:
                continue
    for _, path in sorted(candidates, reverse=True):
        try:
            if not ast.parse(path.read_bytes(), str(path)).body:
                continue
        except SyntaxError:
            pass  # A broken attempt still needs feedback.
        except OSError:
            continue
        return path
    return None


def all_levels():
    return FOUNDATIONS + INTERMEDIATE + COURSES + CAPSTONES


def resume_levels():
    path = latest_attempt(all_levels())
    if path is None:
        return FOUNDATIONS
    if path.parent in CAPSTONES:
        return [path.parent]
    track = COURSES if path.parent in COURSES else FOUNDATIONS + INTERMEDIATE
    return track[track.index(path.parent):]


def exercise_path(folder, number):
    matches = list(folder.glob(f"exercise_{number:02}_*.py"))
    if len(matches) != 1:
        raise ValueError(
            f"{folder.name}: expected one exercise_{number:02}_*.py file, found {len(matches)}"
        )
    return matches[0]


def load_hints(folder):
    path = HINTS / folder.parent.name / f"{level_id(folder)}.json"
    entries = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(entries, dict):
        raise ValueError(f"Expected an exercise map in {path.name}")
    return entries


def show_hint(folders, number, tier):
    path = None if number is not None else latest_attempt(folders)
    try:
        if path is None:
            path = exercise_path(folders[0], number or 1)
        hints = load_hints(path.parent).get(path.stem)
        if (not isinstance(hints, list) or len(hints) != len(HINT_LEVELS)
                or not all(isinstance(h, str) and h.strip() for h in hints)):
            raise ValueError(f"Expected three hints for {path.stem}")
    except (OSError, ValueError) as error:
        print(f"Hint unavailable: {error}", file=sys.stderr)
        return 1
    _, index, title = path.stem.split("_", 2)
    unit = "Milestone" if path.parent in CAPSTONES else "Exercise"
    print(f"{level_id(path.parent)} - {unit} {index} - {title.replace('_', ' ').capitalize()}")
    print(f"[HINT {tier}/3] {HINT_LEVELS[tier - 1]}\n")
    print(hints[tier - 1])
    return 0


def grade(path, verbose):
    try:
        tree = ast.parse(path.read_bytes(), str(path))
        if not tree.body:
            if verbose:
                print("Not started. Read the grading contract in", path.name)
            return "open"
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(ROOT / "tests/check.py"), str(path)],
            cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, timeout=10, encoding="utf-8", errors="replace",
        )
    except (SyntaxError, OSError, subprocess.TimeoutExpired) as error:
        print(path.name, error)
        return "failed"
    passed = result.returncode == 0 and result.stdout.rstrip().endswith("Checks complete")
    if verbose or not passed or "Your output: " in result.stdout or "Your TODO " in result.stdout:
        print(path.parent.name, path.name)
        print(result.stdout.removesuffix("Checks complete\n").strip() or "Checks interrupted")
    return "passed" if passed else "failed"


def grade_level(folder, focus=None):
    results = []
    latest = latest_attempt([folder]) if focus is None else None
    for index in range(1, level_size(level_id(folder)) + 1):
        try:
            path = exercise_path(folder, index)
        except ValueError as error:
            print(error)
            state = "failed"
        else:
            selected = index == focus or path == latest
            with contextlib.redirect_stdout(io.StringIO()) as feedback:
                state = grade(path, selected)
            if selected or (focus is None and state == "failed" and latest is None):
                print(feedback.getvalue(), end="")
                if selected and state == "failed":
                    print(f"\nNeed help? python grader.py {level_id(folder)} {index:02} --hint 1")
            elif state == "failed" and focus is None:
                print(f"Review: python grader.py {level_id(folder)} {index:02}")
        results.append(state)
    return results


def level_title(folder):
    if folder == PREP:
        return "LeetCode Prep"
    return folder.name.split("_", 1)[1].replace("_", " ").title().replace("Siem", "SIEM")


def show_level(folder, results):
    passed = results.count("passed")
    size = len(results)
    if folder in CAPSTONES:
        print(f"CAPSTONE {level_id(folder)} - {level_title(folder)}")
        labels = {"passed": "PASS", "failed": "FAIL", "open": "OPEN"}
        for number, state in enumerate(results, 1):
            try:
                name = exercise_path(folder, number).stem.split("_", 2)[2]
            except ValueError:
                name = "check_starter_filename"
            print(f"[{labels[state]}] Milestone {number} - {name.replace('_', ' ').capitalize()}")
    bar = "".join({"passed": "#", "failed": "!", "open": "."}[s] for s in results)
    print(f"{folder.name} [{bar}] {passed}/{size} ({passed/size:.0%})")
    print(f"Needs work {results.count('failed')} | Unstarted {results.count('open')}")
    for index, state in enumerate(results, 1):
        if state != "passed":
            print(f"Next: python grader.py {level_id(folder)} {index:02}")
            return


def load_history():
    try:
        saved = json.loads(HISTORY.read_text(encoding="utf-8"))
        if not isinstance(saved, dict):
            return {}
        if saved.get("sequence") != 2:
            return {key: value for key, value in saved.items() if key in ("01", "02", "03", "04")}
        return saved
    except (OSError, ValueError):
        return {}


def celebrate(folder, results, focus, history):
    level = level_id(folder)
    title = level_title(folder)
    previous = history.get(level, [])
    if not isinstance(previous, list):
        previous = []
    passed = [i for i, state in enumerate(results, 1) if state == "passed"]
    new = [i for i in passed if i not in previous]
    if focus is not None:
        new = [focus] if focus in passed else []
    if new:
        numbers = ", ".join(f"{i:02}" for i in new)
        label = "Milestone" if folder in CAPSTONES else "Exercise"
        if len(new) > 1:
            label += "s"
        print(f"Congratulations! {label} {numbers} complete! All checks passed.")
        if folder == PREP:
            for index in new:
                path = exercise_path(folder, index)
                lines = path.read_text(encoding="utf-8-sig").splitlines()
                challenge = next((line.removeprefix("# Next challenge: ") for line in lines
                                  if line.startswith("# Next challenge: ")), "Practice")
                link = next((line[2:] for line in lines
                             if line.startswith("# https://leetcode.com/problems/")), "")
                if link:
                    print(f"Try next on LeetCode: {challenge} - {link}")
    if len(passed) == len(results) and (focus or previous != passed):
        kind, units = ("Capstone", "milestones") if folder in CAPSTONES else ("Level", "exercises")
        print(f"Congratulations! You completed {kind} {level} - {title} "
              f"with all {len(results)} {units} passed!")
    if focus is not None and len(passed) < len(results):
        # Don't silently consume notices for other exercises graded in the background.
        history[level] = [i for i in passed if i == focus or i in previous]
    else:
        history[level] = passed


def save_history(history):
    try:
        HISTORY.parent.mkdir(exist_ok=True)
        HISTORY.write_text(json.dumps({**history, "sequence": 2}), encoding="utf-8")
    except OSError:
        print("Could not save completion notices. They may repeat next time.")


def tracks():
    return {
        "Foundations and Intermediate": [level_id(p) for p in FOUNDATIONS + INTERMEDIATE],
        "Review and Interview Prep": [level_id(p) for p in COURSES],
    }


def run(args):
    if args.hint is not None:
        folders = all_levels()
        if args.course:
            folders = [folder for folder in folders if level_id(folder) == args.course]
        return show_hint(folders, args.exercise, args.hint)

    score_path = HISTORY.with_name("mastery.json")
    scores = {} if args.all else mastery.read_scores(score_path)
    sequences = tracks()
    if args.mastery:
        mastery.dashboard(sequences, scores)
        return 0

    failed = False
    history = {} if args.all else load_history()
    if args.all:
        levels = all_levels()
    elif args.core:
        levels = COURSES
    elif args.course:
        levels = [p for p in all_levels() if level_id(p) == args.course]
    else:
        levels = resume_levels()
    for folder in levels:
        code = level_id(folder)
        track = next((seq for seq in sequences.values() if code in seq), [])
        if not args.all and track:
            required = mastery.blocker(track, code, scores)
            if required:
                print(f"{code} is locked. Complete {required} and score at least 80%.")
                print(f"Practice: python grader.py {required}")
                print(f"Assessment: python grader.py {required} --assess")
                return 1
        with contextlib.redirect_stdout(io.StringIO()) as feedback:
            results = grade_level(folder, args.exercise)
        complete = all(state == "passed" for state in results)
        if args.all:
            print(feedback.getvalue(), end="")
            print(f"{folder.name}: {results.count('passed')}/{len(results)} passed")
            failed |= "failed" in results
            continue
        if args.assess:
            if not complete:
                print(f"Complete all {code} exercises before submitting the assessment.")
                show_level(folder, results)
                return 1
            following = track[track.index(code)+1:]
            return mastery.assess(code, scores, score_path, following[0] if following else None)
        needs_assessment = bool(track) and complete and not mastery.passed(scores, code)
        show = args.course or not complete or needs_assessment or folder == levels[-1]
        if show or history.get(code) != list(range(1, len(results)+1)):
            print(feedback.getvalue(), end="")
        celebrate(folder, results, args.exercise, history)
        if show:
            save_history(history)
            show_level(folder, results)
            if needs_assessment:
                print(f"Mastery required (80%). Work in assessments/{code}/")
                print(f"Next: python grader.py {code} --assess")
            elif complete and code == "F10":
                print("Phase 1 complete! Continue with python grader.py I01")
            elif complete and code == "I07":
                print("Phase 2 complete! Explore interview_prep/README.md.")
            if args.exercise:
                return int(results[args.exercise-1] != "passed")
            return int("failed" in results)
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course", nargs="?", help="F01-F10, I01-I07, 01-10 or C01-C15")
    parser.add_argument("exercise", nargs="?", type=int, help="exercise or milestone number")
    parser.add_argument("--all", action="store_true", help="verify every level for CI")
    parser.add_argument("--core", action="store_true", help="resume the original ten courses")
    parser.add_argument("--assess", action="store_true", help="submit a completed level's assessment")
    parser.add_argument("--mastery", action="store_true", help="show assessment progress")
    parser.add_argument("--hint", type=int, choices=(1, 2, 3),
                        help="show a concept, direction or breakdown without grading")
    args = parser.parse_args()
    if sum([args.all, args.core, args.course is not None]) > 1:
        parser.error("Select one level, --core or --all")
    if args.course:
        prefix = args.course[:1].upper() if args.course[:1].upper() in ("F", "I", "C") else ""
        args.course = prefix + args.course[len(prefix):].zfill(2)
        if args.course not in {level_id(p) for p in all_levels()}:
            parser.error("Choose F01-F10, I01-I07, 01-10 or C01-C15")
    if args.exercise is not None and not 1 <= args.exercise <= level_size(args.course):
        units = "milestones" if args.course.startswith("C") else "exercises"
        parser.error(f"Level {args.course} has {units} 1 to {level_size(args.course)}")
    if args.mastery and (args.course or args.all or args.core or args.assess or args.hint):
        parser.error("Use --mastery by itself")
    if args.assess and (not args.course or args.course.startswith("C") or args.exercise or args.hint):
        parser.error("Use --assess with one exercise level, for example F01 --assess")
    if args.hint and (args.all or args.core):
        parser.error("Use --hint alone or with a level and optional exercise")
    try:
        return run(args)
    except (OSError, ValueError) as error:
        print(f"Could not process course data: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
