# Binary Search on the Answer

> **TL;DR:** Sometimes you don't search in an array but among all **possible answers**. If you can check for a value x "Is x sufficient?", and if from some point on the answer is always yes, then you can use binary search for this point. Signal words: **"minimize the maximum"**, **"maximize the minimum"**, "smallest speed / capacity so that …". Effort: O(check · log(range)).

---

## 1. An Example

*Koko eats bananas. There are piles of 3, 6, 7 and 11. In each hour, she chooses one pile and eats up to k bananas of it. She has 8 hours. What is the smallest k?*

Calculating k directly is difficult. But **checking** a given k is easy:

| k | Hours | Enough for 8? |
|--:|---|:-:|
| 1 | 3 + 6 + 7 + 11 = 27 | ✗ |
| 2 | 2 + 3 + 4 + 6 = 15 | ✗ |
| 3 | 1 + 2 + 3 + 4 = 10 | ✗ |
| **4** | 1 + 2 + 2 + 3 = 8 | **✓** |
| 5 | 1 + 2 + 2 + 3 = 8 | ✓ |
| 11 | 1 + 1 + 1 + 1 = 4 | ✓ |

✗ ✗ ✗ ✓ ✓ ✓ … Whoever eats faster never needs longer. So there is exactly one border, and we look for the **first ✓**.

![The search takes place in the range of possible answers](diagrams/answer-space.svg)

<sub>Editable source: [`answer-space.drawio`](diagrams/answer-space.drawio)</sub>

```cpp
int minEatingSpeed(const vector<int>& piles, int hours) {
    auto enough = [&](int k) {
        long long needed = 0;
        for (int p : piles) needed += (p + k - 1) / k;           // rounded up
        return needed <= hours;
    };
    int low = 1, high = *max_element(piles.begin(), piles.end());
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (enough(mid)) high = mid;                             // perhaps it can be smaller
        else low = mid + 1;
    }
    return low;
}
```

```cpp
cout << minEatingSpeed({3, 6, 7, 11}, 8) << "\n";
```

```text
4
```

---

## 2. The Recipe

1. **What is the answer?** A number: speed, capacity, distance, day.
2. **Range:** what is the smallest and the largest answer that is possible?
3. **Check:** write `possible(x)`. Usually a simple greedy loop.
4. **Monotonic?** If x works, does x + 1 work too (or x − 1)? If not, the method isn't allowed.
5. **Direction:** first true (minimum) or last true (maximum)?

| Wanted | Pattern | Loop |
|---|---|---|
| **Smallest** x that works | F F F T T T | `if (ok(mid)) high = mid; else low = mid + 1;` |
| **Largest** x that works | T T T F F F | `mid` rounded **up**, `if (ok(mid)) low = mid; else high = mid - 1;` |

In the second case, `mid` has to be rounded up: `low + (high - low + 1) / 2`. Otherwise there is an endless loop with two elements.

---

## 3. Minimize the Maximum

*Divide an array into k contiguous parts so that the largest sum of a part is as small as possible.* {7, 2, 5, 10, 8} with k = 2 → [7, 2, 5] and [10, 8], largest sum 18.

**Turn the question round:** "If no part may be larger than S, how many parts do I need?" That is easy: fill each part as full as possible.

```cpp
int partsNeeded(const vector<int>& a, long long limit) {
    int parts = 1;
    long long sum = 0;
    for (int x : a) {
        if (sum + x > limit) { parts++; sum = 0; }               // start a new part
        sum += x;
    }
    return parts;
}
long long splitArray(const vector<int>& a, int k) {
    long long low = *max_element(a.begin(), a.end());            // each element must fit
    long long high = accumulate(a.begin(), a.end(), 0LL);        // everything in one part
    while (low < high) {
        long long mid = low + (high - low) / 2;
        if (partsNeeded(a, mid) <= k) high = mid;
        else low = mid + 1;
    }
    return low;
}
```

```cpp
cout << splitArray({7, 2, 5, 10, 8}, 2) << "\n";
```

```text
18
```

![A limit of 17 needs three parts, a limit of 18 only two](diagrams/split-array.svg)

<sub>Editable source: [`split-array.drawio`](diagrams/split-array.drawio)</sub>

**The same problem in other clothes:** *book allocation* (students read consecutive books, the largest number of pages should be minimal), *painter's partition* (painters paint consecutive boards), *ship packages within D days* (smallest capacity). Whoever has understood one of them can solve all four.

---

## 4. Maximize the Minimum

*Aggressive cows: place k cows in stalls so that the smallest distance between two is as large as possible.* Check: "Can I place k cows with a distance of at least d?" Place each one as early as possible:

```cpp
int aggressiveCows(vector<int> stalls, int cows) {
    sort(stalls.begin(), stalls.end());                          // don't forget!
    auto possible = [&](int d) {
        int placed = 1, last = stalls[0];
        for (int s : stalls)
            if (s - last >= d) { placed++; last = s; }
        return placed >= cows;
    };
    int low = 0, high = stalls.back() - stalls.front();
    while (low < high) {
        int mid = low + (high - low + 1) / 2;                    // rounded up
        if (possible(mid)) low = mid;                            // perhaps it can be larger
        else high = mid - 1;
    }
    return low;
}
```

```cpp
cout << aggressiveCows({1, 2, 8, 4, 9}, 3) << "\n";              // stalls 1, 4 and 8 (or 9)
```

```text
3
```

---

## 5. k-th Smallest

*k-th smallest value in a table whose rows and columns are sorted.* The check is now: "How many values are ≤ x?" The smallest x with at least k values is the answer:

```cpp
int kthSmallest(const vector<vector<int>>& m, int k) {
    int n = m.size(), low = m[0][0], high = m[n - 1][n - 1];
    while (low < high) {
        int mid = low + (high - low) / 2, count = 0;
        for (int row = 0, col = n - 1; row < n; row++) {         // staircase: O(n)
            while (col >= 0 && m[row][col] > mid) col--;
            count += col + 1;
        }
        if (count >= k) high = mid;
        else low = mid + 1;
    }
    return low;
}
```

**Is `low` really in the table?** Yes. It is the *smallest* number with at least k values ≤ it, and the count only changes at values that exist.

**Integer square root** is the simplest example: the largest x with x · x ≤ n.

```cpp
int integerRoot(int n) {
    long long low = 0, high = n;
    while (low < high) {
        long long mid = low + (high - low + 1) / 2;
        if (mid * mid <= n) low = mid; else high = mid - 1;
    }
    return low;
}
```

---

## 6. How Do I Recognize It?

- "**Minimize the maximum**" or "**maximize the minimum**"
- "Smallest … **so that** it is possible to …"
- The answer is a number in a known range, and the range is large (up to 10⁹)
- Checking is easy, calculating directly is hard

**Effort:** O(n · log(range)). With n = 10⁵ and a range of 10⁹, that is 10⁵ · 30 = 3 million steps.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Lower border too small | For splitting: the largest element, not 0 or 1 |
| Not checking monotonicity | "If x works, does x + 1 work?" Say it aloud |
| Rounding down when looking for the largest | `(high - low + 1) / 2` |
| `int` in the check | Sums as `long long` |
| Forgetting to sort | For cows, magnets and similar problems |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Medium |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium |
| 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium |
| 1283 | [Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/) | Medium |
| 1482 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium |
| 1552 | [Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | Medium |
| 2187 | [Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/) | Medium |
| 2439 | [Minimize Maximum of Array](https://leetcode.com/problems/minimize-maximum-of-array/) | Medium |
| 410 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard |
| 719 | [Find K-th Smallest Pair Distance](https://leetcode.com/problems/find-k-th-smallest-pair-distance/) | Hard |
| 774 | [Minimize Max Distance to Gas Station](https://leetcode.com/problems/minimize-max-distance-to-gas-station/) 🔒 | Hard |

🔒 = needs a LeetCode subscription

*Magnetic Force Between Two Balls* is the aggressive cows problem. *Split Array Largest Sum* is book allocation and painter's partition.

---

## Key Takeaways

- Search among the answers and not in the array.

- Checking must be easy and monotonic.

- Minimum: first true. Maximum: last true, with `mid` rounded up.

- Book allocation, painters, ships and split array are the same problem.

---

## Test yourself

<details>
<summary>1. What is the requirement for binary search on the answer?</summary>

Monotonicity: from some value on, the check is always true (or always false).
</details>

<details>
<summary>2. Which phrases in a task point to this technique?</summary>

"Minimize the maximum", "maximize the minimum", "smallest capacity / speed so that …".
</details>

<details>
<summary>3. Why is the lower border for "split array" the largest element?</summary>

Every element has to fit into a part, so no smaller limit is possible.
</details>

<details>
<summary>4. Why must <code>mid</code> be rounded up when looking for the largest valid value?</summary>

Otherwise, with two remaining values, mid equals low and the loop never ends.
</details>

<details>
<summary>5. What is the complexity?</summary>

Cost of one check × log(size of the answer range).
</details>

---

[← Prev: Binary Search](Binary%20Search.md) · [Subject index](../README.md) · [Next: Sorting Overview →](../Sorting%20Algorithms/Sorting%20Overview.md)
