# LeetCode prep

[All courses](../../README.md) · [Previous course](../05_algorithms/README.md) · [Next course](../../review/07_type_hints_and_generics/README.md)

Apply the techniques from [Algorithms](../05_algorithms/README.md) to 24 original problems. Each exercise links to a different challenge on LeetCode. The pattern carries over, while the input format, constraints or required result changes.

## How to practice

1. Use the **Review** link for a simpler exercise. Study the linked concept if needed.
2. Implement the named function in the starter. Preserve inputs except for exercise 03. Use zero-based positions. Check the examples and write the extra checks in TODO 3 under a main guard.
3. Run the file directly for your own assertions. From the project root run `python grader.py 06 01` to check exercise 01 or `python grader.py 06` for the entire level. Local checks run offline and assess selected outputs and input changes. They do not verify every extra assertion, implementation strategy or complexity bound.
4. After passing, use the transfer note to adapt the skill to the linked problem. Check its input limits, return type and mutation rules before writing a separate submission. The grader does not submit code or check your LeetCode account.

For exercises 11, 13 and 14, the grader supplies node objects. The compact examples list arguments as tuples. A one-element tuple represents one argument. For more practice, explore [LeetCode's Top Interview 150](https://leetcode.com/studyplan/top-interview-150/).

## Practice map

### Foundations and scanning

| # | Pattern | Review | Local exercise | Try next on LeetCode |
| --- | --- | --- | --- | --- |
| 01 | Arrays and sets | [Frequency tables](../05_algorithms/exercise_02_tally.py) | [Repeat visitors](exercise_01_repeat_visitors.py) | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) |
| 02 | Strings and hash maps | [Frequency tables](../05_algorithms/exercise_02_tally.py) | [Missing label tiles](exercise_02_missing_label_tiles.py) | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) |
| 03 | Two pointers | [Read and write positions](../05_algorithms/exercise_03_compact.py) | [Repair a playlist](exercise_03_repair_a_playlist.py) | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) |
| 04 | Prefix sums | [Prefix totals](../05_algorithms/exercise_04_prefix_totals.py) | [Meter changes](exercise_04_meter_changes.py) | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) |
| 05 | Sliding windows | [Sliding windows](../05_algorithms/exercise_05_pair_totals.py) | [Quiet shifts](exercise_05_quiet_shifts.py) | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) |
| 06 | Stacks | [Stack operations](../05_algorithms/exercise_06_stack_depth.py) | [Check nested deliveries](exercise_06_check_nested_deliveries.py) | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) |

### Ordering and data structures

| # | Pattern | Review | Local exercise | Try next on LeetCode |
| --- | --- | --- | --- | --- |
| 07 | Monotonic stacks | [Stack operations](../05_algorithms/exercise_06_stack_depth.py) | [Previous higher readings](exercise_07_previous_higher_readings.py) | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) |
| 08 | Binary search | [Binary search](../05_algorithms/exercise_07_locate.py) | [Ticket price bands](exercise_08_ticket_price_bands.py) | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) |
| 09 | Intervals and sorting | [Sorting and greedy choice](../05_algorithms/exercise_08_book_rooms.py) | [Breaks in studio bookings](exercise_09_breaks_in_studio_bookings.py) | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) |
| 10 | Greedy choices | [Sorting and greedy choice](../05_algorithms/exercise_08_book_rooms.py) | [Courier assignments](exercise_10_courier_assignments.py) | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) |
| 11 | Linked lists | [Pointers and links](../05_algorithms/exercise_09_walk_links.py) | [Split a relay chain](exercise_11_split_a_relay_chain.py) | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) |
| 12 | Heaps and priority queues | [Heap priorities](../05_algorithms/exercise_10_dispatch_order.py) | [Printer availability](exercise_12_printer_availability.py) | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) |

### Trees, graphs and prefixes

| # | Pattern | Review | Local exercise | Try next on LeetCode |
| --- | --- | --- | --- | --- |
| 13 | Trees and breadth-first search | [Breadth-first search](../05_algorithms/exercise_12_distances.py) | [Floor budgets](exercise_13_floor_budgets.py) | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) |
| 14 | Binary search trees | [Recursion and tree traversal](../05_algorithms/exercise_11_leaf_values.py) | [Shelf neighbors](exercise_14_shelf_neighbors.py) | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) |
| 15 | Matrices and depth-first search | [Recursion and tree traversal](../05_algorithms/exercise_11_leaf_values.py) | [Garden fencing](exercise_15_garden_fencing.py) | [Flood Fill](https://leetcode.com/problems/flood-fill/) |
| 16 | Graphs and queues | [Breadth-first search](../05_algorithms/exercise_12_distances.py) | [Relay reach](exercise_16_relay_reach.py) | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) |
| 17 | Topological sorting | [Dependency counts](../05_algorithms/exercise_13_ready_tasks.py) | [Build waves](exercise_17_build_waves.py) | [Course Schedule](https://leetcode.com/problems/course-schedule/) |
| 18 | Tries and prefixes | [Prefix trees](../05_algorithms/exercise_14_prefix_nodes.py) | [Catalog updates](exercise_18_catalog_updates.py) | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) |

### Search, optimization and math

| # | Pattern | Review | Local exercise | Try next on LeetCode |
| --- | --- | --- | --- | --- |
| 19 | Backtracking | [Backtracking](../05_algorithms/exercise_15_routes.py) | [Workshop bundles](exercise_19_workshop_bundles.py) | [Subsets](https://leetcode.com/problems/subsets/) |
| 20 | One-dimensional dynamic programming | [Dynamic programming](../05_algorithms/exercise_16_journeys.py) | [Delivery energy](exercise_20_delivery_energy.py) | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) |
| 21 | Grid dynamic programming | [Dynamic programming](../05_algorithms/exercise_16_journeys.py) | [Harvest route](exercise_21_harvest_route.py) | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) |
| 22 | Bit manipulation | [Binary representation](../05_algorithms/exercise_17_binary_digits.py) | [Changed switches](exercise_22_changed_switches.py) | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) |
| 23 | Math and strings | [Euclidean algorithm](../05_algorithms/exercise_18_shared_unit.py) | [Shared print blocks](exercise_23_shared_print_blocks.py) | [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/description/) |
| 24 | Weighted graphs | [Weighted paths](../05_algorithms/exercise_19_relax.py) | [Reachable clinics](exercise_24_reachable_clinics.py) | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) |

## Exercise details

<a id="prep-01"></a>

### 01 · Repeat visitors

[exercise_01_repeat_visitors.py](exercise_01_repeat_visitors.py) · [Study arrays and sets](https://docs.python.org/3.12/tutorial/datastructures.html#sets) · [Review Frequency tables](../05_algorithms/exercise_02_tally.py) · `python grader.py 06 01`

A set can track which names have appeared without searching the whole list again.

**I.** Implement `repeat_visitors(names)`. Read a list of case-sensitive names in arrival order. Identify the second visit by each person.

**II.** Return each returning name once, in order of its second visit. Ignore third and later visits.

```text
repeat_visitors(["Jo","Bo","Bo","Jo","Bo"]) -> ["Bo","Jo"]
repeat_visitors([]) -> []
```

**III.** Assert that ["A","a","A"] gives ["A"]. For a new duplicate check, verify that a nonempty result signals a repeated name.

**Try next** · [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/). Track membership, then simplify the result to a yes or no decision.

<a id="prep-02"></a>

### 02 · Missing label tiles

[exercise_02_missing_label_tiles.py](exercise_02_missing_label_tiles.py) · [Study strings and hash maps](https://docs.python.org/3.12/library/collections.html#collections.Counter) · [Review Frequency tables](../05_algorithms/exercise_02_tally.py) · `python grader.py 06 02`

A frequency table records how many copies of each character remain.

**I.** Implement `missing_tiles(stock, label)`. Use each letter in stock at most once to build label from left to right. Inputs are lowercase letters.

**II.** Return the missing letters as a string in request order, including repeated shortages.

```text
missing_tiles("aba","baaca") -> "ca"
missing_tiles("","zz") -> "zz"
```

**III.** Check that stock "aab" satisfies "aba" but leaves "b" missing from "abb". Equal length alone cannot confirm matching letter counts.

**Try next** · [Valid Anagram](https://leetcode.com/problems/valid-anagram/). Compare character inventories when both strings must use exactly the same counts.

<a id="prep-03"></a>

### 03 · Repair a playlist

[exercise_03_repair_a_playlist.py](exercise_03_repair_a_playlist.py) · [Study two pointers](https://usaco.guide/silver/two-pointers) · [Review Read and write positions](../05_algorithms/exercise_03_compact.py) · `python grader.py 06 03`

A read position inspects each slot. A write position marks the next place for a retained song.

**I.** Implement `repair_playlist(slots)`. Work in place on a list of strings. Remove each "SKIP" from the active part while keeping all other titles in order, including duplicates.

**II.** Fill the unused tail with "FREE". Return the number of removed entries. Keep the same list length and aim for constant extra space.

```text
repair_playlist(["SKIP","B","SKIP","A"]) -> 2, list becomes ["B","A","FREE","FREE"]
repair_playlist([]) -> 0, list stays []
```

**III.** Check ["x","SKIP","x"]. Assert a return of 1 and verify that the original list now contains ["x","x","FREE"].

**Try next** · [Move Zeroes](https://leetcode.com/problems/move-zeroes/). Use the same stable in-place movement with a numeric marker and the site's required return convention.

<a id="prep-04"></a>

### 04 · Meter changes

[exercise_04_meter_changes.py](exercise_04_meter_changes.py) · [Study prefix sums](https://usaco.guide/silver/prefix-sums) · [Review Prefix totals](../05_algorithms/exercise_04_prefix_totals.py) · `python grader.py 06 04`

A prefix total summarizes all entries before a position. Reuse those totals for many requests.

**I.** Implement `meter_changes(readings, spans)`. Read a list of signed daily changes and a list of (start, stop) pairs. Use zero-based positions and exclude stop. All spans are valid.

**II.** Return a list of span totals in request order, with 0 for empty spans. Aim to process each request in constant time after preparation.

```text
meter_changes([3,-1,4,2],[(0,2),(1,4),(2,2)]) -> [2,5,0]
meter_changes([],[(0,0)]) -> [0]
```

**III.** For [3,-1,4], check that spans (0,3) and (2,3) return [6,4]. Include the last reading by setting stop one past its position.

**Try next** · [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/). Adapt your interval convention to a query object with inclusive endpoints.

<a id="prep-05"></a>

### 05 · Quiet shifts

[exercise_05_quiet_shifts.py](exercise_05_quiet_shifts.py) · [Study sliding windows](https://usaco.guide/silver/two-pointers) · [Review Sliding windows](../05_algorithms/exercise_05_pair_totals.py) · `python grader.py 06 05`

Adjacent windows share most of their entries. Keep a running measurement as the boundaries move.

**I.** Implement `quiet_shifts(noise, width, limit)`. Read integer noise readings, a positive window width and an integer limit. Include overlapping windows of exactly that width.

**II.** Return the zero-based start positions whose window sum is at most limit. If no full window fits, return an empty list.

```text
quiet_shifts([2,1,3,0],2,3) -> [0,2]
quiet_shifts([1,1,1],2,2) -> [0,1]
```

**III.** For [2,4,0] and width 2, check that limit 4 returns [1]. Verify the larger window sum is 6 and its average is 3.

**Try next** · [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/). Use the same fixed-width updates to optimize an average instead of collecting positions.

<a id="prep-06"></a>

### 06 · Check nested deliveries

[exercise_06_check_nested_deliveries.py](exercise_06_check_nested_deliveries.py) · [Study stacks](https://docs.python.org/3.12/tutorial/datastructures.html#using-lists-as-stacks) · [Review Stack operations](../05_algorithms/exercise_06_stack_depth.py) · `python grader.py 06 06`

The most recent unfinished package must be closed before an outer package can close.

**I.** Implement `packing_error(actions)`. Read actions such as "+A" to open package A and "-A" to close it. Each action is a sign and a case-sensitive one-letter ID. Return the zero-based position of the first wrong or unmatched close.

**II.** If the input ends with open packages, return the number of actions. Return -1 only when all packages closed in the correct order.

```text
packing_error(["+A","+B","-A","-B"]) -> 2
packing_error(["+A","+B","-B","-A"]) -> -1
```

**III.** Check a close without an open for error 0. Check a single unclosed package for error 1. Verify an empty sequence gives -1.

**Try next** · [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/). Translate opening and closing package IDs into paired symbols. The website asks only whether the entire sequence is valid.

<a id="prep-07"></a>

### 07 · Previous higher readings

[exercise_07_previous_higher_readings.py](exercise_07_previous_higher_readings.py) · [Study monotonic stacks](https://usaco.guide/gold/stacks) · [Review Stack operations](../05_algorithms/exercise_06_stack_depth.py) · `python grader.py 06 07`

A monotonic stack keeps candidate positions ordered by their values. Equal heights need a deliberate rule.

**I.** Implement `previous_peak(values)`. For each integer reading, find the nearest earlier reading that is strictly higher. Equal readings do not qualify.

**II.** Return that earlier position for each reading, or -1 if absent. Use zero-based positions and aim for linear time.

```text
previous_peak([4,2,2,5,1]) -> [-1,0,0,-1,3]
previous_peak([3,3]) -> [-1,-1]
```

**III.** Check [4,4,2] for [-1,-1,1]. Reverse the scan direction in a separate check and verify the first strictly higher reading after 2 in [2,4,4] is one step away.

**Try next** · [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/). Switch from an earlier greater value to a later one and report a distance.

<a id="prep-08"></a>

### 08 · Ticket price bands

[exercise_08_ticket_price_bands.py](exercise_08_ticket_price_bands.py) · [Study binary search](https://docs.python.org/3.12/library/bisect.html) · [Review Binary search](../05_algorithms/exercise_07_locate.py) · `python grader.py 06 08`

Binary search locates a boundary in sorted data. The side chosen for equality affects duplicates.

**I.** Implement `price_counts(prices, limits)`. Read ascending integer prices and a list of spending limits. Keep the prices sorted and unchanged.

**II.** Return how many prices are affordable at each limit, including exact ties. Aim for logarithmic time per limit.

```text
price_counts([2,4,4,9],[4,1,10,3]) -> [3,0,4,1]
price_counts([],[5]) -> [0]
```

**III.** Check [2,4,9] with limits [1,4,10] for [0,2,3]. Also check that just one price is strictly below 4, even though two are affordable.

**Try next** · [Search Insert Position](https://leetcode.com/problems/search-insert-position/). Find an insertion boundary in a sorted array and handle an exact match.

<a id="prep-09"></a>

### 09 · Breaks in studio bookings

[exercise_09_breaks_in_studio_bookings.py](exercise_09_breaks_in_studio_bookings.py) · [Study intervals and sorting](https://docs.python.org/3.12/howto/sorting.html#key-functions) · [Review Sorting and greedy choice](../05_algorithms/exercise_08_book_rooms.py) · `python grader.py 06 09`

Sorting by start time makes it possible to track how far the booked period extends.

**I.** Implement `studio_breaks(bookings)`. Read unsorted (start, end) integer pairs with start below end. Treat overlapping and touching bookings as uninterrupted work.

**II.** Return only positive gaps between bookings as ordered (start, end) tuples. Exclude time before the first booking and after the last.

```text
studio_breaks([(6,8),(1,4),(2,3),(8,9)]) -> [(4,6)]
studio_breaks([]) -> []
```

**III.** Assert that [(1,8),(2,4),(5,7)] has no gap. Check [(1,2),(2,3)] too. Neither nesting nor touching creates a break.

**Try next** · [Merge Intervals](https://leetcode.com/problems/merge-intervals/). Return the covered periods instead of the uncovered gaps.

<a id="prep-10"></a>

### 10 · Courier assignments

[exercise_10_courier_assignments.py](exercise_10_courier_assignments.py) · [Study greedy choices](https://usaco.guide/bronze/intro-greedy) · [Review Sorting and greedy choice](../05_algorithms/exercise_08_book_rooms.py) · `python grader.py 06 10`

A greedy assignment must save larger capacities for heavier items whenever possible.

**I.** Implement `unassigned(weights, capacities)`. Each courier can carry one package of at most their capacity. Inputs are unsorted lists of positive integers. Match as many packages as possible. Among maximum matchings prefer serving lighter packages first.

**II.** Return the weights left behind, sorted in ascending order, including duplicates. Keep both input lists unchanged.

```text
unassigned([8,2,5],[5,3]) -> [8]
unassigned([4,2,3],[4]) -> [3,4]
```

**III.** Check [2,2,2] with capacities [2,2]. Verify one package remains and two were served. Neither courier may be reused.

**Try next** · [Assign Cookies](https://leetcode.com/problems/assign-cookies/). Identify which values represent requirements and which represent available resources. Report the number of matches on the website.

<a id="prep-11"></a>

### 11 · Split a relay chain

[exercise_11_split_a_relay_chain.py](exercise_11_split_a_relay_chain.py) · [Study linked lists](https://visualgo.net/en/list) · [Review Pointers and links](../05_algorithms/exercise_09_walk_links.py) · `python grader.py 06 11`

Practice moving two references along the same chain at different speeds. Nodes have val and next. The last node points to None.

**I.** Implement `relay_split(head)`. Split a finite chain into two equal halves. For odd lengths omit the central node. Locate the last node of the first half and the first node of the second half without converting the chain to a list.

**II.** Return the two boundary values as a tuple. Return None for a chain with fewer than two nodes. Use constant extra space. Examples show the values in chain order.

```text
Arguments (["A","B","C","D"],) -> ("B","C")
Arguments ([1,2,3,4,5],) -> (2,4)
```

**III.** Check chains of lengths 2 and 3. Values [2,3] give (2,3) and [1,2,3] give (1,3). Verify that you skip the center only for odd lengths.

**Try next** · [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/). Use the faster reference to distinguish even and odd lengths. On the website, return a node rather than a pair of values.

<a id="prep-12"></a>

### 12 · Printer availability

[exercise_12_printer_availability.py](exercise_12_printer_availability.py) · [Study heaps and priority queues](https://docs.python.org/3.12/library/heapq.html) · [Review Heap priorities](../05_algorithms/exercise_10_dispatch_order.py) · `python grader.py 06 12`

A min-heap makes the earliest available time easy to retrieve and update.

**I.** Implement `print_schedule(durations, printers)`. Start with a positive number of idle printers at time 0. Assign each positive-duration job in arrival order to the next available printer.

**II.** Return job start times in arrival order. Jobs can start simultaneously. Empty input gives an empty list.

```text
print_schedule([4,2,1,3],2) -> [0,0,2,3]
print_schedule([],1) -> []
```

**III.** For [4,2,1,3] and two printers, assert [0,0,2,3]. Separately use a heap to remove the two largest durations and check they are 4 and 3.

**Try next** · [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/). Adapt repeated priority removal to retrieving the largest items first.

<a id="prep-13"></a>

### 13 · Floor budgets

[exercise_13_floor_budgets.py](exercise_13_floor_budgets.py) · [Study trees and breadth-first search](https://cp-algorithms.com/graph/breadth-first-search.html) · [Review Breadth-first search](../05_algorithms/exercise_12_distances.py) · `python grader.py 06 13`

Breadth-first search visits a tree by depth. Each node exposes val, left and right. Missing children are None.

**I.** Implement `floor_budgets(root)`. Start at depth zero and group integer values by their depth. Examples show nested (value, left, right) triples.

**II.** Return the sum at each depth in a list, beginning with the root. An empty tree gives an empty list.

```text
Arguments ((5,(2,None,(3,None,None)),(7,None,None)),) -> [5,9,3]
Arguments (None,) -> []
```

**III.** Assert that children 2 and 7 give a second-level total of 9. Also collect the original values at that level and verify their left-to-right order is [2,7].

**Try next** · [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/). Keep all values for each level instead of aggregating them.

<a id="prep-14"></a>

### 14 · Shelf neighbors

[exercise_14_shelf_neighbors.py](exercise_14_shelf_neighbors.py) · [Study binary search trees](https://visualgo.net/en/bst) · [Review Recursion and tree traversal](../05_algorithms/exercise_11_leaf_values.py) · `python grader.py 06 14`

In a binary search tree all left descendants are smaller and all right descendants are larger. Values are distinct integers.

**I.** Implement `shelf_neighbors(root, target)`. Find the closest stored value strictly below target and the closest strictly above. Skip any exact match. Nodes expose val, left and right.

**II.** Return (lower, higher), using None for either missing neighbor. Examples show nested (value, left, right) triples.

```text
Arguments ((5,(2,None,None),(9,None,None)),5) -> (2,9)
Arguments ((5,None,None),8) -> (5,None)
```

**III.** Check that a root 5 with left child 2 and target 1 gives (None,2). For target 5, verify the equal node is excluded from both neighbors.

**Try next** · [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/). Use the same ordering to decide which branches can contribute to a range total.

<a id="prep-15"></a>

### 15 · Garden fencing

[exercise_15_garden_fencing.py](exercise_15_garden_fencing.py) · [Study matrices and depth-first search](https://cp-algorithms.com/graph/depth-first-search.html) · [Review Recursion and tree traversal](../05_algorithms/exercise_11_leaf_values.py) · `python grader.py 06 15`

A component contains cells reachable through shared edges. Mark visited positions to avoid cycles.

**I.** Implement `fence_length(grid, row, col)`. Read a rectangular list of strings using X for planted cells and . for empty cells. Start at a valid zero-based row and column. Empty starts return 0.

**II.** Return the number of exposed unit edges of this planted component. Count boundaries and edges against empty cells. Ignore diagonal neighbors.

```text
fence_length(["XX.","X.X"],0,0) -> 8
fence_length(["X"],0,0) -> 4
```

**III.** Check a two-by-two block of X cells for perimeter 8. Add a separate test with only diagonal X cells and assert the starting component has perimeter 4.

**Try next** · [Flood Fill](https://leetcode.com/problems/flood-fill/). Traverse the same kind of region while changing its color instead of measuring its boundary.

<a id="prep-16"></a>

### 16 · Relay reach

[exercise_16_relay_reach.py](exercise_16_relay_reach.py) · [Study graphs and queues](https://cp-algorithms.com/graph/breadth-first-search.html) · [Review Breadth-first search](../05_algorithms/exercise_12_distances.py) · `python grader.py 06 16`

Breadth-first search groups unweighted graph vertices by minimum hop count.

**I.** Implement `relay_reach(n, links, start, hops)`. Stations are numbered 0 through n minus 1. Build an undirected graph from pairs of station IDs. Use the supplied valid start and nonnegative hop limit.

**II.** Return a sorted list of all stations at most that many hops away, including start once. Handle cycles and isolated stations.

```text
relay_reach(5,[(0,2),(2,1),(1,0),(2,3)],0,1) -> [0,1,2]
relay_reach(3,[],2,3) -> [2]
```

**III.** For links [(0,1),(1,2)] and four stations, check that three hops from 0 reach 2 but not 3. Confirm the start is always reachable.

**Try next** · [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/). Use reachability to decide whether two particular vertices are connected.

<a id="prep-17"></a>

### 17 · Build waves

[exercise_17_build_waves.py](exercise_17_build_waves.py) · [Study topological sorting](https://cp-algorithms.com/graph/topological-sort.html) · [Review Dependency counts](../05_algorithms/exercise_13_ready_tasks.py) · `python grader.py 06 17`

A dependency graph permits a task to start only after all its prerequisites are complete.

**I.** Implement `build_waves(n, edges)`. Tasks are numbered from 0 to n minus 1. A distinct pair (a, b) requires a to finish before b. Each round runs every currently eligible task.

**II.** Return a list of rounds, each a sorted list of task IDs. Return None if any cycle prevents completion. No tasks gives [].

```text
build_waves(4,[(0,2),(1,2),(2,3)]) -> [[0,1],[2],[3]]
build_waves(2,[(0,1),(1,0)]) -> None
```

**III.** Test a two-task cycle and a self-loop. Verify both return None. Check that zero tasks returns [] and counts as a successful schedule.

**Try next** · [Course Schedule](https://leetcode.com/problems/course-schedule/). Turn the scheduling result into a completion decision and check the direction of each dependency.

<a id="prep-18"></a>

### 18 · Catalog updates

[exercise_18_catalog_updates.py](exercise_18_catalog_updates.py) · [Study tries and prefixes](https://cs50.harvard.edu/x/notes/5/) · [Review Prefix trees](../05_algorithms/exercise_14_prefix_nodes.py) · `python grader.py 06 18`

A trie shares initial letters between words. A path can exist without being a complete word. Study tries in the linked lecture.

**I.** Implement `catalog_updates(actions)`. Process (operation, text) pairs in order. "add" inserts a lowercase word, including duplicates. "word" counts complete copies and "prefix" counts all entries beginning with the supplied text. Practice using a trie.

**II.** Return a list of integer answers for queries only. A prefix matches the word itself. Store counts separately for full words and prefixes.

```text
catalog_updates([("add","cart"),("word","car"),("prefix","car")]) -> [0,1]
catalog_updates([("add","a"),("add","ab"),("word","a"),("prefix","a")]) -> [1,2]
```

**III.** Query "x" before inserting it. Add it twice and check the exact count is 2. Query an unrelated prefix and check the answer is 0.

**Try next** · [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/). Turn the two kinds of counts into separate Boolean queries and maintain your index across calls.

<a id="prep-19"></a>

### 19 · Workshop bundles

[exercise_19_workshop_bundles.py](exercise_19_workshop_bundles.py) · [Study backtracking](https://usaco.guide/bronze/complete-rec) · [Review Backtracking](../05_algorithms/exercise_15_routes.py) · `python grader.py 06 19`

Backtracking explores choices and restores state before trying another branch.

**I.** Implement `bundles(costs, budget)`. Select workshops by zero-based index from a list of positive costs. Use each index at most once and spend the exact nonnegative budget.

**II.** Return all qualifying index tuples in lexicographic order, each tuple strictly increasing. The empty tuple is the only selection for budget zero.

```text
bundles([2,3,2,5],5) -> [(0,1),(1,2),(3,)]
bundles([1,1],1) -> [(0,),(1,)]
```

**III.** Check budget zero for [()]. Then check [1,1] at budget 1 for [(0,),(1,)]. Distinct positions must remain separate choices.

**Try next** · [Subsets](https://leetcode.com/problems/subsets/). Explore both inclusion and exclusion without a target budget.

<a id="prep-20"></a>

### 20 · Delivery energy

[exercise_20_delivery_energy.py](exercise_20_delivery_energy.py) · [Study one-dimensional dynamic programming](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html) · [Review Dynamic programming](../05_algorithms/exercise_16_journeys.py) · `python grader.py 06 20`

Dynamic programming stores results for smaller decisions so that repeated choices do not require a fresh search.

**I.** Implement `energy(costs)`. Start on pad 0 and pay its cost. Move forward 1 or 3 pads at a time. Pay the nonnegative cost of each pad you land on. Finish exactly on the last pad.

**II.** Return the lowest total cost, including both endpoints. An empty route costs 0.

```text
energy([2,9,8,1,3]) -> 6
energy([5]) -> 5
```

**III.** Check [5] for cost 5 and [1,2,3] for 6. Verify that both the first and last pads contribute to these totals.

**Try next** · [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/). Identify the permitted starting points, step lengths and finish condition in a different cost problem.

<a id="prep-21"></a>

### 21 · Harvest route

[exercise_21_harvest_route.py](exercise_21_harvest_route.py) · [Study grid dynamic programming](https://usaco.guide/gold/paths-grids) · [Review Dynamic programming](../05_algorithms/exercise_16_journeys.py) · `python grader.py 06 21`

Each grid position can depend on neighboring positions already processed. Unreachable states need a distinct marker.

**I.** Implement `harvest(grid)`. Move only right or down from the top left to the bottom right of a nonempty rectangular list of lists. Each cell holds a nonnegative reward or None for a barrier.

**II.** Return the maximum reward collected including both endpoints. Return None if no route exists, including a blocked endpoint.

```text
harvest([[2,1,8],[5,None,1],[1,1,2]]) -> 14
harvest([[0]]) -> 0
```

**III.** Check [[0]] for reward 0 and [[None]] for None. Verify that a blocked finish is unreachable even if its neighbors are open.

**Try next** · [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/). Change the quantity kept at each cell from best reward to number of routes.

<a id="prep-22"></a>

### 22 · Changed switches

[exercise_22_changed_switches.py](exercise_22_changed_switches.py) · [Study bit manipulation](https://cp-algorithms.com/algebra/bit-manipulation.html) · [Review Binary representation](../05_algorithms/exercise_17_binary_digits.py) · `python grader.py 06 22`

A bit position represents one switch. Position zero is the least significant bit.

**I.** Implement `switch_changes(before, after)`. Compare two nonnegative integer masks. Find positions that changed from on to off or from off to on.

**II.** Return all changed positions in ascending order. Match leading zeros as needed and return [] for identical masks.

```text
switch_changes(10,5) -> [0,1,2,3]
switch_changes(8,8) -> []
```

**III.** Check a change from 0 to 13 for [0,2,3]. Assert the number of returned positions is 3. Repeat with 13 to 13 and expect zero changes.

**Try next** · [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/). Count set bits after learning how individual bit positions represent state.

<a id="prep-23"></a>

### 23 · Shared print blocks

[exercise_23_shared_print_blocks.py](exercise_23_shared_print_blocks.py) · [Study math and strings](https://cp-algorithms.com/algebra/euclid-algorithm.html) · [Review Euclidean algorithm](../05_algorithms/exercise_18_shared_unit.py) · `python grader.py 06 23`

A common factor of two lengths gives a possible block size. Text must also repeat exactly.

**I.** Implement `shared_blocks(left, right)`. Read two nonempty uppercase strings. Count every positive block length for which both strings are made entirely of repetitions of the same block. Include a single full-length copy when applicable.

**II.** Return a count, not the blocks. Reject lengths that divide both sizes but fail the text check.

```text
shared_blocks("AAAA","AAAAAAAA") -> 3
shared_blocks("ABAB","ABABAB") -> 1
```

**III.** Verify "AB" and "BA" give 0 despite equal lengths. Check "AAAA" and "AAAAAAAA" for three valid sizes, 1, 2 and 4.

**Try next** · [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/description/). Use the same repetition test when selecting the largest valid text block instead of counting all valid sizes.

<a id="prep-24"></a>

### 24 · Reachable clinics

[exercise_24_reachable_clinics.py](exercise_24_reachable_clinics.py) · [Study weighted graphs](https://cp-algorithms.com/graph/dijkstra.html) · [Review Weighted paths](../05_algorithms/exercise_19_relax.py) · `python grader.py 06 24`

Dijkstra's algorithm prioritizes the lowest known travel cost. All travel costs here are positive.

**I.** Implement `clinics(n, roads, start, budget)`. Clinics are numbered from 0 to n minus 1. Each directed road (a, b, minutes) allows travel from a to b only. Start at a valid clinic with a nonnegative time budget.

**II.** Return sorted (clinic, shortest_time) tuples for clinics within budget, including (start, 0). Sort by clinic ID. Ignore unreachable clinics.

```text
clinics(4,[(0,1,9),(0,2,2),(2,1,3),(1,3,4)],0,5) -> [(0,0),(1,5),(2,2)]
clinics(2,[(1,0,1)],0,4) -> [(0,0)]
```

**III.** Check a network with one unreachable clinic and another where a cheaper indirect road wins. For the fully reachable example, assert that the largest shortest time is 2.

**Try next** · [Network Delay Time](https://leetcode.com/problems/network-delay-time/). Use all shortest travel times to assess when an entire directed network receives a signal.
