# Queue and Deque

> **TL;DR:** **First in, first out** (FIFO), like at the ticket counter. In at the back, out at the front, both O(1). With an array you need a **circular buffer**, otherwise space is wasted. A **deque** can do both at both ends. Queues are the basis of **breadth-first search**, of printers, of task lists and of everything that has to be processed in order.

---

## 1. The Idea

![In at the back, out at the front](diagrams/queue-fifo.svg)

<sub>Editable source: [`queue-fifo.drawio`](diagrams/queue-fifo.drawio)</sub>

| Operation | `std::queue` | Time |
|---|---|---|
| Insert at the back | `push(x)` | O(1) |
| Remove at the front | `pop()` | O(1) |
| Look at the front | `front()` | O(1) |
| Look at the back | `back()` | O(1) |

| | Stack | Queue |
|---|---|---|
| Order | Last in, first out | First in, first out |
| Ends | One | Two |
| Typical | Undo, nesting, DFS | Waiting, order, BFS |

---

## 2. Implementation with an Array

If you remove at the front, a gap arises. Moving everything up would cost O(n). If you only move the pointer, the array runs full at the end although there is space at the front.

The solution: consider the array as a **ring**. After the last place comes the first one again:

![After the last place comes the first one again](diagrams/circular-queue.svg)

<sub>Editable source: [`circular-queue.drawio`](diagrams/circular-queue.drawio)</sub>

```cpp
class CircularQueue {
    vector<int> data;
    int head = 0, count = 0;
public:
    CircularQueue(int k) : data(k) {}
    bool enqueue(int x) {
        if (full()) return false;
        data[(head + count) % data.size()] = x;                    // behind the last one
        count++;
        return true;
    }
    bool dequeue() {
        if (empty()) return false;
        head = (head + 1) % data.size();
        count--;
        return true;
    }
    int front() const  { return count ? data[head] : -1; }
    int back() const   { return count ? data[(head + count - 1) % data.size()] : -1; }
    bool empty() const { return count == 0; }
    bool full() const  { return count == data.size(); }
};
```

**Empty or full?** If you store only `head` and `tail`, `head == tail` means both. There are two solutions: count the elements (as above) or leave one place empty.

Circular buffers are used in keyboards, network cards and for audio data.

---

## 3. A Queue from Two Stacks

A classic interview question. One stack reverses the order, two stacks restore it:

![Pouring over reverses the order](diagrams/two-stacks-queue.svg)

<sub>Editable source: [`two-stacks-queue.drawio`](diagrams/two-stacks-queue.drawio)</sub>

```cpp
class QueueFromStacks {
    stack<int> in, out;
    void pour() {
        if (!out.empty()) return;                       // only if out is empty!
        while (!in.empty()) { out.push(in.top()); in.pop(); }
    }
public:
    void push(int x) { in.push(x); }
    int  peek()      { pour(); return out.top(); }
    int  pop()       { pour(); int x = out.top(); out.pop(); return x; }
    bool empty()     { return in.empty() && out.empty(); }
};
```

**Complexity:** a single `pop` can cost O(n). But each element is moved at most once from `in` to `out`. So it is O(1) **amortized**.

**A stack from queues** works too, but there, either `push` or `pop` costs O(n): insert the new element and then let all the others queue up behind it once.

---

## 4. Deque

A *double-ended queue* allows inserting and removing at **both** ends in O(1). In C++, `std::deque` also offers access by index.

| Method | |
|---|---|
| `push_front`, `push_back` | Insert |
| `pop_front`, `pop_back` | Remove |
| `front`, `back`, `d[i]` | Read |

It consists of several blocks and not of one contiguous piece of memory. That's why it doesn't have to copy everything when growing at the front.

**Its most important use** in interviews is the [maximum in every window](../Arrays/Sliding%20Window%20Patterns.md), and 0–1 BFS in [shortest paths](../Graphs/Shortest%20Path%20Algos.md).

---

## 5. BFS: Queues in Action

A queue processes things in the order of their distance. First everything with distance 1, then distance 2:

```cpp
int shortestInGrid(vector<string> g) {                  // '.' free, '#' wall
    int m = g.size(), n = g[0].size();
    if (g[0][0] == '#') return -1;
    queue<pair<int, int>> q;
    q.push({0, 0});
    g[0][0] = '#';                                      // visited
    for (int steps = 0; !q.empty(); steps++) {
        for (int k = q.size(); k > 0; k--) {            // all with the same distance
            auto [r, c] = q.front(); q.pop();
            if (r == m - 1 && c == n - 1) return steps;
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int x = r + dr, y = c + dc;
                if (x < 0 || y < 0 || x >= m || y >= n || g[x][y] == '#') continue;
                g[x][y] = '#';                          // mark when inserting, not when removing
                q.push({x, y});
            }
        }
    }
    return -1;
}
```

```cpp
cout << shortestInGrid({"..#",
                        "#..",
                        "##."}) << "\n";
```

```text
4
```

Everything about this is in [Breadth First Search](../Graphs/Breadth%20First%20Search.md).

---

## 6. The Last k Seconds

*How many requests were there in the last 3,000 milliseconds?* New ones come in at the back, outdated ones go out at the front. The queue always contains exactly the current window:

```cpp
class RecentCounter {
    queue<int> q;
public:
    int ping(int t) {
        q.push(t);
        while (q.front() < t - 3000) q.pop();
        return q.size();
    }
};
```

Rate limiters in web servers can work like this.

---

## 7. Kinds of Queues

| Kind | Rule | Use |
|---|---|---|
| Queue | Whoever comes first | Printer, BFS |
| Circular queue | The same in a fixed array | Buffers |
| Deque | Both ends | Window maximum |
| **Priority queue** | The most important first | [Heap](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md) |
| Blocking queue | Waits if empty or full | Threads (producer–consumer) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `front()` on an empty queue | Check `empty()` first |
| Pouring over although `out` still has elements | Mixes up the order |
| `for (i < q.size())` while inserting | The size changes. Save it beforehand |
| Marking as visited only when removing (BFS) | Cells get into the queue several times |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy |
| 346 | [Moving Average from Data Stream](https://leetcode.com/problems/moving-average-from-data-stream/) 🔒 | Easy |
| 933 | [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Easy |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Medium |
| 641 | [Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) | Medium |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- FIFO: in at the back, out at the front.

- A ring buffer avoids moving elements: `(index + 1) % size`.

- Queue from two stacks: O(1) amortized, pour over only when empty.

- BFS = queue. Mark when inserting.

---

## Test yourself

<details>
<summary>1. What is the difference between a stack and a queue?</summary>

Stack: last in, first out. Queue: first in, first out.
</details>

<details>
<summary>2. Why do you use a circular buffer?</summary>

So that the places freed at the front can be used again without moving anything.
</details>

<details>
<summary>3. How do you distinguish empty from full in a circular queue?</summary>

Count the elements, or always leave one place empty.
</details>

<details>
<summary>4. Why is a queue from two stacks O(1) amortized?</summary>

Every element is pushed at most twice and popped at most twice.
</details>

<details>
<summary>5. Why is a queue needed for BFS and not a stack?</summary>

The queue delivers nodes in the order of their distance. A stack would go into the depth.
</details>

---

[← Prev: Stack](Stack.md) · [Subject index](../README.md) · [Next: Monotonic Stack →](Monotonic%20Stack.md)
