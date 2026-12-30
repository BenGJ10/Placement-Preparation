# How to Identify and Solve Graph Problems

> **TL;DR:** Ask: *what are the nodes, what are the edges?* Then three questions: **directed? weighted? what exactly is being asked for?** This almost always leads to one of eight algorithms. The real difficulty is usually not the algorithm but **recognizing the graph** and choosing the right **state**.

---

## 1. Is It a Graph at All?

Signals in the text:

| In the text | Nodes and edges |
|---|---|
| Grid, labyrinth, map | Cells, neighbours |
| "connected", "friends", "network" | People or computers, connections |
| "must come before", "depends on" | Tasks, order (directed) |
| "transform A into B with as few steps as possible" | States, permitted moves |
| "a / b = 2, b / c = 3" | Variables, ratios |
| Flights, roads, prices | Places, weighted edges |

**If you can describe it as "from here I can get to there", it's a graph.**

---

## 2. The Decision

![From the question to the algorithm](diagrams/graph-decision.svg)

<sub>Editable source: [`graph-decision.drawio`](diagrams/graph-decision.drawio)</sub>

| Question | Algorithm |
|---|---|
| Reachable? How many groups? | [DFS](Depth%20First%20Search.md) / [BFS](Breadth%20First%20Search.md) |
| Groups that change | [Union-Find](Disjoint%20Set%20Union.md) |
| Fewest steps, equal costs | [BFS](Breadth%20First%20Search.md) |
| Cheapest path | [Dijkstra](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) |
| Negative costs, at most k steps | [Bellman–Ford](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) |
| All pairs, n ≤ 400 | [Floyd–Warshall](Floyd%20Warshall.md) |
| Order with dependencies | [Topological sort](Topological%20Sort.md) |
| Connect everything as cheaply as possible | [MST](Minimum%20Spanning%20Tree.md) |
| Two groups, "enemies" | [Bipartite](Introduction%20to%20Graphs.md) |
| Which connection is critical? | [Bridges](Bridges%20and%20Strongly%20Connected%20Components.md) |
| Visit everything, n ≤ 20 | [Bitmask DP](../Dynamic%20Programming/DP%20on%20Trees%20and%20Bitmasks.md) |

---

## 3. Six Questions Before You Start Writing

1. What is a node? (A place alone, or place + additional information?)
2. What is an edge? Directed? Does it have a weight?
3. Can there be cycles? Loops? Several edges?
4. Is the graph connected?
5. How large are V and E? (10⁵ → O(E log V). 500 → O(V³) is possible)
6. What exactly is returned: yes/no, number, length, or the path itself?

Asking these questions aloud makes a good impression in an interview.

---

## 4. Example 1: Word Ladder

*From "hit" to "cog", change one letter at a time, only words from a list.*

- Node: word. Edge: one letter differs. Undirected, no weights.
- "Fewest steps" → BFS.
- **Finding the neighbours:** comparing with all n words costs O(n · L) per word. Better: replace each letter with a–z and look in a hash set: O(26 · L).

```cpp
int ladderLength(const string& from, const string& to, const vector<string>& words) {
    unordered_set<string> left(words.begin(), words.end());
    if (!left.count(to)) return 0;
    queue<string> q;
    q.push(from);
    for (int length = 1; !q.empty(); length++)
        for (int k = q.size(); k > 0; k--) {
            string w = q.front(); q.pop();
            if (w == to) return length;
            for (char& c : w) {
                char old = c;
                for (c = 'a'; c <= 'z'; c++)
                    if (left.erase(w)) q.push(w);       // erase = mark as visited
                c = old;
            }
        }
    return 0;
}
```

```cpp
cout << ladderLength("hit", "cog", {"hot", "dot", "dog", "lot", "log", "cog"}) << "\n";
```

```text
5
```

---

## 5. Example 2: Evaluate Division

*a / b = 2, b / c = 3. What is a / c?*

- Node: variable. Edge: a → b with weight 2, and b → a with weight 1/2.
- a / c is the **product** along a path. Any path will do → DFS or BFS.

```cpp
using Ratios = unordered_map<string, unordered_map<string, double>>;

double divide(const Ratios& g, const string& from, const string& to,
              unordered_set<string>& seen) {
    if (!g.count(from) || !g.count(to)) return -1;
    if (from == to) return 1;
    seen.insert(from);
    for (auto& [next, ratio] : g.at(from)) {
        if (seen.count(next)) continue;
        double rest = divide(g, next, to, seen);
        if (rest > 0) return ratio * rest;
    }
    return -1;
}
```

---

## 6. Example 3: a State with Additional Information

*Shortest path through a grid, where you may break up to k walls.*

If you only remember the cell, you lose information: an arrival later but with more remaining k can still be better. So the node is **(row, column, remaining k)**:

![The same cell with different possibilities is several nodes](diagrams/state-graph.svg)

<sub>Editable source: [`state-graph.drawio`](diagrams/state-graph.drawio)</sub>

```cpp
int shortestWithBreaks(const vector<string>& g, int k) {
    int m = g.size(), n = g[0].size();
    vector<vector<int>> best(m, vector<int>(n, -1));    // most breaks left on arrival
    queue<array<int, 3>> q;
    q.push({0, 0, k});
    best[0][0] = k;
    for (int steps = 0; !q.empty(); steps++)
        for (int c = q.size(); c > 0; c--) {
            auto [r, col, left] = q.front(); q.pop();
            if (r == m - 1 && col == n - 1) return steps;
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int x = r + dr, y = col + dc;
                if (x < 0 || y < 0 || x >= m || y >= n) continue;
                int now = left - (g[x][y] == '#');
                if (now < 0 || now <= best[x][y]) continue;     // been here with as much left
                best[x][y] = now;
                q.push({x, y, now});
            }
        }
    return -1;
}
```

```cpp
vector<string> g = {"...", "##.", "...", ".##", "..."};
cout << shortestWithBreaks(g, 0) << " " << shortestWithBreaks(g, 1) << "\n";
```

```text
10 6
```

---

## 7. Tricks That Help Again and Again

| Trick | Example |
|---|---|
| **All sources at once** | Distance to the nearest 0 |
| **Start from the edge or the target** | Surrounded Regions, Pacific Atlantic |
| **Virtual node** | Wells as an additional node in the MST |
| **Backwards in time** | Removing edges → adding them with DSU |
| **Cell as a number** | `r * n + c` for Union-Find |
| **Binary search + BFS** | "Smallest maximum so that you can still get through" |
| **Reverse the edges** | "Who can reach the target?" |

---

## 8. Checking the Complexity

- DFS, BFS, topological sort: O(V + E)
- Grid m × n: V = m · n, E ≈ 4 · V, so O(m · n)
- With additional information, multiply: O(m · n · k)
- Dijkstra: O(E log V)

Always state V and E in terms of the problem. "O(V + E)" for a grid sounds learned by heart, "O(m · n), because each cell is visited once" sounds understood.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Writing code before nodes and edges are clear | First say it in one sentence |
| Taking only the place as the state | Include everything that influences the future |
| Forgetting unconnected parts | Loop over all nodes |
| DFS for "shortest" | BFS or Dijkstra |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium |
| 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Medium |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium |
| 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium |
| 785 | [Is Graph Bipartite](https://leetcode.com/problems/is-graph-bipartite/) | Medium |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard |
| 332 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | Hard |
| 815 | [Bus Routes](https://leetcode.com/problems/bus-routes/) | Hard |
| 847 | [Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | Hard |
| 864 | [Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys/) | Hard |
| 1192 | [Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | Hard |
| 1293 | [Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | Hard |

---

## Key Takeaways

- First name the nodes and edges, then the algorithm.

- Weights and the question decide on the choice.

- Everything that influences the future belongs to the state.

- Multi-source, virtual nodes and starting backwards solve many "difficult" problems.

---

## Test yourself

<details>
<summary>1. What do you clarify first in a graph problem?</summary>

What the nodes and edges are, whether the edges are directed or weighted, and what is being asked for.
</details>

<details>
<summary>2. Which algorithm fits "minimum number of moves"?</summary>

BFS over the states, since every move costs the same.
</details>

<details>
<summary>3. How do you recognize that a state needs additional information?</summary>

If you can be in the same place with different possibilities for the future.
</details>

<details>
<summary>4. What is a virtual node good for?</summary>

It turns special options or many sources into ordinary edges.
</details>

<details>
<summary>5. n ≤ 400 and the distances between all pairs are needed. What do you take?</summary>

Floyd–Warshall, O(n³).
</details>

<details>
<summary>6. How do you find all cells from which you can reach the sea?</summary>

Start at the sea and search in the opposite direction.
</details>

---

[← Prev: Bridges and Strongly Connected Components](Bridges%20and%20Strongly%20Connected%20Components.md) · [Subject index](../README.md) · [Next: Introduction to DP →](../Dynamic%20Programming/Introduction%20to%20DP.md)
