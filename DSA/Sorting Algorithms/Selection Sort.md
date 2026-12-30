# Selection Sort

> **TL;DR:** Look for the smallest element of the unsorted part and put it at the front. Repeat. Always about n²/2 comparisons, no matter how the data looks, but **at most n − 1 swaps**. That is its only strength: it suits cases in which writing is expensive. In place, not stable, not adaptive.

---

## 1. The Idea

You sort cards by laying them all out on the table and always taking the smallest one. The array is divided into two parts: sorted on the left, unsorted on the right. In each round, the border moves one place to the right.

![In each round, the smallest remaining element is moved to the front](diagrams/selection-sort.svg)

<sub>Editable source: [`selection-sort.drawio`](diagrams/selection-sort.drawio)</sub>

---

## 2. Going Through It

{64, 25, 12, 22, 11}:

| Round | Smallest | After the swap |
|:-:|:-:|---|
| 1 | 11 | **11** 25 12 22 64 |
| 2 | 12 | **11 12** 25 22 64 |
| 3 | 22 | **11 12 22** 25 64 |
| 4 | 25 | **11 12 22 25** 64 |

The last element is automatically right, so n − 1 rounds are enough.

---

## 3. The Code

```cpp
void selectionSort(vector<int>& a) {
    int n = a.size();
    for (int i = 0; i < n - 1; i++) {
        int smallest = i;
        for (int j = i + 1; j < n; j++)
            if (a[j] < a[smallest]) smallest = j;       // remember only the position
        if (smallest != i) swap(a[i], a[smallest]);     // one swap per round
    }
}
```

```cpp
vector<int> a = {64, 25, 12, 22, 11};
selectionSort(a);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
11 12 22 25 64
```

---

## 4. Complexity

| | Comparisons | Swaps |
|---|---|---|
| Best, average, worst | n(n − 1)/2, always | At most n − 1 |

**Why doesn't sorted data help?** To be sure that an element is the smallest, you have to look at *all* the remaining ones. The method learns nothing from the comparisons for the next round.

[Heap sort](Heap%20Sort.md) is the same idea, but improved: it finds the largest element with a heap in O(log n) instead of O(n).

---

## 5. Why Isn't It Stable?

An example with two fives, 5a and 5b:

```text
5a 5b 2          the smallest is 2, swap with 5a
2  5b 5a         5b is now in front of 5a: the order has changed
```

![The swap over a long distance jumps over an equal element](diagrams/selection-not-stable.svg)

<sub>Editable source: [`selection-not-stable.drawio`](diagrams/selection-not-stable.drawio)</sub>

The **long** swap jumps over equal elements. If you *shift* everything instead of swapping, the method becomes stable but loses its advantage of few writes.

---

## 6. When Is It Useful?

- **Writing is expensive.** Flash memory wears out with every write access, or the elements are very large. With at most n − 1 swaps, selection sort writes very little. (Cycle sort is even better, with the minimum possible number of writes.)
- **You only need the k smallest** elements and k is tiny: after k rounds, you can stop. O(n · k).
- For very small arrays in which simplicity counts.

| | Selection | Bubble | Insertion |
|---|---|---|---|
| Comparisons (random) | n²/2 | n²/2 | n²/4 |
| Writes | **at most 2n** | up to n² | up to n²/2 |
| Sorted data | O(n²) | O(n) | O(n) |
| Stable | ✗ | ✓ | ✓ |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Swapping as soon as something smaller appears | Remember the position, swap once at the end |
| Claiming that it is stable | Give the example with the two fives |
| "O(n) in the best case" | It is always O(n²) |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1051 | [Height Checker](https://leetcode.com/problems/height-checker/) | Easy |
| 2037 | [Minimum Number of Moves to Seat Everyone](https://leetcode.com/problems/minimum-number-of-moves-to-seat-everyone/) | Easy |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 1151 | [Minimum Swaps to Group All 1's Together](https://leetcode.com/problems/minimum-swaps-to-group-all-1s-together/) 🔒 | Medium |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Look for the smallest, put it at the front, repeat.

- Always n²/2 comparisons, but at most n − 1 swaps.

- Not stable, because of the long swaps.

- Heap sort is its fast relative.

---

## Test yourself

<details>
<summary>1. How many swaps does selection sort perform at most?</summary>

n − 1, one per round.
</details>

<details>
<summary>2. Why is it O(n²) even for sorted data?</summary>

To find the smallest element, all the remaining ones must be examined in every round.
</details>

<details>
<summary>3. Show that it isn't stable.</summary>

5a, 5b, 2: the 2 is swapped with 5a, and then 5b stands in front of 5a.
</details>

<details>
<summary>4. When would you prefer selection sort?</summary>

When write operations are very expensive, because it swaps so rarely.
</details>

<details>
<summary>5. How is it related to heap sort?</summary>

Both take the extreme element in each round. Heap sort finds it with a heap in O(log n).
</details>

---

[← Prev: Bubble Sort](Bubble%20Sort.md) · [Subject index](../README.md) · [Next: Insertion Sort →](Insertion%20Sort.md)
