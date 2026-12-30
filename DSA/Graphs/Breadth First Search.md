# Breadth First Search

> **TL;DR:** BFS explores in **waves**: first all direct neighbours, then their neighbours. It uses a **queue** and marks each node **when inserting it**. Therefore it finds the **shortest path when all edges cost the same**. Variants: **multi-source** (all sources in the queue at the beginning), **0–1 BFS** (deque), and BFS over **states** instead of places. O(V + E).

---

## 1. The Idea

Throw a stone into the water. The ring reaches everything one metre away first, then everything two metres away. The first time the wave touches a point is also the shortest way there.

![The wave reaches the nodes in order of their distance](diagrams/bfs-waves.svg)

<sub>Editable source: [`bfs-waves.drawio`](diagrams/bfs-waves.drawio)</sub>

---

## 2. The Code

```cpp
vector<int> bfs(const vector<vector<int>>& g, int start) {
    vector<int> dist(g.size(), -1);                     // -1: not visited
    queue<int> q;
    dist[start] = 0;
    q.push(start);
    while (!q.empty()) {
        int v = q.front(); q.pop();
        for (int w : g[v]) {
            if (dist[w] != -1) continue;
            dist[w] = dist[v] + 1;                      // mark when inserting
            q.push(w);
        }
    }
    return dist;
}
```

```cpp
vector<vector<int>> g = {{1, 2}, {0, 3}, {0, 3}, {1, 2, 4}, {3}, {}};
for (int d : bfs(g, 0)) cout << d << " ";
cout << "\n";
```

```text
0 1 1 2 3 -1
```

Node 5 is unreachable (−1). The distance list serves as the "visited" list at the same time.

**Why mark when inserting and not when removing?** Otherwise a node could be inserted several times before it has its turn. In a grid, the queue then grows enormously. This is the most common reason for "Time Limit Exceeded".

**Complexity:** each node enters the queue once, and each edge is considered once (twice if undirected): **O(V + E)**. Memory O(V).

### Why is the path the shortest?

The queue always contains nodes with at most two different distances: first d, then d + 1. So all nodes with distance d are processed before the first one with d + 1. When a node is discovered for the first time, there can't be a shorter path.

This applies only if **all edges cost the same**. With different weights, a path with more edges can be cheaper → [Dijkstra](Dijkstra%20and%20Bellman%20Ford's%20Algos.md).

---

## 3. Reconstructing the Path

Remember for each node where you came from:

```cpp
vector<int> shortestPath(const vector<vector<int>>& g, int from, int to) {
    vector<int> parent(g.size(), -1);
    queue<int> q;
    parent[from] = from;
    for (q.push(from); !q.empty(); q.pop())
        for (int w : g[q.front()])
            if (parent[w] == -1) { parent[w] = q.front(); q.push(w); }
    if (parent[to] == -1) return {};
    vector<int> path = {to};
    while (path.back() != from) path.push_back(parent[path.back()]);
    reverse(path.begin(), path.end());                  // was collected backwards
    return path;
}
```

---

## 4. Several Sources at Once

*Rotten oranges infect their neighbours every minute. When are all rotten?*

Starting a separate BFS from each rotten one would be far too slow. Instead, put **all** of them into the queue at the beginning. Imagine an additional node that is connected to all sources:

![All sources start at the same time, the waves meet](diagrams/multi-source-bfs.svg)

<sub>Editable source: [`multi-source-bfs.drawio`](diagrams/multi-source-bfs.drawio)</sub>

```cpp
int orangesRotting(vector<vector<int>> g) {             // 1 fresh, 2 rotten
    int m = g.size(), n = g[0].size(), fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++) {
            if (g[r][c] == 2) q.push({r, c});           // all sources
            fresh += g[r][c] == 1;
        }
    while (fresh > 0 && !q.empty()) {
        minutes++;
        for (int k = q.size(); k > 0; k--) {            // one wave = one minute
            auto [r, c] = q.front(); q.pop();
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int x = r + dr, y = c + dc;
                if (x < 0 || y < 0 || x >= m || y >= n || g[x][y] != 1) continue;
                g[x][y] = 2;
                fresh--;
                q.push({x, y});
            }
        }
    }
    return fresh ? -1 : minutes;
}
```

```cpp
cout << orangesRotting({{2, 1, 1}, {1, 1, 0}, {0, 1, 1}}) << "\n";
```

```text
4
```

**The same trick for "distance to the nearest …":** nearest hospital, nearest 0, nearest gate. Start from all the *targets*, not from every single house.

---

## 5. States Instead of Places

A node doesn't have to be a place. It can be any **state**, and an edge a possible move.

*A combination lock with 4 wheels, some combinations are forbidden. Fewest turns from "0000" to the target?*

```cpp
int openLock(const vector<string>& forbidden, const string& target) {
    unordered_set<string> seen(forbidden.begin(), forbidden.end());
    if (seen.count("0000")) return -1;
    queue<pair<string, int>> q;
    q.push({"0000", 0});
    seen.insert("0000");
    while (!q.empty()) {
        auto [s, turns] = q.front(); q.pop();
        if (s == target) return turns;
        for (int i = 0; i < 4; i++)
            for (int step : {1, 9}) {                   // +1 or -1 (= +9 modulo 10)
                string t = s;
                t[i] = '0' + (t[i] - '0' + step) % 10;
                if (seen.insert(t).second) q.push({t, turns + 1});
            }
    }
    return -1;
}
```

**If something additional counts** (keys collected, walls broken, fuel left), it belongs to the state: `visited[row][column][walls broken]`. Being at the same place with more possibilities is a different node.

---

## 6. BFS from Both Sides

If the start and target are known, start two waves. They meet in the middle. With b neighbours per node and distance d, you visit about 2 · b^(d/2) nodes instead of b^d. For b = 10 and d = 6, that's 2,000 instead of a million. Useful for *Word Ladder*, for example.

---

## 7. 0–1 BFS

If edges cost only **0 or 1**, use a deque: edges with cost 0 go to the front, those with cost 1 to the back. O(V + E) without a heap. The code is in [Shortest Path Algorithms](Shortest%20Path%20Algos.md).

---

## 8. BFS or DFS?

| | BFS | DFS |
|---|---|---|
| Shortest path (equal costs) | ✓ | ✗ |
| Memory | Width: can be huge | Depth |
| Target is close to the start | ✓ | |
| All paths, backtracking | | ✓ |
| Cycles in directed graphs | With [Kahn](Topological%20Sort.md) | ✓ |
| Components | ✓ | ✓ |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Marking when removing | Mark when inserting |
| BFS with weighted edges | Dijkstra |
| Separate BFS from every source | All sources in the queue at the beginning |
| Forgetting an additional state | Include it in the `visited` list |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 733 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy |
| 286 | [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) 🔒 | Medium |
| 433 | [Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/) | Medium |
| 542 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium |
| 752 | [Open the Lock](https://leetcode.com/problems/open-the-lock/) | Medium |
| 909 | [Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | Medium |
| 934 | [Shortest Bridge](https://leetcode.com/problems/shortest-bridge/) | Medium |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium |
| 1162 | [As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/) | Medium |
| 1926 | [Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | Medium |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard |
| 815 | [Bus Routes](https://leetcode.com/problems/bus-routes/) | Hard |
| 1293 | [Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Queue, waves, shortest path with equal costs.

- Mark when inserting.

- Several sources: all in the queue at the beginning.

- Nodes can be states, and additional conditions belong to the state.

---

## Test yourself

<details>
<summary>1. Why does BFS find the shortest path in an unweighted graph?</summary>

Nodes are processed in order of their distance. So the first arrival is the shortest one.
</details>

<details>
<summary>2. Why must a node be marked when it is inserted?</summary>

Otherwise it could get into the queue several times before it is processed.
</details>

<details>
<summary>3. How do you find the distance to the nearest hospital for every house?</summary>

Multi-source BFS that starts at all hospitals at the same time.
</details>

<details>
<summary>4. Why doesn't BFS work with different weights?</summary>

A path with more edges could be cheaper than one with fewer.
</details>

<details>
<summary>5. What does a node look like in a grid where you may break k walls?</summary>

(Row, column, number of walls broken so far).
</details>

<details>
<summary>6. What does the search from both sides bring?</summary>

Instead of b^d nodes, only about 2 · b^(d/2) are visited.
</details>

---

[← Prev: Introduction to Graphs](Introduction%20to%20Graphs.md) · [Subject index](../README.md) · [Next: Depth First Search →](Depth%20First%20Search.md)
