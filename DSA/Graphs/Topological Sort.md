# Topological Sort

> **TL;DR:** An order of the nodes in which each edge points **forwards**: everything that is required comes first. This only works in a **directed graph without cycles (DAG)**. Two methods, both O(V + E): **Kahn** (repeatedly take a node with no open requirements) and **DFS** (reverse the order of finishing). Kahn detects cycles on the side: if nodes are left over, there is one.

---

## 1. The Problem

In the morning: first underwear, then trousers, then shoes. Socks before shoes. The shirt at any time. There are several valid orders, but not all are possible.

![The same graph, arranged so that all arrows point to the right](diagrams/topological-order.svg)

<sub>Editable source: [`topological-order.drawio`](diagrams/topological-order.drawio)</sub>

The same problem: courses with prerequisites, compiling programs (`make`), installing packages, the calculation of cells in a spreadsheet, tasks in a project.

**Why no cycles?** If A requires B and B requires A, nobody can begin.

---

## 2. Kahn's Algorithm

1. Count for each node how many edges arrive (**in-degree** = open requirements).
2. All nodes with in-degree 0 go into a queue. They can begin immediately.
3. Take one, append it to the result, and reduce the in-degree of its successors. If one reaches 0, it goes into the queue.

![In each step, a node without open requirements is removed](diagrams/kahn-steps.svg)

<sub>Editable source: [`kahn-steps.drawio`](diagrams/kahn-steps.drawio)</sub>

```cpp
vector<int> topologicalSort(int n, const vector<pair<int, int>>& edges) {   // (before, after)
    vector<vector<int>> next(n);
    vector<int> open(n, 0);
    for (auto [a, b] : edges) { next[a].push_back(b); open[b]++; }
    queue<int> ready;
    for (int v = 0; v < n; v++) if (open[v] == 0) ready.push(v);
    vector<int> order;
    while (!ready.empty()) {
        int v = ready.front(); ready.pop();
        order.push_back(v);
        for (int w : next[v])
            if (--open[w] == 0) ready.push(w);          // all requirements fulfilled
    }
    if (order.size() < n) return {};                    // the rest is in or behind a cycle
    return order;
}
```

```cpp
for (int v : topologicalSort(6, {{5, 2}, {5, 0}, {4, 0}, {4, 1}, {2, 3}, {3, 1}}))
    cout << v << " ";
cout << "\n" << topologicalSort(2, {{0, 1}, {1, 0}}).size() << "\n";
```

```text
4 5 2 0 3 1 
0
```

**Why does this detect cycles?** Every node in a cycle waits for its predecessor in the cycle. None of them ever reaches 0. So they never get into the result.

**Course Schedule:** `prerequisites = [a, b]` means "b before a", so the edge goes from b to a. This is often mixed up.

---

## 3. With DFS

A node is **finished** when everything after it is finished. So the node that finishes last belongs at the front:

```cpp
bool visit(const vector<vector<int>>& g, int v, vector<int>& colour, vector<int>& done) {
    colour[v] = 1;
    for (int w : g[v]) {
        if (colour[w] == 1) return false;               // cycle
        if (colour[w] == 0 && !visit(g, w, colour, done)) return false;
    }
    colour[v] = 2;
    done.push_back(v);                              // everything after v is already in the list
    return true;
}
vector<int> topologicalDfs(const vector<vector<int>>& g) {
    vector<int> colour(g.size(), 0), done;
    for (int v = 0; v < g.size(); v++)
        if (colour[v] == 0 && !visit(g, v, colour, done)) return {};
    reverse(done.begin(), done.end());
    return done;
}
```

| | Kahn | DFS |
|---|---|---|
| Tool | In-degrees + queue | Three colours + recursion |
| Cycle | Nodes are left over | Edge to a grey node |
| Smallest order alphabetically | ✓ with a priority queue | ✗ |
| Steps that can be done in parallel | ✓ one wave = one step | ✗ |
| Risk | None | Deep recursion |

In interviews, Kahn is usually easier to explain.

---

## 4. Applications

### How many semesters are needed at least?

Take as many courses as you like at the same time, if the prerequisites are fulfilled. Process Kahn **in waves** (like BFS). The number of waves is the length of the longest chain:

```cpp
int minSemesters(int n, const vector<pair<int, int>>& edges) {
    vector<vector<int>> next(n);
    vector<int> open(n, 0);
    for (auto [a, b] : edges) { next[a].push_back(b); open[b]++; }
    vector<int> wave;
    for (int v = 0; v < n; v++) if (!open[v]) wave.push_back(v);
    int semesters = 0, done = 0;
    while (!wave.empty()) {
        semesters++;
        vector<int> following;
        for (int v : wave) {
            done++;
            for (int w : next[v]) if (--open[w] == 0) following.push_back(w);
        }
        wave = following;
    }
    return done == n ? semesters : -1;
}
```

### Longest or shortest path in a DAG

In topological order, every node is finished before anyone needs it. So one pass is sufficient, even with **negative** weights: O(V + E).

```cpp
vector<long long> longestPaths(int n, const vector<array<int, 3>>& edges, int start) {
    vector<vector<pair<int, int>>> g(n);
    vector<pair<int, int>> plain;
    for (auto [a, b, w] : edges) { g[a].push_back({b, w}); plain.push_back({a, b}); }
    vector<long long> best(n, LLONG_MIN);
    best[start] = 0;
    for (int v : topologicalSort(n, plain)) {
        if (best[v] == LLONG_MIN) continue;             // not reachable
        for (auto [w, len] : g[v]) best[w] = max(best[w], best[v] + len);
    }
    return best;
}
```

In a general graph, the longest path is NP-hard. In a DAG, it's easy. In project planning, it's called the **critical path**.

### Alien Dictionary

*Words are sorted according to an unknown alphabet. Which one?* Compare neighbouring words. The first differing letter gives an edge. Then sort topologically:

```cpp
string alienOrder(const vector<string>& words) {
    map<char, set<char>> next;
    map<char, int> open;
    for (auto& w : words) for (char c : w) open[c] = 0;
    for (int i = 0; i + 1 < words.size(); i++) {
        const string &a = words[i], &b = words[i + 1];
        int k = 0;
        while (k < a.size() && k < b.size() && a[k] == b[k]) k++;
        if (k == b.size() && a.size() > b.size()) return "";    // "abc" before "ab": impossible
        if (k < a.size() && k < b.size() && next[a[k]].insert(b[k]).second) open[b[k]]++;
    }
    string order;
    queue<char> q;
    for (auto [c, n] : open) if (n == 0) q.push(c);
    for (; !q.empty(); q.pop()) {
        order += q.front();
        for (char d : next[q.front()]) if (--open[d] == 0) q.push(d);
    }
    return order.size() == open.size() ? order : "";
}
```

```cpp
cout << alienOrder({"wrt", "wrf", "er", "ett", "rftt"}) << "\n";
```

```text
wertf
```

---

## 5. Is the Order Unique?

Only if the queue never contains more than one node. Then every node has an edge to the next one, and there is a path through all of them.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Edge in the wrong direction | From the requirement to what follows |
| Not checking for a cycle | `order.size() < n` |
| DFS order not reversed | The last one finished comes first |
| Duplicate edges with Alien Dictionary | Increase the in-degree only for new edges |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium |
| 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Medium |
| 444 | [Sequence Reconstruction](https://leetcode.com/problems/sequence-reconstruction/) 🔒 | Medium |
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium |
| 1136 | [Parallel Courses](https://leetcode.com/problems/parallel-courses/) 🔒 | Medium |
| 2115 | [Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Medium |
| 269 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) 🔒 | Hard |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard |
| 1203 | [Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) | Hard |
| 2050 | [Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Only in directed graphs without cycles.

- Kahn: in-degree 0 is ready. Left-over nodes mean a cycle.

- DFS: order of finishing, reversed.

- In waves: smallest number of steps. In a DAG, the longest path is easy.

---

## Test yourself

<details>
<summary>1. Why does a topological order exist only for a DAG?</summary>

In a cycle, each node would have to come before the others, and that's a contradiction.
</details>

<details>
<summary>2. How does Kahn's algorithm detect a cycle?</summary>

Fewer than V nodes are in the result, because nodes in a cycle never reach in-degree 0.
</details>

<details>
<summary>3. Why is the DFS order reversed?</summary>

A node is finished only after all its successors. So the last one finished belongs at the front.
</details>

<details>
<summary>4. How do you get the alphabetically smallest order?</summary>

Kahn with a priority queue (min-heap) instead of the queue.
</details>

<details>
<summary>5. Why is the longest path in a DAG easy?</summary>

In topological order, all predecessors are finished when it is a node's turn, so one pass is enough.
</details>

---

[← Prev: Depth First Search](Depth%20First%20Search.md) · [Subject index](../README.md) · [Next: Shortest Path Algos →](Shortest%20Path%20Algos.md)
