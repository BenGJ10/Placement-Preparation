# DP on Stocks

> **TL;DR:** Six LeetCode problems, one idea: a **state machine**. On each day, you either **own** a share or you don't. For both, keep the best amount of money. Every rule (number of transactions, waiting time, fee) changes only **one** line. Once you have drawn the states with their arrows, the code writes itself.

---

## 1. The States

![Two states and the permitted transitions](diagrams/stock-states.svg)

<sub>Editable source: [`stock-states.drawio`](diagrams/stock-states.drawio)</sub>

- `hold` = most money if I **own** a share at the end of the day
- `free` = most money if I own **none**

| | Yesterday free | Yesterday hold |
|---|---|---|
| **Today free** | Do nothing | **Sell:** + price |
| **Today hold** | **Buy:** − price | Do nothing |

At the beginning: `free = 0`, `hold = −∞` (you can't own anything yet). At the end, `free` is the answer: an unsold share is worth nothing here.

---

## 2. One Transaction

*Buy once, sell once.* When buying, you always have exactly 0 before it, so `−price`:

```cpp
int oneTransaction(const vector<int>& p) {
    int hold = INT_MIN, free = 0;
    for (int x : p) {
        free = max(free, hold == INT_MIN ? 0 : hold + x);
        hold = max(hold, -x);                           // first purchase: money before it is 0
    }
    return free;
}
```

This is the same as "remember the lowest price so far":

```cpp
int oneTransactionSimple(const vector<int>& p) {
    int lowest = INT_MAX, best = 0;
    for (int x : p) {
        lowest = min(lowest, x);
        best = max(best, x - lowest);
    }
    return best;
}
```

---

## 3. Any Number of Transactions

One line is different: when buying, you already have money from before:

```cpp
int anyNumber(const vector<int>& p) {
    long long hold = LLONG_MIN / 2, free = 0;
    for (int x : p) {
        long long before = free;
        free = max(free, hold + x);
        hold = max(hold, before - x);                   // instead of: -x
    }
    return free;
}
```

**Greedy alternative:** take every rise: add up all positive differences between neighbouring days. A rise from 1 to 5 over several days is the same as the sum of the individual steps.

![Every rise is taken](diagrams/stock-profit.svg)

<sub>Editable source: [`stock-profit.drawio`](diagrams/stock-profit.drawio)</sub>

---

## 4. With a Waiting Day

*After selling, you have to wait one day.* A third state is needed:

![After selling, first a day of rest](diagrams/stock-cooldown.svg)

<sub>Editable source: [`stock-cooldown.drawio`](diagrams/stock-cooldown.drawio)</sub>

```cpp
int withCooldown(const vector<int>& p) {
    long long hold = LLONG_MIN / 2, sold = LLONG_MIN / 2, free = 0;
    for (int x : p) {
        long long newHold = max(hold, free - x);        // buy only from "free"
        long long newSold = hold + x;                   // sell today
        long long newFree = max(free, sold);            // the waiting day is over
        hold = newHold; sold = newSold; free = newFree;
    }
    return max(sold, free);
}
```

---

## 5. With a Fee

One more subtraction when selling:

```cpp
int withFee(const vector<int>& p, int fee) {
    long long hold = LLONG_MIN / 2, free = 0;
    for (int x : p) {
        long long before = free;
        free = max(free, hold + x - fee);
        hold = max(hold, before - x);
    }
    return free;
}
```

---

## 6. At Most K Transactions

The state additionally contains the number of transactions. Count when **buying**:

- `hold[t]` = own a share, currently in transaction t
- `free[t]` = own none, at most t transactions used

```cpp
int atMostK(const vector<int>& p, int k) {
    if (k >= p.size() / 2) return anyNumber(p);         // the limit doesn't matter any more
    vector<long long> hold(k + 1, LLONG_MIN / 2), free(k + 1, 0);
    for (int x : p)
        for (int t = 1; t <= k; t++) {
            free[t] = max(free[t], hold[t] + x);        // sell
            hold[t] = max(hold[t], free[t - 1] - x);    // buy: a new transaction
        }
    return free[k];
}
```

O(n · k) time, O(k) memory. For k = 2 (*Best Time III*), simply call `atMostK(p, 2)`.

**Why the first line?** In n days, there can be at most n/2 useful transactions. If k is larger, there is effectively no limit, and O(n · k) would be wasted.

**Why is it fine that `free[t - 1]` might already be from today?** Selling and buying again on the same day changes nothing about the money, so nothing invalid arises.

```cpp
vector<int> p = {3, 2, 6, 5, 0, 3};
cout << oneTransaction(p) << " " << atMostK(p, 2) << " " << anyNumber(p) << " "
     << withCooldown(p) << " " << withFee(p, 1) << "\n";
```

```text
4 7 7 7 5
```

---

## 7. All Six at a Glance

| Problem | What changes |
|---|---|
| I: once | Buying: `-x` |
| II: any number | Buying: `free - x` |
| III: at most twice | k = 2 |
| IV: at most k | One more index |
| With cooldown | Additional state "sold" |
| With fee | `- fee` when selling |

---

## 8. State Machines Elsewhere

The same idea solves:

- **House Robber:** states "took the last one" and "didn't take the last one"
- **Paint House:** the state is the last colour. No two neighbours with the same colour
- **Wiggle Subsequence:** states "last step up" and "last step down"
- **Binary strings without two consecutive 1s:** the state is the last character

*Paint houses in three colours, neighbours differ, as cheaply as possible:*

```cpp
int paintHouses(const vector<array<int, 3>>& cost) {
    array<int, 3> dp = {0, 0, 0};                       // cheapest with the last colour c
    for (auto& c : cost)
        dp = {c[0] + min(dp[1], dp[2]), c[1] + min(dp[0], dp[2]), c[2] + min(dp[0], dp[1])};
    return min({dp[0], dp[1], dp[2]});
}
```

**The recipe:** write down the states, draw the permitted transitions, write one line per state.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `hold = 0` at the beginning | −∞. Otherwise you could sell without having bought |
| `INT_MIN - x` | Overflow. Use `long long` or `LLONG_MIN / 2` |
| Counting transactions twice | Only when buying **or** only when selling |
| Several shares at the same time | Not allowed in any of these problems |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy |
| 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium |
| 256 | [Paint House](https://leetcode.com/problems/paint-house/) 🔒 | Medium |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium |
| 376 | [Wiggle Subsequence](https://leetcode.com/problems/wiggle-subsequence/) | Medium |
| 714 | [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Medium |
| 1911 | [Maximum Alternating Subsequence Sum](https://leetcode.com/problems/maximum-alternating-subsequence-sum/) | Medium |
| 123 | [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | Hard |
| 188 | [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Two states: hold and free. One line for each.

- Every rule changes one line or adds a state.

- Start with hold = −∞, end with free.

- At most k: additional index, and count only when buying.

---

## Test yourself

<details>
<summary>1. Which two states are enough for the basic version?</summary>

Owning a share (hold) and owning none (free).
</details>

<details>
<summary>2. Which line changes between "once" and "any number of times"?</summary>

The purchase: −price becomes free − price, because the profit from before may be used.
</details>

<details>
<summary>3. Why does the version with a waiting day need a third state?</summary>

The day directly after a sale must be distinguished from free days on which buying is allowed.
</details>

<details>
<summary>4. Why do you start with hold = −∞?</summary>

At the beginning, you own nothing. Otherwise the first sale would bring money out of nothing.
</details>

<details>
<summary>5. When does the limit k no longer play a role?</summary>

If k ≥ n/2, since more useful transactions aren't possible in n days.
</details>

---

[← Prev: Longest Increasing Subsequence](Longest%20Increasing%20Subsequence.md) · [Subject index](../README.md) · [Next: Partition DP →](Partition%20DP.md)
