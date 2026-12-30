# Partition DP (Interval DP)

> **TL;DR:** The state is a **range** [i, j]. You try every place k at which the range can be divided (or every element that is treated **last**), and combine both halves. O(n²) ranges × O(n) places = **O(n³)**, so for n ≤ about 500. The table is filled by **length**: short ranges first. Classics: matrix chain, burst balloons, cutting sticks.

---

## 1. How Do I Recognize It?

- The order of operations influences the cost, but not the arrangement of the elements.
- After one step, **two independent ranges** remain, or two neighbours become one.
- n is small (100 to 500).

---

## 2. Matrix Chain Multiplication

*The result of A · B · C is always the same, but the effort isn't.* A (10 × 30), B (30 × 5), C (5 × 60):

| Bracketing | Multiplications |
|---|---|
| (A · B) · C | 10·30·5 + 10·5·60 = 1,500 + 3,000 = **4,500** |
| A · (B · C) | 30·5·60 + 10·30·60 = 9,000 + 18,000 = **27,000** |

Which multiplication comes **last**? It divides the chain at place k into two independent parts:

> dp[i][j] = min over k of dp[i][k] + dp[k+1][j] + rows(i) · columns(k) · columns(j)

![The last multiplication divides the chain into two parts](diagrams/matrix-chain.svg)

<sub>Editable source: [`matrix-chain.drawio`](diagrams/matrix-chain.drawio)</sub>

```cpp
int solveChain(const vector<int>& d, int i, int j, vector<vector<int>>& memo) {
    if (i == j) return 0;                               // a single matrix costs nothing
    int& best = memo[i][j];
    if (best != -1) return best;
    best = INT_MAX;
    for (int k = i; k < j; k++)
        best = min(best, solveChain(d, i, k, memo) + solveChain(d, k + 1, j, memo)
                         + d[i - 1] * d[k] * d[j]);
    return best;
}
int matrixChain(const vector<int>& d) {                 // matrix i has the size d[i-1] x d[i]
    int n = d.size();
    vector<vector<int>> memo(n, vector<int>(n, -1));
    return solveChain(d, 1, n - 1, memo);
}
```

```cpp
cout << matrixChain({10, 30, 5, 60}) << " " << matrixChain({40, 20, 30, 10, 30}) << "\n";
```

```text
4500 26000
```

---

## 3. The Template and the Order

As a table, dp[i][j] needs all shorter ranges within [i, j]. So go by **length**:

![The table is filled diagonally: first length 1, then 2, then 3](diagrams/interval-order.svg)

<sub>Editable source: [`interval-order.drawio`](diagrams/interval-order.drawio)</sub>

```cpp
for (int len = 2; len <= n; len++)              // first short ranges
    for (int i = 0; i + len - 1 < n; i++) {
        int j = i + len - 1;
        dp[i][j] = INF;
        for (int k = i; k < j; k++)             // every place for dividing
            dp[i][j] = min(dp[i][j], dp[i][k] + dp[k + 1][j] + cost(i, k, j));
    }
```

Two loops with i **backwards** and j forwards work as well. With memoization, you don't have to think about the order at all. In interviews, that's usually the safer way.

---

## 4. Cutting a Stick

*A stick of length 7 must be cut at the places 1, 3, 4 and 5. Each cut costs the current length of the piece. In which order is it cheapest?*

Add the ends 0 and 7 and sort. `dp[i][j]` = cost for the piece between cut i and cut j. The **first** cut in this piece divides it into two independent ones:

```cpp
int minCost(int n, vector<int> cuts) {
    cuts.push_back(0);
    cuts.push_back(n);
    sort(cuts.begin(), cuts.end());
    int m = cuts.size();
    vector<vector<int>> dp(m, vector<int>(m, 0));               // neighbours: nothing to cut
    for (int len = 2; len < m; len++)
        for (int i = 0; i + len < m; i++) {
            int j = i + len;
            dp[i][j] = INT_MAX;
            for (int k = i + 1; k < j; k++)
                dp[i][j] = min(dp[i][j], dp[i][k] + dp[k][j] + cuts[j] - cuts[i]);
        }
    return dp[0][m - 1];
}
```

```cpp
cout << minCost(7, {1, 3, 4, 5}) << "\n";
```

```text
16
```

---

## 5. Burst Balloons: What Comes Last?

*Bursting balloon i brings a[left] · a[i] · a[right], where left and right are the current neighbours. Maximum?* {3, 1, 5, 8} → 167

Thinking of the **first** one fails: afterwards, the two sides become neighbours and influence each other. The trick is to ask which one is burst **last** in the range. Then the edges are still standing, and both sides are independent:

![If k is last, its neighbours are the edges of the range](diagrams/burst-balloons.svg)

<sub>Editable source: [`burst-balloons.drawio`](diagrams/burst-balloons.drawio)</sub>

```cpp
int maxCoins(const vector<int>& balloons) {
    vector<int> a = {1};                                        // additional edges with value 1
    a.insert(a.end(), balloons.begin(), balloons.end());
    a.push_back(1);
    int n = a.size();
    vector<vector<int>> dp(n, vector<int>(n, 0));               // dp[l][r]: strictly between
    for (int len = 2; len < n; len++)
        for (int l = 0; l + len < n; l++) {
            int r = l + len;
            for (int k = l + 1; k < r; k++)                     // k is burst last
                dp[l][r] = max(dp[l][r], dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
        }
    return dp[0][n - 1];
}
```

```cpp
cout << maxCoins({3, 1, 5, 8}) << "\n";
```

```text
167
```

> **If the parts influence each other, ask for the last step instead of the first.**

---

## 6. Boolean Expressions

*T|F&T: how many ways are there to set brackets so that the result is true?* Divide at every operator. For each part, count both the ways for true and for false:

```cpp
pair<long long, long long> evaluate(const string& s, int i, int j,
                                    map<pair<int, int>, pair<long long, long long>>& memo) {
    if (i == j) return {s[i] == 'T', s[i] == 'F'};      // (true, false)
    if (memo.count({i, j})) return memo[{i, j}];
    long long yes = 0, no = 0;
    for (int k = i + 1; k < j; k += 2) {                // operators are at the odd positions
        auto [lt, lf] = evaluate(s, i, k - 1, memo);
        auto [rt, rf] = evaluate(s, k + 1, j, memo);
        long long all = (lt + lf) * (rt + rf), t;
        if (s[k] == '&') t = lt * rt;
        else if (s[k] == '|') t = all - lf * rf;
        else t = lt * rf + lf * rt;                     // ^ (xor)
        yes += t;
        no += all - t;
    }
    return memo[{i, j}] = {yes, no};
}
```

---

## 7. Dividing from the Front

Sometimes you divide the array into pieces from left to right. Then one index is enough: `dp[i]` = best for the first i elements. Try every **last piece**:

*Divide the array into pieces of length at most k. Each element becomes the maximum of its piece. Largest sum?*

```cpp
int maxSumAfterPartitioning(const vector<int>& a, int k) {
    vector<int> dp(a.size() + 1, 0);
    for (int i = 1; i <= a.size(); i++) {
        int biggest = 0;
        for (int len = 1; len <= min(k, i); len++) {
            biggest = max(biggest, a[i - len]);         // the last piece grows to the left
            dp[i] = max(dp[i], dp[i - len] + biggest * len);
        }
    }
    return dp[a.size()];
}
```

O(n · k). *Palindrome Partitioning II* and *Word Break* also belong here. *Split Array Largest Sum* works too, but [binary search on the answer](../Searching%20Algorithms/Binary%20Search%20on%20Answer.md) is faster.

---

## 8. Which Kind?

| | State | Time | Examples |
|---|---|---|---|
| Range, divide at k | `dp[i][j]` | O(n³) | Matrix chain, stick, balloons, Boolean |
| From the front, last piece | `dp[i]` | O(n²) or O(n · k) | Word break, palindrome cuts |
| Exactly m pieces | `dp[i][m]` | O(n² · m) | Split Array, Paint House |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Looping over i and j in ascending order | By length, or i backwards |
| Balloons: "which first?" | "Which last?" |
| Forgetting the ends for the stick | Add 0 and n, and sort |
| k from i to j for matrices | k < j, otherwise one part is empty |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 241 | [Different Ways to Add Parentheses](https://leetcode.com/problems/different-ways-to-add-parentheses/) | Medium |
| 375 | [Guess Number Higher or Lower II](https://leetcode.com/problems/guess-number-higher-or-lower-ii/) | Medium |
| 877 | [Stone Game](https://leetcode.com/problems/stone-game/) | Medium |
| 1039 | [Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/) | Medium |
| 1043 | [Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/) | Medium |
| 1130 | [Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/) | Medium |
| 132 | [Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/) | Hard |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard |
| 546 | [Remove Boxes](https://leetcode.com/problems/remove-boxes/) | Hard |
| 664 | [Strange Printer](https://leetcode.com/problems/strange-printer/) | Hard |
| 1000 | [Minimum Cost to Merge Stones](https://leetcode.com/problems/minimum-cost-to-merge-stones/) | Hard |
| 1547 | [Minimum Cost to Cut a Stick](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/) | Hard |

---

## Key Takeaways

- State = range, try every place k.

- Fill by length: short ranges first.

- If parts influence each other, ask for the **last** step.

- O(n³), so n must be small.

---

## Test yourself

<details>
<summary>1. In which order do you fill the table with interval DP?</summary>

By increasing length of the range, because dp[i][j] needs all shorter ranges within it.
</details>

<details>
<summary>2. Why do you ask for the last balloon in Burst Balloons?</summary>

Because then the edges are still standing and both sides are independent of each other.
</details>

<details>
<summary>3. What is the complexity of matrix chain multiplication?</summary>

O(n³) time and O(n²) memory.
</details>

<details>
<summary>4. What does the multiplication of a p × q with a q × r matrix cost?</summary>

p · q · r multiplications.
</details>

<details>
<summary>5. When is one index sufficient instead of two?</summary>

When you divide from left to right, and only the end of the part already processed matters.
</details>

---

[← Prev: DP on Stocks](DP%20on%20Stocks.md) · [Subject index](../README.md) · [Next: DP on Trees and Bitmasks →](DP%20on%20Trees%20and%20Bitmasks.md)
