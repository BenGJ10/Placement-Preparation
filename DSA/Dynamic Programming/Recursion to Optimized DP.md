# From Recursion to Optimized DP

> **TL;DR:** Every DP solution can be developed in the same four steps: **recursion** → **memoization** → **table** → **less memory**. Shown here with one example from start to finish. Whoever can do this transformation doesn't have to learn any table by heart. It's also exactly the course that interviewers want to see.

---

## 1. The Example

*Is there a subset of {3, 4, 5, 2} with the sum 9?* (4 + 5, yes)

For each number, there are two possibilities: **take it or leave it**.

![One problem, four stages](diagrams/four-steps.svg)

<sub>Editable source: [`four-steps.drawio`](diagrams/four-steps.drawio)</sub>

---

## 2. Step 1: Recursion

In words: `solve(i, rest)` = can the sum `rest` be formed from the first i numbers?

```cpp
bool solve(const vector<int>& a, int i, int rest) {
    if (rest == 0) return true;                         // done
    if (i == 0) return false;                           // no more numbers
    bool leave = solve(a, i - 1, rest);
    bool take = a[i - 1] <= rest && solve(a, i - 1, rest - a[i - 1]);
    return leave || take;
}
```

Two calls per number: **O(2ⁿ)**. With 40 numbers, that's a trillion.

---

## 3. Step 2: Memoization

**Which parameters change?** `i` and `rest`. So the table has exactly these two dimensions. There are (n + 1) · (target + 1) different calls:

```cpp
bool memoSolve(const vector<int>& a, int i, int rest, vector<vector<int>>& memo) {
    if (rest == 0) return true;
    if (i == 0) return false;
    if (memo[i][rest] != -1) return memo[i][rest];              // + this line
    bool leave = memoSolve(a, i - 1, rest, memo);
    bool take = a[i - 1] <= rest && memoSolve(a, i - 1, rest - a[i - 1], memo);
    memo[i][rest] = leave || take;                              // + storing
    return memo[i][rest];
}
```

A few additional lines, and O(2ⁿ) becomes **O(n · target)**.

---

## 4. Step 3: Table

Translate mechanically:

| Recursion | Table |
|---|---|
| Parameters `i`, `rest` | Dimensions `dp[i][s]` |
| Base case | First row and column |
| Recursive call | Access to the table |
| Calls go to smaller i | Loop from small to large i |

```cpp
bool tableSolve(const vector<int>& a, int target) {
    int n = a.size();
    vector<vector<char>> dp(n + 1, vector<char>(target + 1, false));
    for (int i = 0; i <= n; i++) dp[i][0] = true;               // base case: rest == 0
    for (int i = 1; i <= n; i++)
        for (int s = 1; s <= target; s++) {
            dp[i][s] = dp[i - 1][s];                            // leave
            if (a[i - 1] <= s) dp[i][s] |= dp[i - 1][s - a[i - 1]];     // take
        }
    return dp[n][target];
}
```

![Each cell looks at the row above: straight up, or a few cells further left](diagrams/subset-sum-table.svg)

<sub>Editable source: [`subset-sum-table.drawio`](diagrams/subset-sum-table.drawio)</sub>

---

## 5. Step 4: Less Memory

Each row needs only the **previous** one. So two rows are enough. And with a trick, even one:

```cpp
bool oneRow(const vector<int>& a, int target) {
    vector<char> dp(target + 1, false);
    dp[0] = true;
    for (int x : a)
        for (int s = target; s >= x; s--)                       // BACKWARDS!
            dp[s] |= dp[s - x];
    return dp[target];
}
```

### Why backwards?

`dp[s - x]` must still be the value from the **previous** row (without x). If you went forwards, `dp[s - x]` would already have been changed in this round, and x would be used a second time:

![Backwards: each number once. Forwards: any number of times](diagrams/backward-forward.svg)

<sub>Editable source: [`backward-forward.drawio`](diagrams/backward-forward.drawio)</sub>

| Direction | Meaning |
|---|---|
| **Backwards** | Each number at most once (**0/1**) |
| **Forwards** | Each number any number of times (**unbounded**) |

This one difference separates two large families of problems.

```cpp
vector<int> a = {3, 4, 5, 2};
vector<vector<int>> memo(5, vector<int>(10, -1));
cout << solve(a, 4, 9) << memoSolve(a, 4, 9, memo) << tableSolve(a, 9) << oneRow(a, 9) << "\n";
```

```text
1111
```

---

## 6. Another Example, in Fast Motion

*Climb stairs with costs. From i, you can go 1 or 2 steps. Start at 0 or 1.*

```cpp
int costRecursive(const vector<int>& c, int i) {                // cost of reaching step i
    if (i <= 1) return 0;
    return min(costRecursive(c, i - 1) + c[i - 1], costRecursive(c, i - 2) + c[i - 2]);
}
int costOptimized(const vector<int>& c) {
    int two = 0, one = 0;                                       // dp[i-2], dp[i-1]
    for (int i = 2; i <= c.size(); i++) {
        int now = min(one + c[i - 1], two + c[i - 2]);
        two = one;
        one = now;
    }
    return one;
}
```

**General rule for saving memory:** what does the current value depend on? Keep exactly that. The last two values → two variables. The previous row → one row.

---

## 7. Finding Out the Solution Itself

The table gives the value. How do you get the **numbers**? Go through the table backwards and ask each time: where did this value come from?

```cpp
vector<int> whichNumbers(const vector<int>& a, int target) {
    int n = a.size();
    vector<vector<char>> dp(n + 1, vector<char>(target + 1, false));
    for (int i = 0; i <= n; i++) dp[i][0] = true;
    for (int i = 1; i <= n; i++)
        for (int s = 1; s <= target; s++)
            dp[i][s] = dp[i - 1][s] || (a[i - 1] <= s && dp[i - 1][s - a[i - 1]]);
    if (!dp[n][target]) return {};
    vector<int> chosen;
    for (int i = n, s = target; i > 0; i--)
        if (!dp[i - 1][s]) { chosen.push_back(a[i - 1]); s -= a[i - 1]; }      // was needed
    return chosen;
}
```

```cpp
for (int x : whichNumbers({3, 4, 5, 2}, 9)) cout << x << " ";
cout << "\n";
```

```text
5 4
```

**Careful:** for this, you need the complete table. With the version that uses one row, the way back is lost.

---

## 8. In an Interview

1. State the recursion and its complexity: "2ⁿ, because of two choices each."
2. "The same (i, rest) occurs several times, so I'll store it." → memoization.
3. "Each row only depends on the previous one." → save memory.

If you jump straight to the finished one-line table, you often can't explain why the loop runs backwards.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Memoizing with too many parameters | Only those that change |
| 0/1 with a forward loop | Backwards |
| Reducing memory first and then looking for the solution path | Keep the table |
| `vector<bool>` in fast loops | `vector<char>`, or `bitset` for very fast |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy |
| 746 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium |
| 120 | [Triangle](https://leetcode.com/problems/triangle/) | Medium |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium |
| 494 | [Target Sum](https://leetcode.com/problems/target-sum/) | Medium |

---

## Key Takeaways

- Recursion → memoization → table → less memory.

- Changing parameters = dimensions of the table.

- 0/1: loop backwards. Unbounded: forwards.

- To reconstruct the solution, you need the complete table.

---

## Test yourself

<details>
<summary>1. How do you determine the dimensions of the memo table?</summary>

They are the parameters of the recursion that change.
</details>

<details>
<summary>2. Why does the loop run backwards for 0/1 problems with one row?</summary>

So that dp[s − x] still contains the value without the current element and it isn't used twice.
</details>

<details>
<summary>3. What happens if it runs forwards?</summary>

The element can be used any number of times, which is the unbounded variant.
</details>

<details>
<summary>4. How do you find out which elements belong to the solution?</summary>

Go backwards through the complete table and check at each step whether the element was needed.
</details>

<details>
<summary>5. What complexity does the subset sum have after memoization?</summary>

O(n · target), since there are that many different states with constant work each.
</details>

---

[← Prev: Introduction to DP](Introduction%20to%20DP.md) · [Subject index](../README.md) · [Next: Overview of 1D DP →](Overview%20of%201D%20DP.md)
