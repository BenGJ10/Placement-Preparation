# Data Structures and Algorithms

From complexity to dynamic programming, organized by **pattern**. Every lesson explains the idea with a picture, develops the code from the simple to the fast version, states time and memory, and ends with LeetCode problems and self-test questions.

The code is **C++**, because it is the shortest to write in a coding round. Every program in these lessons was compiled and tested, and the outputs shown are real.

**New to the subject?** Read the sections in order. **Short on time?** Start with the lessons marked ⭐. **Stuck on a problem?** Start with the two guides: [array problems](Arrays/How%20to%20solve%20Array%20problems%20based%20on%20these%20patterns.md) and [graph problems](Graphs/How%20to%20identify%20and%20solve%20Graph%20problems.md).

**More practice:** the companion repository [LeetCode 250 Explanations](https://github.com/BenGJ10/LeetCode-250-Explanations) explains the solutions to more than 250 problems.

![Decision tree: which array pattern fits?](Arrays/diagrams/array-decision.svg)

---

## Which pattern do I need?

| The task says… | Look at |
|---|---|
| Sorted array, find something | [Binary Search](Searching%20Algorithms/Binary%20Search.md), [Two Pointers](Arrays/Two%20Pointers%20Patterns.md) |
| Longest or shortest contiguous part | [Sliding Window](Arrays/Sliding%20Window%20Patterns.md) |
| Sum of a range, subarray with sum k | [Prefix Sum](Arrays/Prefix%20Sum%20Patterns.md) |
| "Have I seen this before?" | [Hashing](Strings%20and%20Hashing/Hashing.md) |
| "Smallest maximum", "largest minimum" | [Binary Search on Answer](Searching%20Algorithms/Binary%20Search%20on%20Answer.md) |
| Next larger or smaller element | [Monotonic Stack](Stacks%20and%20Queues/Monotonic%20Stack.md) |
| k largest, most frequent, closest | [Heap](Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md) |
| Meetings, bookings, ranges of time | [Intervals](Heaps%20and%20Greedy/Intervals.md) |
| All combinations or arrangements | [Backtracking](Recursion/Understand%20Backtracking.md) |
| Number of ways, minimum cost, "is it possible?" | [Dynamic Programming](Dynamic%20Programming/Introduction%20to%20DP.md) |
| Fewest steps from A to B | [BFS](Graphs/Breadth%20First%20Search.md) |
| Prerequisites, order of tasks | [Topological Sort](Graphs/Topological%20Sort.md) |
| Words with the same beginning | [Trie](Trees/Trie.md) |

And from the size of the input you can tell which complexity is allowed:

| n up to | Fast enough | Typical |
|--:|---|---|
| 12 | O(n!) | Permutations |
| 20 | O(2ⁿ · n) | Bitmasks, subsets |
| 500 | O(n³) | Partition DP, Floyd–Warshall |
| 5,000 | O(n²) | 2D DP |
| 10⁵ to 10⁶ | O(n log n) | Sorting, heaps, trees |
| 10⁷ and more | O(n), O(log n) | Two pointers, binary search |

---

## Lessons

### 1. Basics

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Time and Space Complexity](Basics/Time%20and%20Space%20Complexity.md) ⭐ | State the complexity of any loop or recursion, and estimate from n which one is allowed |
| 2 | [CPP STL for Interviews](Basics/CPP%20STL%20for%20Interviews.md) ⭐ | Choose the right container and write comparators without mistakes |
| 3 | [Bit Manipulation](Basics/Bit%20Manipulation.md) | Check, set and count bits, and use XOR and bitmasks |

### 2. Arrays

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 4 | [Two Pointers Patterns](Arrays/Two%20Pointers%20Patterns.md) ⭐ | Solve pairs, triples, partitioning and trapping rain water in O(n) |
| 5 | [Sliding Window Patterns](Arrays/Sliding%20Window%20Patterns.md) ⭐ | Find the longest or shortest part with a condition |
| 6 | [Prefix Sum Patterns](Arrays/Prefix%20Sum%20Patterns.md) ⭐ | Answer range sums in O(1) and count subarrays with a hash map |
| 7 | [Difference Array](Arrays/Difference%20Array.md) | Carry out many range updates with two changes each |
| 8 | [Kadane and Classic Array Algorithms](Arrays/Kadane%20and%20Classic%20Array%20Algorithms.md) ⭐ | Use Kadane, majority vote, next permutation, cyclic placement and matrix tricks |
| 9 | [How to solve Array problems based on these patterns](Arrays/How%20to%20solve%20Array%20problems%20based%20on%20these%20patterns.md) ⭐ | Recognize the pattern from the text of the task |

### 3. Strings and Hashing

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 10 | [Hashing](Strings%20and%20Hashing/Hashing.md) ⭐ | Explain collisions and rehashing, and replace a loop with a lookup |
| 11 | [String Pattern Matching](Strings%20and%20Hashing/String%20Pattern%20Matching.md) | Find a pattern in O(n + m) with KMP, Z or Rabin–Karp |

### 4. Searching Algorithms

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 12 | [Binary Search](Searching%20Algorithms/Binary%20Search.md) ⭐ | Write it without errors, including bounds and rotated arrays |
| 13 | [Binary Search on Answer](Searching%20Algorithms/Binary%20Search%20on%20Answer.md) ⭐ | Search the range of possible answers (Koko, book allocation, aggressive cows) |

### 5. Sorting Algorithms

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 14 | [Sorting Overview](Sorting%20Algorithms/Sorting%20Overview.md) ⭐ | Compare all methods and choose one with reasons |
| 15 | [Bubble Sort](Sorting%20Algorithms/Bubble%20Sort.md) | Explain passes, early stopping and inversions |
| 16 | [Selection Sort](Sorting%20Algorithms/Selection%20Sort.md) | Show why it isn't stable and when few swaps matter |
| 17 | [Insertion Sort](Sorting%20Algorithms/Insertion%20Sort.md) | Explain why libraries use it for small arrays |
| 18 | [Merge Sort](Sorting%20Algorithms/Merge%20Sort.md) ⭐ | Write it, count inversions, sort linked lists and huge files |
| 19 | [Quick Sort](Sorting%20Algorithms/Quick%20Sort.md) ⭐ | Partition in three ways, avoid the worst case, use quickselect |
| 20 | [Heap Sort](Sorting%20Algorithms/Heap%20Sort.md) ⭐ | Build a heap in O(n) and sort with O(1) memory |
| 21 | [Counting Sort](Sorting%20Algorithms/Counting%20Sort.md) | Sort a small range of values stably in O(n + k) |
| 22 | [Radix Sort](Sorting%20Algorithms/Radix%20Sort.md) | Sort numbers digit by digit |
| 23 | [Bucket Sort](Sorting%20Algorithms/Bucket%20Sort.md) | Use buckets by value and by frequency |

### 6. Recursion

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 24 | [Introduction to Recursion](Recursion/Introduction%20to%20Recursion.md) ⭐ | Write a recursion by trusting the smaller call, and state its cost |
| 25 | [Understand Backtracking](Recursion/Understand%20Backtracking.md) ⭐ | Generate subsets, permutations and combinations; solve N-Queens |
| 26 | [Recursion to Iteration](Recursion/Recursion%20to%20Iteration.md) | Replace any recursion with a loop or your own stack |

### 7. Linked Lists

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 27 | [Overview of Linked Lists](Linked%20Lists/Overview%20of%20Linked%20Lists.md) ⭐ | Use dummy nodes, fast and slow pointers, reversal, and build an LRU cache |
| 28 | [Linked Lists in CPP](Linked%20Lists/Linked%20Lists%20in%20CPP.md) | Handle pointers, references, `delete` and smart pointers safely |

### 8. Stacks and Queues

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 29 | [Stack](Stacks%20and%20Queues/Stack.md) ⭐ | Solve brackets, min stack, expressions and nested strings |
| 30 | [Queue and Deque](Stacks%20and%20Queues/Queue%20and%20Deque.md) | Build a circular queue and a queue from two stacks |
| 31 | [Monotonic Stack](Stacks%20and%20Queues/Monotonic%20Stack.md) ⭐ | Find the next larger or smaller element for all positions in O(n) |

### 9. Trees

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 32 | [Overview of Trees](Trees/Overview%20of%20Trees.md) ⭐ | Use the terms correctly and solve tree problems with one recipe |
| 33 | [Properties of Binary Trees](Trees/Properties%20of%20Binary%20Trees.md) | Derive the formulas and recognize full, complete and balanced trees |
| 34 | [Tree Traversals (Recursive and Iterative)](Trees/Tree%20Traversals%20%28Recursive%20and%20Iterative%29.md) ⭐ | Write all four orders with and without recursion |
| 35 | [Binary Search Trees (BST)](Trees/Binary%20Search%20Trees%20%28BST%29.md) ⭐ | Search, insert, delete, validate and find the k-th smallest |
| 36 | [Problems on Binary Trees](Trees/Problems%20on%20Binary%20Trees.md) ⭐ | Solve diameter, path sums and lowest common ancestor in one pass |
| 37 | [Tree Views and Advanced Patterns](Trees/Tree%20Views%20and%20Advanced%20Patterns.md) | Handle views, distance k, building and serializing |
| 38 | [Balanced Trees (AVL and Red-Black)](Trees/Balanced%20Trees%20%28AVL%20and%20Red-Black%29.md) | Explain rotations and compare AVL with red-black |
| 39 | [Trie](Trees/Trie.md) ⭐ | Find words by their beginning; solve Word Search II |
| 40 | [Segment Tree and Fenwick Tree](Trees/Segment%20Tree%20and%20Fenwick%20Tree.md) | Combine range queries with updates in O(log n) |

### 10. Heaps and Greedy

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 41 | [Heap and Priority Queue](Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md) ⭐ | Use top k, k-way merge and two heaps for the median |
| 42 | [Greedy Algorithms](Heaps%20and%20Greedy/Greedy%20Algorithms.md) ⭐ | Justify a greedy choice, or find the counterexample |
| 43 | [Intervals](Heaps%20and%20Greedy/Intervals.md) ⭐ | Merge, insert and select intervals; count rooms |

### 11. Graphs

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 44 | [Introduction to Graphs](Graphs/Introduction%20to%20Graphs.md) ⭐ | Store a graph, find components, and test whether it is bipartite |
| 45 | [Breadth First Search](Graphs/Breadth%20First%20Search.md) ⭐ | Find shortest paths without weights, also from several sources |
| 46 | [Depth First Search](Graphs/Depth%20First%20Search.md) ⭐ | Find islands and detect cycles in both kinds of graphs |
| 47 | [Topological Sort](Graphs/Topological%20Sort.md) ⭐ | Order tasks with dependencies using Kahn or DFS |
| 48 | [Shortest Path Algos](Graphs/Shortest%20Path%20Algos.md) | Choose the right algorithm from the weights |
| 49 | [Dijkstra and Bellman Ford's Algos](Graphs/Dijkstra%20and%20Bellman%20Ford%27s%20Algos.md) ⭐ | Write both and explain what negative weights change |
| 50 | [Floyd Warshall](Graphs/Floyd%20Warshall.md) | Calculate all pairs and explain the order of the loops |
| 51 | [Disjoint Set Union](Graphs/Disjoint%20Set%20Union.md) ⭐ | Merge groups in practically constant time |
| 52 | [Minimum Spanning Tree](Graphs/Minimum%20Spanning%20Tree.md) | Write Kruskal and Prim and explain why greedy works |
| 53 | [Bridges and Strongly Connected Components](Graphs/Bridges%20and%20Strongly%20Connected%20Components.md) | Find weak spots with one DFS, and groups with Kosaraju |
| 54 | [How to identify and solve Graph problems](Graphs/How%20to%20identify%20and%20solve%20Graph%20problems.md) ⭐ | Turn a text into nodes, edges and the right algorithm |

### 12. Dynamic Programming

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 55 | [Introduction to DP](Dynamic%20Programming/Introduction%20to%20DP.md) ⭐ | Recognize DP and follow five steps |
| 56 | [Recursion to Optimized DP](Dynamic%20Programming/Recursion%20to%20Optimized%20DP.md) ⭐ | Turn a recursion into memoization, a table, and one row |
| 57 | [Overview of 1D DP](Dynamic%20Programming/Overview%20of%201D%20DP.md) ⭐ | Solve coin change, decode ways and word break |
| 58 | [Overview of 2D DP](Dynamic%20Programming/Overview%20of%202D%20DP.md) ⭐ | Solve paths, minimum sums and largest squares |
| 59 | [DP on Subsequences](Dynamic%20Programming/DP%20on%20Subsequences.md) ⭐ | Recognize the knapsack in partition and target sum |
| 60 | [DP on Strings](Dynamic%20Programming/DP%20on%20Strings.md) ⭐ | Solve LCS, edit distance and palindromes |
| 61 | [Longest Increasing Subsequence](Dynamic%20Programming/Longest%20Increasing%20Subsequence.md) ⭐ | Write O(n²) and O(n log n), and spot LIS in disguise |
| 62 | [DP on Stocks](Dynamic%20Programming/DP%20on%20Stocks.md) | Solve all six stock problems with one state machine |
| 63 | [Partition DP](Dynamic%20Programming/Partition%20DP.md) | Solve matrix chain and burst balloons |
| 64 | [DP on Trees and Bitmasks](Dynamic%20Programming/DP%20on%20Trees%20and%20Bitmasks.md) | Use pairs of states on trees, and sets as states |

---

## Checklist

- [ ] I can state the time and memory of my solution before I write it
- [ ] I can write binary search with both bounds without an endless loop
- [ ] I can explain when a sliding window fails and prefix sums are needed
- [ ] I can write merge sort and quicksort and compare them
- [ ] I can reverse a linked list and find the start of a cycle, and prove why it works
- [ ] I can write inorder traversal without recursion
- [ ] I can delete a node with two children from a BST
- [ ] I can explain why the k largest elements need a min-heap
- [ ] I can justify a greedy choice with an exchange argument
- [ ] I can detect a cycle in a directed graph and explain the three colours
- [ ] I can write Dijkstra and explain what happens with negative weights
- [ ] I can turn a recursion into memoization and then into a table
- [ ] I can explain why the knapsack loop runs backwards
- [ ] I can recognize LCS, LIS and knapsack in disguise

---

## Diagrams

Every diagram is original. Each `.svg` has an editable `.drawio` file with the same name in the section's `diagrams/` folder. They are generated by the `dsa_*.py` files in [`tools/diagrams`](../tools/diagrams).

## Further reading

- **Introduction to Algorithms** (CLRS), Cormen, Leiserson, Rivest and Stein
- **Competitive Programmer's Handbook**, Antti Laaksonen ([free PDF](https://cses.fi/book/book.pdf))
- [GeeksforGeeks DSA Tutorial](https://www.geeksforgeeks.org/data-structures/)
- [NeetCode DSA Patterns](https://neetcode.io/)
- [LeetCode problems](https://leetcode.com/problemset/all/)
- [VisuAlgo](https://visualgo.net/), animations of the most important algorithms

---

[Back to the main guide](../README.md)
