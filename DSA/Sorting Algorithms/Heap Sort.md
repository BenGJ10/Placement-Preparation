# Heap Sort

> **TL;DR:** Turn the array into a **max-heap**, so that the largest element is at the front. Swap it with the last one, make the heap one smaller, and repair it. Repeat. **Guaranteed O(n log n) with O(1) memory**, a combination that neither merge sort nor quicksort offers. Not stable, and usually slower than quicksort in practice, because it jumps around in memory.

---

## 1. The Heap in the Array

A **max-heap** is a complete binary tree in which each parent is at least as large as its children. It needs no pointers. The array itself is the tree:

![The tree and the array are the same thing](diagrams/heap-as-array.svg)

<sub>Editable source: [`heap-as-array.drawio`](diagrams/heap-as-array.drawio)</sub>

| Relationship (index i, starting at 0) | Index |
|---|---|
| Left child | 2i + 1 |
| Right child | 2i + 2 |
| Parent | (i − 1) / 2 |
| Last node with children | n/2 − 1 |

The heap isn't sorted. It only guarantees that the largest element is at the top. More about heaps as a data structure can be found in [Heap and Priority Queue](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md).

---

## 2. Sift Down

If a single element violates the rule, it sinks: swap it with its **larger** child until everything is right again.

```cpp
void siftDown(vector<int>& a, int i, int size) {
    while (true) {
        int largest = i, l = 2 * i + 1, r = 2 * i + 2;
        if (l < size && a[l] > a[largest]) largest = l;
        if (r < size && a[r] > a[largest]) largest = r;
        if (largest == i) return;                       // in the right place
        swap(a[i], a[largest]);
        i = largest;
    }
}
```

At most as many steps as the tree is high: O(log n).

---

## 3. The Method

```cpp
void heapSort(vector<int>& a) {
    int n = a.size();
    for (int i = n / 2 - 1; i >= 0; i--) siftDown(a, i, n);      // 1. build the heap
    for (int end = n - 1; end > 0; end--) {
        swap(a[0], a[end]);                                      // 2. largest to the end
        siftDown(a, 0, end);                                     // 3. repair the rest
    }
}
```

```cpp
vector<int> a = {4, 10, 3, 5, 1};
heapSort(a);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
1 3 4 5 10
```

{4, 10, 3, 5, 1}:

| Step | Array |
|---|---|
| Build the heap | 10 5 3 4 1 |
| 10 to the end, repair | 5 4 3 1 **10** |
| 5 to the end, repair | 4 1 3 **5 10** |
| 4 to the end, repair | 3 1 **4 5 10** |
| 3 to the end, finished | 1 **3 4 5 10** |

![The heap shrinks, the sorted part grows at the end](diagrams/heap-sort-steps.svg)

<sub>Editable source: [`heap-sort-steps.drawio`](diagrams/heap-sort-steps.drawio)</sub>

**Why a max-heap for ascending order?** The largest element goes to the end, and exactly there space becomes free when the heap shrinks. With a min-heap, you would need a second array.

---

## 4. Building the Heap Is O(n)

It looks like n/2 · log n. But most nodes are at the **bottom** and sink only a little:

| Level from the bottom | Nodes | Steps each |
|---|---|---|
| 0 (leaves) | n/2 | 0 |
| 1 | n/4 | 1 |
| 2 | n/8 | 2 |
| 3 | n/16 | 3 |

n · (1/4 + 2/8 + 3/16 + …) = n · 1. So **O(n)** in total. This is a favourite question in interviews.

The other way round, inserting one element after another at the bottom and letting them rise costs O(n log n), because then the *many* nodes at the bottom have the long way.

---

## 5. Complexity

| | |
|---|---|
| Time | O(n log n): O(n) for building + n times O(log n) |
| Memory | O(1), `siftDown` works without recursion |
| Stable | No: swapping with the last element jumps over others |
| Adaptive | No |

---

## 6. Why Isn't It the Standard Then?

On paper, it is the best. In practice, quicksort is usually clearly faster, because heap sort **jumps** through the array: from i to 2i + 1, to 4i + 3 … Almost every access is in another place, so the CPU cache helps very little.

But it is the **safety net** of `std::sort`: if quicksort goes wrong, introsort switches to heap sort and thus guarantees O(n log n).

| | Heap | Quick | Merge |
|---|---|---|---|
| Worst case | **O(n log n)** | O(n²) | **O(n log n)** |
| Memory | **O(1)** | O(log n) | O(n) |
| Stable | ✗ | ✗ | ✓ |
| Speed in practice | Medium | Fast | Good |

**Suitable** for embedded systems with little memory and for real-time systems that need a guaranteed time. **Partial sorting:** to get the k largest elements, build a heap (O(n)) and take k times: O(n + k log n).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Swapping with the first larger child | Always with the **larger** of the two |
| Building from the front | From n/2 − 1 back to 0 |
| `siftDown(a, 0, n)` after swapping | The size has to shrink: `end` |
| "A heap is a sorted array" | Only the top is known |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium |

---

## Key Takeaways

- Largest to the end, heap one smaller, repair.

- O(n log n) guaranteed, O(1) memory.

- Building a heap is O(n), because most nodes are at the bottom.

- Slower than quicksort in practice because of jumps in memory. Safety net in introsort.

---

## Test yourself

<details>
<summary>1. At which index are the children of node i?</summary>

2i + 1 and 2i + 2 (counting from 0).
</details>

<details>
<summary>2. Why is building a heap O(n) and not O(n log n)?</summary>

Half of the nodes are leaves and don't move. The higher a node, the longer its way, but there are correspondingly fewer such nodes.
</details>

<details>
<summary>3. Why do you use a max-heap to sort in ascending order?</summary>

The largest element goes to the end, where the shrinking heap frees up a place.
</details>

<details>
<summary>4. What advantage does heap sort have over merge sort and quicksort?</summary>

O(n log n) guaranteed (unlike quicksort) with O(1) memory (unlike merge sort).
</details>

<details>
<summary>5. Why is it slower than quicksort in practice?</summary>

It jumps through the array, so the CPU cache is used badly.
</details>

---

[← Prev: Quick Sort](Quick%20Sort.md) · [Subject index](../README.md) · [Next: Counting Sort →](Counting%20Sort.md)
