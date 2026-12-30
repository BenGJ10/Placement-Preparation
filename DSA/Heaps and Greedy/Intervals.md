# Intervals

> **TL;DR:** Sort first. **By start** if you want to merge or insert, **by end** if you want to choose as many as possible. Two intervals overlap if **a.start < b.end and b.start < a.end**. For "how many at the same time?", go through starts and ends in chronological order (**sweep line**), or use a heap with the ends. Interval questions are frequent, because every calendar and every booking system needs them.

---

## 1. When Do Two Intervals Overlap?

There are many positions relative to each other. It's easier to ask when they **don't** overlap: one ends before the other starts.

![Two intervals either lie one after the other, or they overlap](diagrams/interval-overlap.svg)

<sub>Editable source: [`interval-overlap.drawio`](diagrams/interval-overlap.drawio)</sub>

> Overlap ⇔ a.start < b.end **and** b.start < a.end

The common part is [max(starts), min(ends)].

**Always clarify:** do [1, 3] and [3, 5] touch or overlap? Meetings: no. When merging, on LeetCode: yes. This decides between `<` and `<=`.

---

## 2. Merging

*{[1,3], [2,6], [8,10], [15,18]} → {[1,6], [8,10], [15,18]}*

After sorting by start, an interval can only overlap with the **last** one of the result:

```cpp
using Interval = vector<int>;                                   // {start, end}

vector<Interval> merge(vector<Interval> v) {
    sort(v.begin(), v.end());
    vector<Interval> out;
    for (auto& x : v) {
        if (!out.empty() && x[0] <= out.back()[1])
            out.back()[1] = max(out.back()[1], x[1]);           // extend
        else
            out.push_back(x);
    }
    return out;
}
```

![After sorting, only the last interval has to be considered](diagrams/merge-intervals.svg)

<sub>Editable source: [`merge-intervals.drawio`](diagrams/merge-intervals.drawio)</sub>

**Why `max`?** The new one could lie completely inside: [1, 10] and [2, 3].

```cpp
for (auto& x : merge({{8, 10}, {1, 3}, {2, 6}, {15, 18}}))
    cout << "[" << x[0] << "," << x[1] << "] ";
cout << "\n";
```

```text
[1,6] [8,10] [15,18]
```

---

## 3. Inserting

*The list is already sorted and without overlaps. Insert a new one.* Three phases, O(n) without sorting again:

```cpp
vector<Interval> insertInterval(const vector<Interval>& v, Interval x) {
    vector<Interval> out;
    int i = 0, n = v.size();
    while (i < n && v[i][1] < x[0]) out.push_back(v[i++]);      // completely before
    while (i < n && v[i][0] <= x[1]) {                          // overlaps: absorb
        x = {min(x[0], v[i][0]), max(x[1], v[i][1])};
        i++;
    }
    out.push_back(x);
    while (i < n) out.push_back(v[i++]);                        // completely after
    return out;
}
```

---

## 4. Removing as Few as Possible

*How many must be removed so that none overlap?* Turn it round: keep as many as possible. That's [activity selection](Greedy%20Algorithms.md), so sort by **end**:

```cpp
int eraseOverlap(vector<Interval> v) {
    sort(v.begin(), v.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
    int kept = 0, end = INT_MIN;
    for (auto& x : v)
        if (x[0] >= end) { kept++; end = x[1]; }
    return (int)v.size() - kept;
}
```

**Bursting balloons with arrows** is the same thing: one arrow for each group. Here, touching counts as a hit, so `>` instead of `>=`.

---

## 5. How Many Rooms?

*Meetings with start and end. How many rooms are needed at the same time?*

### Sweep line

At each start, somebody enters (+1), and at each end, somebody leaves (−1). The highest number present at the same time is the answer:

![Going through starts and ends in chronological order](diagrams/sweep-line.svg)

<sub>Editable source: [`sweep-line.drawio`](diagrams/sweep-line.drawio)</sub>

```cpp
int minRooms(const vector<Interval>& v) {
    vector<pair<int, int>> events;
    for (auto& x : v) {
        events.push_back({x[0], +1});
        events.push_back({x[1], -1});
    }
    sort(events.begin(), events.end());                         // same time: -1 before +1
    int now = 0, most = 0;
    for (auto [time, change] : events) most = max(most, now += change);
    return most;
}
```

**The order at the same time matters:** if one meeting ends at 10 and the next begins at 10, one room is enough. Since −1 < +1, the end automatically comes first.

### Heap

Sort by start. The heap contains the ends of the ongoing meetings. If the earliest ends before the new one begins, its room becomes free:

```cpp
int minRoomsHeap(vector<Interval> v) {
    sort(v.begin(), v.end());
    priority_queue<int, vector<int>, greater<int>> ends;
    for (auto& x : v) {
        if (!ends.empty() && ends.top() <= x[0]) ends.pop();    // reuse the room
        ends.push(x[1]);
    }
    return ends.size();
}
```

```cpp
vector<Interval> v = {{9, 11}, {10, 12}, {11, 13}, {10, 14}};
cout << minRooms(v) << " " << minRoomsHeap(v) << "\n";
```

```text
3 3
```

If you also need to know **which** room, take the heap. If you only need the number, the sweep line is simpler. With a small time range, a [difference array](../Arrays/Difference%20Array.md) also works.

---

## 6. The Common Part of Two Lists

*Two people's free times. When are both free?* Two pointers. After each comparison, move the one that **ends first**, because it can't overlap with anything else:

```cpp
vector<Interval> intersect(const vector<Interval>& a, const vector<Interval>& b) {
    vector<Interval> out;
    int i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        int lo = max(a[i][0], b[j][0]), hi = min(a[i][1], b[j][1]);
        if (lo <= hi) out.push_back({lo, hi});
        a[i][1] < b[j][1] ? i++ : j++;
    }
    return out;
}
```

---

## 7. Calendar: Bookings One After Another

*Accept a booking only if it doesn't collide.* Sorting anew each time would be too slow. A `map` (start → end) finds the neighbours in O(log n):

```cpp
class Calendar {
    map<int, int> booked;                                       // start -> end
public:
    bool book(int start, int end) {
        auto next = booked.lower_bound(start);                  // first one that starts later
        if (next != booked.end() && next->first < end) return false;
        if (next != booked.begin() && prev(next)->second > start) return false;
        booked[start] = end;
        return true;
    }
};
```

---

## 8. Overview

| Question | Sort by | Method |
|---|---|---|
| Merge | Start | Compare with the last one of the result |
| Insert | (sorted already) | Before, overlapping, after |
| Keep as many as possible | **End** | Greedy |
| How many at the same time? | Events | Sweep line or heap |
| Common part | Start | Two pointers |
| Bookings one after another | – | `map` with `lower_bound` |
| With values, maximum profit | End | [DP](../Dynamic%20Programming/Longest%20Increasing%20Subsequence.md) + binary search |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `out.back()[1] = x[1]` | `max(…)`, one can lie inside the other |
| Sorting by start when choosing | By end |
| `<` and `<=` not clarified | Ask whether touching counts |
| Order of events at the same time | End before start |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) 🔒 | Easy |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) 🔒 | Medium |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium |
| 729 | [My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium |
| 731 | [My Calendar II](https://leetcode.com/problems/my-calendar-ii/) | Medium |
| 986 | [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Medium |
| 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium |
| 759 | [Employee Free Time](https://leetcode.com/problems/employee-free-time/) 🔒 | Hard |
| 1235 | [Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) | Hard |
| 1851 | [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Overlap: a.start < b.end and b.start < a.end.

- Merge → by start. Choose as many as possible → by end.

- At the same time → sweep line or heap.

- Clarify whether touching counts.

---

## Test yourself

<details>
<summary>1. How do you check whether two intervals overlap?</summary>

a.start < b.end and b.start < a.end.
</details>

<details>
<summary>2. Why is it enough to compare with the last interval when merging?</summary>

After sorting by start, all earlier ones end before the last one begins, or have been merged with it.
</details>

<details>
<summary>3. By what do you sort if as many intervals as possible are to be kept?</summary>

By their end.
</details>

<details>
<summary>4. Two events have the same time, one is an end and one is a start. Which comes first when counting rooms?</summary>

The end, so that the room can be reused.
</details>

<details>
<summary>5. What does the heap contain in Meeting Rooms II?</summary>

The end times of all ongoing meetings, with the earliest on top.
</details>

---

[← Prev: Greedy Algorithms](Greedy%20Algorithms.md) · [Subject index](../README.md) · [Next: Introduction to Graphs →](../Graphs/Introduction%20to%20Graphs.md)
