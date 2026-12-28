# C13 · File Integrity Monitor

A fictional lab wants to compare a small practice folder with a saved inventory. Report file changes without modifying any monitored files.

**Prerequisites** · Intermediate through I07 and practice with dictionaries and files. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Use only the grader-supplied temporary paths or a private folder of fictional test files. A snapshot maps immediate regular filenames to lowercase SHA-256 hex digests of raw bytes. Ignore subdirectories. No symbolic links are supplied. The baseline is a dictionary supplied separately.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments after any leading pathlib.Path supplied by the grader. `folder` describes relative filenames and their initial contents. `bytes` describes the exact ASCII file contents. Output paths start absent unless initial contents are shown. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "folder": {
    "a.txt": "abc",
    "b.txt": "",
    "sub/c.txt": "abc"
  },
  "args": [
    {
      "a.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "gone": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    }
  ],
  "result": {
    "changes": {
      "added": [
        "b.txt"
      ],
      "removed": [
        "gone"
      ],
      "changed": [
        "a.txt"
      ]
    },
    "count": 3
  }
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `digest(path)`](exercise_01_digest.py) | Return the lowercase SHA-256 hex digest of the file bytes using hashlib. Include every byte, even line endings. | `python grader.py C13 01` |
| [02 · `snapshot(folder)`](exercise_02_snapshot.py) | Return a snapshot of regular files directly inside folder. Include empty files and ignore directories. | `python grader.py C13 02` |
| [03 · `compare(before, after)`](exercise_03_compare.py) | Return sorted filename lists under added, removed and changed. Changed means present in both with different digests. Omit unchanged names. | `python grader.py C13 03` |
| [04 · `change_count(report)`](exercise_04_change_count.py) | Return the total number of filenames across the three change lists. | `python grader.py C13 04` |
| [05 · `monitor(folder, before)`](exercise_05_monitor.py) | Compare current files with before. Return a dictionary with changes (the compare report) and count (total affected names). Preserve all files and the baseline. | `python grader.py C13 05` |

## Try it yourself

Run `python grader.py C13` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C13 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Export a dated change report outside the monitored folder.

[All capstones](../README.md)
