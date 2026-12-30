# Introduction to Graphs

> **TL;DR:** A graph consists of **nodes** and **edges**. Roads, friendships, dependencies, networks: everything is a graph. Store it as an **adjacency list** (almost always) or as a matrix (small and dense). Ask three questions first: **directed? weighted? cycles?** Then the algorithm is almost decided. All basic traversals are **O(V + E)**.

---

## 1. What Is a Graph?

![Undirected, directed and weighted](diagrams/graph-kinds.svg)

<sub>Editable source: [`graph-kinds.drawio`](diagrams/graph-kinds.drawio)</sub>

| Term | Meaning | Example |
|---|---|---|
| **Node** (vertex) | A thing | City, person, web page |
| **Edge** | A connection | Road, friendship, link |
| **Directed** | One way only | "follows" on Instagram |
| **Undirected** | Both ways | Friendship |
| **Weighted** | The edge has a number | Distance, price |
| **Degree** | Number of edges at a node | In a directed graph: in-degree and out-degree |
| **Path** | A sequence of edges | |
| **Cycle** | A path back to the start | |
| **Connected** | Everything is reachable from everywhere | |
| **DAG** | Directed without cycles | Course prerequisites |

A [tree](../Trees/Overview%20of%20Trees.md) is a connected graph without cycles.

**V** nodes, **E** edges. An undirected graph has at most V(V − 1)/2 edges. **Sum of all degrees = 2E**, because each edge has two ends.

---

## 2. Storing a Graph

![The same graph as an adjacency list and as a matrix](diagrams/graph-storage.svg)

<sub>Editable source: [`graph-storage.drawio`](diagrams/graph-storage.drawio)</sub>

```cpp
vector<vector<int>> buildGraph(int n, const vector<pair<int, int>>& edges, bool directed) {
    vector<vector<int>> graph(n);
    for (auto [a, b] : edges) {
        graph[a].push_back(b);
        if (!directed) graph[b].push_back(a);           // both directions!
    }
    return graph;
}
```

With weights: `vector<vector<pair<int, int>>>` with (neighbour, weight).

| | Adjacency list | Matrix | Edge list |
|---|---|---|---|
| Memory | **O(V + E)** | O(V²) | O(E) |
| Is there an edge a–b? | O(degree) | **O(1)** | O(E) |
| All neighbours | **O(degree)** | O(V) | O(E) |
| Good for | Almost everything | V ≤ about 500, [Floyd–Warshall](Floyd%20Warshall.md) | [Kruskal](Minimum%20Spanning%20Tree.md), [Bellman–Ford](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) |

A network with a million people, each with 200 friends: the list needs 200 million entries, the matrix a trillion.

**If the nodes are names,** use `unordered_map<string, vector<string>>`, or give the names numbers first.

---

## 3. Hidden Graphs

Many problems don't mention the word "graph":

| Problem | Nodes | Edges |
|---|---|---|
| Labyrinth, islands | Cells | Neighbouring free cells |
| Course prerequisites | Courses | "must come before" |
| Word ladder | Words | One letter differs |
| Water jugs, puzzles | States | Possible moves |
| Currency exchange | Currencies | Rates |

A grid needs no adjacency list. You calculate the neighbours:

```cpp
const int DR[] = {1, -1, 0, 0}, DC[] = {0, 0, 1, -1};

int freeNeighbours(const vector<string>& g, int r, int c) {
    int count = 0;
    for (int d = 0; d < 4; d++) {
        int x = r + DR[d], y = c + DC[d];
        if (x < 0 || y < 0 || x >= g.size() || y >= g[0].size()) continue;
        count += g[x][y] == '.';
    }
    return count;
}
```

---

## 4. The Two Traversals

| | [BFS](Breadth%20First%20Search.md) | [DFS](Depth%20First%20Search.md) |
|---|---|---|
| Procedure | In waves | One path to the end, then back |
| Tool | Queue | Recursion or stack |
| Good for | Shortest path (without weights) | Cycles, components, ordering |

In both cases, you need a list of **visited** nodes. Otherwise you run in circles forever.

**Always remember:** a graph may consist of several parts. So start from every node that hasn't been visited:

```cpp
void visit(const vector<vector<int>>& g, int v, vector<bool>& seen) {
    seen[v] = true;
    for (int w : g[v]) if (!seen[w]) visit(g, w, seen);
}
int components(const vector<vector<int>>& g) {
    vector<bool> seen(g.size());
    int count = 0;
    for (int v = 0; v < g.size(); v++)
        if (!seen[v]) { count++; visit(g, v, seen); }
    return count;
}
```

```cpp
auto g = buildGraph(6, {{0, 1}, {1, 2}, {3, 4}}, false);
cout << components(g) << " components\n";
```

```text
3 components
```

---

## 5. Two-Colourable: Bipartite Graphs

*Can the nodes be divided into two groups so that every edge goes from one group to the other?* For example students and seats, or players and teams. Colour the neighbours alternately. If two neighbours have the same colour, it's impossible:

![Alternate colouring works with an even cycle but not with an odd one](diagrams/bipartite.svg)

<sub>Editable source: [`bipartite.drawio`](diagrams/bipartite.drawio)</sub>

```cpp
bool isBipartite(const vector<vector<int>>& g) {
    vector<int> colour(g.size(), -1);
    for (int s = 0; s < g.size(); s++) {
        if (colour[s] != -1) continue;
        colour[s] = 0;
        queue<int> q;
        for (q.push(s); !q.empty(); q.pop())
            for (int w : g[q.front()]) {
                if (colour[w] == colour[q.front()]) return false;
                if (colour[w] == -1) { colour[w] = 1 - colour[q.front()]; q.push(w); }
            }
    }
    return true;
}
```

> A graph is bipartite exactly if it has no cycle of **odd** length.

---

## 6. Which Algorithm?

| Question | Algorithm | Time |
|---|---|---|
| Reachable? Components? | DFS, BFS, [Union-Find](Disjoint%20Set%20Union.md) | O(V + E) |
| Shortest path, no weights | BFS | O(V + E) |
| Shortest path, weights ≥ 0 | Dijkstra | O(E log V) |
| Negative weights | Bellman–Ford | O(V · E) |
| Between all pairs | Floyd–Warshall | O(V³) |
| Order with dependencies | [Topological sort](Topological%20Sort.md) | O(V + E) |
| Connect everything cheaply | [Minimum spanning tree](Minimum%20Spanning%20Tree.md) | O(E log V) |
| Critical connections | [Bridges](Bridges%20and%20Strongly%20Connected%20Components.md) | O(V + E) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Undirected edge inserted only once | Both directions |
| No "visited" list | Endless loop |
| Starting only at node 0 | The graph can have several parts |
| Counting from 1 instead of 0 | Array of size n + 1 |
| Matrix with 10⁵ nodes | 10¹⁰ entries. Take a list |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 997 | [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | Easy |
| 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | Easy |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium |
| 785 | [Is Graph Bipartite](https://leetcode.com/problems/is-graph-bipartite/) | Medium |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium |
| 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Medium |
| 886 | [Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) | Medium |
| 1615 | [Maximal Network Rank](https://leetcode.com/problems/maximal-network-rank/) | Medium |

---

## Key Takeaways

- Nodes and edges. Directed? Weighted? Cycles?

- Adjacency list as the default, matrix for small dense graphs.

- Mark visited nodes, and start in every component.

- Grids, words and states are graphs too.

---

## Test yourself

<details>
<summary>1. When is an adjacency matrix better than a list?</summary>

If the graph is small and dense, or if you frequently ask whether a particular edge exists.
</details>

<details>
<summary>2. What is the sum of all degrees in an undirected graph?</summary>

2E, because every edge counts at both of its ends.
</details>

<details>
<summary>3. What is a DAG?</summary>

A directed graph without cycles.
</details>

<details>
<summary>4. When is a graph bipartite?</summary>

If it can be coloured with two colours so that neighbours differ, i.e. if it has no odd cycle.
</details>

<details>
<summary>5. How much memory does an adjacency list need?</summary>

O(V + E).
</details>

<details>
<summary>6. What are the nodes and edges in the word ladder problem?</summary>

Words are the nodes. An edge connects two words that differ in exactly one letter.
</details>

---

[← Prev: Intervals](../Heaps%20and%20Greedy/Intervals.md) · [Subject index](../README.md) · [Next: Breadth First Search →](Breadth%20First%20Search.md)
