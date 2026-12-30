# Shortest Path Algorithms

> **TL;DR:** Which algorithm you need depends only on the **weights**. All equal: **BFS**. Only 0 and 1: **0–1 BFS**. Non-negative: **Dijkstra**. Negative: **Bellman–Ford**. All pairs: **Floyd–Warshall**. DAG: **topological order**. They all share the same basic step, **relaxation**: *"Is it cheaper via this node?"*

---

## 1. Choosing

![The weights decide on the algorithm](diagrams/shortest-path-choice.svg)

<sub>Editable source: [`shortest-path-choice.drawio`](diagrams/shortest-path-choice.drawio)</sub>

| Graph | Algorithm | Time |
|---|---|---|
| All edges cost the same | [BFS](Breadth%20First%20Search.md) | O(V + E) |
| Weights 0 or 1 | 0–1 BFS | O(V + E) |
| Weights ≥ 0 | [Dijkstra](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) | O(E log V) |
| Negative weights | [Bellman–Ford](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) | O(V · E) |
| No cycles (DAG), any weights | [Topological sort](Topological%20Sort.md) | O(V + E) |
| Between all pairs, small V | [Floyd–Warshall](Floyd%20Warshall.md) | O(V³) |
| At most k edges | Bellman–Ford with k rounds | O(k · E) |

---

## 2. The Common Core: Relaxation

`dist[v]` is the best path **known so far**. If the detour via u is shorter, improve it:

```cpp
if (dist[u] + weight < dist[v]) {
    dist[v] = dist[u] + weight;
    parent[v] = u;                      // to reconstruct the path later
}
```

![A shorter path via u improves the entry of v](diagrams/relaxation.svg)

<sub>Editable source: [`relaxation.drawio`](diagrams/relaxation.drawio)</sub>

At the beginning: `dist[start] = 0`, everything else ∞. The algorithms differ only in the **order** in which they relax the edges.

**A negative cycle** makes the question meaningless: with every round it gets cheaper, down to −∞.

---

## 3. 0–1 BFS

*In a grid, how many walls must be broken at least to get from the top left to the bottom right?* A free cell costs 0, a wall costs 1.

Dijkstra would work, but a heap isn't necessary. Use a **deque**: cost 0 → to the front (same distance as now), cost 1 → to the back. The deque always remains sorted:

![Edges with cost 0 go to the front, with cost 1 to the back](diagrams/zero-one-bfs.svg)

<sub>Editable source: [`zero-one-bfs.drawio`](diagrams/zero-one-bfs.drawio)</sub>

```cpp
int minWallsToBreak(const vector<string>& g) {
    int m = g.size(), n = g[0].size();
    vector<vector<int>> dist(m, vector<int>(n, INT_MAX));
    deque<pair<int, int>> q = {{0, 0}};
    dist[0][0] = 0;
    while (!q.empty()) {
        auto [r, c] = q.front(); q.pop_front();
        for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int x = r + dr, y = c + dc;
            if (x < 0 || y < 0 || x >= m || y >= n) continue;
            int cost = g[x][y] == '#';
            if (dist[r][c] + cost >= dist[x][y]) continue;
            dist[x][y] = dist[r][c] + cost;
            if (cost) q.push_back({x, y}); else q.push_front({x, y});
        }
    }
    return dist[m - 1][n - 1];
}
```

```cpp
cout << minWallsToBreak({".##",
                         "##.",
                         "##."}) << "\n";
```

```text
2
```

---

## 4. Another Question: the Worst Edge

Not always is the **sum** decisive. *Climb over a field of heights so that the largest single step is as small as possible.* Dijkstra still works if the "length" of a path never becomes smaller when it is extended. Instead of `dist + w`, you simply calculate `max(dist, w)`:

```cpp
int minimumEffort(const vector<vector<int>>& h) {
    int m = h.size(), n = h[0].size();
    vector<vector<int>> best(m, vector<int>(n, INT_MAX));
    priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> q;
    q.push({0, 0, 0});
    best[0][0] = 0;
    while (true) {
        auto [effort, r, c] = q.top(); q.pop();
        if (r == m - 1 && c == n - 1) return effort;    // the first arrival is the best one
        for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
            int x = r + dr, y = c + dc;
            if (x < 0 || y < 0 || x >= m || y >= n) continue;
            int e = max(effort, abs(h[x][y] - h[r][c]));        // instead of a sum
            if (e < best[x][y]) { best[x][y] = e; q.push({e, x, y}); }
        }
    }
}
```

```cpp
cout << minimumEffort({{1, 2, 2}, {3, 8, 2}, {5, 3, 5}}) << "\n";
```

```text
2
```

Problems of this kind can also be solved with [binary search on the answer](../Searching%20Algorithms/Binary%20Search%20on%20Answer.md) + BFS, or with [Union-Find](Disjoint%20Set%20Union.md).

---

## 5. Additional Conditions Belong to the State

*Shortest route with at most one free ticket.* "Being in the city" isn't sufficient information. What matters is also whether the ticket has already been used. So each city becomes two nodes: (city, used?). Then run Dijkstra on this larger graph.

---

## 6. A*

Dijkstra expands equally in all directions, even away from the target. **A\*** sorts by *distance so far + estimated remaining distance* (for example as the crow flies). If the estimate is never too large, the result is still the shortest. Route planners and games use it. In an interview, a mention is enough.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| BFS with different weights | Dijkstra |
| Dijkstra with negative weights | Bellman–Ford |
| `INT_MAX + weight` | Overflow. Use `long long` or a smaller ∞ |
| Dijkstra although all weights are 1 | BFS is simpler and faster |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium |
| 1334 | [Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | Medium |
| 1514 | [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | Medium |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium |
| 1976 | [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) | Medium |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard |
| 1368 | [Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | Hard |
| 2045 | [Second Minimum Time to Reach Destination](https://leetcode.com/problems/second-minimum-time-to-reach-destination/) | Hard |
| 2290 | [Minimum Obstacle Removal to Reach Corner](https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/) | Hard |

---

## Key Takeaways

- First look at the weights, then choose the algorithm.

- Relaxation: is it cheaper via this node?

- 0 and 1: deque instead of a heap.

- Additional conditions become part of the node.

---

## Test yourself

<details>
<summary>1. Which algorithm do you take if all edges have weight 5?</summary>

BFS. The number of edges times 5 gives the length.
</details>

<details>
<summary>2. What is relaxation?</summary>

Checking whether the path to v via u is shorter than the best one known so far, and improving it if so.
</details>

<details>
<summary>3. Why is a deque sufficient for 0–1 BFS?</summary>

Edges with cost 0 keep the distance (front), edges with cost 1 increase it by 1 (back). So the deque stays sorted.
</details>

<details>
<summary>4. What happens with a negative cycle?</summary>

There is no shortest path, because every round makes the path cheaper.
</details>

<details>
<summary>5. Under what condition does Dijkstra work with a different "length", such as the maximum?</summary>

Extending a path must never make it better.
</details>

---

[← Prev: Topological Sort](Topological%20Sort.md) · [Subject index](../README.md) · [Next: Dijkstra and Bellman Ford's Algos →](Dijkstra%20and%20Bellman%20Ford%27s%20Algos.md)
