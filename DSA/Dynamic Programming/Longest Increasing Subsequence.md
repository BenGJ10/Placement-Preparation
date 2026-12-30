# Longest Increasing Subsequence (LIS)

> **TL;DR:** `dp[i]` = longest increasing subsequence that **ends exactly at i**. Look at all smaller elements before it: O(n²). With **binary search**, it's O(n log n): maintain an array with the *smallest possible last element* for each length. Many problems become LIS after **sorting**: envelopes, chains of pairs, divisible subsets.

---

## 1. The Problem

{10, 9, 2, 5, 3, 7, 101, 18} → for example {2, 3, 7, 18}, length 4. The elements don't have to be next to each other, but the order must be kept.

---

## 2. O(n²): "Ending at i"

Which predecessor can come before a[i]? Any smaller one. Take the one with the longest sequence:

> dp[i] = 1 + max(dp[j]) for all j < i with a[j] < a[i]

![Each element extends the longest sequence of a smaller predecessor](diagrams/lis-dp.svg)

<sub>Editable source: [`lis-dp.drawio`](diagrams/lis-dp.drawio)</sub>

| i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| a[i] | 10 | 9 | 2 | 5 | 3 | 7 | 101 | 18 |
| dp[i] | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 4 |

```cpp
vector<int> lisSequence(const vector<int>& a) {
    int n = a.size(), last = 0;
    vector<int> dp(n, 1), parent(n, -1);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++)
            if (a[j] < a[i] && dp[j] + 1 > dp[i]) { dp[i] = dp[j] + 1; parent[i] = j; }
        if (dp[i] > dp[last]) last = i;                 // the end can be anywhere
    }
    vector<int> out;
    for (int i = last; i != -1; i = parent[i]) out.push_back(a[i]);
    reverse(out.begin(), out.end());
    return out;
}
```

```cpp
for (int x : lisSequence({10, 9, 2, 5, 3, 7, 101, 18})) cout << x << " ";
cout << "\n";
```

```text
2 5 7 101
```

**The answer is the maximum of all dp[i]**, not `dp[n-1]`.

---

## 3. O(n log n): Keep the Ends Small

`tail[k]` = the **smallest** last element of any increasing subsequence with length k + 1. The smaller the end, the easier it is to extend.

For each new x:

- larger than everything → append (a longer sequence is possible)
- otherwise → replace the first element ≥ x (the same length with a better end)

![tail is always sorted, so binary search is possible](diagrams/lis-tails.svg)

<sub>Editable source: [`lis-tails.drawio`](diagrams/lis-tails.drawio)</sub>

| x | tail |
|:-:|---|
| 10 | 10 |
| 9 | 9 |
| 2 | 2 |
| 5 | 2 5 |
| 3 | 2 3 |
| 7 | 2 3 7 |
| 101 | 2 3 7 101 |
| 18 | 2 3 7 18 |

```cpp
int lengthOfLIS(const vector<int>& a) {
    vector<int> tail;
    for (int x : a) {
        auto it = lower_bound(tail.begin(), tail.end(), x);     // first one >= x
        if (it == tail.end()) tail.push_back(x);
        else *it = x;
    }
    return tail.size();
}
```

> **Careful:** `tail` is **not** the subsequence itself. For {2, 5, 1}, `tail` becomes {1, 5}, but 1 comes after 5 in the array. Only the **length** is right.

**Equal elements allowed** (non-decreasing)? Then `upper_bound` instead of `lower_bound`.

---

## 4. Counting: How Many LIS Are There?

In addition to the length, count the ways:

```cpp
int findNumberOfLIS(const vector<int>& a) {
    int n = a.size(), longest = 0, total = 0;
    vector<int> len(n, 1), ways(n, 1);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (a[j] >= a[i]) continue;
            if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; ways[i] = ways[j]; }    // longer
            else if (len[j] + 1 == len[i]) ways[i] += ways[j];                      // equal
        }
        if (len[i] > longest) { longest = len[i]; total = ways[i]; }
        else if (len[i] == longest) total += ways[i];
    }
    return total;
}
```

The same scheme (length and number together) works for shortest paths as well.

---

## 5. Problems That Become LIS

### Bitonic sequence: first up, then down

LIS from the left + LIS from the right (backwards) − 1, since the peak is counted twice. *Minimum Number of Removals to Make Mountain Array* is n minus this.

### Russian doll envelopes

*An envelope fits into another if width and height are smaller.* Sort by width in **ascending** order, and for equal width by height in **descending** order. Then the LIS of the heights:

```cpp
int maxEnvelopes(vector<pair<int, int>> e) {
    sort(e.begin(), e.end(), [](auto& a, auto& b) {
        return a.first < b.first || (a.first == b.first && a.second > b.second);
    });
    vector<int> heights;
    for (auto& x : e) heights.push_back(x.second);
    return lengthOfLIS(heights);
}
```

**Why descending?** With equal width, no envelope fits into the other one. In descending order, two of them can never both be in an increasing subsequence.

![Descending heights for equal width prevent invalid pairs](diagrams/envelopes.svg)

<sub>Editable source: [`envelopes.drawio`](diagrams/envelopes.drawio)</sub>

### Largest divisible subset

Sort. If a[j] divides a[i] and everything before a[j] divides a[j], then everything also divides a[i]. So it's the O(n²) version with `a[i] % a[j] == 0` instead of `a[j] < a[i]`.

### Weighted intervals: Job Scheduling

*Jobs with start, end and profit, without overlapping. Maximum profit?* Without profit, it would be [greedy](../Heaps%20and%20Greedy/Greedy%20Algorithms.md). With profit: sort by end. For each job: leave it, or take it plus the best of everything that ends before its start (binary search):

```cpp
int jobScheduling(vector<array<int, 3>> jobs) {         // {end, start, profit}
    sort(jobs.begin(), jobs.end());
    vector<pair<int, int>> best = {{0, 0}};             // (end, maximum profit up to there)
    for (auto [end, start, profit] : jobs) {
        auto it = upper_bound(best.begin(), best.end(), make_pair(start, INT_MAX));
        int total = prev(it)->second + profit;
        if (total > best.back().second) best.push_back({end, total});
    }
    return best.back().second;
}
```

```cpp
cout << jobScheduling({{3, 1, 50}, {4, 2, 10}, {5, 3, 40}, {6, 3, 70}}) << "\n";
```

```text
120
```

### LIS and LCS

If all elements are different, LIS(a) = LCS(a, sorted a). A nice connection, but slower: O(n²).

---

## 6. Which Version?

| Situation | Version |
|---|---|
| n ≤ 5,000, or the sequence itself or the number is needed | O(n²) |
| n up to 10⁵, only the length | O(n log n) |
| Additional condition, such as "difference at most k" | [Segment tree](../Trees/Segment%20Tree%20and%20Fenwick%20Tree.md) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Returning `dp[n-1]` | Maximum over all i |
| Outputting `tail` as the solution | Only its length is right |
| `upper_bound` with strictly increasing | `lower_bound` |
| Envelopes: equal width with ascending height | Descending |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium |
| 334 | [Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence/) | Medium |
| 368 | [Largest Divisible Subset](https://leetcode.com/problems/largest-divisible-subset/) | Medium |
| 646 | [Maximum Length of Pair Chain](https://leetcode.com/problems/maximum-length-of-pair-chain/) | Medium |
| 673 | [Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence/) | Medium |
| 1027 | [Longest Arithmetic Subsequence](https://leetcode.com/problems/longest-arithmetic-subsequence/) | Medium |
| 1048 | [Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium |
| 354 | [Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | Hard |
| 1235 | [Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard |
| 1671 | [Minimum Number of Removals to Make Mountain Array](https://leetcode.com/problems/minimum-number-of-removals-to-make-mountain-array/) | Hard |
| 1964 | [Find the Longest Valid Obstacle Course at Each Position](https://leetcode.com/problems/find-the-longest-valid-obstacle-course-at-each-position/) | Hard |
| 2407 | [Longest Increasing Subsequence II](https://leetcode.com/problems/longest-increasing-subsequence-ii/) | Hard |

---

## Key Takeaways

- dp[i] = LIS that ends exactly at i. The answer is the maximum.

- O(n log n): keep the smallest end for each length, binary search.

- `tail` gives only the length.

- After suitable sorting, many problems are LIS.

---

## Test yourself

<details>
<summary>1. Why isn't dp[n − 1] the answer?</summary>

dp[i] describes sequences that end at i. The longest one can end anywhere.
</details>

<details>
<summary>2. What does tail[k] contain?</summary>

The smallest last element of all increasing subsequences of length k + 1.
</details>

<details>
<summary>3. Why is it allowed to replace an element in tail?</summary>

The length remains the same, but the smaller end can be extended more easily.
</details>

<details>
<summary>4. What changes if equal elements are allowed?</summary>

`upper_bound` instead of `lower_bound`.
</details>

<details>
<summary>5. Why do you sort envelopes with the same width by descending height?</summary>

So that two of them never both appear in an increasing sequence of heights.
</details>

---

[← Prev: DP on Strings](DP%20on%20Strings.md) · [Subject index](../README.md) · [Next: DP on Stocks →](DP%20on%20Stocks.md)
