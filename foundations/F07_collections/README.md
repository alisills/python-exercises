# F07 · Collections

[Phase 1](../README.md) · [Previous](../F06_loops_and_iteration/README.md) · [Next](../F08_functions_and_scope/README.md)

## Choose and transform containers

Lists keep order and duplicates. Tuples group a fixed set of values. Sets keep unique values. Dictionaries associate keys with values. Work through the container exercises in that order.

```python
labels = "tea milk".split()
```

An empty line split on whitespace gives an empty list. A list method that changes the list often returns None. Check the original list after that call.

Read one input line per field, in the listed order. Use input() without a prompt. Convert numeric fields as indicated. Store the answer in a top-level variable named result. Print it to inspect it. The grader checks result directly with several inputs.

[Study the concept](https://docs.python.org/3.12/tutorial/datastructures.html) · Run `python grader.py F07` from the repository root.

### Choose a container

| Container | Example | Behavior |
| --- | --- | --- |
| List | `["red", "red"]` | Ordered, editable, keeps duplicates |
| Tuple | `("red", 3)` | Ordered fields with fixed positions |
| Set | `{"red", "blue"}` | Unique members, iteration order is unspecified |
| Dictionary | `{"red": 3}` | Retrieve a value by key |

An empty dictionary is `{}`. An empty set is `set()`. The method `get` can supply a fallback for an absent key. For example, `prices.get("tea", 0)` gives zero when tea is absent. For an input line like `"2 11"`, split first and convert each separate token to an integer before comparing or summing. In collection results, the grader ignores dictionary and set order and preserves list and tuple order.

## 01 · Word list

[exercise_01_word_list.py](exercise_01_word_list.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 01`

split with no separator groups words and ignores extra whitespace.

Create result at the top level. Match the expected value and type.

1. Read a line of words. Use input() once per line without a prompt.
2. Create a list of words in the original order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "". Check for [].

```text
lines ["one  two"] -> ["one","two"]
lines [" a "] -> ["a"]
```

## 02 · First and last

[exercise_02_first_and_last.py](exercise_02_first_and_last.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 02`

List indices work like string indices. Each item here is a whole word.

Create result at the top level. Match the expected value and type.

1. Read at least one word. Use input() once per line without a prompt.
2. Split on whitespace and return a two-item list holding the first and last words, even if identical. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "blue sky". Check for ["blue","sky"].

```text
lines ["a b c"] -> ["a","c"]
lines ["tea"] -> ["tea","tea"]
```

## 03 · First three

[exercise_03_first_three.py](exercise_03_first_three.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 03`

List slices preserve order. Short lists can be sliced safely.

Create result at the top level. Match the expected value and type.

1. Read a line of words. Use input() once per line without a prompt.
2. Return a list of up to the first three words. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "". Check for [].

```text
lines ["a b c d"] -> ["a","b","c"]
lines ["a"] -> ["a"]
```

## 04 · Append guest

[exercise_04_append_guest.py](exercise_04_append_guest.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 04`

append adds one item to the end of an existing list.

Create result at the top level. Match the expected value and type.

1. Read a line of words and a new single name. Use input() once per line without a prompt.
2. Split the first line and append the new name. Return the updated list. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["B","B"]. Check for ["B","B"].

```text
lines ["Jo Sam","Ada"] -> ["Jo","Sam","Ada"]
lines ["","A"] -> ["A"]
```

## 05 · Insert guest

[exercise_05_insert_guest.py](exercise_05_insert_guest.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 05`

insert places one item before the current item at a position.

Create result at the top level. Match the expected value and type.

1. Read a line of words and a new single name. Use input() once per line without a prompt.
2. Insert the name at the front and return the entire list. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["A","B"]. Check for ["B","A"].

```text
lines ["B C","A"] -> ["A","B","C"]
lines ["","Jo"] -> ["Jo"]
```

## 06 · Remove last

[exercise_06_remove_last.py](exercise_06_remove_last.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 06`

pop removes and returns an item. An empty list has no final item.

Create result at the top level. Match the expected value and type.

1. Read a line of words. Use input() once per line without a prompt.
2. Remove the final word if present. Store the remaining list. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a". Check for [].

```text
lines ["a b c"] -> ["a","b"]
lines [""] -> []
```

## 07 · Remove one

[exercise_07_remove_one.py](exercise_07_remove_one.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 07`

remove uses an item value and removes its first occurrence. Guard against a missing value.

Create result at the top level. Match the expected value and type.

1. Read a line of words and a word to remove. Use input() once per line without a prompt.
2. Delete only the first occurrence of the target and keep the list in order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["","x"]. Check for [].

```text
lines ["b a b","b"] -> ["a","b"]
lines ["a","x"] -> ["a"]
```

## 08 · Join lists

[exercise_08_join_lists.py](exercise_08_join_lists.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 08`

List extension adds the individual elements of a second collection.

Create result at the top level. Match the expected value and type.

1. Read two lines of words. Use input() once per line without a prompt.
2. Combine both lists into one flat list, first line first. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["a","a"]. Check for ["a","a"].

```text
lines ["a b","c"] -> ["a","b","c"]
lines ["",""] -> []
```

## 09 · Sort names

[exercise_09_sort_names.py](exercise_09_sort_names.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 09`

Sorting strings uses alphabetic order for simple lowercase English letters.

Create result at the top level. Match the expected value and type.

1. Read a line of lowercase words. Use input() once per line without a prompt.
2. Store a sorted list including duplicates. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "z z a". Check for ["a","z","z"].

```text
lines ["zoe amy ben"] -> ["amy","ben","zoe"]
lines [""] -> []
```

## 10 · Number list

[exercise_10_number_list.py](exercise_10_number_list.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 10`

Tokens from split are text until you convert each one.

Create result at the top level. Match the expected value and type.

1. Read a line of space-separated integers. Use input() once per line without a prompt.
2. Build a list of integers in the supplied order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "0". Check for [0].

```text
lines ["2 03 -1"] -> [2,3,-1]
lines [""] -> []
```

## 11 · Peak count

[exercise_11_peak_count.py](exercise_11_peak_count.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 11`

Numeric ordering differs from alphabetic ordering. Decide what an empty input means before taking a maximum.

Create result at the top level. Match the expected value and type.

1. Read a line of space-separated integers. Use input() once per line without a prompt.
2. Store the largest integer or None when the line is empty. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "". Check for None.

```text
lines ["9 10 3"] -> 10
lines ["-8 -3"] -> -3
```

## 12 · Keep positive

[exercise_12_keep_positive.py](exercise_12_keep_positive.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 12`

Filtering selects a subset of entries without changing their order.

Create result at the top level. Match the expected value and type.

1. Read a line of space-separated integers. Use input() once per line without a prompt.
2. Return a list of integers strictly above zero. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "-2 0". Check for [].

```text
lines ["3 -1 0 4"] -> [3,4]
lines [""] -> []
```

## 13 · Row matrix

[exercise_13_row_matrix.py](exercise_13_row_matrix.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 13`

A nested list preserves row boundaries. Each row is itself a list.

Create result at the top level. Match the expected value and type.

1. Read two lines of words. Use input() once per line without a prompt.
2. Store a list of two rows. Each row contains its own words in order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["x","y z"]. Check for [["x"],["y","z"]].

```text
lines ["a b","c"] -> [["a","b"],["c"]]
lines ["",""] -> [[],[]]
```

## 14 · Flatten rows

[exercise_14_flatten_rows.py](exercise_14_flatten_rows.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 14`

Nested loops can process an entire row before visiting the next one.

Create result at the top level. Match the expected value and type.

1. Read two lines of words. Use input() once per line without a prompt.
2. Build two word lists and use nested loops to collect one flat list of uppercase words. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["","x"]. Check for ["X"].

```text
lines ["a b","c"] -> ["A","B","C"]
lines ["",""] -> []
```

## 15 · Point pair

[exercise_15_point_pair.py](exercise_15_point_pair.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 15`

Tuples store an ordered group that cannot be reassigned item by item.

Create result at the top level. Match the expected value and type.

1. Read two integer coordinates. Use input() once per line without a prompt.
2. Group the two integers into a tuple in input order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["-1","3"]. Check for (-1, 3).

```text
lines ["1","2"] -> (1, 2)
lines ["0","0"] -> (0, 0)
```

## 16 · Split point

[exercise_16_split_point.py](exercise_16_split_point.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 16`

Unpacking assigns consecutive values to separate names.

Create result at the top level. Match the expected value and type.

1. Read one line containing two space-separated integers. Use input() once per line without a prompt.
2. Unpack the coordinates and store their sum as an integer. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "4 -1". Check for 3.

```text
lines ["1 3"] -> 4
lines ["0 0"] -> 0
```

## 17 · Unique names

[exercise_17_unique_names.py](exercise_17_unique_names.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 17`

A set stores unique values without a defined order.

Create result at the top level. Match the expected value and type.

1. Read a line of names. Use input() once per line without a prompt.
2. Store a set containing each distinct name once. Keep case differences. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a A". Check for {"a", "A"}.

```text
lines ["A B A"] -> {"A", "B"}
lines [""] -> set()
```

## 18 · Both days

[exercise_18_both_days.py](exercise_18_both_days.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 18`

Intersection keeps only values shared by both sets.

Create result at the top level. Match the expected value and type.

1. Read two lines of names. Use input() once per line without a prompt.
2. Store the set of names seen on both days. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["a b","b a"]. Check for {"a", "b"}.

```text
lines ["a a b","b c"] -> {"b"}
lines ["","a"] -> set()
```

## 19 · New names

[exercise_19_new_names.py](exercise_19_new_names.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 19`

Set difference is directional. The order of the two sets matters.

Create result at the top level. Match the expected value and type.

1. Read two lines of names. Use input() once per line without a prompt.
2. Store the names on the second line that never appeared on the first as a set. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["a","a"]. Check for set().

```text
lines ["a b","b c"] -> {"c"}
lines ["","b"] -> {"b"}
```

## 20 · Create record

[exercise_20_create_record.py](exercise_20_create_record.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 20`

A dictionary uses meaningful keys to identify fields.

Create result at the top level. Match the expected value and type.

1. Read a name and an integer age. Use input() once per line without a prompt.
2. Return a dictionary with keys name and age. Keep age numeric. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["A B","7"]. Check for {"name":"A B","age":7}.

```text
lines ["Jo","20"] -> {"name":"Jo","age":20}
lines ["Bo","0"] -> {"name":"Bo","age":0}
```

## 21 · Lookup role

[exercise_21_lookup_role.py](exercise_21_lookup_role.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 21`

Dictionary lookup can supply a fallback for a key that is absent.

Create result at the top level. Match the expected value and type.

1. Read one name. Use input() once per line without a prompt.
2. Create a mapping from Jo to admin and Bo to guest. Look up the supplied name and use "unknown" for any other name. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "jo". Check for "unknown".

```text
lines ["Jo"] -> "admin"
lines ["Bo"] -> "guest"
```

## 22 · Word counts

[exercise_22_word_counts.py](exercise_22_word_counts.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 22`

A dictionary can keep a separate counter for each distinct word.

Create result at the top level. Match the expected value and type.

1. Read a line of lowercase words. Use input() once per line without a prompt.
2. Produce a dictionary mapping each word to its frequency. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "x x". Check for {"x":2}.

```text
lines ["red red blue"] -> {"red":2,"blue":1}
lines [""] -> {}
```

## 23 · Group initials

[exercise_23_group_initials.py](exercise_23_group_initials.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 23`

Each dictionary value can itself be a list. Give different keys independent lists.

Create result at the top level. Match the expected value and type.

1. Read a line of lowercase words. Use input() once per line without a prompt.
2. Map each first letter to the list of words starting with it in arrival order. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "a a". Check for {"a":["a","a"]}.

```text
lines ["ant bee art"] -> {"a":["ant","art"],"b":["bee"]}
lines [""] -> {}
```

## 24 · Count positions

[exercise_24_count_positions.py](exercise_24_count_positions.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 24`

enumerate provides an index and a value together.

Create result at the top level. Match the expected value and type.

1. Read a line of words and a target word. Use input() once per line without a prompt.
2. Create a list of the zero-based positions of exact matches. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use separate lines ["b b","b"]. Check for [0,1].

```text
lines ["a b a","a"] -> [0,2]
lines ["","z"] -> []
```

## 25 · Project visit report

[exercise_25_project_visit_report.py](exercise_25_project_visit_report.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py F07 25`

Project. Combine case normalization, a set and a dictionary of counts.

Create result at the top level. Match the expected value and type.

1. Read a line of visitor names. Use input() once per line without a prompt.
2. Produce a dictionary with keys total for visit count, unique for distinct lowercase names and counts for visits per lowercase name. Store the answer in result.
3. Print the value stored in result.

**Self-check** · Use input "A a". Check for {"total":2,"unique":1,"counts":{"a":2}}.

```text
lines ["Jo Bo JO"] -> {"total":3,"unique":2,"counts":{"jo":2,"bo":1}}
lines [""] -> {"total":0,"unique":0,"counts":{}}
```
