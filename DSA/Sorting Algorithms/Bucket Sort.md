# Bucket Sort

> **TL;DR:** Distribute the elements to **buckets** according to their value range, sort each bucket, and put them together. If the values are **evenly distributed**, each bucket contains only a few elements, and everything together is O(n) on average. If all land in one bucket, it becomes as slow as the method inside. The idea "bucket = frequency" solves *Top K Frequent Elements* in O(n).

---

## 1. The Idea

Sorting post: first by city, then by district, then by street. Nobody compares a letter to Delhi with one to Pune. After a rough distribution, only small piles have to be sorted.

![Distribute, sort each bucket, put together](diagrams/bucket-sort.svg)

<sub>Editable source: [`bucket-sort.drawio`](diagrams/bucket-sort.drawio)</sub>

---

## 2. Decimal Numbers from 0 to 1

```cpp
void bucketSort(vector<double>& a) {                    // values in [0, 1)
    int n = a.size();
    vector<vector<double>> buckets(n);
    for (double x : a) buckets[(int)(x * n)].push_back(x);         // 1. distribute
    int i = 0;
    for (auto& b : buckets) {
        sort(b.begin(), b.end());                                  // 2. sort (small)
        for (double x : b) a[i++] = x;                             // 3. put together
    }
}
```

```cpp
vector<double> a = {0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68};
bucketSort(a);
for (double x : a) cout << x << " ";
cout << "\n";
```

```text
0.12 0.17 0.21 0.23 0.26 0.39 0.68 0.72 0.78 0.94
```

With ten elements, 0.78 lands in bucket ⌊0.78 · 10⌋ = 7, together with 0.72.

For any range, first convert: `index = (x − min) / (max − min) · (n − 1)`.

```cpp
void bucketSortRange(vector<double>& a) {
    if (a.empty()) return;
    int n = a.size();
    double low = *min_element(a.begin(), a.end()), high = *max_element(a.begin(), a.end());
    if (low == high) return;                                       // all equal
    vector<vector<double>> buckets(n);
    for (double x : a) buckets[(int)((x - low) / (high - low) * (n - 1))].push_back(x);
    int i = 0;
    for (auto& b : buckets) {
        sort(b.begin(), b.end());
        for (double x : b) a[i++] = x;
    }
}
```

---

## 3. Complexity

| Case | Time | When |
|---|---|---|
| Average | O(n) | Even distribution, about n buckets |
| Worst | O(n²) with insertion sort in the buckets, O(n log n) with `sort` | Everything in one bucket |

Memory O(n). **Stable**, if the method within the buckets is stable (insertion sort or `stable_sort`; the code above with `sort` isn't).

**Why O(n)?** With n elements in n buckets, there is one element per bucket on average. Even though some have two or three, sorting them costs only a constant amount on average.

![Even distribution compared with everything in one bucket](diagrams/bucket-distribution.svg)

<sub>Editable source: [`bucket-distribution.drawio`](diagrams/bucket-distribution.drawio)</sub>

Everything depends on the **distribution**. Incomes, for example, are extremely uneven: 99% of the people would land in the first bucket.

---

## 4. The Most Useful Application: Buckets by Frequency

*The k most frequent elements.* With a heap, it is O(n log k). But the frequency lies between 1 and n, so it can be an index:

```cpp
vector<int> topKFrequent(const vector<int>& a, int k) {
    unordered_map<int, int> count;
    for (int x : a) count[x]++;
    vector<vector<int>> buckets(a.size() + 1);          // buckets[f] = all with frequency f
    for (auto& [x, f] : count) buckets[f].push_back(x);
    vector<int> result;
    for (int f = a.size(); f > 0 && result.size() < k; f--)
        for (int x : buckets[f])
            if (result.size() < k) result.push_back(x);
    return result;
}
```

O(n), and that is often the follow-up question: "Can you do it without a heap?"

---

## 5. Maximum Gap

*The largest difference between neighbours in sorted order, in O(n).* Another beautiful bucket idea. n numbers between min and max have n − 1 gaps, so the largest is **at least** the average (max − min)/(n − 1). If the buckets are no wider than that, you don't have to look for it *within* a bucket. So you only need the minimum and maximum of each one:

```cpp
int maximumGap(const vector<int>& a) {
    int n = a.size();
    if (n < 2) return 0;
    int low = *min_element(a.begin(), a.end()), high = *max_element(a.begin(), a.end());
    int width = max(1, (high - low) / (n - 1)), m = (high - low) / width + 1;
    vector<int> mn(m, INT_MAX), mx(m, INT_MIN);
    for (int x : a) {
        int b = (x - low) / width;
        mn[b] = min(mn[b], x);
        mx[b] = max(mx[b], x);
    }
    int best = 0, previous = low;
    for (int b = 0; b < m; b++) {
        if (mn[b] == INT_MAX) continue;                 // empty bucket
        best = max(best, mn[b] - previous);
        previous = mx[b];
    }
    return best;
}
```

---

## 6. Compared with Its Relatives

| | Bucket = | Within the bucket |
|---|---|---|
| [Counting sort](Counting%20Sort.md) | Exactly one value | Nothing to do |
| **Bucket sort** | A range of values | Has to be sorted |
| [Radix sort](Radix%20Sort.md) | One digit | The next digit takes care of it |

Counting sort is therefore a bucket sort with one bucket per value.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| `x * n` with x = 1.0 | Index n: outside. Limit it with `min(n - 1, …)` |
| Dividing by (max − min) = 0 | Check for equal values first |
| Using it for uneven data | The advantage is gone |
| Negative index for negative numbers | Subtract the minimum |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 164 | [Maximum Gap](https://leetcode.com/problems/maximum-gap/) | Medium |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium |
| 220 | [Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/) | Hard |

---

## Key Takeaways

- Distribute roughly, sort in small groups, put together.

- O(n) on average, if the data is evenly distributed.

- Frequency as the bucket number: top k in O(n).

- Counting sort is the special case with one bucket per value.

---

## Test yourself

<details>
<summary>1. What does the speed of bucket sort depend on?</summary>

On whether the values are evenly distributed over the buckets.
</details>

<details>
<summary>2. What is the worst case?</summary>

All elements land in one bucket. Then only the method within the bucket counts.
</details>

<details>
<summary>3. How do you find the k most frequent elements in O(n)?</summary>

Count with a hash map, put the elements into buckets by frequency, and collect from the highest frequency downwards.
</details>

<details>
<summary>4. How is counting sort related to bucket sort?</summary>

It is bucket sort with exactly one bucket for each value.
</details>

<details>
<summary>5. When is bucket sort preferable to counting sort?</summary>

For decimal numbers or a very large range with evenly distributed values.
</details>

---

[← Prev: Radix Sort](Radix%20Sort.md) · [Subject index](../README.md) · [Next: Introduction to Recursion →](../Recursion/Introduction%20to%20Recursion.md)
