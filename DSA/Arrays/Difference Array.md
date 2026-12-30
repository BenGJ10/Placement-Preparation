# Difference Array

> **TL;DR:** The counterpart of the prefix sum. Adding a value to a whole range costs only **two changes**: `+x` at the start, `−x` just after the end. After **all** updates, one pass of prefix sums delivers the final array. q updates cost O(q + n) instead of O(q · n). It is made for "many range updates, one result at the end".

---

## 1. The Problem

An airline receives bookings: "5 seats on flights 1 to 3", "2 seats on flights 2 to 5" and 100,000 more. How many seats are booked on each flight?

If you go through the whole range for every booking, that's up to 10⁵ · 10⁵ steps.

**The idea:** don't write down how many people *are* on each flight but how the number **changes** from one flight to the next. A booking for 1 to 3 changes something at only two places: from flight 1 on, there are 5 more. From flight 4 on, there are 5 fewer.

---

## 2. Step by Step

Six flights (0 to 5), +5 on [1, 3] and +2 on [2, 5]:

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|--:|--:|--:|--:|--:|--:|--:|
| after +5 on [1, 3] | 0 | **5** | 0 | 0 | **−5** | 0 | 0 |
| after +2 on [2, 5] | 0 | 5 | **2** | 0 | −5 | 0 | **−2** |
| running sum = result | 0 | 5 | 7 | 7 | 2 | 2 | |

![Two changes per booking, then one running sum](diagrams/difference-array.svg)

<sub>Editable source: [`difference-array.drawio`](diagrams/difference-array.drawio)</sub>

```cpp
vector<long long> applyUpdates(int n, const vector<array<int,3>>& updates) {
    vector<long long> diff(n + 1, 0);                  // one more: space for the "end" at n
    for (auto [l, r, x] : updates) {
        diff[l] += x;
        diff[r + 1] -= x;
    }
    for (int i = 1; i < n; i++) diff[i] += diff[i - 1];
    diff.pop_back();
    return diff;
}
```

```cpp
for (long long x : applyUpdates(6, {{1, 3, 5}, {2, 5, 2}})) cout << x << " ";
cout << "\n";
```

```text
0 5 7 7 2 2
```

If the array isn't empty at the beginning, simply add the original values at the end.

---

## 3. Why Is It Correct?

The difference array of a is d[i] = a[i] − a[i−1]. The running sum of d gives a again, because everything in between cancels out. Prefix sum and difference are therefore **inverse** operations, like integrating and differentiating.

If you increase a[l..r] by x, all differences *within* the range stay the same. Only the one at the beginning and the one just after the end change.

---

## 4. Points in Time: Car Pooling

*A car has 4 seats. Passengers get on and off at certain kilometres. Does it always work out?* Each trip is a range update on the road:

```cpp
bool carPooling(const vector<vector<int>>& trips, int capacity) {      // {people, from, to}
    vector<int> change(1001, 0);
    for (auto& t : trips) {
        change[t[1]] += t[0];
        change[t[2]] -= t[0];                          // getting off at "to": free again there
    }
    int inside = 0;
    for (int c : change)
        if ((inside += c) > capacity) return false;
    return true;
}
```

**Look at the end carefully.** Is the last position included (`r + 1`) or not (`to`)? This is the most frequent error with this technique.

### When the coordinates are huge

For times up to 10⁹, an array is too large. Then use a `map` in which only the points of change are stored. This is called a **sweep line**:

```cpp
int maxAtTheSameTime(const vector<pair<int,int>>& meetings) {          // [start, end)
    map<int, int> change;
    for (auto [s, e] : meetings) { change[s]++; change[e]--; }
    int now = 0, best = 0;
    for (auto [time, c] : change) best = max(best, now += c);
    return best;
}
```

This is the number of meeting rooms needed. More about it in [Intervals](../Heaps%20and%20Greedy/Intervals.md).

---

## 5. Two Dimensions

To add x to a rectangle, four corners change. Afterwards, sum up the rows and then the columns:

![Four corners change for one rectangle](diagrams/difference-2d.svg)

<sub>Editable source: [`difference-2d.drawio`](diagrams/difference-2d.drawio)</sub>

```cpp
vector<vector<int>> updateRectangles(int m, int n, const vector<array<int,5>>& updates) {
    vector<vector<int>> d(m + 1, vector<int>(n + 1, 0));
    for (auto [r1, c1, r2, c2, x] : updates) {
        d[r1][c1] += x;      d[r1][c2 + 1] -= x;
        d[r2 + 1][c1] -= x;  d[r2 + 1][c2 + 1] += x;
    }
    for (int i = 0; i < m; i++)
        for (int j = 1; j < n; j++) d[i][j] += d[i][j - 1];
    for (int i = 1; i < m; i++)
        for (int j = 0; j < n; j++) d[i][j] += d[i - 1][j];
    d.pop_back();
    for (auto& row : d) row.pop_back();
    return d;
}
```

---

## 6. Which Tool When?

| | Range update | Query | Suitable if |
|---|---|---|---|
| Plain array | O(n) | O(1) | Few updates |
| **Difference array** | **O(1)** | O(n) once at the end | All updates first, then one result |
| Prefix sum | O(n) | **O(1)** per range | No updates, many questions |
| Fenwick / segment tree | O(log n) | O(log n) | Updates and questions mixed |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Array of size n | n + 1, otherwise `r + 1` is outside |
| Asking in between | The array is only correct after the running sum |
| Inclusive and exclusive mixed up | Read the task: is the end part of it? |
| Overflow | `long long` |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 370 | [Range Addition](https://leetcode.com/problems/range-addition/) 🔒 | Medium |
| 731 | [My Calendar II](https://leetcode.com/problems/my-calendar-ii/) | Medium |
| 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium |
| 1109 | [Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | Medium |
| 1589 | [Maximum Sum Obtained of Any Permutation](https://leetcode.com/problems/maximum-sum-obtained-of-any-permutation/) | Medium |
| 2381 | [Shifting Letters II](https://leetcode.com/problems/shifting-letters-ii/) | Medium |
| 2536 | [Increment Submatrices by One](https://leetcode.com/problems/increment-submatrices-by-one/) | Medium |
| 995 | [Minimum Number of K Consecutive Bit Flips](https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Range update: +x at l, −x at r + 1.

- One running sum at the end makes the final array.

- The difference array is the inverse of the prefix sum.

- For huge coordinates: a `map` of changes (sweep line).

- Mixed updates and questions need a tree.

---

## Test yourself

<details>
<summary>1. Why are only two changes necessary for a range update?</summary>

Only the difference at the beginning and the one just after the end change. Within the range, everything moves by the same amount.
</details>

<details>
<summary>2. Why does the array have size n + 1?</summary>

If the range ends at the last element, `r + 1` is equal to n.
</details>

<details>
<summary>3. When is the difference array unsuitable?</summary>

When values are asked for between the updates.
</details>

<details>
<summary>4. What is the relationship to the prefix sum?</summary>

They are inverse to each other. The prefix sum of the difference array is the original.
</details>

<details>
<summary>5. How do you handle times up to 10⁹?</summary>

With a `map` that stores only the points of change, a sweep line.
</details>

---

[← Prev: Prefix Sum Patterns](Prefix%20Sum%20Patterns.md) · [Subject index](../README.md) · [Next: Kadane and Classic Array Algorithms →](Kadane%20and%20Classic%20Array%20Algorithms.md)
