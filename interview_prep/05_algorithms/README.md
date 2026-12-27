# Algorithms

[All courses](../../README.md) · [Previous course](../../review/04_data_structures/README.md) · [Next course](../06_leetcode_prep/README.md)

Data structures organize values. An algorithm is the sequence of steps you use to solve a task with those values. Learn one technique here, then follow the matching [LeetCode prep](../06_leetcode_prep/README.md) link to apply it in a less guided setting.

Run `python grader.py 05` from the project root. Each exercise has three coding tasks. Use the first two examples as local checks. The grader checks additional inputs. It checks results, not your choice of technique or your time complexity.

## Learning path

- **01–05** · Count operations, reuse information and move through sequences.
- **06–10** · Handle unfinished work, search, sort, follow links and select priorities.
- **11–15** · Visit trees and graphs, resolve dependencies and explore choices.
- **16–19** · Reuse partial results, work with binary digits and divisors, and improve weighted paths.

### Measuring work

For a list of size *n*, a constant number of steps is **O(1)**, halving the remaining range repeatedly is **O(log n)**, one full pass is **O(n)** and comparing every pair can cost **O(n²)**. Extra storage matters too. Saving one count for each of *n* distinct labels takes **O(n)** additional space. In exercise 01, compare the inspection counts for a first-position hit and a missing value.

## 01 · Linear search

[exercise_01_first_scan.py](exercise_01_first_scan.py) · [Study](https://docs.python.org/3.12/tutorial/datastructures.html) · `python grader.py 05 01`

A scan inspects items in order. Counting comparisons makes the cost visible. O(n) means the worst-case work grows in proportion to the input length.

**I.** Implement `first_scan(values, target)`. Read integers from left to right. Stop at the first match.

**II.** Return (index, inspections). Use -1 for a missing index and count only visited items.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
first_scan([9,4,4],4) -> (1,2)
first_scan([],8) -> (-1,0)
```

Next, compare these inspection counts with the binary search exercise.

## 02 · Frequency tables

[exercise_02_tally.py](exercise_02_tally.py) · [Study](https://docs.python.org/3.12/library/collections.html) · `python grader.py 05 02`

A dictionary keeps information from earlier visits. One pass can replace a separate scan for every label.

**I.** Implement `tally(labels)`. Read a list of strings. Treat uppercase and lowercase labels as distinct.

**II.** Return a dictionary mapping each label to its total number of appearances.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
tally(["a","B","a"]) -> {"a":2,"B":1}
tally([]) -> {}
```

Apply in [Prep 01](../06_leetcode_prep/README.md#prep-01), [Prep 02](../06_leetcode_prep/README.md#prep-02).

## 03 · Read and write positions

[exercise_03_compact.py](exercise_03_compact.py) · [Study](https://usaco.guide/silver/two-pointers) · `python grader.py 05 03`

A read position visits each input. A write position marks the next available slot. Preserve the order of retained items.

**I.** Implement `compact(items)`. Skip None entries in a list of integers. Write the remaining integers into the front of the same list, without changing its length.

**II.** Return the number of retained items. The grader checks the prefix of that length and ignores the remaining slots.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
compact([None, 4, None, 0]) -> 2 with prefix [4, 0]
compact([]) -> 0 with prefix []
```

Apply in [Prep 03](../06_leetcode_prep/README.md#prep-03).

## 04 · Prefix totals

[exercise_04_prefix_totals.py](exercise_04_prefix_totals.py) · [Study](https://usaco.guide/silver/prefix-sums) · `python grader.py 05 04`

A prefix stores the total for all entries before a position. A leading zero represents the empty prefix.

**I.** Implement `prefix_totals(changes)`. Start with a balance of zero. Process a list of signed integer changes once.

**II.** Return a list containing the starting balance followed by the balance after each change.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
prefix_totals([4,-1,2]) -> [0,4,3,5]
prefix_totals([]) -> [0]
```

Apply in [Prep 04](../06_leetcode_prep/README.md#prep-04).

## 05 · Sliding windows

[exercise_05_pair_totals.py](exercise_05_pair_totals.py) · [Study](https://usaco.guide/silver/two-pointers) · `python grader.py 05 05`

Neighboring windows overlap. Track which item leaves and which enters before moving to larger windows.

**I.** Implement `pair_totals(values)`. Visit every consecutive pair of integers in order. Allow a number to belong to two adjacent pairs.

**II.** Return a list of pair sums. Fewer than two values gives an empty list.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
pair_totals([1,4,2,5]) -> [5,6,7]
pair_totals([9]) -> []
```

Apply in [Prep 05](../06_leetcode_prep/README.md#prep-05).

## 06 · Stack operations

[exercise_06_stack_depth.py](exercise_06_stack_depth.py) · [Study](https://usaco.guide/gold/stacks) · `python grader.py 05 06`

A stack stores unfinished work. The most recent open operation is the first to close.

**I.** Implement `stack_depth(commands)`. Read a string of + and - commands. Push a marker for + and remove one for -. Stop with -1 if removal is impossible.

**II.** Return the largest simultaneous stack size reached. The stack may be nonempty at the end.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
stack_depth("++-+") -> 2
stack_depth("+-") -> 1
```

Apply in [Prep 06](../06_leetcode_prep/README.md#prep-06), [Prep 07](../06_leetcode_prep/README.md#prep-07).

## 07 · Binary search

[exercise_07_locate.py](exercise_07_locate.py) · [Study](https://docs.python.org/3.12/library/bisect.html) · `python grader.py 05 07`

Looking at the middle of a sorted range lets you discard half the remaining candidates. O(log n) grows by about one step when the input doubles.

**I.** Implement `locate(ids, target)`. Search an ascending list of distinct integers by repeatedly halving the search range. Avoid a linear scan.

**II.** Return the zero-based index of the exact target or -1 if absent.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
locate([2,6,9,14],9) -> 2
locate([2,6],4) -> -1
```

Apply in [Prep 08](../06_leetcode_prep/README.md#prep-08).

## 08 · Sorting and greedy choice

[exercise_08_book_rooms.py](exercise_08_book_rooms.py) · [Study](https://usaco.guide/bronze/intro-greedy) · `python grader.py 05 08`

A greedy algorithm commits to one choice at a time. Earlier finishes leave more room for later bookings.

**I.** Implement `book_rooms(slots)`. Read unsorted (start, end) integer pairs with start below end. Consider them in order of earliest finish. Touching bookings are compatible.

**II.** Return the largest number of nonoverlapping bookings that can fit in one room.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
book_rooms([(0,8),(1,3),(3,5)]) -> 2
book_rooms([]) -> 0
```

Apply in [Prep 09](../06_leetcode_prep/README.md#prep-09), [Prep 10](../06_leetcode_prep/README.md#prep-10).

## 09 · Pointers and links

[exercise_09_walk_links.py](exercise_09_walk_links.py) · [Study](https://visualgo.net/en/list) · `python grader.py 05 09`

A list can model a chain by storing the next position instead of the next object. None marks its end.

**I.** Implement `walk_links(links, start)`. Begin at a valid index or None. Each list entry is the next index or None. There are no cycles.

**II.** Return visited indices in order. Stop at None, even if some positions remain unvisited.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
walk_links([2,None,1],0) -> [0,2,1]
walk_links([],None) -> []
```

Apply in [Prep 11](../06_leetcode_prep/README.md#prep-11).

## 10 · Heap priorities

[exercise_10_dispatch_order.py](exercise_10_dispatch_order.py) · [Study](https://docs.python.org/3.12/library/heapq.html) · `python grader.py 05 10`

A heap exposes the smallest priority without sorting the full collection after every removal.

**I.** Implement `dispatch_order(jobs)`. Read (priority, name) pairs. Use heapq to process smaller integer priorities first. Break ties by alphabetical name.

**II.** Return just the job names in dispatch order. Preserve repeated jobs.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
dispatch_order([(3,"Z"),(1,"B"),(1,"A")]) -> ["A","B","Z"]
dispatch_order([]) -> []
```

Apply in [Prep 12](../06_leetcode_prep/README.md#prep-12).

## 11 · Recursion and tree traversal

[exercise_11_leaf_values.py](exercise_11_leaf_values.py) · [Study](https://cp-algorithms.com/graph/depth-first-search.html) · `python grader.py 05 11`

A recursive call processes a smaller subtree. A leaf has no children, and None represents an empty subtree.

**I.** Implement `leaf_values(tree)`. Use nested (value, left, right) tuples. Visit the entire left subtree before the right. Stop at missing nodes.

**II.** Return a list of leaf values from left to right. A lone root is also a leaf.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
leaf_values((4,(1,None,None),(7,None,None))) -> [1,7]
leaf_values(None) -> []
```

Apply in [Prep 14](../06_leetcode_prep/README.md#prep-14), [Prep 15](../06_leetcode_prep/README.md#prep-15).

## 12 · Breadth-first search

[exercise_12_distances.py](exercise_12_distances.py) · [Study](https://cp-algorithms.com/graph/breadth-first-search.html) · `python grader.py 05 12`

A queue processes earlier discoveries first. Visit each vertex once to handle cycles.

**I.** Implement `distances(graph, start)`. Read a dictionary of integer vertices to lists of outgoing neighbors. All vertices have entries. Start at the supplied vertex with distance zero.

**II.** Return a dictionary of minimum edge counts from start, omitting unreachable vertices.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
distances({0:[1,2],1:[2],2:[0],3:[]},0) -> {0:0,1:1,2:1}
distances({2:[]},2) -> {2:0}
```

Apply in [Prep 13](../06_leetcode_prep/README.md#prep-13), [Prep 16](../06_leetcode_prep/README.md#prep-16).

## 13 · Dependency counts

[exercise_13_ready_tasks.py](exercise_13_ready_tasks.py) · [Study](https://cp-algorithms.com/graph/topological-sort.html) · `python grader.py 05 13`

An incoming edge is an unmet prerequisite. A task can start when none remain.

**I.** Implement `ready_tasks(n, edges)`. Create an incoming edge count for every task numbered 0 through n minus 1. A pair (a, b) requires a before b.

**II.** Return the sorted task IDs that can start immediately, including isolated tasks.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
ready_tasks(4,[(0,2),(1,2)]) -> [0,1,3]
ready_tasks(2,[(0,1),(1,0)]) -> []
```

Apply in [Prep 17](../06_leetcode_prep/README.md#prep-17).

## 14 · Prefix trees

[exercise_14_prefix_nodes.py](exercise_14_prefix_nodes.py) · [Study](https://cs50.harvard.edu/x/notes/5/) · `python grader.py 05 14`

A trie is a tree of characters. Words sharing a starting sequence share a path from the root.

**I.** Implement `prefix_nodes(words)`. Build a trie from lowercase strings. Add a node only when a character extends a path that does not yet exist.

**II.** Return the number of distinct nonempty prefix nodes. Exclude the root and do not count a repeated word twice.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
prefix_nodes(["cat","car","cat"]) -> 4
prefix_nodes([]) -> 0
```

Apply in [Prep 18](../06_leetcode_prep/README.md#prep-18).

## 15 · Backtracking

[exercise_15_routes.py](exercise_15_routes.py) · [Study](https://usaco.guide/bronze/complete-rec) · `python grader.py 05 15`

Backtracking explores a choice, records completed paths, then restores the earlier state before another choice.

**I.** Implement `routes(n)`. Generate strings of length n made of L and R. Reject paths containing two consecutive R characters. Assume n is between 0 and 10.

**II.** Return all valid routes in alphabetical order. Length zero has one empty route.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
routes(2) -> ["LL","LR","RL"]
routes(0) -> [""]
```

Apply in [Prep 19](../06_leetcode_prep/README.md#prep-19).

## 16 · Dynamic programming

[exercise_16_journeys.py](exercise_16_journeys.py) · [Study](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html) · `python grader.py 05 16`

Dynamic programming stores the result for each smaller destination so repeated routes need no fresh search.

**I.** Implement `journeys(n)`. Count ordered ways to reach exactly n units using moves of 1 or 2. Start with one way to remain at zero. Use stored counts for earlier destinations.

**II.** Return the count for a nonnegative integer n. Different move orders count separately.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
journeys(3) -> 3
journeys(0) -> 1
```

Apply in [Prep 20](../06_leetcode_prep/README.md#prep-20), [Prep 21](../06_leetcode_prep/README.md#prep-21).

## 17 · Binary representation

[exercise_17_binary_digits.py](exercise_17_binary_digits.py) · [Study](https://cp-algorithms.com/algebra/bit-manipulation.html) · `python grader.py 05 17`

Each binary digit corresponds to a power of two. The lowest position represents one.

**I.** Implement `binary_digits(value)`. Read a nonnegative integer and inspect its binary digits, starting at the least significant position.

**II.** Return the digits as integers in that order. Represent zero with one digit.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
binary_digits(6) -> [0,1,1]
binary_digits(0) -> [0]
```

Apply in [Prep 22](../06_leetcode_prep/README.md#prep-22).

## 18 · Euclidean algorithm

[exercise_18_shared_unit.py](exercise_18_shared_unit.py) · [Study](https://cp-algorithms.com/algebra/euclid-algorithm.html) · `python grader.py 05 18`

The greatest common divisor stays unchanged when the larger number is replaced by its remainder after division by the smaller one.

**I.** Implement `shared_unit(a, b)`. Use repeated remainders to find the largest integer dividing both positive inputs evenly.

**II.** Return that positive divisor. Handle equal inputs and either order.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
shared_unit(18,12) -> 6
shared_unit(7,3) -> 1
```

Apply in [Prep 23](../06_leetcode_prep/README.md#prep-23).

## 19 · Weighted paths

[exercise_19_relax.py](exercise_19_relax.py) · [Study](https://cp-algorithms.com/graph/dijkstra.html) · `python grader.py 05 19`

Relaxing an edge means checking whether its source offers a cheaper route to its destination.

**I.** Implement `relax(costs, edges)`. Read current costs as a list with None for unreachable vertices. Each directed edge is (start, end, weight) with positive weight. Make one pass using only the original costs as starting costs.

**II.** Return an updated list of minimum costs after at most one extra edge. Preserve the input and skip unreachable sources.

**III.** Write local assertions for both examples. Place them under a main guard.

```text
relax([0,None,None],[(0,1,2),(1,2,3)]) -> [0,2,None]
relax([0,4,9],[(0,2,8),(1,2,1)]) -> [0,4,5]
```

Apply in [Prep 24](../06_leetcode_prep/README.md#prep-24).
