# Quick Sort

> **TL;DR:** Choose an element (**pivot**), put the smaller ones to its left and the larger ones to its right (**partition**), and do the same with both sides. The pivot is then in its final place. **O(n log n) on average**, O(n²) in the worst case, which a **random pivot** practically excludes. In place, not stable, and very fast in practice. The same partitioning finds the k-th smallest element in O(n): **quickselect**.

---

## 1. The Idea

The gym teacher calls Meera to the front: "Everyone shorter to the left, everyone taller to the right!" Now Meera is exactly where she belongs, and both groups can be sorted independently. Nobody ever has to change sides again.

![Each pivot is in its final place, both sides are sorted separately](diagrams/quick-sort-tree.svg)

<sub>Editable source: [`quick-sort-tree.drawio`](diagrams/quick-sort-tree.drawio)</sub>

In contrast to merge sort, the work is done **before** the recursion. Nothing has to be merged at the end.

---

## 2. Lomuto Partition

Simple to remember. The last element is the pivot. `i` marks the border of the smaller ones:

```cpp
int lomuto(vector<int>& a, int low, int high) {
    int pivot = a[high], i = low;                       // [low, i) is smaller than the pivot
    for (int j = low; j < high; j++)
        if (a[j] < pivot) swap(a[i++], a[j]);
    swap(a[i], a[high]);                                // pivot to its place
    return i;
}
```

{4, 9, 2, 7, 5}, pivot 5:

| j | a[j] | Smaller than 5? | Array |
|:-:|:-:|:-:|---|
| 0 | 4 | ✓ | **4** 9 2 7 5 |
| 1 | 9 | ✗ | 4 9 2 7 5 |
| 2 | 2 | ✓, swap with 9 | **4 2** 9 7 5 |
| 3 | 7 | ✗ | 4 2 9 7 5 |
| end | | pivot to place 2 | 4 2 **5** 7 9 |

![The border between smaller and larger elements moves to the right](diagrams/lomuto.svg)

<sub>Editable source: [`lomuto.drawio`](diagrams/lomuto.drawio)</sub>

---

## 3. The Complete Method

```cpp
mt19937 rng(42);

void quickSort(vector<int>& a, int low, int high) {
    while (low < high) {
        swap(a[low + rng() % (high - low + 1)], a[high]);     // random pivot
        int p = lomuto(a, low, high);
        if (p - low < high - p) {                             // smaller side recursively,
            quickSort(a, low, p - 1);
            low = p + 1;                                      // larger side in the loop
        } else {
            quickSort(a, p + 1, high);
            high = p - 1;
        }
    }
}
```

```cpp
vector<int> a = {4, 9, 2, 7, 5};
quickSort(a, 0, a.size() - 1);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
2 4 5 7 9
```

The loop instead of the second recursive call ensures that the recursion never becomes deeper than log₂ n. Otherwise the stack could overflow in the worst case.

---

## 4. The Worst Case

If the pivot is always the smallest or largest element, one side is empty. Then there are n levels instead of log n:

n + (n − 1) + (n − 2) + … = **O(n²)**

This happens, for example, if the array is already **sorted** and you always take the last element. Unfortunately, sorted data is quite common.

| Remedy | Effect |
|---|---|
| **Random pivot** | No particular input is bad any more. O(n²) becomes extremely unlikely |
| **Median of three** | Median of first, middle and last element |
| **Introsort** | Switch to heap sort if the recursion gets too deep. Guarantees O(n log n) |
| **Three-way partition** | Helps with many equal elements |

### Many equal elements

If all elements are equal, even a random pivot doesn't help Lomuto: every split is as uneven as possible. The three-way partition collects all elements equal to the pivot in the middle:

```cpp
void quickSort3(vector<int>& a, int low, int high) {
    if (low >= high) return;
    int pivot = a[low + rng() % (high - low + 1)];
    int lt = low, i = low, gt = high;                    // < pivot | == pivot | unknown | > pivot
    while (i <= gt) {
        if (a[i] < pivot) swap(a[lt++], a[i++]);
        else if (a[i] > pivot) swap(a[i], a[gt--]);
        else i++;
    }
    quickSort3(a, low, lt - 1);
    quickSort3(a, gt + 1, high);
}
```

It is the same idea as in [Sort Colors](../Arrays/Two%20Pointers%20Patterns.md).

---

## 5. Hoare Partition

The original version. Two pointers move towards each other and swap what is on the wrong side. It needs about three times fewer swaps than Lomuto:

```cpp
int hoare(vector<int>& a, int low, int high) {
    int pivot = a[low + (high - low) / 2], i = low - 1, j = high + 1;
    while (true) {
        do i++; while (a[i] < pivot);
        do j--; while (a[j] > pivot);
        if (i >= j) return j;                       // j is the border, not the pivot's place!
        swap(a[i], a[j]);
    }
}
void quickSortHoare(vector<int>& a, int low, int high) {
    if (low >= high) return;
    int p = hoare(a, low, high);
    quickSortHoare(a, low, p);                           // p is included here
    quickSortHoare(a, p + 1, high);
}
```

**The difference that people often stumble over:** with Hoare, the pivot isn't necessarily at position p afterwards. So the left call goes up to `p` and not to `p - 1`.

---

## 6. Quickselect: the k-th Smallest

After a partition, the pivot is in its final place p. If you look for place k, only **one** side is still interesting:

```cpp
int quickSelect(vector<int> a, int k) {                  // k = 0: the smallest
    int low = 0, high = (int)a.size() - 1;
    while (true) {
        swap(a[low + rng() % (high - low + 1)], a[high]);
        int p = lomuto(a, low, high);
        if (p == k) return a[p];
        if (p < k) low = p + 1; else high = p - 1;
    }
}
```

With good splits: n + n/2 + n/4 + … = 2n, so **O(n) on average**. In C++, this is `nth_element`. It is one of the best answers to "Kth Largest Element".

---

## 7. Why Is It Usually Faster Than Merge Sort?

Both are O(n log n), but quicksort

- works in the array itself, without copying back and forth,
- runs through the memory in order, so the CPU cache is well used,
- has a very short inner loop.

**Not stable**, because swaps go over long distances.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Fixed pivot at the edge | O(n²) for sorted data |
| Hoare with `p - 1` | Wrong results |
| Forgetting many equal values | O(n²) with Lomuto |
| "Quicksort needs no memory" | O(log n) for the recursion, up to O(n) if done badly |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium |
| 324 | [Wiggle Sort II](https://leetcode.com/problems/wiggle-sort-ii/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium |

---

## Key Takeaways

- Partition, then sort both sides. The pivot is in its final place.

- Average O(n log n), worst case O(n²). A random pivot helps.

- Many equal elements: three-way partition.

- Quickselect: only one side, O(n) on average.

---

## Test yourself

<details>
<summary>1. When does the worst case occur?</summary>

When the pivot is always the smallest or largest element, for example with sorted data and a fixed pivot at the edge.
</details>

<details>
<summary>2. How do you avoid it?</summary>

With a random pivot, median of three, or introsort.
</details>

<details>
<summary>3. What is the difference between Lomuto and Hoare?</summary>

With Lomuto, the pivot is in its final place afterwards. Hoare only returns a border and needs fewer swaps.
</details>

<details>
<summary>4. Why is quickselect O(n) and not O(n log n)?</summary>

It continues with only one side: n + n/2 + n/4 + … is about 2n.
</details>

<details>
<summary>5. Is quicksort stable?</summary>

No. Swaps over long distances can change the order of equal elements.
</details>

<details>
<summary>6. Why do you recurse only into the smaller side?</summary>

Then the recursion depth stays at O(log n), even with bad splits.
</details>

---

[← Prev: Merge Sort](Merge%20Sort.md) · [Subject index](../README.md) · [Next: Heap Sort →](Heap%20Sort.md)
