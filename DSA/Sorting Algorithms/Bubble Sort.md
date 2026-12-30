# Bubble Sort

> **TL;DR:** Compare neighbours and swap them if they are in the wrong order. After each pass, the largest remaining element is at the end, like a bubble that rises. O(n²) on average and in the worst case, O(n) if the array is already sorted **and** you stop after a pass without a swap. Stable, in place, and unsuitable for practical use.

---

## 1. The Idea

People stand in a row and should line up by height, but everyone can only see their direct neighbour. Each pair compares: if the left one is taller, they swap. If you go through the row once, the tallest person inevitably arrives at the right end.

![The first pass carries the largest element to the end](diagrams/bubble-sort-pass.svg)

<sub>Editable source: [`bubble-sort-pass.drawio`](diagrams/bubble-sort-pass.drawio)</sub>

---

## 2. Going Through It

{5, 1, 4, 2, 8}:

| Pass | Result | Swaps |
|:-:|---|:-:|
| 1 | 1 4 2 5 **8** | 3 |
| 2 | 1 2 4 **5 8** | 1 |
| 3 | 1 2 **4 5 8** | 0 → finished |

After pass *i*, the last *i* elements are in their final place. So the inner loop can become shorter each time.

---

## 3. The Code

```cpp
void bubbleSort(vector<int>& a) {
    int n = a.size();
    for (int pass = 0; pass < n - 1; pass++) {
        bool swapped = false;
        for (int i = 0; i < n - 1 - pass; i++) {        // the end is already sorted
            if (a[i] > a[i + 1]) {
                swap(a[i], a[i + 1]);
                swapped = true;
            }
        }
        if (!swapped) return;                           // no swap: everything is in order
    }
}
```

```cpp
vector<int> a = {5, 1, 4, 2, 8};
bubbleSort(a);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
1 2 4 5 8
```

Without the variable `swapped`, the method always needs O(n²), even with sorted data. This small improvement is exactly what is asked for in interviews.

---

## 4. Complexity

| Case | Comparisons | Swaps | Example |
|---|---|---|---|
| Best | n − 1 | 0 | Already sorted |
| Average | about n²/2 | about n²/4 | Random |
| Worst | n(n − 1)/2 | n(n − 1)/2 | Sorted backwards |

**Memory:** O(1).

**Number of swaps = number of inversions.** An *inversion* is a pair in the wrong order. Each swap of two neighbours removes exactly one. If a question is "How many neighbouring swaps are at least necessary?", the answer is therefore the number of inversions. They can be counted faster with [merge sort](Merge%20Sort.md).

---

## 5. Stable? Yes

Equal neighbours aren't swapped, because the condition is `>` and not `>=`. With `>=`, the method would lose its stability and would never stop early with equal elements.

---

## 6. Rabbits and Turtles

Large elements at the front move to the end in a single pass (*rabbits*). Small elements at the end move only **one** place to the left per pass (*turtles*). For {2, 3, 4, 5, 1}, the 1 alone causes four passes.

**Cocktail sort** goes back and forth alternately and helps with this case, but it remains at O(n²).

---

## 7. When Is It Used?

Practically never. [Insertion sort](Insertion%20Sort.md) is just as simple, also stable, and faster in almost every case. Bubble sort is useful

- for learning loops and invariants,
- for checking whether an array is sorted (one pass),
- as a starting point for the question "How could it be improved?".

| | Bubble | Selection | Insertion |
|---|---|---|---|
| Swaps | Many | At most n − 1 | Shifts instead of swaps |
| Nearly sorted | Fast only without turtles | O(n²) | Fast |
| Stable | ✓ | ✗ | ✓ |

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Inner loop up to n − 1 | `a[i + 1]` is outside the array |
| `>=` instead of `>` | Not stable, unnecessary swaps |
| Forgetting `- pass` | Correct, but twice as many comparisons |
| Forgetting `swapped` | No O(n) in the best case |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1051 | [Height Checker](https://leetcode.com/problems/height-checker/) | Easy |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |

---

## Key Takeaways

- Neighbours are compared and swapped. The largest rises to the end.

- With early stopping, O(n) for sorted data, otherwise O(n²).

- Number of swaps = number of inversions.

- Stable and in place, but too slow for practice.

---

## Test yourself

<details>
<summary>1. What is certain after the k-th pass?</summary>

The k largest elements are in their final places at the end.
</details>

<details>
<summary>2. How do you achieve O(n) in the best case?</summary>

Remember whether there was a swap. If a pass had none, stop.
</details>

<details>
<summary>3. Is bubble sort stable?</summary>

Yes, as long as only strictly larger elements are swapped.
</details>

<details>
<summary>4. How many swaps does {3, 2, 1} need?</summary>

3, because there are three inversions: (3,2), (3,1) and (2,1).
</details>

<details>
<summary>5. Why is insertion sort preferred?</summary>

It does fewer operations, shifts instead of swapping, and works better with nearly sorted data.
</details>

---

[← Prev: Sorting Overview](Sorting%20Overview.md) · [Subject index](../README.md) · [Next: Selection Sort →](Selection%20Sort.md)
