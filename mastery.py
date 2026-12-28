"""Offline assessment scoring and progress, independent of exercise notices."""
import ast
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PASS = 80
SECTIONS = ("Predict output", "Debugging", "Independent coding", "Practical problems")
GROUPS = (0, 0, 1, 1, 2, 2, 2, 2, 3, 3)
POINTS = (5, 5, 10, 10, 10, 10, 10, 10, 15, 15)


def category(score):
    if score >= 90:
        return "MASTERED"
    if score >= PASS:
        return "PROFICIENT"
    return "NEEDS REVIEW" if score >= 70 else "NEEDS PRACTICE"


def read_scores(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict) or any(
        not isinstance(scores, list) or not scores or
        any(type(n) is not int or not 0 <= n <= 100 or n % 5 for n in scores)
        for scores in data.values()
    ):
        raise ValueError("Invalid mastery history")
    return data


def save_scores(path, scores):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as out:
        json.dump(scores, out)
    Path(out.name).replace(path)


def passed(scores, code):
    return max(scores.get(code, [0])) >= PASS


def blocker(track, code, scores):
    for previous in track:
        if previous == code:
            break
        if not passed(scores, previous):
            return previous
    return None


def dashboard(tracks, scores):
    print("MASTERY | 80% required | best score retained")
    for name, track in tracks.items():
        print(f"\n{name}")
        for code in track:
            attempts = scores.get(code, [])
            if attempts:
                best = max(attempts)
                print(f"{code}  {category(best):<15} best {best}%  latest {attempts[-1]}%  attempts {len(attempts)}")
            else:
                locked = blocker(track, code, scores)
                print(f"{code}  " + (f"LOCKED until {locked} passes" if locked else "NOT ATTEMPTED"))


def questions(code):
    bank = ROOT / "tests" / "assessment_cases" / f"{code}.json"
    rows = json.loads(bank.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or len(rows) != len(POINTS):
        raise ValueError(f"Expected ten questions in {bank.name}")
    files = [ROOT / "assessments" / code / (row["name"] + ".py") for row in rows]
    if any(not p.is_file() for p in files):
        raise ValueError(f"Missing assessment file in assessments/{code}")
    return list(zip(files, rows))


def evaluate(path, number):
    try:
        if not ast.parse(path.read_bytes(), str(path)).body:
            return "OPEN"
    except SyntaxError as exc:
        return f"SYNTAX line {exc.lineno}"
    try:
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-B", "-X", "utf8", str(ROOT / "tests/assess.py"),
                 str(path), str(number)], cwd=tmp, stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=6,
            )
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    if result.returncode == 0 and result.stdout.strip() == b"OK":
        return "PASS"
    return "REVIEW"


def assess(code, scores, history_path, next_code):
    print(f"MASTERY ASSESSMENT {code} | assessments/{code}/")
    total = 0
    sections = Counter()
    available = Counter()
    review = {}
    attempted = False
    for i, (path, row) in enumerate(questions(code)):
        status = evaluate(path, i)
        attempted |= status != "OPEN"
        earned = POINTS[i] if status == "PASS" else 0
        total += earned
        sections[GROUPS[i]] += earned
        available[GROUPS[i]] += POINTS[i]
        print(f"{i+1:02} {status:<12} {row['topic']} ({earned}/{POINTS[i]})")
        if not earned:
            review.setdefault(row["practice"], []).append(row["topic"])
    if not attempted:
        print(f"Start in assessments/{code}/question_01_*.py. No attempt recorded.")
        return 1
    for index, name in enumerate(SECTIONS):
        print(f"{name:<22} {sections[index]}/{available[index]}")
    print(f"Score: {total}/100 | {category(total)} | Pass mark: {PASS}%")
    scores.setdefault(code, []).append(total)
    save_scores(history_path, scores)
    if review:
        print("Review these concepts before retrying:")
        for number, topics in review.items():
            print(f"  {', '.join(topics)} - python grader.py {code} {number:02}")
    if passed(scores, code):
        print(f"Best score: {max(scores[code])}%")
        if next_code:
            print(f"Unlocked: python grader.py {next_code} 01")
        else:
            print("Track complete!")
    if total < PASS:
        print(f"Retake: python grader.py {code} --assess")
    return int(total < PASS)
