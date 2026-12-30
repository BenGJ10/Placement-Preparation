# Understand Backtracking

> **TL;DR:** Backtracking tries out all possibilities systematically: **choose** something, **explore** further, **undo** the choice. It is a depth-first search through the tree of decisions. If you notice early that a path can't work, you cut it off (**pruning**). It solves subsets, permutations, combinations, N-Queens and Sudoku. Exponential, therefore only for small inputs.

---

## 1. The Idea

You are in a maze. At every junction, you choose a path. If it turns out to be a dead end, you go back to the last junction and take the next one. The crucial point is **going back**: afterwards, everything has to be as it was before.

```cpp
void backtrack(state) {
    if (finished) { save the solution; return; }
    for (each possible choice) {
        if (not allowed) continue;          // pruning
        make the choice;                    // 1. choose
        backtrack(next state);              // 2. explore
        undo the choice;                    // 3. undo
    }
}
```

Three questions lead to every solution: **What do I choose at each level? What are the options? When am I finished?**

---

## 2. Subsets

*All subsets of {1, 2, 3}.* For each element there are two options: in or out.

![Each path through the tree is one subset](diagrams/subsets-tree.svg)

<sub>Editable source: [`subsets-tree.drawio`](diagrams/subsets-tree.drawio)</sub>

```cpp
void subsets(const vector<int>& a, int start, vector<int>& current, vector<vector<int>>& out) {
    out.push_back(current);                              // every node is a solution
    for (int i = start; i < a.size(); i++) {
        current.push_back(a[i]);                         // choose
        subsets(a, i + 1, current, out);                 // only elements after it
        current.pop_back();                              // undo
    }
}
```

```cpp
vector<int> a = {1, 2, 3}, current;
vector<vector<int>> out;
subsets(a, 0, current, out);
for (auto& s : out) { cout << "{"; for (int x : s) cout << x; cout << "} "; }
cout << "\n";
```

```text
{} {1} {12} {123} {13} {2} {23} {3}
```

**What is `start` for?** It ensures that {1, 2} arises but not also {2, 1}. Since only later elements are taken, each subset appears once. There are 2ⁿ subsets, and the time is O(n · 2ⁿ).

---

## 3. Permutations

*All orders.* Now the order matters, so at each level, **all unused** elements are options:

```cpp
void permute(vector<int>& a, int pos, vector<vector<int>>& out) {
    if (pos == a.size()) { out.push_back(a); return; }
    for (int i = pos; i < a.size(); i++) {
        swap(a[pos], a[i]);                              // a[i] comes to this position
        permute(a, pos + 1, out);
        swap(a[pos], a[i]);                              // undo
    }
}
```

n! orders, O(n · n!) time. n = 10 is still possible (3.6 million), n = 13 isn't any more.

---

## 4. Combinations with a Sum

*Which combinations of {2, 3, 6, 7} have the sum 7? Each number may be used any number of times.*

```cpp
void combine(const vector<int>& a, int start, int rest,
             vector<int>& cur, vector<vector<int>>& out) {
    if (rest == 0) { out.push_back(cur); return; }
    for (int i = start; i < a.size(); i++) {
        if (a[i] > rest) break;                          // pruning: a is sorted
        cur.push_back(a[i]);
        combine(a, i, rest - a[i], cur, out);            // i and not i + 1: may be used again
        cur.pop_back();
    }
}
```

```cpp
vector<int> a = {2, 3, 6, 7}, cur;
vector<vector<int>> out;
combine(a, 0, 7, cur, out);
for (auto& s : out) { for (int x : s) cout << x << " "; cout << "| "; }
cout << "\n";
```

```text
2 2 3 | 7 |
```

**A single character decides:**

| Next call | Meaning |
|---|---|
| `i + 1` | Each element at most once |
| `i` | Any number of times |
| `0` with a "used" list | Order matters |

---

## 5. Duplicates in the Input

*Subsets of {1, 2, 2} without repetition.* Sort, and at **the same level** skip equal values:

```cpp
void uniqueSubsets(const vector<int>& a, int start,
                   vector<int>& cur, vector<vector<int>>& out) {
    out.push_back(cur);
    for (int i = start; i < a.size(); i++) {
        if (i > start && a[i] == a[i - 1]) continue;     // same value, same level
        cur.push_back(a[i]);
        uniqueSubsets(a, i + 1, cur, out);
        cur.pop_back();
    }
}
```

**Why `i > start` and not `i > 0`?** The first 2 may be followed by the second 2 at the *next* level ({2, 2} is a valid subset). Only two branches with the same value next to each other would be a repetition.

---

## 6. N-Queens

*Place n queens on an n × n board so that none attacks another.* In every row there is exactly one, so each level decides about a row. For fast checking, remember occupied columns and diagonals:

![A solution for four queens, and what the diagonals have in common](diagrams/n-queens.svg)

<sub>Editable source: [`n-queens.drawio`](diagrams/n-queens.drawio)</sub>

- Diagonal ↘: row − column is constant
- Diagonal ↙: row + column is constant

```cpp
int queens(int n, int row, vector<bool>& col, vector<bool>& d1, vector<bool>& d2) {
    if (row == n) return 1;
    int count = 0;
    for (int c = 0; c < n; c++) {
        if (col[c] || d1[row - c + n] || d2[row + c]) continue;          // attacked
        col[c] = d1[row - c + n] = d2[row + c] = true;
        count += queens(n, row + 1, col, d1, d2);
        col[c] = d1[row - c + n] = d2[row + c] = false;                  // undo
    }
    return count;
}
int totalQueens(int n) {
    vector<bool> col(n), d1(2 * n), d2(2 * n);
    return queens(n, 0, col, d1, d2);
}
```

```cpp
cout << totalQueens(4) << " " << totalQueens(8) << "\n";
```

```text
2 92
```

**What does pruning bring?** For n = 8, there are 8⁸ ≈ 16.8 million arrangements with one queen per row. Because hopeless ones are cut off immediately, only about 2,000 positions are visited.

**Sudoku** works in the same way: choice = digit for the next empty cell, allowed = not yet in the row, column and box.

---

## 7. Searching in a Grid

*Can the word be found in the grid of letters?* Mark the visited cell so that it isn't used twice, and restore it afterwards:

```cpp
bool find(vector<string>& g, const string& w, int r, int c, int k) {
    if (k == w.size()) return true;
    if (r < 0 || c < 0 || r >= g.size() || c >= g[0].size() || g[r][c] != w[k]) return false;
    char saved = g[r][c];
    g[r][c] = '#';                                                       // visited
    bool ok = find(g, w, r + 1, c, k + 1) || find(g, w, r - 1, c, k + 1)
           || find(g, w, r, c + 1, k + 1) || find(g, w, r, c - 1, k + 1);
    g[r][c] = saved;                                                     // undo
    return ok;
}
bool wordSearch(vector<string> g, const string& w) {
    for (int r = 0; r < g.size(); r++)
        for (int c = 0; c < g[0].size(); c++)
            if (find(g, w, r, c, 0)) return true;
    return false;
}
```

---

## 8. Backtracking or Dynamic Programming?

| | Backtracking | DP |
|---|---|---|
| Asked for | **All** solutions, or one concrete one | The **number**, the **best** value, yes/no |
| Same subproblems | Rarely | Often: store them |
| Effort | Exponential | Usually polynomial |
| n | ≤ about 20 | Up to thousands |

"Give me *all* combinations" → backtracking. "*How many* combinations are there?" → DP.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Forgetting to undo | Later solutions contain remains of earlier ones |
| Saving a reference to `current` | All results change together. Save a copy |
| `i + 1` and `i` mixed up | Elements are used too often or too rarely |
| Pruning too late | Unnecessary work. Check before the call |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium |
| 47 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium |
| 77 | [Combinations](https://leetcode.com/problems/combinations/) | Medium |
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium |
| 93 | [Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | Medium |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium |
| 37 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Hard |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard |

---

## Key Takeaways

- Choose, explore, undo.

- `i + 1`: once. `i`: any number of times. All unused ones: permutations.

- Duplicates: sort and skip equal values at the same level.

- Pruning early is what makes it fast.

---

## Test yourself

<details>
<summary>1. What are the three steps of backtracking?</summary>

Make a choice, explore further, undo the choice.
</details>

<details>
<summary>2. How many subsets and how many permutations does a set with n elements have?</summary>

2ⁿ subsets and n! permutations.
</details>

<details>
<summary>3. How do you avoid repetitions when the input contains duplicates?</summary>

Sort, and skip an element that equals its predecessor at the same level: `i > start && a[i] == a[i-1]`.
</details>

<details>
<summary>4. How do you recognize a diagonal in N-Queens?</summary>

On one kind, row − column is constant, on the other one row + column.
</details>

<details>
<summary>5. When do you use DP instead of backtracking?</summary>

When only the number or the best value is asked for and the same subproblems occur repeatedly.
</details>

---

[← Prev: Introduction to Recursion](Introduction%20to%20Recursion.md) · [Subject index](../README.md) · [Next: Recursion to Iteration →](Recursion%20to%20Iteration.md)
