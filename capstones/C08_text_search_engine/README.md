# C08 · Text Search Engine

A small archive needs offline search across short documents. Return only documents containing every query word and rank them by relevance.

**Prerequisites** · Intermediate through I07. Use Python 3.12+ and the standard library. Choose your own helpers and internal design.

## What goes in and what comes out

Documents map case-sensitive string IDs to text. Tokens are maximal runs of ASCII letters or digits, converted to lowercase. Treat punctuation, underscores and non-ASCII characters as separators. The index maps tokens to sorted lists of distinct IDs.

In [sample.json](sample.json), each entry describes one call. The `args` list contains positional arguments. JSON true, false and null correspond to Python True, False and None.

Try the final milestone with these inputs.

```json
{
  "args": [
    {
      "b": "Red red fox",
      "a": "Fox!",
      "c": "RED sky"
    },
    "RED!"
  ],
  "result": [
    "b",
    "c"
  ]
}
```

## Acceptance criteria

Keep input collections and source files unchanged except for explicitly requested writes. Return results to the caller and keep demonstrations under a main guard. Each starter is imported separately. You can import earlier modules by filename without the .py extension. The first four milestones can be tested independently. The final milestone checks the combined behavior.

| Starter and public interface | Required behavior | Check |
| --- | --- | --- |
| [01 · `tokens(text)`](exercise_01_tokens.py) | Return a list of tokens in order, retaining repeated words. | `python grader.py C08 01` |
| [02 · `build_index(documents)`](exercise_02_build_index.py) | Return the token index. Omit empty documents and keep each ID at most once per token. | `python grader.py C08 02` |
| [03 · `candidates(index, words)`](exercise_03_candidates.py) | Given normalized tokens, return sorted IDs present for every word. Return an empty list for no words or an unknown word. | `python grader.py C08 03` |
| [04 · `rank(documents, ids, words)`](exercise_04_rank.py) | For distinct candidate IDs, return IDs ordered by descending total occurrences of distinct query terms in each text, then ascending ID. Words are normalized. | `python grader.py C08 04` |
| [05 · `search(documents, query)`](exercise_05_search.py) | Tokenize the query and return ranked IDs satisfying all terms. No terms means no results. | `python grader.py C08 05` |

## Try it yourself

Run `python grader.py C08` from the course root. Change one input from the example and predict the new output before running your code. For help, request `python grader.py C08 05 --hint 1` and change the tier to 2 or 3 for more direction.

**Optional extension** · Add a short highlighted excerpt for each result.

[All capstones](../README.md)
