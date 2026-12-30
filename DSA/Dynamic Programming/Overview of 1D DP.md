# Overview of 1D DP

> **TL;DR:** One number is enough to describe the situation: a position, a step, an amount. `dp[i]` depends on earlier entries, either on a **fixed number** (stairs, house robber) or on **all** previous ones (word break, coin change). Three questions: *minimum, number, or possible?* They differ only in the operation: `min + 1`, `+`, `or`.

---

## 1. Two Meanings of dp[i]

Before you write anything, decide:

| Meaning | Example | Answer |
|---|---|---|
| Best solution **up to** i | House Robber | `dp[n-1]` |
| Best solution that **ends exactly at** i | Maximum subarray, [LIS](Longest%20Increasing%20Subsequence.md) | Maximum over all i |

Mixing these two up is a common mistake.

---

## 2. Looking Back a Fixed Distance

**House Robber II:** the houses stand in a **circle**, so the first and the last are neighbours. They can't both be robbed. So calculate it twice, once without the first and once without the last:

```cpp
int robRow(const vector<int>& a, int from, int to) {
    int before = 0, best = 0;
    for (int i = from; i < to; i++) {
        int now = max(best, before + a[i]);
        before = best;
        best = now;
    }
    return best;
}
int robCircle(const vector<int>& a) {
    int n = a.size();
    if (n == 1) return a[0];
    return max(robRow(a, 0, n - 1), robRow(a, 1, n));
}
```

**Decode Ways:** *A = 1, B = 2 … Z = 26. In how many ways can "226" be decoded?* (BZ, VF, BBF → 3). The last letter comes from one digit or from two:

```cpp
int numDecodings(const string& s) {
    int two = 0, one = 1;                               // dp[i-2], dp[i-1]; empty string: 1 way
    for (int i = 0; i < s.size(); i++) {
        int now = s[i] != '0' ? one : 0;                // one digit
        if (i > 0) {
            int pair = (s[i - 1] - '0') * 10 + (s[i] - '0');
            if (pair >= 10 && pair <= 26) now += two;   // two digits
        }
        two = one;
        one = now;
    }
    return one;
}
```

---

## 3. Coin Change

*As few coins as possible for the amount 11, coins {1, 2, 5}, each available any number of times.*

`dp[s]` = smallest number of coins for amount s. The last coin is c, so before that you had s − c:

> dp[s] = min over all c of dp[s − c] + 1

![The amount 11 needs one coin more than the best of 10, 9 and 6](diagrams/coin-change.svg)

<sub>Editable source: [`coin-change.drawio`](diagrams/coin-change.drawio)</sub>

```cpp
int coinChange(const vector<int>& coins, int amount) {
    const int INF = amount + 1;                         // more than can ever be needed
    vector<int> dp(amount + 1, INF);
    dp[0] = 0;
    for (int s = 1; s <= amount; s++)
        for (int c : coins)
            if (c <= s) dp[s] = min(dp[s], dp[s - c] + 1);
    return dp[amount] == INF ? -1 : dp[amount];
}
```

```cpp
cout << coinChange({1, 2, 5}, 11) << " " << coinChange({2}, 3) << "\n";
cout << coinChange({1, 3, 4}, 6) << "\n";
```

```text
3 -1
2
```

The last example is the one at which the [greedy approach](../Heaps%20and%20Greedy/Greedy%20Algorithms.md) fails (3 + 3).

### How many ways? The order of the loops decides

```cpp
int combinations(const vector<int>& coins, int amount) {        // 1+2 and 2+1 are the same
    vector<unsigned long long> dp(amount + 1, 0);
    dp[0] = 1;
    for (int c : coins)                                         // coins on the outside
        for (int s = c; s <= amount; s++) dp[s] += dp[s - c];
    return dp[amount];
}
int permutations(const vector<int>& coins, int amount) {        // 1+2 and 2+1 are different
    vector<unsigned long long> dp(amount + 1, 0);
    dp[0] = 1;
    for (int s = 1; s <= amount; s++)                           // amount on the outside
        for (int c : coins) if (c <= s) dp[s] += dp[s - c];
    return dp[amount];
}
```

```cpp
cout << combinations({1, 2}, 3) << " " << permutations({1, 2}, 3) << "\n";
```

```text
2 3
```

![Coins outside: combinations. Amount outside: orders](diagrams/coin-loops.svg)

<sub>Editable source: [`coin-loops.drawio`](diagrams/coin-loops.drawio)</sub>

**Why?** If the coins are on the outside, first all 1s are used and then all 2s. So "2 before 1" never occurs. If the amount is on the outside, every coin can be the last one each time, and each order is counted. On LeetCode: *Coin Change II* and *Combination Sum IV*.

---

## 4. Looking Back at Everything

**Word Break:** *Can "applepenapple" be split into words from the dictionary?*

`dp[i]` = the first i characters can be split. Try every last word:

```cpp
bool wordBreak(const string& s, const vector<string>& words) {
    unordered_set<string> dict(words.begin(), words.end());
    size_t longest = 0;
    for (auto& w : words) longest = max(longest, w.size());
    vector<char> dp(s.size() + 1, false);
    dp[0] = true;                                       // the empty string can always be split
    for (int i = 1; i <= s.size(); i++)
        for (int len = 1; len <= longest && len <= i; len++)
            if (dp[i - len] && dict.count(s.substr(i - len, len))) { dp[i] = true; break; }
    return dp[s.size()];
}
```

**Perfect Squares** (*as few square numbers as possible with the sum n*) is coin change with the coins 1, 4, 9, 16 …

**Maximum Product Subarray:** multiplying by a negative number turns the smallest into the largest. So keep **both**:

```cpp
int maxProduct(const vector<int>& a) {
    int best = a[0], high = a[0], low = a[0];           // ending exactly here
    for (int i = 1; i < a.size(); i++) {
        if (a[i] < 0) swap(high, low);
        high = max(a[i], high * a[i]);
        low  = min(a[i], low * a[i]);
        best = max(best, high);
    }
    return best;
}
```

---

## 5. The Three Questions Side by Side

| Question | Operation | Base case | Impossible |
|---|---|---|---|
| **Minimum** number | `min(dp[s], dp[s - c] + 1)` | `dp[0] = 0` | ∞ |
| **Number** of ways | `dp[s] += dp[s - c]` | `dp[0] = 1` | 0 |
| **Is it possible?** | `dp[s] \|= dp[s - c]` | `dp[0] = true` | false |

If you understand one, you know all three.

---

## 6. 0/1 or Unbounded?

| | Each item once | Any number of times |
|---|---|---|
| Inner loop | **Backwards** | **Forwards** |
| Examples | Partition Equal Subset Sum, Target Sum | Coin Change, Rod Cutting |

The reason is explained in [From Recursion to Optimized DP](Recursion%20to%20Optimized%20DP.md), and the problems in [DP on Subsequences](DP%20on%20Subsequences.md).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `INT_MAX + 1` with min + 1 | Overflow. Use `amount + 1` as infinity |
| `dp[0] = 0` when counting | There is exactly one way to do nothing: 1 |
| Loops the wrong way round | Combinations: coins outside |
| Returning `dp[n]` although "ending at i" was defined | Take the maximum over all i |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium |
| 279 | [Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Medium |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium |
| 343 | [Integer Break](https://leetcode.com/problems/integer-break/) | Medium |
| 377 | [Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium |
| 740 | [Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium |
| 983 | [Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/) | Medium |
| 2140 | [Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower/) | Medium |

---

## Key Takeaways

- One number describes the state.

- Distinguish "up to i" and "ending exactly at i".

- Minimum, number, possible: the same structure, a different operation.

- Coins outside: combinations. Amount outside: orders.

---

## Test yourself

<details>
<summary>1. What does dp[0] = 1 mean when counting?</summary>

There is exactly one way to form the amount 0: take nothing.
</details>

<details>
<summary>2. How do Coin Change II and Combination Sum IV differ in the code?</summary>

In the order of the loops. Coins outside counts combinations, amount outside counts orders.
</details>

<details>
<summary>3. Why do you keep the minimum as well with the maximum product?</summary>

A negative number turns the smallest product into the largest.
</details>

<details>
<summary>4. How do you solve House Robber with houses in a circle?</summary>

Twice as a row: once without the first and once without the last house.
</details>

<details>
<summary>5. Which value is suitable as infinity in coin change?</summary>

amount + 1, because more than `amount` coins are never needed and nothing overflows.
</details>

---

[← Prev: Recursion to Optimized DP](Recursion%20to%20Optimized%20DP.md) · [Subject index](../README.md) · [Next: Overview of 2D DP →](Overview%20of%202D%20DP.md)
