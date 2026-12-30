# Greedy Algorithms

> **TL;DR:** A greedy algorithm always takes what looks best **right now** and never reconsiders. Usually: sort, then one pass. It's fast and short, but **only correct if you can justify it**. The usual proof is the **exchange argument**: any optimal solution can be changed step by step into the greedy one without becoming worse. If you find a counterexample, you need [dynamic programming](../Dynamic%20Programming/Introduction%20to%20DP.md).

---

## 1. When Does It Work, and When Not?

**Pay 60 with as few coins as possible.** With 50, 20 and 10, you always take the largest: 50 + 10, two coins. Right.

With the coins 1, 3 and 4 and the amount 6, the same approach gives 4 + 1 + 1 (three coins). But 3 + 3 is better.

![The same strategy: once right, once wrong](diagrams/greedy-coins.svg)

<sub>Editable source: [`greedy-coins.drawio`](diagrams/greedy-coins.drawio)</sub>

Two properties must hold:

| Property | Meaning |
|---|---|
| **Greedy choice** | There is an optimal solution that contains the greedy first step |
| **Optimal substructure** | What remains is the same problem, only smaller |

---

## 2. The Exchange Argument

*A room, many events. How many can take place at most without overlapping?*

Which rule is right?

| Rule | Counterexample |
|---|---|
| The one that starts first | It could last the whole day |
| The shortest | It could lie across two others |
| **The one that ends first** | None |

![Always take the event that ends first](diagrams/activity-selection.svg)

<sub>Editable source: [`activity-selection.drawio`](diagrams/activity-selection.drawio)</sub>

**Proof:** let O be an optimal solution, and g the event that ends first of all. If the first event in O isn't g, replace it with g. Since g ends no later, it doesn't collide with anything that comes after it. O is still just as large. So there is an optimal solution with g, and the same applies to the rest.

```cpp
int maxEvents(vector<pair<int, int>> e) {                       // (start, end)
    sort(e.begin(), e.end(), [](auto& a, auto& b) { return a.second < b.second; });
    int count = 0, freeFrom = INT_MIN;
    for (auto [start, end] : e)
        if (start >= freeFrom) { count++; freeFrom = end; }
    return count;
}
```

```cpp
cout << maxEvents({{1, 4}, {3, 5}, {0, 6}, {5, 7}, {3, 9}, {8, 11}}) << "\n";
```

```text
3
```

In an interview, two sentences like the ones above are enough as a justification. But you should be able to say them.

---

## 3. Jump Game

*a[i] = maximum jump length from i. Can you reach the end?* You don't need to know **how**, only how far you can get:

```cpp
bool canJump(const vector<int>& a) {
    int reach = 0;
    for (int i = 0; i < a.size(); i++) {
        if (i > reach) return false;                            // unreachable
        reach = max(reach, i + a[i]);
    }
    return true;
}
```

*As few jumps as possible:* like a [BFS](../Graphs/Breadth%20First%20Search.md) without a queue. `end` is the limit of the current jump. When you arrive there, you have to jump again:

```cpp
int minJumps(const vector<int>& a) {
    int jumps = 0, end = 0, reach = 0;
    for (int i = 0; i + 1 < a.size(); i++) {
        reach = max(reach, i + a[i]);
        if (i == end) { jumps++; end = reach; }
    }
    return jumps;
}
```

![Each jump opens up the next section](diagrams/jump-game.svg)

<sub>Editable source: [`jump-game.drawio`](diagrams/jump-game.drawio)</sub>

---

## 4. Gas Station

*gas[i] is what you get, cost[i] what the way to the next station costs. From where can you drive once around?*

- If the total is negative, it's impossible.
- If you break down between start and i, then **no** station between them is a possible start either: you arrived at each of them with a tank ≥ 0, and still it wasn't enough. So continue directly at i + 1.

```cpp
int canCompleteCircuit(const vector<int>& gas, const vector<int>& cost) {
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < gas.size(); i++) {
        int d = gas[i] - cost[i];
        total += d;
        tank += d;
        if (tank < 0) { start = i + 1; tank = 0; }
    }
    return total < 0 ? -1 : start;
}
```

---

## 5. Fractional Knapsack

*Fill a bag with a limited weight. Goods can be divided (flour, gold dust).* Take the one with the best **value per kilogram** first:

```cpp
// items: (value, weight)
double fractionalKnapsack(vector<pair<double, double>> items, double capacity) {
    sort(items.begin(), items.end(),
         [](auto& a, auto& b) { return a.first * b.second > b.first * a.second; });
    double value = 0;
    for (auto [v, w] : items) {
        double take = min(w, capacity);
        value += v * take / w;
        capacity -= take;
    }
    return value;
}
```

```cpp
cout << fractionalKnapsack({{60, 10}, {100, 20}, {120, 30}}, 50) << "\n";
```

```text
240
```

If the items **can't** be divided (0/1 knapsack), the greedy approach fails: it would take the first two (160), but 100 + 120 = 220 would be better. Then you need [DP](../Dynamic%20Programming/DP%20on%20Subsequences.md). A favourite question about the difference between greedy and DP.

---

## 6. Two Passes: Candy

*Children in a row with ratings. Each gets at least one sweet, and whoever has a higher rating than their neighbour gets more. As few as possible.*

Both neighbours at once are confusing. Separately, it's simple: from left to right for the left neighbour, from right to left for the right one, and take the maximum:

```cpp
int candy(const vector<int>& r) {
    int n = r.size();
    vector<int> c(n, 1);
    for (int i = 1; i < n; i++) if (r[i] > r[i - 1]) c[i] = c[i - 1] + 1;
    for (int i = n - 2; i >= 0; i--) if (r[i] > r[i + 1]) c[i] = max(c[i], c[i + 1] + 1);
    return accumulate(c.begin(), c.end(), 0);
}
```

---

## 7. Deadlines

*Each job takes one day and has a deadline and a profit. Maximum profit?* Sort by deadline. Accept each job, and if there are more than days available, drop the one with the smallest profit (with a [heap](Heap%20and%20Priority%20Queue.md)):

```cpp
int jobScheduling(vector<pair<int, int>> jobs) {                // (deadline, profit)
    sort(jobs.begin(), jobs.end());
    priority_queue<int, vector<int>, greater<int>> chosen;
    int sum = 0;
    for (auto [deadline, profit] : jobs) {
        chosen.push(profit);
        sum += profit;
        if (chosen.size() > deadline) { sum -= chosen.top(); chosen.pop(); }
    }
    return sum;
}
```

"Accept first, regret later" is a useful variant of the greedy idea.

---

## 8. Known Greedy Algorithms

| Algorithm | Greedy choice |
|---|---|
| [Dijkstra](../Graphs/Dijkstra%20and%20Bellman%20Ford's%20Algos.md) | The closest unfinished node |
| [Kruskal](../Graphs/Minimum%20Spanning%20Tree.md) | The cheapest edge without a cycle |
| [Prim](../Graphs/Minimum%20Spanning%20Tree.md) | The cheapest edge to a new node |
| **Huffman coding** | Combine the two rarest letters |
| Interval problems | The one that ends first → [Intervals](Intervals.md) |

**Huffman** (used in ZIP and JPEG): frequent letters get short codes, rare ones long ones. Repeatedly combine the two smallest frequencies using a heap:

```cpp
int huffmanLength(const vector<int>& frequency) {               // total length in bits
    priority_queue<int, vector<int>, greater<int>> q(frequency.begin(), frequency.end());
    int bits = 0;
    while (q.size() > 1) {
        int a = q.top(); q.pop();
        int b = q.top(); q.pop();
        bits += a + b;                                      // everything below gets one bit more
        q.push(a + b);
    }
    return bits;
}
```

---

## 9. Greedy or DP?

1. Look for a simple rule ("always the largest / earliest / cheapest").
2. Try to **break** it with a small example, including ties and extreme values.
3. If you can't, justify it with an exchange argument.
4. If you find a counterexample → DP.

| | Greedy | DP |
|---|---|---|
| Decisions | One, final | Compares all |
| Time | Usually O(n log n) | O(n²), O(n · W) … |
| Justification | Must be proven | Follows from the recurrence |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Sorting by start instead of by end | Look for a counterexample |
| "It works in the examples" | Not a proof. Try small random cases against brute force |
| 0/1 knapsack by value per weight | DP |
| Division in the comparator | Multiply crosswise, avoids rounding errors |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 455 | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) | Easy |
| 860 | [Lemonade Change](https://leetcode.com/problems/lemonade-change/) | Easy |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium |
| 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium |
| 406 | [Queue Reconstruction by Height](https://leetcode.com/problems/queue-reconstruction-by-height/) | Medium |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium |
| 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium |
| 881 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium |
| 135 | [Candy](https://leetcode.com/problems/candy/) | Hard |
| 630 | [Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | Hard |
| 871 | [Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | Hard |

---

## Key Takeaways

- Always the best now, never reconsider.

- Only correct with a justification: exchange argument.

- Events: the one that ends first.

- Counterexample found → DP.

---

## Test yourself

<details>
<summary>1. What is the exchange argument?</summary>

You show that an optimal solution can be changed into the greedy one without becoming worse.
</details>

<details>
<summary>2. For which knapsack problem does greedy work?</summary>

For the fractional one, where items can be divided. Not for 0/1 knapsack.
</details>

<details>
<summary>3. Why do you sort by the end when choosing events?</summary>

The event that ends first leaves the most time for the others.
</details>

<details>
<summary>4. Give an example where taking the largest coin first is wrong.</summary>

Coins 1, 3, 4 and the amount 6: greedy needs three coins, 3 + 3 only two.
</details>

<details>
<summary>5. In Gas Station, why can you skip all the stations between the start and the breakdown?</summary>

You arrived at each of them with a tank of at least 0. Starting there with an empty tank wouldn't get you any further.
</details>

---

[← Prev: Heap and Priority Queue](Heap%20and%20Priority%20Queue.md) · [Subject index](../README.md) · [Next: Intervals →](Intervals.md)
