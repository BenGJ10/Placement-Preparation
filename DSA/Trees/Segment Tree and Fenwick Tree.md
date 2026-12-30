# Segment Tree and Fenwick Tree

> **TL;DR:** You need range queries (sum, minimum) **and** updates. A prefix sum has O(1) queries but O(n) updates. A **segment tree** does both in **O(log n)**, for every operation that can be combined (sum, min, max, gcd). A **Fenwick tree** (BIT) can only do sums (or similar), but with ten lines of code. **Lazy propagation** also makes updates of whole ranges O(log n).

---

## 1. The Problem

| | Query of a range | Changing a value |
|---|---|---|
| Plain array | O(n) | O(1) |
| [Prefix sum](../Arrays/Prefix%20Sum%20Patterns.md) | O(1) | O(n) |
| **Segment tree, Fenwick tree** | **O(log n)** | **O(log n)** |

With 10⁵ queries and 10⁵ updates mixed together, the first two need about 10¹⁰ steps, and the trees only a few million.

---

## 2. The Segment Tree

Each node is responsible for a range and stores its result. The children each have half of it:

![Each node stores the sum of its range](diagrams/segment-tree.svg)

<sub>Editable source: [`segment-tree.drawio`](diagrams/segment-tree.drawio)</sub>

**Query [1, 4]:** take as few complete nodes as possible. No more than two per level are needed, so O(log n).

**Update:** only the nodes on the path from the leaf to the root change: O(log n).

```cpp
class SegmentTree {
    int n;
    vector<long long> t;                                // t[1] is the root
    void build(const vector<int>& a, int v, int lo, int hi) {
        if (lo == hi) { t[v] = a[lo]; return; }
        int mid = (lo + hi) / 2;
        build(a, 2 * v, lo, mid);
        build(a, 2 * v + 1, mid + 1, hi);
        t[v] = t[2 * v] + t[2 * v + 1];                 // combine
    }
    void update(int v, int lo, int hi, int i, int value) {
        if (lo == hi) { t[v] = value; return; }
        int mid = (lo + hi) / 2;
        if (i <= mid) update(2 * v, lo, mid, i, value);
        else          update(2 * v + 1, mid + 1, hi, i, value);
        t[v] = t[2 * v] + t[2 * v + 1];
    }
    long long query(int v, int lo, int hi, int l, int r) {
        if (r < lo || hi < l) return 0;                 // no overlap: neutral element
        if (l <= lo && hi <= r) return t[v];            // completely inside
        int mid = (lo + hi) / 2;                        // partly: ask both
        return query(2 * v, lo, mid, l, r) + query(2 * v + 1, mid + 1, hi, l, r);
    }
public:
    SegmentTree(const vector<int>& a) : n(a.size()), t(4 * a.size()) { build(a, 1, 0, n - 1); }
    void update(int i, int value)  { update(1, 0, n - 1, i, value); }
    long long query(int l, int r)  { return query(1, 0, n - 1, l, r); }
};
```

```cpp
SegmentTree s({2, 1, 5, 3, 4, 6});
cout << s.query(1, 4) << " ";
s.update(2, 10);
cout << s.query(1, 4) << "\n";
```

```text
13 18
```

**The three cases of the query** are the heart of the matter: outside → neutral element, inside → finished value, partly → ask both children.

**Why 4n?** If n isn't a power of two, some indices remain empty. 4n is always enough.

---

## 3. Other Operations

Only two things have to be changed:

| Query | Combine | Neutral element |
|---|---|---|
| Sum | a + b | 0 |
| Minimum | min(a, b) | +∞ |
| Maximum | max(a, b) | −∞ |
| Greatest common divisor | gcd(a, b) | 0 |
| Number of a value | a + b | 0 |

Everything that is **associative** works. A node can also store several values: for the *maximum subarray sum of a range*, for example, sum, best prefix, best suffix and best part.

---

## 4. Fenwick Tree (Binary Indexed Tree)

For sums, there is a far shorter solution. `t[i]` stores the sum of a block that ends at i. Its length is the **lowest set bit** of i (`i & -i`):

![Every index is responsible for a block of the length i & -i](diagrams/fenwick-tree.svg)

<sub>Editable source: [`fenwick-tree.drawio`](diagrams/fenwick-tree.drawio)</sub>

```cpp
class Fenwick {
    vector<long long> t;                                // indices from 1
public:
    Fenwick(int n) : t(n + 1) {}
    void add(int i, long long delta) {                  // i from 1
        for (; i < t.size(); i += i & -i) t[i] += delta;
    }
    long long sum(int i) const {                        // sum of 1..i
        long long s = 0;
        for (; i > 0; i -= i & -i) s += t[i];
        return s;
    }
    long long range(int l, int r) const { return sum(r) - sum(l - 1); }
};
```

**Example `sum(6)`:** 6 = 110₂. Take t[6] (5 to 6), remove the lowest bit → 4 = 100₂. Take t[4] (1 to 4) → 0. Finished: two steps.

**Changing a value** means adding the *difference*: `add(i, new − old)`.

### Application: count smaller elements after each one

Go from right to left. The Fenwick tree counts which values have already occurred:

```cpp
vector<int> countSmaller(const vector<int>& a) {
    vector<int> sorted(a);                              // compress values to 1..k
    sort(sorted.begin(), sorted.end());
    Fenwick f(a.size());
    vector<int> result(a.size());
    for (int i = (int)a.size() - 1; i >= 0; i--) {
        int rank = lower_bound(sorted.begin(), sorted.end(), a[i]) - sorted.begin() + 1;
        result[i] = f.sum(rank - 1);
        f.add(rank, 1);
    }
    return result;
}
```

```cpp
for (int x : countSmaller({5, 2, 6, 1})) cout << x << " ";
cout << "\n";
```

```text
2 1 1 0
```

Replacing large values by their **rank** is called *coordinate compression*, and it is useful in many places.

---

## 5. Changing Whole Ranges: Lazy Propagation

*Add 3 to all elements from l to r.* With single updates, that would be O(n log n). The idea is **laziness**: if a node lies completely within the range, change only its value and leave a note for its children: "+3 still to be passed on". Only when somebody goes further down is the note passed on.

![The note stays at the node until somebody needs the children](diagrams/lazy-propagation.svg)

<sub>Editable source: [`lazy-propagation.drawio`](diagrams/lazy-propagation.drawio)</sub>

```cpp
class LazyTree {                                        // add to a range, sum of a range
    int n;
    vector<long long> t, note;
    void apply(int v, int lo, int hi, long long x) {
        t[v] += x * (hi - lo + 1);
        note[v] += x;
    }
    void push(int v, int lo, int hi) {                  // pass the note on
        int mid = (lo + hi) / 2;
        apply(2 * v, lo, mid, note[v]);
        apply(2 * v + 1, mid + 1, hi, note[v]);
        note[v] = 0;
    }
    void add(int v, int lo, int hi, int l, int r, long long x) {
        if (r < lo || hi < l) return;
        if (l <= lo && hi <= r) { apply(v, lo, hi, x); return; }
        push(v, lo, hi);
        int mid = (lo + hi) / 2;
        add(2 * v, lo, mid, l, r, x);
        add(2 * v + 1, mid + 1, hi, l, r, x);
        t[v] = t[2 * v] + t[2 * v + 1];
    }
    long long query(int v, int lo, int hi, int l, int r) {
        if (r < lo || hi < l) return 0;
        if (l <= lo && hi <= r) return t[v];
        push(v, lo, hi);
        int mid = (lo + hi) / 2;
        return query(2 * v, lo, mid, l, r) + query(2 * v + 1, mid + 1, hi, l, r);
    }
public:
    LazyTree(int size) : n(size), t(4 * size), note(4 * size) {}
    void add(int l, int r, long long x) { add(1, 0, n - 1, l, r, x); }
    long long query(int l, int r)       { return query(1, 0, n - 1, l, r); }
};
```

If **all** updates come first and then a single query, a [difference array](../Arrays/Difference%20Array.md) is enough.

---

## 6. Which One Do I Take?

| Situation | Structure |
|---|---|
| No updates, sums | Prefix sum |
| No updates, minimum or maximum | **Sparse table**: O(n log n) preparation, O(1) query |
| Updates of single values, sums | **Fenwick tree** |
| Updates of single values, min/max/other | **Segment tree** |
| Updates of ranges | Segment tree with lazy propagation |
| First all updates, then read | Difference array |

In placement interviews, these structures are rare. In online tests and at companies with a focus on algorithms, they do occur. The Fenwick tree has the best ratio of benefit to effort.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Fenwick with index 0 | `0 & -0 = 0`: endless loop. Always start at 1 |
| Wrong neutral element | For a minimum +∞ and not 0 |
| Array with 2n instead of 4n | Overflow if n isn't a power of two |
| Forgetting `push` in the query | Outdated values |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium |
| 307 | [Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | Medium |
| 406 | [Queue Reconstruction by Height](https://leetcode.com/problems/queue-reconstruction-by-height/) | Medium |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard |
| 493 | [Reverse Pairs](https://leetcode.com/problems/reverse-pairs/) | Hard |
| 699 | [Falling Squares](https://leetcode.com/problems/falling-squares/) | Hard |
| 732 | [My Calendar III](https://leetcode.com/problems/my-calendar-iii/) | Hard |
| 2407 | [Longest Increasing Subsequence II](https://leetcode.com/problems/longest-increasing-subsequence-ii/) | Hard |

---

## Key Takeaways

- Queries **and** updates in O(log n).

- Segment tree: outside, inside, partly. Works for every associative operation.

- Fenwick: `i & -i`, ten lines, only for sums and similar.

- Lazy propagation: change ranges by leaving notes.

---

## Test yourself

<details>
<summary>1. Why isn't a prefix sum enough if values change?</summary>

Every change affects all following prefix sums: O(n) per update.
</details>

<details>
<summary>2. What are the three cases in a segment tree query?</summary>

The node's range lies outside, completely inside, or partly inside the range asked for.
</details>

<details>
<summary>3. What does <code>i &amp; -i</code> mean in a Fenwick tree?</summary>

The lowest set bit of i, which is the length of the block that ends at i.
</details>

<details>
<summary>4. What changes if you want the minimum instead of the sum?</summary>

The combination (min) and the neutral element (+∞).
</details>

<details>
<summary>5. What is lazy propagation for?</summary>

To change whole ranges in O(log n) by passing the change on to the children only when needed.
</details>

<details>
<summary>6. When is a segment tree better than a Fenwick tree?</summary>

When the operation can't be undone by subtraction, such as minimum and maximum.
</details>

---

[← Prev: Trie](Trie.md) · [Subject index](../README.md) · [Next: Heap and Priority Queue →](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md)
