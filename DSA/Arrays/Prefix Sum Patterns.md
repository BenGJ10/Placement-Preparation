# Prefix Sum Patterns

> **TL;DR:** Add up the array once, and afterwards every range sum costs only **one subtraction**: sum(l..r) = P[r+1] − P[l]. Combined with a **hash map**, this finds subarrays with a certain sum in O(n), even with **negative** numbers, where the sliding window fails. In two dimensions, four values are enough for any rectangle.

---

## 1. The Idea

A shop has the sales of 100,000 days. The boss keeps asking: "How much from day 300 to day 5,000?" Adding it up each time costs O(n) per question.

But if you know the **total up to each day**, a subtraction is enough. It is like the kilometre stones on a road: nobody measures the distance from town to town, everybody subtracts the two numbers.

![The prefix array, and a range sum as a difference](diagrams/prefix-sum.svg)

<sub>Editable source: [`prefix-sum.drawio`](diagrams/prefix-sum.drawio)</sub>

```cpp
struct RangeSum {
    vector<long long> P;                                 // P[i] = sum of the first i elements
    RangeSum(const vector<int>& a) : P(a.size() + 1, 0) {
        for (int i = 0; i < a.size(); i++) P[i + 1] = P[i] + a[i];
    }
    long long sum(int l, int r) const { return P[r + 1] - P[l]; }     // both included
};
```

```cpp
RangeSum s({3, 1, 4, 1, 5, 9});
cout << s.sum(1, 3) << " " << s.sum(0, 5) << "\n";
```

```text
6 23
```

**Why one element more?** P[0] = 0 stands for "nothing added yet". So the case l = 0 doesn't need special treatment. This one additional zero prevents most off-by-one errors.

Preparation O(n), each question O(1).

---

## 2. Subarray with Sum k

*How many contiguous parts have the sum k?* Negative numbers are allowed.

The sum of a part is a difference of two prefix sums. We look for **P[j] − P[i] = k**, that is, **P[i] = P[j] − k**. So at each position, we ask: *how often has the value "current sum − k" already occurred?*

```cpp
int countSubarrays(const vector<int>& a, int k) {
    unordered_map<long long, int> seen = {{0, 1}};       // the empty prefix
    long long sum = 0;
    int count = 0;
    for (int x : a) {
        sum += x;
        auto it = seen.find(sum - k);
        if (it != seen.end()) count += it->second;
        seen[sum]++;
    }
    return count;
}
```

An example with a = {3, 4, −7, 5, 2} and k = 7:

| x | Sum | Looking for sum − 7 | Seen before | Count |
|--:|--:|--:|---|--:|
| 3 | 3 | −4 | 0 times | 0 |
| 4 | 7 | 0 | 1 time (the empty prefix) | 1 |
| −7 | 0 | −7 | 0 times | 1 |
| 5 | 5 | −2 | 0 times | 1 |
| 2 | 7 | 0 | **2 times** | 3 |

```cpp
cout << countSubarrays({3, 4, -7, 5, 2}, 7) << "\n";     // {3,4}, {3,4,-7,5,2}, {5,2}
```

```text
3
```

![Two equal prefix sums mean that the part between them has the sum 0](diagrams/prefix-hashmap.svg)

<sub>Editable source: [`prefix-hashmap.drawio`](diagrams/prefix-hashmap.drawio)</sub>

**The entry {0, 1} is indispensable.** Without it, all parts that begin at index 0 would be missing.

**First look, then insert.** With k = 0, a prefix would otherwise find itself.

---

## 3. The Longest Instead of the Number

For the longest part with sum k, you don't store how often a sum occurred but **where it occurred first**:

```cpp
int longestWithSum(const vector<int>& a, long long k) {
    unordered_map<long long, int> first = {{0, -1}};
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < a.size(); i++) {
        sum += a[i];
        if (first.count(sum - k)) best = max(best, i - first[sum - k]);
        first.emplace(sum, i);                           // only inserts if it is new
    }
    return best;
}
```

---

## 4. Translate the Problem into a Sum

Many problems don't look like prefix sums at first.

**As many 0s as 1s.** Count a 0 as −1. "Equal number" then means "sum 0":

```cpp
int equalZerosAndOnes(vector<int> a) {
    for (int& x : a) if (x == 0) x = -1;
    return longestWithSum(a, 0);
}
```

**Sum divisible by k.** Two prefix sums with the **same remainder** differ by a multiple of k:

```cpp
int divisibleByK(const vector<int>& a, int k) {
    vector<int> remainder(k, 0);
    remainder[0] = 1;
    int sum = 0, count = 0;
    for (int x : a) {
        sum = ((sum + x) % k + k) % k;                   // in C++, % can be negative
        count += remainder[sum]++;
    }
    return count;
}
```

**XOR instead of sum.** The same works for every operation that can be undone, for example XOR.

---

## 5. Prefix and Suffix

*Product of all elements except the own one, without dividing.* For each position: product of everything to the left × product of everything to the right.

```cpp
vector<int> productExceptSelf(const vector<int>& a) {
    int n = a.size();
    vector<int> result(n, 1);
    for (int i = 1; i < n; i++) result[i] = result[i - 1] * a[i - 1];       // left part
    for (int i = n - 1, right = 1; i >= 0; i--) {                           // times right part
        result[i] *= right;
        right *= a[i];
    }
    return result;
}
```

**Why not simply divide the total product?** Because of zeros.

---

## 6. Two Dimensions

P[i][j] is the sum of the rectangle from the top left corner. For any rectangle, you subtract the part above and the part on the left. The corner was then subtracted twice, so it is added again:

![Whole minus top minus left plus corner](diagrams/prefix-2d.svg)

<sub>Editable source: [`prefix-2d.drawio`](diagrams/prefix-2d.drawio)</sub>

```cpp
struct MatrixSum {
    vector<vector<int>> P;
    MatrixSum(const vector<vector<int>>& m) : P(m.size() + 1, vector<int>(m[0].size() + 1, 0)) {
        for (int i = 0; i < m.size(); i++)
            for (int j = 0; j < m[0].size(); j++)
                P[i + 1][j + 1] = m[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j];
    }
    int sum(int r1, int c1, int r2, int c2) const {
        return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1];
    }
};
```

---

## 7. Limits

- **The array changes between the questions.** Then every change would cost O(n). Use a [Fenwick or segment tree](../Trees/Segment%20Tree%20and%20Fenwick%20Tree.md).
- **Many range *updates*, one final result:** [Difference Array](Difference%20Array.md), the counterpart.
- **Minimum or maximum of a range:** can't be subtracted. Use a sparse table or a segment tree.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Forgetting `{0, 1}` or `{0, -1}` | Parts from index 0 are missing |
| `int` for the sums | `long long` |
| Negative remainder | `((x % k) + k) % k` |
| Overwriting the first occurrence | `emplace` keeps the first one |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 303 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy |
| 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium |
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium |
| 325 | [Maximum Size Subarray Sum Equals k](https://leetcode.com/problems/maximum-size-subarray-sum-equals-k/) 🔒 | Medium |
| 523 | [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Medium |
| 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium |
| 974 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium |
| 1314 | [Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum/) | Medium |
| 1658 | [Minimum Operations to Reduce X to Zero](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/) | Medium |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- sum(l..r) = P[r+1] − P[l], with P[0] = 0.

- "Subarray with sum k" = two prefix sums with the difference k → hash map.

- It also works with negative numbers.

- Many problems become sums after a small translation (0 → −1, remainders).

- 2D: whole − top − left + corner.

---

## Test yourself

<details>
<summary>1. Why does the prefix array have one element more than the original?</summary>

P[0] = 0 makes the formula valid for ranges that begin at index 0.
</details>

<details>
<summary>2. Why does the map start with {0, 1} when counting subarrays?</summary>

The empty prefix counts too. Otherwise the parts that begin at index 0 would be missing.
</details>

<details>
<summary>3. When do you use prefix sums with a hash map instead of a sliding window?</summary>

For exact sums when the array contains negative numbers.
</details>

<details>
<summary>4. How do you find the longest part with an equal number of 0s and 1s?</summary>

Count 0 as −1 and look for the longest part with the sum 0.
</details>

<details>
<summary>5. Which formula gives the sum of a rectangle?</summary>

Whole − part above − part to the left + corner.
</details>

<details>
<summary>6. Why doesn't the idea work for the minimum of a range?</summary>

A minimum can't be undone by subtracting.
</details>

---

[← Prev: Sliding Window Patterns](Sliding%20Window%20Patterns.md) · [Subject index](../README.md) · [Next: Difference Array →](Difference%20Array.md)
