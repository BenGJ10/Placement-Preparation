# Introduction to Dynamic Programming

> **TL;DR:** Dynamic programming = **recursion + remembering**. It works when the same smaller problems occur again and again (**overlapping subproblems**) and the best solution consists of best partial solutions (**optimal substructure**). Always follow the same five steps: state, transition, base case, order, answer. The hardest one is the first: *"What does dp[i] mean?"* in one precise sentence.

---

## 1. The Idea

Write on a sheet: 1 + 1 + 1 + 1 + 1 + 1. "How much is it?" – "Six." Now add another "+ 1" on the left. "And now?" – "Seven!" You didn't count again. You **remembered** the previous result. That's all there is to it.

### Where do we lose time without it?

*How many ways are there to climb n steps if you take 1 or 2 at a time?* For the last step, there are two possibilities: from n − 1 or from n − 2. So ways(n) = ways(n − 1) + ways(n − 2).

![The same subproblems occur many times in the recursion tree](diagrams/dp-overlap.svg)

<sub>Editable source: [`dp-overlap.drawio`](diagrams/dp-overlap.drawio)</sub>

```cpp
int calls = 0;
long long ways(int n) {
    calls++;
    if (n <= 1) return 1;
    return ways(n - 1) + ways(n - 2);
}
```

```cpp
cout << ways(30) << " ways with " << calls << " calls\n";
```

```text
1346269 ways with 2692537 calls
```

Almost 2.7 million calls, although there are only **31 different** questions. If each is answered only once, 31 calculations are enough.

---

## 2. Two Ways

### Top-down: memoization

Write the recursion as usual. At the beginning, check whether the answer is already known:

```cpp
long long memoWays(int n, vector<long long>& memo) {
    if (n <= 1) return 1;
    if (memo[n] != -1) return memo[n];                          // known already
    return memo[n] = memoWays(n - 1, memo) + memoWays(n - 2, memo);
}
```

### Bottom-up: tabulation

Begin with the smallest problem and fill a table:

```cpp
long long tableWays(int n) {
    vector<long long> dp(n + 2);
    dp[0] = dp[1] = 1;
    for (int i = 2; i <= n; i++) dp[i] = dp[i - 1] + dp[i - 2];
    return dp[n];
}
```

If only the last two values are needed, the table can be omitted entirely: two variables, O(1) memory.

![From the question down, or from the smallest value up](diagrams/top-down-bottom-up.svg)

<sub>Editable source: [`top-down-bottom-up.drawio`](diagrams/top-down-bottom-up.drawio)</sub>

| | Top-down | Bottom-up |
|---|---|---|
| Direction | From the question to the base case | From the base case to the question |
| Easier to write | ✓ (recursion + 2 lines) | You must find the order yourself |
| Calculates | Only what is needed | Everything |
| Risk | Stack overflow with great depth | None |
| Memory can be reduced | Hardly | ✓ |

In interviews: first explain the recursion, then memoization, and if there is time, the table.

---

## 3. How Do I Recognize DP?

**The question sounds like this:**

- "In how many ways …?"
- "Minimum / maximum cost, profit, length …"
- "Is it possible to …?"
- "Longest / shortest …"

**And:** at each step, there is a **choice** that influences later ones.

| | Suited |
|---|---|
| All solutions must be listed | [Backtracking](../Recursion/Understand%20Backtracking.md) |
| One local rule is provably right | [Greedy](../Heaps%20and%20Greedy/Greedy%20Algorithms.md) |
| The number or the best value, and choices influence each other | **DP** |
| Subproblems don't overlap | Divide and conquer (merge sort) |

**A look at the constraints:** n ≤ 20 → bitmask. n ≤ 500 → O(n³). n ≤ 5,000 → O(n²). n · W ≤ 10⁷ → knapsack.

---

## 4. The Five Steps

*House Robber: houses in a row with amounts of money. Two neighbouring ones may not be robbed. Maximum?* Example: {2, 7, 9, 3, 1}

1. **State:** `dp[i]` = the maximum from the houses 0..i.
2. **Transition:** leave house i out → `dp[i-1]`. Or take it → `dp[i-2] + a[i]`. The better one wins.
3. **Base case:** `dp[0] = a[0]`, `dp[1] = max(a[0], a[1])`.
4. **Order:** from left to right, because dp[i] needs the two previous ones.
5. **Answer:** `dp[n-1]`.

| i | 0 | 1 | 2 | 3 | 4 |
|---|:-:|:-:|:-:|:-:|:-:|
| a[i] | 2 | 7 | 9 | 3 | 1 |
| leave out | – | 2 | 7 | 11 | 11 |
| take | 2 | 7 | 11 | 10 | 12 |
| **dp[i]** | **2** | **7** | **11** | **11** | **12** |

![Leave out or take: the better one wins](diagrams/house-robber.svg)

<sub>Editable source: [`house-robber.drawio`](diagrams/house-robber.drawio)</sub>

```cpp
int rob(const vector<int>& a) {
    int before = 0, best = 0;                           // dp[i-2] and dp[i-1]
    for (int x : a) {
        int now = max(best, before + x);
        before = best;
        best = now;
    }
    return best;
}
```

```cpp
cout << rob({2, 7, 9, 3, 1}) << "\n";
```

```text
12
```

---

## 5. Finding the State

The state contains **everything that influences the future**, and nothing more. Imagine that you are in the middle of the problem and somebody takes over. What do you have to tell them?

| Problem | They need to know | State |
|---|---|---|
| Climbing stairs | Which step I'm on | `dp[i]` |
| Knapsack | Which item is next, how much space is left | `dp[i][capacity]` |
| Two strings | How far I am in each | `dp[i][j]` |
| Shares with a cooldown | Day, do I own a share? | `dp[day][owns]` |
| Grid | Position | `dp[row][column]` |

**Number of states × work per state = time.** With `dp[i][capacity]` and two choices: O(n · W).

---

## 6. The Families

![The families of DP problems and their states](diagrams/dp-families.svg)

<sub>Editable source: [`dp-families.drawio`](diagrams/dp-families.drawio)</sub>

| Family | Typical state | Lesson |
|---|---|---|
| Linear | `dp[i]` | [1D DP](Overview%20of%201D%20DP.md) |
| Grid | `dp[r][c]` | [2D DP](Overview%20of%202D%20DP.md) |
| Take or leave, knapsack | `dp[i][sum]` | [DP on Subsequences](DP%20on%20Subsequences.md) |
| Two strings | `dp[i][j]` | [DP on Strings](DP%20on%20Strings.md) |
| Longest increasing subsequence | `dp[i]` ending at i | [LIS](Longest%20Increasing%20Subsequence.md) |
| Shares | `dp[day][state]` | [DP on Stocks](DP%20on%20Stocks.md) |
| Ranges | `dp[left][right]` | [Partition DP](Partition%20DP.md) |
| Trees, sets | `dp[node]`, `dp[mask]` | [DP on Trees and Bitmasks](DP%20on%20Trees%20and%20Bitmasks.md) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Starting with the code | First write down the sentence "dp[i] is …" |
| `memo` initialized with 0 although 0 is a valid answer | Use −1 or an additional array |
| Passing `memo` by value | Every call copies it. Pass by reference |
| Wrong base case | Check it with n = 0 and n = 1 |
| State too large | Leave out what follows from the rest |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy |
| 118 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | Easy |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy |
| 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy |
| 746 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy |
| 1137 | [N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | Easy |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium |
| 740 | [Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium |

---

## Key Takeaways

- DP = recursion + remembering.

- Overlapping subproblems and optimal substructure.

- State, transition, base case, order, answer.

- State: what does somebody need to know in order to continue?

- Time = number of states × work per state.

---

## Test yourself

<details>
<summary>1. Which two properties must a problem have for DP?</summary>

Overlapping subproblems and optimal substructure.
</details>

<details>
<summary>2. What is the difference between memoization and tabulation?</summary>

Memoization is recursion with stored results (from top to bottom). Tabulation fills a table from the smallest problem upwards.
</details>

<details>
<summary>3. How do you determine the complexity of a DP solution?</summary>

Number of states times the work per state.
</details>

<details>
<summary>4. How does DP differ from divide and conquer?</summary>

With divide and conquer, the subproblems are independent and don't repeat. With DP, they overlap.
</details>

<details>
<summary>5. What should the state contain?</summary>

Everything that influences the remaining decisions, and nothing else.
</details>

---

[← Prev: How to identify and solve Graph problems](../Graphs/How%20to%20identify%20and%20solve%20Graph%20problems.md) · [Subject index](../README.md) · [Next: Recursion to Optimized DP →](Recursion%20to%20Optimized%20DP.md)
