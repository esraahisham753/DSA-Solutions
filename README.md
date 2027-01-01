# DSA Practice Journey

> A day-by-day collection of solutions built while developing problem-solving habits and recognizing reusable data-structure and algorithm patterns.

This repository contains solutions from **Day 1 through Day 57**, written in **Python and Java**. The folders preserve the order of practice; this guide groups the work by the ideas and techniques used across those days.

## Repository structure

Each `Day N` folder contains one or more problem solutions. Filenames follow the problem titles where practical, so you can browse chronologically or search for a problem directly.

```text
Day 1/
  1-runningSum.py
  2-mostWordsFound.py
  3-containsDuplicate.py
...
Day 56/
  MaxAreaofIsland.py
  RottingOranges.py
Day 57/
  NumberofProvinces.py
  NumberofOperationstoMakeNetworkConnected.py
```

## Patterns practiced

### Arrays, strings, and hash-based lookup

- **Counting and frequency maps:** count values or characters to validate anagrams, find duplicates, rank frequent items, and compare collections.
- **Sets for membership and uniqueness:** detect duplicates, find intersections, and expand consecutive sequences from their starts.
- **Index maps:** record positions for complement lookup, character windows, and permutation differences.
- **In-place array updates:** overwrite a compacted prefix to remove or compress values while keeping constant extra space where possible.
- **String construction and parsing:** reverse or compress strings, validate palindromes, and process nested or encoded expressions.
- **Examples:** Two Sum, Group Anagrams, Longest Consecutive Sequence, String Compression, Top K Frequent Words.

### Prefix sums and running totals

- Build cumulative totals to answer range-sum and left/right contribution questions efficiently.
- Count prior prefix sums to find subarrays with a target sum or a sum divisible by a value; this turns a subarray condition into a lookup over earlier cumulative states.
- Apply row/column accumulation to matrix and grid problems.
- **Examples:** Subarray Sum Equals K, Subarrays Divisible by K, Contiguous Array, Number of Submatrices That Sum to Target, Grid Game.

### Two pointers

- Move pointers inward for sorted-pair and container problems, choosing which side can still improve the answer.
- Use read/write pointers to filter or compact arrays in place.
- Compare values from both ends for palindrome and rain-water problems.
- **Examples:** Two Sum II, 3Sum, Container With Most Water, Remove Element, Trapping Rain Water.

### Sliding windows

- Maintain a contiguous range with moving boundaries, updating counts or aggregates as elements enter and leave.
- Use fixed-size windows for sums, averages, and distinct-element constraints; use variable-size windows when a condition becomes valid or invalid.
- Track character frequencies for replacement, permutation, and minimum-cover windows.
- Maintain monotonic deques when a window needs its maximum or minimum in constant amortized time.
- **Examples:** Maximum Average Subarray I, Minimum Size Subarray Sum, Longest Repeating Character Replacement, Minimum Window Substring, Sliding Window Maximum, Sliding Window Median.

### Stacks, queues, and monotonic structures

- Use a stack for nested delimiters, expression evaluation, undo-like histories, and simulation.
- Use a **monotonic stack** to find next greater elements, spans, discounts, visible people, or the smallest result after removals.
- Use a queue or deque for order-preserving processing, recent-call windows, and breadth-first traversal.
- Use two stacks to implement a queue; use a stack to implement a minimum-tracking stack.
- **Examples:** Daily Temperatures, Basic Calculator, Online Stock Span, Remove K Digits, Asteroid Collision, Number of Recent Calls.

### Linked lists and pointer manipulation

- Traverse and update links for deletion, insertion, and reversal, with explicit handling of head changes.
- Use slow/fast pointers to find a middle node or detect a cycle; align pointers or use a cycle-entry reset to find shared nodes and cycle starts.
- Use a dummy node to simplify edge cases, and split/reconnect lists for reordering, palindrome checks, and k-group reversal.
- Merge sorted lists pairwise or with a priority queue; use merge sort to sort a list without array indexing.
- **Examples:** Reverse Linked List II, Linked List Cycle II, Reorder List, Remove Nth Node From End, Merge k Sorted Lists.

### Binary search and ordered data

- Search a sorted range by repeatedly discarding half the candidates; adapt boundary updates for insertion positions, first/last occurrences, peaks, and rotated arrays.
- Search the **answer space** when feasibility is monotonic, such as minimum processing speed or integer square root.
- Use sorted interval starts/ends and binary search to find matching or neighboring intervals.
- **Examples:** Find First and Last Position, Search in Rotated Sorted Array, Koko Eating Bananas, Find Right Interval, Find K Closest Elements.

### Intervals and greedy decisions

- Sort intervals, then merge overlaps or insert a new interval while preserving order.
- Use earliest-finish ordering to determine whether meetings can fit without overlap.
- Make local choices when the problem's ordering or invariant proves they lead to a valid global result.
- **Examples:** Merge Intervals, Insert Interval, Meeting Rooms, Relative Sort Array.

### Recursion and backtracking

- Build a partial choice, recurse, then undo the choice (choose, explore, unchoose).
- Track a start index to avoid duplicate combinations, and sort or skip equal values to avoid repeated outputs.
- Use constraint checks to prune invalid branches in arrangement and board-placement problems.
- Model subsets, permutations, combinations, sum constraints, phone-digit choices, and word paths as search trees.
- **Examples:** Subsets, Permutations II, Combination Sum II, N-Queens, Word Search.

### Trees, graphs, and grid traversal

- Use **DFS** for recursive tree traversals, path construction, subtree comparisons, and aggregate values such as depth, diameter, or maximum path sum.
- Use **BFS** with a queue for level-order traversal and shortest-step spread across a grid.
- Mark visited nodes or cells to prevent repeated work in connected components, path search, and island counting.
- Represent graph connections with adjacency lists or an adjacency matrix; use visited tracking when traversing or cloning a graph.
- Count connected components by starting a traversal from each unvisited node. For an undirected network, this identifies the separate groups that need to be connected.
- Use **disjoint set union (Union-Find)** to maintain components as edges are processed. Find roots with path compression, and join smaller components under larger ones with union by size. A successful union reduces the component count by one.
- Check feasibility before reconnecting a network: fewer than `n - 1` cables cannot connect `n` computers. When enough cables exist, connecting `c` components takes `c - 1` cable moves.
- Apply tree-specific ordering and bounds for BST search, validation, deletion, and lowest common ancestor.
- **Examples:** Number of Islands, Max Area of Island, Clone Graph, Rotting Oranges, Find if Path Exists in Graph, Number of Provinces, Number of Operations to Make Network Connected, Binary Tree Zigzag Level Order, Validate BST, Lowest Common Ancestor.

### Heaps, priority queues, and top-k selection

- Keep only the best `k` candidates with a bounded heap, or use a heap to repeatedly retrieve the next smallest/largest item.
- Combine sorted inputs incrementally by placing each list's current head in a min-heap.
- Use two heaps to maintain a running median; use indexed/lazy deletion when a sliding window needs removals from a heap.
- Use a trie or custom ordering when the ranking rule includes lexicographic tie-breaking.
- **Examples:** Kth Largest Element, Find Median from Data Stream, K Pairs with Smallest Sums, Smallest Range Covering Elements from K Lists, Top K Frequent Elements.

### Trie and prefix search

- Store characters along root-to-node paths for prefix lookup and dictionary membership.
- Mark complete words at terminal nodes; use recursive search when a pattern includes wildcard characters.
- **Examples:** Implement Trie, Design Add and Search Words, Longest Common Prefix with Trie, Word Search II.

### Basic dynamic programming and state reuse

- Express a problem as smaller overlapping states and reuse previously computed results instead of repeating work.
- Practice a recurrence with iterative state updates for Fibonacci, and recognize where memoization or tabulation can apply.
- **Example:** Fibonacci Number.

## Practice progression

The folder sequence reflects a broad progression: basic arrays and strings, lookup and prefix techniques, windows and stacks, linked lists, search and intervals, recursive combinations, then trees, heaps, tries, and graph/grid traversal. The latest graph practice extends traversal into connected-component counting and Union-Find for network connectivity. These patterns often combine: for example, a sliding window can use a frequency map, and graph traversal uses a queue or recursion plus a visited set.

## Languages and running solutions

Solutions are written in **Python** and **Java**. Many files are standalone LeetCode-style implementations, so class and method names follow the original problem format.

For Python:

```bash
python "Day 1/1-runningSum.py"
```

For Java, compile and run from the relevant directory (the class name is in the source file):

```bash
javac FileName.java
java ClassName
```

## Notes

- This is a personal learning and interview-preparation repository.
- The pattern guide summarizes techniques represented by the solutions; individual implementations may use different variants of a pattern.
- The pattern guide reflects the solutions currently present through Day 57; new practice can be added to the relevant sections as the journey continues.
