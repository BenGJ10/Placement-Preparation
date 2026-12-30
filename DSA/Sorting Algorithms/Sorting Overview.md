# Sorting Overview

> **TL;DR:** Simple methods (bubble, selection, insertion) need O(n²). Good ones (**merge, quick, heap**) need O(n log n), and with comparisons alone it can't be done faster. If the values are small integers, **counting, radix and bucket sort** get by without comparisons and reach O(n). In practice you call `sort()`, but interviewers ask for **stability**, **memory**, **worst case** and which method fits when.

---

## 1. Why Learn It If sort() Exists?

- The ideas come back everywhere: *merging*, *partitioning*, *heap*, *divide and conquer*.
- Many problems become easy **after** sorting: duplicates stand side by side, pairs can be found with [two pointers](../Arrays/Two%20Pointers%20Patterns.md), intervals can be merged.
- "Explain quicksort" is still one of the most common questions.

---

## 2. Terms

### Stable

A sorting method is **stable** if equal elements keep their original order.

![Sorting by mark: stable keeps the order of the names](diagrams/stable-vs-unstable.svg)

<sub>Editable source: [`stable-vs-unstable.drawio`](diagrams/stable-vs-unstable.drawio)</sub>

Why does it matter? You have sorted a list by name and now sort it by mark. With a stable method, students with the same mark are still in alphabetical order.

### In place

Needs only little additional memory, usually O(1) or O(log n) for the recursion.

### Adaptive

Becomes faster if the data is already nearly sorted.

### Comparison-based

Only uses the question "is a < b?". Counting, radix and bucket sort use the *value* itself instead.

---

## 3. All Methods at a Glance

| Method | Best | Average | Worst | Memory | Stable |
|---|---|---|---|---|:-:|
| [Bubble](Bubble%20Sort.md) | O(n) | O(n²) | O(n²) | O(1) | ✓ |
| [Selection](Selection%20Sort.md) | O(n²) | O(n²) | O(n²) | O(1) | ✗ |
| [Insertion](Insertion%20Sort.md) | O(n) | O(n²) | O(n²) | O(1) | ✓ |
| [Merge](Merge%20Sort.md) | O(n log n) | O(n log n) | O(n log n) | O(n) | ✓ |
| [Quick](Quick%20Sort.md) | O(n log n) | O(n log n) | **O(n²)** | O(log n) | ✗ |
| [Heap](Heap%20Sort.md) | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ |
| [Counting](Counting%20Sort.md) | O(n + k) | O(n + k) | O(n + k) | O(n + k) | ✓ |
| [Radix](Radix%20Sort.md) | O(d(n + b)) | O(d(n + b)) | O(d(n + b)) | O(n + b) | ✓ |
| [Bucket](Bucket%20Sort.md) | O(n) | O(n) | O(n²) | O(n) | ✓ |

*k = range of values, d = number of digits, b = base*

**Memory aid for "not stable":** the methods that swap over long distances, namely **selection, quick and heap**.

---

## 4. Why Not Faster Than n log n?

There are n! possible orders of n elements. Each comparison has two answers, so it can at best halve the possibilities. To get from n! to 1, you need at least log₂(n!) ≈ n log₂ n comparisons.

![Three elements have six orders, so at least three comparisons are needed](diagrams/decision-tree-sorting.svg)

<sub>Editable source: [`decision-tree-sorting.drawio`](diagrams/decision-tree-sorting.drawio)</sub>

For 3 elements: 3! = 6 orders. Two comparisons distinguish only 4 cases, so you need at least 3.

Counting sort isn't a contradiction. It doesn't compare at all but uses the value as an index.

---

## 5. Which One When?

| Situation | Method | Why |
|---|---|---|
| Nothing special | `sort()` (introsort) | Fast on average, guaranteed O(n log n) |
| Order of equal elements must remain | `stable_sort()` (merge) | Stable |
| Very small (n < 20) or nearly sorted | Insertion | Little overhead |
| Hardly any memory, guaranteed time | Heap | O(1) memory |
| Linked list | Merge | Needs no index access |
| Larger than the memory | External merge sort | Reads from the front to the back |
| Integers in a small range | Counting | O(n) |
| Long numbers, many of them | Radix | O(d · n) |
| Only the k largest | Heap or quickselect | You don't have to sort everything |

### What is behind sort()?

- **C++ `std::sort`: introsort.** Starts with quicksort. If the recursion gets too deep, it switches to heapsort (no O(n²)), and it finishes small parts with insertion sort. Not stable.
- **Python and Java (objects): Timsort.** A merge sort that uses parts that are already sorted. Stable.
- **Java (primitive types):** quicksort with two pivots. Here stability doesn't matter, since two equal numbers can't be told apart.

---

## 6. Problems That Become Easy Through Sorting

**Merge intervals:** sort by start, and then everything that overlaps stands side by side. See [Intervals](../Heaps%20and%20Greedy/Intervals.md).

**Largest number from {3, 30, 34, 5, 9}:** the solution is only the right comparator. Is "3" + "30" larger or "30" + "3"?

```cpp
string largestNumber(const vector<int>& a) {
    vector<string> s;
    for (int x : a) s.push_back(to_string(x));
    sort(s.begin(), s.end(), [](const string& x, const string& y) { return x + y > y + x; });
    if (s[0] == "0") return "0";                              // only zeros
    string result;
    for (auto& x : s) result += x;
    return result;
}
```

```cpp
cout << largestNumber({3, 30, 34, 5, 9}) << "\n";
```

```text
9534330
```

---

## Common Mistakes

| Mistake | Correct |
|---|---|
| "Quicksort is always O(n log n)" | O(n²) in the worst case, avoided by a random pivot |
| "Counting sort is always the fastest" | Only if the range of values is small |
| "`std::sort` is stable" | No. `std::stable_sort` is |
| Comparator with `<=` | Undefined behaviour |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy |
| 1122 | [Relative Sort Array](https://leetcode.com/problems/relative-sort-array/) | Easy |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium |
| 179 | [Largest Number](https://leetcode.com/problems/largest-number/) | Medium |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) 🔒 | Medium |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium |
| 791 | [Custom Sort String](https://leetcode.com/problems/custom-sort-string/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- With comparisons alone, nothing is faster than O(n log n).

- Stable: bubble, insertion, merge, counting, radix. Not stable: selection, quick, heap.

- Merge: stable and reliable, but O(n) memory. Quick: fast, with a bad worst case. Heap: O(1) memory.

- `std::sort` is introsort, a mixture of quick, heap and insertion sort.

---

## Test yourself

<details>
<summary>1. What does stable mean, and when do you need it?</summary>

Equal elements keep their order. It matters when sorting by several criteria one after another.
</details>

<details>
<summary>2. Why can't a comparison-based method be faster than O(n log n)?</summary>

There are n! orders, and each comparison can at best halve the number of possibilities. That requires log₂(n!) ≈ n log n comparisons.
</details>

<details>
<summary>3. Which method does <code>std::sort</code> use?</summary>

Introsort: quicksort, switching to heapsort if the recursion gets too deep, and insertion sort for small parts.
</details>

<details>
<summary>4. Which O(n log n) method would you choose for a linked list?</summary>

Merge sort, because it needs no index access.
</details>

<details>
<summary>5. A million exam marks from 0 to 100. How do you sort them?</summary>

Counting sort: O(n + 101).
</details>

---

[← Prev: Binary Search on Answer](../Searching%20Algorithms/Binary%20Search%20on%20Answer.md) · [Subject index](../README.md) · [Next: Bubble Sort →](Bubble%20Sort.md)
