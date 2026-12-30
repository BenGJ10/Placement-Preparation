# Insertion Sort

> **TL;DR:** Take the next element and insert it into the already sorted part on the left, like playing cards in your hand. O(n²) in general, but **O(n) for nearly sorted data** and very fast for small arrays. Stable, in place, works even while the data is still arriving. That's why `std::sort` and Timsort use it for small parts.

---

## 1. The Idea

You pick up cards one by one. The cards in your hand are always sorted. You take a new one, move the larger ones to the right, and put it into the gap.

![The 5 is inserted into the sorted part](diagrams/insertion-sort.svg)

<sub>Editable source: [`insertion-sort.drawio`](diagrams/insertion-sort.drawio)</sub>

---

## 2. Going Through It

{8, 3, 5, 1}:

| Take | Shift | Result |
|:-:|---|---|
| 3 | 8 → | **3 8** 5 1 |
| 5 | 8 → | **3 5 8** 1 |
| 1 | 8 →, 5 →, 3 → | **1 3 5 8** |

---

## 3. The Code

```cpp
void insertionSort(vector<int>& a) {
    for (int i = 1; i < a.size(); i++) {
        int card = a[i];
        int j = i - 1;
        while (j >= 0 && a[j] > card) {         // larger ones move to the right
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = card;                        // into the gap
    }
}
```

```cpp
vector<int> a = {8, 3, 5, 1};
insertionSort(a);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
1 3 5 8
```

**The order of the conditions is important:** first `j >= 0`, then `a[j]`. The other way round, you would read `a[-1]`.

**Shifting instead of swapping:** a swap means three assignments, a shift only one. This makes it noticeably faster than bubble sort.

---

## 4. Complexity

| Case | Time | Example |
|---|---|---|
| Best | O(n) | Already sorted: one comparison each |
| Average | O(n²), about n²/4 | Random |
| Worst | O(n²), about n²/2 | Sorted backwards |

More precisely: **O(n + number of inversions)**. If every element is at most k places away from its goal, the effort is only O(n · k). This is what *adaptive* means.

**Memory:** O(1). **Stable:** yes, because of `>` and not `>=`. An equal element stops the shifting, and the new one lands behind it.

---

## 5. Why Is a "Slow" Method in the Standard Library?

Big-O hides constants. Quicksort and merge sort have overhead: function calls, choosing a pivot, copying. For small arrays, this overhead outweighs everything else.

![For small n, insertion sort needs fewer steps than n log n methods](diagrams/insertion-crossover.svg)

<sub>Editable source: [`insertion-crossover.drawio`](diagrams/insertion-crossover.drawio)</sub>

So libraries work with a mixture:

- **`std::sort`** (introsort) leaves parts of up to 16 elements and finishes them with insertion sort.
- **Timsort** (Python, Java) extends short sorted runs to 32–64 elements with insertion sort before merging them.

---

## 6. Variants

**Binary insertion sort:** find the place with [binary search](../Searching%20Algorithms/Binary%20Search.md). Only O(n log n) comparisons, but the shifting remains, so O(n²) in total. Useful if comparing is expensive (long strings).

**Shell sort:** first sort elements that are far apart, then with smaller and smaller distances. In the end, only nearly sorted data is left, which is what insertion sort loves. The complexity depends on the distances and lies between O(n log² n) and O(n²).

**Online:** it can sort data that is still arriving one by one. Selection sort can't, because the smallest element might still come.

---

## 7. Comparison

| | Insertion | Bubble | Selection |
|---|---|---|---|
| Comparisons (average) | **n²/4** | n²/2 | n²/2 |
| Already sorted | **O(n)** | O(n) | O(n²) |
| Stable | ✓ | ✓ | ✗ |
| Data arriving one by one | ✓ | ✗ | ✗ |

Of the three simple methods, insertion sort is almost always the best.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Not saving `a[i]` | It is overwritten by the first shift |
| `a[j] > card && j >= 0` | Access outside the array |
| `a[j] = card` | One position too far to the left |
| `>=` | Not stable any more |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 905 | [Sort Array By Parity](https://leetcode.com/problems/sort-array-by-parity/) | Easy |
| 147 | [Insertion Sort List](https://leetcode.com/problems/insertion-sort-list/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard |

---

## Key Takeaways

- The left part is always sorted. The next element is inserted.

- O(n + inversions): excellent for nearly sorted data.

- Faster than O(n log n) methods for small arrays, so it is part of the standard libraries.

- Stable, in place, online.

---

## Test yourself

<details>
<summary>1. For which data is insertion sort particularly fast?</summary>

For nearly sorted data and for very small arrays.
</details>

<details>
<summary>2. Why is it stable?</summary>

Only strictly larger elements are shifted, so the new element lands behind equal ones.
</details>

<details>
<summary>3. Does binary search make it O(n log n)?</summary>

Only the comparisons. Shifting still needs O(n²).
</details>

<details>
<summary>4. Why does <code>std::sort</code> use it for small parts?</summary>

It has hardly any overhead and is therefore faster than quicksort there.
</details>

<details>
<summary>5. Every element is at most 3 places from its goal. What is the complexity?</summary>

O(3n) = O(n).
</details>

---

[← Prev: Selection Sort](Selection%20Sort.md) · [Subject index](../README.md) · [Next: Merge Sort →](Merge%20Sort.md)
