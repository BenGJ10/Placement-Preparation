# Overview of 2D DP

> **TL;DR:** The state consists of **two** numbers, usually row and column. In grid problems, you come from above or from the left, so you fill the table row by row. First row and first column are the base case. Typical: paths, minimum sum, largest square, falling path. If each cell needs only the previous row, **one row** is enough as memory.

---

## 1. Counting Paths

*From the top left to the bottom right, only right and down. How many ways?*

Into each cell, you come either from above or from the left:

> dp[r][c] = dp[r − 1][c] + dp[r][c − 1]

![Each cell is the sum of the one above and the one on the left](diagrams/grid-paths.svg)

<sub>Editable source: [`grid-paths.drawio`](diagrams/grid-paths.drawio)</sub>

```cpp
int uniquePaths(int m, int n) {
    vector<vector<int>> dp(m, vector<int>(n, 1));       // first row and column: 1 way
    for (int r = 1; r < m; r++)
        for (int c = 1; c < n; c++) dp[r][c] = dp[r - 1][c] + dp[r][c - 1];
    return dp[m - 1][n - 1];
}
```

**With mathematics:** there are m − 1 steps down and n − 1 to the right, in any order. That's C(m + n − 2, m − 1). It's nice if you mention it.

**With obstacles:** a blocked cell gets 0. With one row as memory:

```cpp
int pathsWithObstacles(const vector<vector<int>>& g) {  // 1 = obstacle
    vector<long long> dp(g[0].size(), 0);
    dp[0] = 1;
    for (auto& row : g)
        for (int c = 0; c < row.size(); c++) {
            if (row[c]) dp[c] = 0;
            else if (c > 0) dp[c] += dp[c - 1];         // from above + from the left
        }
    return dp.back();
}
```

```cpp
cout << uniquePaths(3, 7) << " " << pathsWithObstacles({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}) << "\n";
```

```text
28 2
```

**Why does one row work?** Before it's overwritten, `dp[c]` still contains the value from the row **above**. `dp[c - 1]` already contains the new value from the **left**. Exactly these two are needed.

---

## 2. Minimum Path Sum

The same with `min` instead of `+`:

```cpp
int minPathSum(const vector<vector<int>>& g) {
    int m = g.size(), n = g[0].size();
    vector<vector<int>> dp(m, vector<int>(n));
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) {
            if (r == 0 && c == 0) { dp[r][c] = g[r][c]; continue; }
            int up   = r > 0 ? dp[r - 1][c] : INT_MAX;
            int left = c > 0 ? dp[r][c - 1] : INT_MAX;
            dp[r][c] = g[r][c] + min(up, left);
        }
    return dp[m - 1][n - 1];
}
```

![The costs and the finished table](diagrams/min-path-sum.svg)

<sub>Editable source: [`min-path-sum.drawio`](diagrams/min-path-sum.drawio)</sub>

```cpp
cout << minPathSum({{1, 3, 1}, {1, 5, 1}, {4, 2, 1}}) << "\n";
```

```text
7
```

**Why not greedy?** The cheaper neighbour can lead into an expensive area. **Why not Dijkstra?** It would work, but only two directions are allowed, so there are no cycles, and one pass is enough. If all **four** directions were permitted, you would need [Dijkstra](../Graphs/Dijkstra%20and%20Bellman%20Ford's%20Algos.md), because there would be no fixed order.

---

## 3. Triangle and Falling Paths

*In a triangle of numbers, from the top to the bottom with the smallest sum.* From the **bottom upwards**, it's simplest: no edges have to be checked, and the answer is at the top:

```cpp
int minimumTotal(vector<vector<int>> t) {
    for (int r = (int)t.size() - 2; r >= 0; r--)
        for (int c = 0; c <= r; c++)
            t[r][c] += min(t[r + 1][c], t[r + 1][c + 1]);
    return t[0][0];
}
```

With *Falling Path Sum*, there are three predecessors (diagonally left, above, diagonally right) and any column as the start and end.

---

## 4. The Largest Square of Ones

`dp[r][c]` = side length of the largest square whose **bottom right corner** is here. It is limited by the smallest of its three neighbours:

> dp[r][c] = 1 + min(above, left, diagonal)

![The smallest of the three neighbours limits the square](diagrams/maximal-square.svg)

<sub>Editable source: [`maximal-square.drawio`](diagrams/maximal-square.drawio)</sub>

```cpp
int maximalSquare(const vector<string>& g) {
    int m = g.size(), n = g[0].size(), side = 0;
    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));       // additional edge of zeros
    for (int r = 1; r <= m; r++)
        for (int c = 1; c <= n; c++)
            if (g[r - 1][c - 1] == '1') {
                dp[r][c] = 1 + min({dp[r - 1][c], dp[r][c - 1], dp[r - 1][c - 1]});
                side = max(side, dp[r][c]);
            }
    return side * side;
}
```

```cpp
cout << maximalSquare({"10100", "10111", "11111", "10010"}) << "\n";
```

```text
4
```

**Why the minimum?** For a square with side 3, all three neighbours need a square with at least side 2. If one is smaller, a 1 is missing somewhere.

**The number of all squares** is the sum of all entries of dp, since each entry k stands for k squares (of size 1 to k) ending here.

The additional row and column of zeros saves all the special cases for the edge. This trick is worthwhile in almost every 2D DP.

---

## 5. Backwards: Dungeon Game

*A knight goes from the top left to the bottom right. Rooms cost or give health. It must never fall below 1. How much does he need at the beginning?*

From the front, it doesn't work, because you would need to know both the current health and the lowest value so far. From **behind**, one number is enough: `dp[r][c]` = how much he needs when entering this room.

```cpp
int calculateMinimumHP(const vector<vector<int>>& d) {
    int m = d.size(), n = d[0].size();
    vector<vector<int>> need(m + 1, vector<int>(n + 1, INT_MAX));
    need[m][n - 1] = need[m - 1][n] = 1;                        // 1 must be left after the target
    for (int r = m - 1; r >= 0; r--)
        for (int c = n - 1; c >= 0; c--)
            need[r][c] = max(1, min(need[r + 1][c], need[r][c + 1]) - d[r][c]);
    return need[0][0];
}
```

> If a DP seems to need two pieces of information, try the opposite direction.

---

## 6. Two People at the Same Time: Cherry Pickup

*Two robots start in the top left and top right corners and go down one row at a time. Together, collect as much as possible.*

One after the other would be wrong, because the first one doesn't know what the second needs. Since both are always in the same row, **(row, column 1, column 2)** is sufficient as the state:

```cpp
int cherryPickup(const vector<vector<int>>& g) {
    int m = g.size(), n = g[0].size();
    vector<vector<int>> dp(n, vector<int>(n, -1));              // -1: not reachable
    dp[0][n - 1] = g[0][0] + g[0][n - 1];
    for (int r = 1; r < m; r++) {
        vector<vector<int>> next(n, vector<int>(n, -1));
        for (int a = 0; a < n; a++)
            for (int b = 0; b < n; b++) {
                if (dp[a][b] < 0) continue;
                for (int x = max(0, a - 1); x <= min(n - 1, a + 1); x++)
                    for (int y = max(0, b - 1); y <= min(n - 1, b + 1); y++) {
                        int gain = g[r][x] + (x != y ? g[r][y] : 0);    // same cell only once
                        next[x][y] = max(next[x][y], dp[a][b] + gain);
                    }
            }
        dp = next;
    }
    int best = 0;
    for (auto& row : dp) for (int v : row) best = max(best, v);
    return best;
}
```

O(rows · n² · 9).

---

## 7. Overview

| Problem | Predecessors | Operation |
|---|---|---|
| Number of paths | Above, left | + |
| Minimum sum | Above, left | min |
| Falling path | Three above | min |
| Square of ones | Above, left, diagonal | min + 1 |
| Dungeon | Below, right (backwards) | min, then max(1, …) |
| Two people | 9 combinations | max |

For two strings, the table also has two dimensions, but with a different meaning → [DP on Strings](DP%20on%20Strings.md).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Reading outside the grid | Additional row and column |
| First cell treated like the others | It has no predecessors |
| Overwriting the diagonal value in the version with one row | Save it in a variable |
| DP with movement in four directions | There is no order. BFS or Dijkstra |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium |
| 63 | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium |
| 120 | [Triangle](https://leetcode.com/problems/triangle/) | Medium |
| 221 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium |
| 576 | [Out of Boundary Paths](https://leetcode.com/problems/out-of-boundary-paths/) | Medium |
| 931 | [Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/) | Medium |
| 1277 | [Count Square Submatrices with All Ones](https://leetcode.com/problems/count-square-submatrices-with-all-ones/) | Medium |
| 85 | [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard |
| 174 | [Dungeon Game](https://leetcode.com/problems/dungeon-game/) | Hard |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard |
| 1463 | [Cherry Pickup II](https://leetcode.com/problems/cherry-pickup-ii/) | Hard |

---

## Key Takeaways

- State = (row, column). Fill row by row.

- First row and column as base cases, or an additional edge.

- One row is enough if only the previous one is needed.

- If two pieces of information seem necessary, calculate backwards.

---

## Test yourself

<details>
<summary>1. Why is one row of memory enough for Unique Paths?</summary>

The old value dp[c] is the one from above, and dp[c − 1] is already the new one from the left. Nothing else is needed.
</details>

<details>
<summary>2. What does dp[r][c] mean for the largest square?</summary>

The side length of the largest square of ones whose bottom right corner is at this cell.
</details>

<details>
<summary>3. Why does grid DP not work if you may walk in all four directions?</summary>

There is no order in which all predecessors are finished. You need BFS or Dijkstra.
</details>

<details>
<summary>4. Why is Dungeon Game calculated from the end?</summary>

From behind, one number is sufficient: the health necessary when entering. From the front, you would need two pieces of information.
</details>

<details>
<summary>5. What is the formula for the number of paths in an m × n grid?</summary>

C(m + n − 2, m − 1).
</details>

---

[← Prev: Overview of 1D DP](Overview%20of%201D%20DP.md) · [Subject index](../README.md) · [Next: DP on Subsequences →](DP%20on%20Subsequences.md)
