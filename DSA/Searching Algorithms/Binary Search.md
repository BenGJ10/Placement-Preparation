# Binary Search

> **TL;DR:** Each comparison halves the search range: a million elements need only 20 steps. The requirement isn't really "sorted" but **monotonic**: there is a point from which a condition is true for good. If you remember only one version, take **"first position at which the condition is true"** (`lower_bound`). Almost all variants can be reduced to it, including rotated arrays and peaks.

---

## 1. The Idea

You look for a name in a telephone directory. You open it in the middle. The name comes earlier in the alphabet, so you can forget the entire right half. After 20 such steps, one page out of a million is left.

![The search range is halved with every step](diagrams/binary-search.svg)

<sub>Editable source: [`binary-search.drawio`](diagrams/binary-search.drawio)</sub>

```cpp
int binarySearch(const vector<int>& a, int target) {
    int low = 0, high = (int)a.size() - 1;               // both borders included
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) low = mid + 1;              // mid is ruled out too
        else high = mid - 1;
    }
    return -1;
}
```

```cpp
vector<int> a = {2, 4, 6, 8, 10, 12, 14};
cout << binarySearch(a, 10) << " " << binarySearch(a, 5) << "\n";
```

```text
4 -1
```

**Why `low + (high - low) / 2`?** `(low + high)` can exceed the range of an `int` with very large arrays. This mistake was in Java's standard library for nine years.

If the array is sorted in **descending** order, only the direction of the comparison is swapped.

---

## 2. The Most Useful Version: First True

Think of the array as a row of answers to a yes/no question:

```text
a[i] >= 8 ?     2  4  6  8  10  12
                F  F  F  T  T   T
                         ^ first true
```

```cpp
int lowerBound(const vector<int>& a, int target) {       // first index with a[i] >= target
    int low = 0, high = a.size();                        // high is not included
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (a[mid] >= target) high = mid;                // true: mid could be the answer
        else low = mid + 1;                              // false: definitely further right
    }
    return low;                                          // a.size() if there is none
}
int upperBound(const vector<int>& a, int target) {       // first index with a[i] > target
    int low = 0, high = a.size();
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (a[mid] > target) high = mid;
        else low = mid + 1;
    }
    return low;
}
```

![Both bounds enclose all equal elements](diagrams/lower-upper-bound.svg)

<sub>Editable source: [`lower-upper-bound.drawio`](diagrams/lower-upper-bound.drawio)</sub>

Everything else follows from it:

| Wanted | Formula |
|---|---|
| First occurrence of x | lb = lowerBound(x), if a[lb] == x |
| Last occurrence | upperBound(x) − 1 |
| Number of x | upperBound(x) − lowerBound(x) |
| Position at which x would be inserted | lowerBound(x) |
| Largest element < x | a[lowerBound(x) − 1] |

```cpp
vector<int> a = {1, 3, 3, 3, 5, 8};
int first = lowerBound(a, 3), after = upperBound(a, 3);
cout << "first " << first << ", last " << after - 1 << ", count " << after - first << "\n";
cout << "insert 4 at " << lowerBound(a, 4) << ", 9 at " << lowerBound(a, 9) << "\n";
```

```text
first 1, last 3, count 3
insert 4 at 4, 9 at 6
```

In C++, you can use `std::lower_bound` and `std::upper_bound` directly.

### Two kinds of loops

| | `while (low <= high)` | `while (low < high)` |
|---|---|---|
| `high` starts at | n − 1 | n |
| When true | store the answer, `high = mid - 1` | `high = mid` |
| End | `low > high` | `low == high` = answer |

Choose **one** and stay with it. Most errors arise when both are mixed: `while (low < high)` with `low = mid` runs forever.

---

## 3. Rotated Array

*{4, 5, 6, 7, 0, 1, 2}: find 0 in O(log n).* The array is no longer sorted, but **one half always is**. Compare with the left border to find out which one:

![One of the two halves is always sorted](diagrams/rotated-search.svg)

<sub>Editable source: [`rotated-search.drawio`](diagrams/rotated-search.drawio)</sub>

```cpp
int searchRotated(const vector<int>& a, int target) {
    int low = 0, high = (int)a.size() - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target) return mid;
        if (a[low] <= a[mid]) {                                      // left half is sorted
            if (a[low] <= target && target < a[mid]) high = mid - 1;
            else low = mid + 1;
        } else {                                                     // right half is sorted
            if (a[mid] < target && target <= a[high]) low = mid + 1;
            else high = mid - 1;
        }
    }
    return -1;
}

int findMinimum(const vector<int>& a) {                 // index of the smallest = the rotation
    int low = 0, high = (int)a.size() - 1;
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (a[mid] > a[high]) low = mid + 1;            // the drop is to the right
        else high = mid;
    }
    return low;
}
```

**With duplicates**, you sometimes can't tell which half is sorted (1 1 1 0 1). Then only `low++` helps, and the worst case becomes O(n).

---

## 4. Without a Sorted Array: Peak

*An element that is larger than its neighbours.* If a[mid] < a[mid + 1], it goes uphill to the right, so there **must** be a peak on this side:

```cpp
int findPeak(const vector<int>& a) {
    int low = 0, high = (int)a.size() - 1;
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (a[mid] < a[mid + 1]) low = mid + 1;         // uphill
        else high = mid;
    }
    return low;
}
```

This shows what really matters: it must be **certain in which half a solution lies**. The array doesn't have to be sorted for that.

---

## 5. Further Variants

**Sorted matrix** (each row continues the previous one): treat it as one long array. Index k is at row k / columns, column k % columns.

**Rows and columns each sorted:** start in the top right corner. Too large → left, too small → down. This is O(m + n).

**Unknown length:** double the upper border (1, 2, 4, 8 …) until the value there is large enough, then search normally.

**Fractions:** *√2 with 6 decimal places.* Halve 100 times instead of comparing `low <= high`:

```cpp
double squareRoot(double x) {
    double low = 0, high = max(1.0, x);
    for (int i = 0; i < 100; i++) {
        double mid = (low + high) / 2;
        (mid * mid <= x ? low : high) = mid;
    }
    return low;
}
bool searchMatrix(const vector<vector<int>>& m, int target) {        // rows and columns sorted
    int row = 0, col = (int)m[0].size() - 1;
    while (row < m.size() && col >= 0) {
        if (m[row][col] == target) return true;
        if (m[row][col] > target) col--; else row++;
    }
    return false;
}
```

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| `low = mid` with rounding down | Endless loop with two elements |
| Mixing the two kinds of loops | The last element is overlooked |
| `(low + high) / 2` | Overflow with large values |
| Not checking the result of `lowerBound` | It may be a.size(), or another value may be there |
| Searching in an unsorted array | Wrong answers without an error message |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy |
| 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy |
| 374 | [Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/) | Easy |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium |
| 81 | [Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) | Medium |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium |
| 162 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium |
| 240 | [Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium |
| 540 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Medium |
| 852 | [Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array/) | Medium |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard |

---

## Key Takeaways

- Binary search needs monotonicity: it must be clear in which half the solution lies.

- "First position with a true condition" is the most versatile version.

- Number of equal elements = upperBound − lowerBound.

- In a rotated array, one half is always sorted.

- Decide on one kind of loop and stay with it.

---

## Test yourself

<details>
<summary>1. How many steps does binary search need for one billion elements?</summary>

About 30, because 2³⁰ is approximately one billion.
</details>

<details>
<summary>2. What does <code>lower_bound</code> return if all elements are smaller?</summary>

The position after the last element.
</details>

<details>
<summary>3. How do you count how often a value appears in a sorted array?</summary>

upperBound − lowerBound, in O(log n).
</details>

<details>
<summary>4. How do you recognize the sorted half in a rotated array?</summary>

If a[low] <= a[mid], the left half is sorted, otherwise the right one.
</details>

<details>
<summary>5. Why can you find a peak with binary search although the array isn't sorted?</summary>

If it goes uphill to the right, there must be a peak on that side. So it is clear which half is sufficient.
</details>

<details>
<summary>6. Why does <code>while (low &lt; high)</code> with <code>low = mid</code> run forever?</summary>

With two elements, mid equals low, so nothing changes.
</details>

---

[← Prev: String Pattern Matching](../Strings%20and%20Hashing/String%20Pattern%20Matching.md) · [Subject index](../README.md) · [Next: Binary Search on Answer →](Binary%20Search%20on%20Answer.md)
