# Heap and Priority Queue

> **TL;DR:** A **priority queue** always hands out the most important element first. It is built with a **heap**: insert and remove O(log n), look at the top O(1). Three patterns solve most problems: **top k** (heap of size k), **merging k sorted lists**, and **two heaps** for the median. The surprising rule: for the k *largest* elements, you need a *min*-heap.

---

## 1. The Idea

In a hospital's emergency room, it isn't the person who came first who has their turn, but the most urgent case. New patients arrive all the time. You don't need a completely sorted list. You only need to know **who is next**.

| | Insert | Remove the smallest | Look at the smallest |
|---|---|---|---|
| Unsorted array | O(1) | O(n) | O(n) |
| Sorted array | O(n) | O(1) | O(1) |
| **Heap** | **O(log n)** | **O(log n)** | **O(1)** |
| Balanced tree | O(log n) | O(log n) | O(log n) |

A heap is therefore the compromise: exactly as much order as necessary.

---

## 2. Structure

A complete binary tree in an array. In a **min-heap**, each parent is ≤ its children. Siblings have no particular order.

![Insert at the end and rise, remove the top and sink](diagrams/heap-push-pop.svg)

<sub>Editable source: [`heap-push-pop.drawio`](diagrams/heap-push-pop.drawio)</sub>

**Inserting:** put it at the end, and let it **rise** as long as it is smaller than its parent.

**Removing the top:** put the last one in its place, and let it **sink**, always swapping with the smaller child.

```cpp
class MinHeap {
    vector<int> a;
public:
    bool empty() const { return a.empty(); }
    int size() const   { return a.size(); }
    int top() const    { return a[0]; }
    void push(int x) {
        a.push_back(x);
        int i = (int)a.size() - 1;
        while (i > 0 && a[i] < a[(i - 1) / 2]) {                // rise
            swap(a[i], a[(i - 1) / 2]);
            i = (i - 1) / 2;
        }
    }
    void pop() {
        a[0] = a.back();
        a.pop_back();
        int i = 0, n = a.size();
        while (2 * i + 1 < n) {                                 // sink
            int child = 2 * i + 1;
            if (child + 1 < n && a[child + 1] < a[child]) child++;
            if (a[i] <= a[child]) break;
            swap(a[i], a[child]);
            i = child;
        }
    }
};
```

Turning a finished array into a heap takes only **O(n)**. The reason is explained in [Heap Sort](../Sorting%20Algorithms/Heap%20Sort.md).

---

## 3. priority_queue in C++

The default is a **max**-heap. For a min-heap, you need `greater`:

```cpp
priority_queue<int> maxHeap;                                    // largest on top
priority_queue<int, vector<int>, greater<int>> minHeap;         // smallest on top
for (int x : {5, 1, 8, 3}) { maxHeap.push(x); minHeap.push(x); }
cout << maxHeap.top() << " " << minHeap.top() << "\n";
```

```text
8 1
```

**Own order:** the function says who is **less important**. So for "shortest first", you write `>`:

```cpp
auto longer = [](const string& a, const string& b) { return a.size() > b.size(); };
priority_queue<string, vector<string>, decltype(longer)> q(longer);
for (string s : {"Meera", "Ben", "Kiran", "Asha"}) q.push(s);
cout << q.top() << "\n";
```

```text
Ben
```

With `pair`, the first component is compared first. That's why Dijkstra stores `{distance, node}` and not the other way round.

**What it can't do:** search, delete in the middle, or change values. Then use a `set`, or insert the new value and ignore outdated ones when removing (*lazy deletion*).

---

## 4. Pattern 1: Top K

*The k largest elements of a data stream.* Keep a **min**-heap with exactly k elements. The smallest of the k best is on top. If a new one is better, it replaces it:

```cpp
int kthLargest(const vector<int>& a, int k) {
    priority_queue<int, vector<int>, greater<int>> best;
    for (int x : a) {
        best.push(x);
        if (best.size() > k) best.pop();                        // the weakest leaves
    }
    return best.top();
}
```

![The k best in a min-heap: the weakest is on top and leaves first](diagrams/top-k-heap.svg)

<sub>Editable source: [`top-k-heap.drawio`](diagrams/top-k-heap.drawio)</sub>

Think of a leaderboard with k places. Whoever wants to get in has to beat the **last** one on the list. So the last one must be quickly accessible.

| Method for the k-th largest | Time | Memory | Suitable for |
|---|---|---|---|
| Sort | O(n log n) | O(1) | Small n |
| **Heap of size k** | O(n log k) | O(k) | Streams, small k |
| Heap of everything | O(n + k log n) | O(n) | Several queries |
| [Quickselect](../Sorting%20Algorithms/Quick%20Sort.md) | O(n) on average | O(1) | One query |

**K closest points to the origin:** a max-heap by distance. The farthest is on top and leaves first.

```cpp
vector<vector<int>> kClosest(const vector<vector<int>>& points, int k) {
    priority_queue<pair<long long, int>> q;                     // farthest on top
    for (int i = 0; i < points.size(); i++) {
        long long x = points[i][0], y = points[i][1];
        q.push({x * x + y * y, i});                             // no square root necessary
        if (q.size() > k) q.pop();
    }
    vector<vector<int>> out;
    for (; !q.empty(); q.pop()) out.push_back(points[q.top().second]);
    return out;
}
```

---

## 5. Pattern 2: Merging K Sorted Lists

The next smallest element is always at the head of one of the lists. The heap contains only the k heads:

![Only the head of each list is in the heap](diagrams/k-way-merge.svg)

<sub>Editable source: [`k-way-merge.drawio`](diagrams/k-way-merge.drawio)</sub>

```cpp
vector<int> mergeK(const vector<vector<int>>& lists) {
    using Item = array<int, 3>;                                 // value, list, position
    priority_queue<Item, vector<Item>, greater<Item>> heads;
    for (int i = 0; i < lists.size(); i++)
        if (!lists[i].empty()) heads.push({lists[i][0], i, 0});
    vector<int> out;
    while (!heads.empty()) {
        auto [value, i, j] = heads.top(); heads.pop();
        out.push_back(value);
        if (j + 1 < lists[i].size()) heads.push({lists[i][j + 1], i, j + 1});   // next one
    }
    return out;
}
```

O(N log k) with N elements in total. The same pattern solves *Kth Smallest in a Sorted Matrix*, *K Pairs with Smallest Sums* and external sorting.

---

## 6. Pattern 3: Two Heaps for the Median

*Numbers arrive one after another. What is the median after each one?* Divide them into a smaller and a larger half. The smaller half is a **max**-heap, the larger one a **min**-heap. The median is at the two tops:

![The median lies at the tops of the two heaps](diagrams/two-heaps.svg)

<sub>Editable source: [`two-heaps.drawio`](diagrams/two-heaps.drawio)</sub>

```cpp
class MedianFinder {
    priority_queue<int> low;                                    // smaller half, largest on top
    priority_queue<int, vector<int>, greater<int>> high;        // larger half, smallest on top
public:
    void addNum(int x) {
        low.push(x);
        high.push(low.top()); low.pop();                        // the largest goes to the right
        if (high.size() > low.size()) { low.push(high.top()); high.pop(); }
    }
    double findMedian() const {
        return low.size() > high.size() ? low.top() : (low.top() + (double)high.top()) / 2;
    }
};
```

```cpp
MedianFinder m;
for (int x : {5, 2, 8, 1}) { m.addNum(x); cout << m.findMedian() << " "; }
cout << "\n";
```

```text
5 3.5 5 3.5
```

The path through the other heap ensures that every element ends up on the correct side.

---

## 7. Pattern 4: Always the Best Next

**Task Scheduler, reorganizing strings, last stone weight, meeting rooms:** in each step, take the largest (or most urgent) element, change it, and put it back.

*Rearrange a string so that no two equal letters stand side by side:*

```cpp
string reorganize(const string& s) {
    map<char, int> count;
    for (char c : s) count[c]++;
    priority_queue<pair<int, char>> q;
    for (auto [c, n] : count) q.push({n, c});
    string out;
    pair<int, char> waiting = {0, ' '};                         // was used just now
    while (!q.empty()) {
        auto [n, c] = q.top(); q.pop();
        out += c;
        if (waiting.first > 0) q.push(waiting);                 // allowed again
        waiting = {n - 1, c};
    }
    return out.size() == s.size() ? out : "";
}
```

The most important application is [Dijkstra](../Graphs/Dijkstra%20and%20Bellman%20Ford's%20Algos.md): the node with the smallest distance comes next.

---

## 8. How Do I Recognize It?

- "k largest / smallest / most frequent / closest"
- "always take the next cheapest"
- "median of a data stream"
- "merge k sorted …"
- Events in chronological order (simulation)

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Max-heap for the k largest | Works, but needs O(n) memory. Min-heap of size k |
| Forgetting that C++ is a max-heap by default | `greater<int>` |
| `top()` when empty | Check `empty()` first |
| Comparator the wrong way round | `a > b` puts the smallest on top |
| Assuming the heap is sorted | Only the top is known |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium |
| 264 | [Ugly Number II](https://leetcode.com/problems/ugly-number-ii/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | Medium |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Medium |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium |
| 767 | [Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard |
| 502 | [IPO](https://leetcode.com/problems/ipo/) | Hard |
| 632 | [Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) | Hard |

---

## Key Takeaways

- Top O(1), insert and remove O(log n), building O(n).

- k largest → min-heap of size k. k smallest → max-heap of size k.

- k sorted lists → only the heads in the heap.

- Median → two heaps.

---

## Test yourself

<details>
<summary>1. Why do you use a min-heap for the k largest elements?</summary>

The smallest of the k best is on top and can be replaced immediately when something better comes.
</details>

<details>
<summary>2. What is the difference between a heap and a binary search tree?</summary>

A heap only guarantees that a parent is smaller (or larger) than its children. A BST has a complete order and can search.
</details>

<details>
<summary>3. How long does merging k sorted lists with N elements in total take?</summary>

O(N log k).
</details>

<details>
<summary>4. How does the median finder work?</summary>

The smaller half is in a max-heap, the larger one in a min-heap. The median lies at the two tops.
</details>

<details>
<summary>5. How do you change the priority of an element in <code>priority_queue</code>?</summary>

You can't. Insert it again and ignore the outdated entry when it appears.
</details>

---

[← Prev: Segment Tree and Fenwick Tree](../Trees/Segment%20Tree%20and%20Fenwick%20Tree.md) · [Subject index](../README.md) · [Next: Greedy Algorithms →](Greedy%20Algorithms.md)
