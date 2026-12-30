# Merge Sort

> **TL;DR:** Divide the array in half, sort both halves (recursively) and **merge** the two sorted halves. **Always O(n log n)**, stable, but O(n) additional memory. It is the first choice for linked lists, for data that doesn't fit into memory, and when stability is required. The merging step also solves other problems, such as **counting inversions**.

---

## 1. The Idea: Divide and Conquer

Merging two *sorted* piles of cards into one is easy: always take the smaller of the two top cards. Each card is touched once.

How do you get two sorted piles? Divide again and again until each pile has one card. One card is always sorted.

![Divide down to single elements, then merge upwards](diagrams/merge-sort-tree.svg)

<sub>Editable source: [`merge-sort-tree.drawio`](diagrams/merge-sort-tree.drawio)</sub>

---

## 2. The Code

```cpp
void merge(vector<int>& a, vector<int>& temp, int left, int mid, int right) {
    int i = left, j = mid + 1, k = left;
    while (i <= mid && j <= right)
        temp[k++] = (a[i] <= a[j]) ? a[i++] : a[j++];       // <= keeps it stable
    while (i <= mid)   temp[k++] = a[i++];                  // the rest of the left half
    while (j <= right) temp[k++] = a[j++];                  // or of the right half
    for (int x = left; x <= right; x++) a[x] = temp[x];
}

void mergeSort(vector<int>& a, vector<int>& temp, int left, int right) {
    if (left >= right) return;                              // 0 or 1 element
    int mid = left + (right - left) / 2;
    mergeSort(a, temp, left, mid);
    mergeSort(a, temp, mid + 1, right);
    if (a[mid] <= a[mid + 1]) return;                       // already in order
    merge(a, temp, left, mid, right);
}
void mergeSort(vector<int>& a) {
    vector<int> temp(a.size());                             // create only once
    mergeSort(a, temp, 0, (int)a.size() - 1);
}
```

```cpp
vector<int> a = {38, 27, 43, 3, 9, 82, 10};
mergeSort(a);
for (int x : a) cout << x << " ";
cout << "\n";
```

```text
3 9 10 27 38 43 82
```

---

## 3. Merging in Detail

![Two sorted halves are merged with two pointers](diagrams/merge-step.svg)

<sub>Editable source: [`merge-step.drawio`](diagrams/merge-step.drawio)</sub>

For [3, 27, 38, 43] and [9, 10, 82]:

| Compare | Take | Result |
|---|:-:|---|
| 3 and 9 | 3 | 3 |
| 27 and 9 | 9 | 3 9 |
| 27 and 10 | 10 | 3 9 10 |
| 27 and 82 | 27 | 3 9 10 27 |
| 38 and 82 | 38 | … 38 |
| 43 and 82 | 43 | … 43 |
| left is empty | 82 | … 82 |

---

## 4. Complexity

There are **log₂ n levels**, and on each level, all n elements are merged once: **n · log₂ n**. This is always the case, regardless of the data.

| | |
|---|---|
| Time | O(n log n) in every case (with the check before merging: O(n) for sorted data) |
| Memory | O(n) for the auxiliary array, O(log n) for the recursion |
| Stable | Yes, if the left element is taken when both are equal |

---

## 5. Counting Inversions

*How many pairs are in the wrong order?* {2, 4, 1, 3, 5} has three: (2,1), (4,1), (4,3).

While merging, you get the answer for free. If an element of the **right** half is taken, it is smaller than **all** remaining elements on the left:

```cpp
long long countInversions(vector<int>& a, vector<int>& temp, int left, int right) {
    if (left >= right) return 0;
    int mid = left + (right - left) / 2;
    long long count = countInversions(a, temp, left, mid)
                    + countInversions(a, temp, mid + 1, right);
    int i = left, j = mid + 1, k = left;
    while (i <= mid && j <= right) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else { count += mid - i + 1; temp[k++] = a[j++]; }      // smaller than all the rest
    }
    while (i <= mid)   temp[k++] = a[i++];
    while (j <= right) temp[k++] = a[j++];
    copy(temp.begin() + left, temp.begin() + right + 1, a.begin() + left);
    return count;
}
```

```cpp
vector<int> a = {2, 4, 1, 3, 5}, temp(5);
cout << countInversions(a, temp, 0, 4) << "\n";
```

```text
3
```

O(n log n) instead of O(n²). The same technique solves *Reverse Pairs* and *Count of Smaller Numbers After Self*.

---

## 6. Linked Lists

For lists, merge sort is ideal: no auxiliary array, because only pointers are changed, and no index access is needed. Find the middle with a fast and a slow pointer, cut the list, sort both halves, merge:

```cpp
struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}
};

ListNode* sortList(ListNode* head) {
    if (!head || !head->next) return head;
    ListNode *slow = head, *fast = head->next;             // so that slow stops before the middle
    while (fast && fast->next) { slow = slow->next; fast = fast->next->next; }
    ListNode* second = sortList(slow->next);
    slow->next = nullptr;                                   // cut
    ListNode* first = sortList(head);
    ListNode dummy(0), *tail = &dummy;
    while (first && second) {
        ListNode*& smaller = first->val <= second->val ? first : second;
        tail = tail->next = smaller;
        smaller = smaller->next;
    }
    tail->next = first ? first : second;
    return dummy.next;
}
```

---

## 7. External Sorting

100 GB of data, 8 GB of memory. Sort portions of 8 GB each and write them to the disk. Then merge all portions at once with a [heap](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md). Merging reads every file only from the front to the back, and disks can do that quickly. Databases use this for large `ORDER BY` queries.

---

## 8. Merge or Quick?

| | Merge | Quick |
|---|---|---|
| Worst case | **O(n log n)** | O(n²) |
| Memory | O(n) | O(log n) |
| Stable | ✓ | ✗ |
| In practice for arrays | Good | Usually faster (cache) |
| Linked lists, files | **Ideal** | Unsuitable |

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| `<` instead of `<=` when merging | Not stable |
| Forgetting the rest of a half | Elements disappear |
| New vectors in every call | Correct, but slow |
| `mid` in both halves | Endless recursion |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard |
| 327 | [Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/) | Hard |
| 493 | [Reverse Pairs](https://leetcode.com/problems/reverse-pairs/) | Hard |

---

## Key Takeaways

- Divide, sort recursively, merge. log n levels with n work each.

- Always O(n log n) and stable, but O(n) memory.

- Inversions can be counted while merging.

- First choice for linked lists and for data larger than the memory.

---

## Test yourself

<details>
<summary>1. Why is merge sort always O(n log n)?</summary>

The array is always halved, which gives log n levels, and on each level n elements are merged.
</details>

<details>
<summary>2. Which character decides on stability?</summary>

`<=` when merging: for equal elements, the left one is taken first.
</details>

<details>
<summary>3. How do you count inversions with merge sort?</summary>

If an element of the right half is taken, it forms an inversion with every element that is still in the left half.
</details>

<details>
<summary>4. Why is it well suited to linked lists?</summary>

Merging needs only sequential access, and no auxiliary array is necessary because only pointers are changed.
</details>

<details>
<summary>5. How do you sort 100 GB with 8 GB of memory?</summary>

Sort portions, write them to the disk, and merge all of them with a heap.
</details>

---

[← Prev: Insertion Sort](Insertion%20Sort.md) · [Subject index](../README.md) · [Next: Quick Sort →](Quick%20Sort.md)
