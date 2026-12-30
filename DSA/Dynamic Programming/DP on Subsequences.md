# DP on Subsequences (Knapsack)

> **TL;DR:** For each element, there are two choices: **take it or leave it**. The state is (which element, how much is left). From **0/1 knapsack** follow subset sum, equal partition, target sum and many more: they are all the same problem in disguise. If each item can be used several times, it's the **unbounded** knapsack, and in the code, only the direction of the inner loop changes.

---

## 1. Subsequence, Subarray, Subset

| | Contiguous | Order kept | Number for n elements |
|---|:-:|:-:|---|
| Subarray | ✓ | ✓ | n(n + 1)/2 |
| Subsequence | ✗ | ✓ | 2ⁿ |
| Subset | ✗ | Doesn't matter | 2ⁿ |

For subarrays, there are [sliding window](../Arrays/Sliding%20Window%20Patterns.md) and [prefix sums](../Arrays/Prefix%20Sum%20Patterns.md). For subsequences, "take or leave".

---

## 2. 0/1 Knapsack

*A bag can carry 5 kg. Each item exists once. Maximum value?*

| Item | Weight | Value |
|---|--:|--:|
| Book | 1 | 15 |
| Camera | 3 | 50 |
| Laptop | 4 | 60 |

`dp[i][w]` = maximum value with the first i items and capacity w:

> dp[i][w] = max( dp[i − 1][w], dp[i − 1][w − weight] + value )

![Take or leave: each cell compares two values from the row above](diagrams/knapsack-table.svg)

<sub>Editable source: [`knapsack-table.drawio`](diagrams/knapsack-table.drawio)</sub>

```cpp
int knapsack(const vector<int>& weight, const vector<int>& value, int capacity) {
    int n = weight.size();
    vector<vector<int>> dp(n + 1, vector<int>(capacity + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int w = 0; w <= capacity; w++) {
            dp[i][w] = dp[i - 1][w];                                    // leave
            if (weight[i - 1] <= w)                                     // take
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weight[i - 1]] + value[i - 1]);
        }
    return dp[n][capacity];
}
int knapsackOneRow(const vector<int>& weight, const vector<int>& value, int capacity) {
    vector<int> dp(capacity + 1, 0);
    for (int i = 0; i < weight.size(); i++)
        for (int w = capacity; w >= weight[i]; w--)                     // backwards: once each
            dp[w] = max(dp[w], dp[w - weight[i]] + value[i]);
    return dp[capacity];
}
```

```cpp
vector<int> weight = {1, 3, 4}, value = {15, 50, 60};
cout << knapsack(weight, value, 5) << " " << knapsackOneRow(weight, value, 5) << "\n";
```

```text
75 75
```

(Book + laptop = 75 beats book + camera = 65.)

**O(n · W) is pseudo-polynomial.** It depends on the *value* of W and not on the length of the input. With W = 10⁹, it's unusable. The problem is NP-hard.

---

## 3. The Same Problem in Disguise

### Equal partition

*Can {1, 5, 11, 5} be divided into two groups with the same sum?* If both are equal, each has sum/2. So the question is: **is there a subset with the sum total/2?**

```cpp
bool canPartition(const vector<int>& a) {
    int total = accumulate(a.begin(), a.end(), 0);
    if (total % 2) return false;                        // odd: impossible
    vector<char> dp(total / 2 + 1, false);
    dp[0] = true;
    for (int x : a)
        for (int s = total / 2; s >= x; s--) dp[s] |= dp[s - x];
    return dp[total / 2];
}
```

### Smallest difference between two groups

If one group has sum s, the other has total − s. The difference is total − 2s. So look for the largest achievable s ≤ total/2:

```cpp
int minDifference(const vector<int>& a) {               // = Last Stone Weight II
    int total = accumulate(a.begin(), a.end(), 0);
    vector<char> dp(total / 2 + 1, false);
    dp[0] = true;
    for (int x : a)
        for (int s = total / 2; s >= x; s--) dp[s] |= dp[s - x];
    int s = total / 2;
    while (!dp[s]) s--;
    return total - 2 * s;
}
```

### Number of subsets with sum k

`|=` becomes `+=`:

```cpp
int countSubsets(const vector<int>& a, int k) {
    vector<int> dp(k + 1, 0);
    dp[0] = 1;
    for (int x : a)
        for (int s = k; s >= x; s--) dp[s] += dp[s - x];
    return dp[k];
}
```

### Target sum

*Put + or − in front of each number so that the result is `target`.* Let P be the sum of the numbers with +, and N of those with −:

> P − N = target and P + N = total ⟹ **P = (total + target) / 2**

![Plus and minus turn into an ordinary subset](diagrams/target-sum.svg)

<sub>Editable source: [`target-sum.drawio`](diagrams/target-sum.drawio)</sub>

```cpp
int findTargetSumWays(const vector<int>& a, int target) {
    int total = accumulate(a.begin(), a.end(), 0);
    if (abs(target) > total || (total + target) % 2) return 0;
    return countSubsets(a, (total + target) / 2);
}
```

```cpp
cout << canPartition({1, 5, 11, 5}) << " " << minDifference({2, 7, 4, 1, 8, 1}) << " "
     << countSubsets({1, 2, 3, 3}, 6) << " " << findTargetSumWays({1, 1, 1, 1, 1}, 3) << "\n";
```

```text
1 1 3 5
```

**Zeros in the input:** a 0 can be taken or left without changing the sum, so it doubles the number of ways. The loop `s >= x` handles this correctly.

---

## 4. Two Limits: Ones and Zeroes

*Choose as many strings as possible with a total of at most m zeros and n ones.* A knapsack with two capacities, so a table with two dimensions:

```cpp
int findMaxForm(const vector<string>& strs, int m, int n) {
    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
    for (auto& s : strs) {
        int zeros = count(s.begin(), s.end(), '0'), ones = s.size() - zeros;
        for (int i = m; i >= zeros; i--)
            for (int j = n; j >= ones; j--)
                dp[i][j] = max(dp[i][j], dp[i - zeros][j - ones] + 1);
    }
    return dp[m][n];
}
```

---

## 5. Unbounded: Each Item Any Number of Times

*Cut a rod of length n into pieces. A piece of length i brings price[i]. Maximum?* The same code, but forwards:

```cpp
int rodCutting(const vector<int>& price) {              // price[i] for length i + 1
    int n = price.size();
    vector<int> dp(n + 1, 0);
    for (int len = 1; len <= n; len++)
        for (int w = len; w <= n; w++)                  // forwards: any number of times
            dp[w] = max(dp[w], dp[w - len] + price[len - 1]);
    return dp[n];
}
```

```cpp
cout << rodCutting({1, 5, 8, 9, 10, 17, 17, 20}) << "\n";
```

```text
22
```

(Lengths 2 and 6: 5 + 17.) Coin change also belongs here → [1D DP](Overview%20of%201D%20DP.md).

---

## 6. Recognizing the Disguise

| In the text | Reality |
|---|---|
| "Divide into two equal groups" | Subset with total/2 |
| "Difference as small as possible" | Largest sum ≤ total/2 |
| "Plus or minus" | Subset with (total + target)/2 |
| "Budget", "capacity", "at most" | Knapsack |
| "Any number of each kind" | Unbounded knapsack |
| "As many as possible with two limits" | Knapsack with two capacities |

| | 0/1 | Unbounded |
|---|---|---|
| Taking, with a 2D table | `dp[i - 1][w - weight]` | `dp[i][w - weight]` (same row) |
| With one row | Backwards | Forwards |

**If the sum is too large** but n ≤ 40: *meet in the middle*. Calculate all 2²⁰ sums of each half and combine them with sorting and binary search.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Forwards with 0/1 | Items are used several times |
| Not checking odd sums | `total % 2` |
| Target Sum: negative index | `abs(target) > total` → 0 |
| Greedy by value per weight | Wrong with indivisible items |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium |
| 377 | [Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium |
| 474 | [Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/) | Medium |
| 494 | [Target Sum](https://leetcode.com/problems/target-sum/) | Medium |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium |
| 698 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Medium |
| 1049 | [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | Medium |
| 879 | [Profitable Schemes](https://leetcode.com/problems/profitable-schemes/) | Hard |
| 956 | [Tallest Billboard](https://leetcode.com/problems/tallest-billboard/) | Hard |
| 2035 | [Partition Array Into Two Arrays to Minimize Sum Difference](https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) | Hard |

---

## Key Takeaways

- Take or leave, state (element, rest).

- Partition, smallest difference and target sum are all subset sum.

- 0/1 backwards, unbounded forwards.

- O(n · W) is pseudo-polynomial.

---

## Test yourself

<details>
<summary>1. What is the transition in 0/1 knapsack?</summary>

dp[i][w] = max(dp[i−1][w], dp[i−1][w − weight] + value).
</details>

<details>
<summary>2. How do you turn Target Sum into a subset problem?</summary>

P = (total + target)/2 is the sum of the numbers with a plus. Count the subsets with this sum.
</details>

<details>
<summary>3. How does the unbounded version differ in the 2D table?</summary>

When taking, you look at the same row (dp[i][…]) and not at the previous one, because the item is still available.
</details>

<details>
<summary>4. What does pseudo-polynomial mean?</summary>

The time depends on the numerical value of the capacity and not only on the length of the input.
</details>

<details>
<summary>5. How do you find the smallest difference between two groups?</summary>

Look for the largest achievable sum s ≤ total/2. The difference is total − 2s.
</details>

---

[← Prev: Overview of 2D DP](Overview%20of%202D%20DP.md) · [Subject index](../README.md) · [Next: DP on Strings →](DP%20on%20Strings.md)
