# Depth First Search

> **TL;DR:** DFS follows a path to the end, goes back to the last junction, and takes the next path. It uses recursion or a stack. Strong for **components, cycles, ordering and all paths**. The most important subject for interviews is cycle detection: in an **undirected** graph, ignore the parent. In a **directed** one, you need **three colours**. O(V + E).

---

## 1. The Idea

In a labyrinth, you keep your hand on the wall: always go on until you can't go any further, then back to the last junction. You need chalk to mark where you've already been.

![DFS goes deep first and then returns](diagrams/dfs-order.svg)

<sub>Editable source: [`dfs-order.drawio`](diagrams/dfs-order.drawio)</sub>

---

## 2. The Code

```cpp
void dfs(const vector<vector<int>>& g, int v, vector<bool>& seen, vector<int>& order) {
    seen[v] = true;
    order.push_back(v);                                 // on arrival
    for (int w : g[v])
        if (!seen[w]) dfs(g, w, seen, order);
                                                        // here: when leaving
}
```

With your own stack, if the graph is very deep (a chain with a million nodes would crash the recursion):

```cpp
vector<int> dfsLoop(const vector<vector<int>>& g, int start) {
    vector<bool> seen(g.size());
    vector<int> order;
    stack<int> st;
    st.push(start);
    while (!st.empty()) {
        int v = st.top(); st.pop();
        if (seen[v]) continue;                          // could be in the stack several times
        seen[v] = true;
        order.push_back(v);
        for (int i = (int)g[v].size() - 1; i >= 0; i--)       // from the back: same order
            if (!seen[g[v][i]]) st.push(g[v][i]);
    }
    return order;
}
```

```cpp
vector<vector<int>> g = {{1, 2}, {0, 3, 4}, {0, 5}, {1}, {1, 5}, {2, 4}};
vector<bool> seen(6);
vector<int> order;
dfs(g, 0, seen, order);
for (int v : order) cout << v << " ";
cout << (order == dfsLoop(g, 0) ? "| the same with a stack\n" : "| different\n");
```

```text
0 1 3 4 5 2 | the same with a stack
```

**Complexity:** O(V + E) time, O(V) memory.

---

## 3. Islands: Components in a Grid

*How many islands are there?* Each unvisited piece of land is a new island. DFS "sinks" it completely, so that it isn't counted twice:

![Each start sinks an entire island](diagrams/islands.svg)

<sub>Editable source: [`islands.drawio`](diagrams/islands.drawio)</sub>

```cpp
int sink(vector<string>& g, int r, int c) {             // returns the area
    if (r < 0 || c < 0 || r >= g.size() || c >= g[0].size() || g[r][c] != '1') return 0;
    g[r][c] = '0';                                      // visited
    return 1 + sink(g, r + 1, c) + sink(g, r - 1, c) + sink(g, r, c + 1) + sink(g, r, c - 1);
}
pair<int, int> islands(vector<string> g) {              // (number, largest area)
    int count = 0, largest = 0;
    for (int r = 0; r < g.size(); r++)
        for (int c = 0; c < g[0].size(); c++)
            if (g[r][c] == '1') { count++; largest = max(largest, sink(g, r, c)); }
    return {count, largest};
}
```

```cpp
auto [count, largest] = islands({"11000",
                                 "11000",
                                 "00100",
                                 "00011"});
cout << count << " islands, the largest has " << largest << " cells\n";
```

```text
3 islands, the largest has 4 cells
```

**Surrounded areas** (*Surrounded Regions*, *Pacific Atlantic*): don't ask "is this area surrounded?" but start from the **edge** and mark everything that is reachable. What remains is surrounded. Turning the question round is a trick that often helps.

---

## 4. Cycles in an Undirected Graph

If you meet a node that has already been visited, it's a cycle, **unless** it's the one you came from:

```cpp
bool cycleFrom(const vector<vector<int>>& g, int v, int parent, vector<bool>& seen) {
    seen[v] = true;
    for (int w : g[v]) {
        if (w == parent) continue;                      // the way back doesn't count
        if (seen[w] || cycleFrom(g, w, v, seen)) return true;
    }
    return false;
}
bool hasCycleUndirected(const vector<vector<int>>& g) {
    vector<bool> seen(g.size());
    for (int v = 0; v < g.size(); v++)
        if (!seen[v] && cycleFrom(g, v, -1, seen)) return true;
    return false;
}
```

**Even simpler:** with [Union-Find](Disjoint%20Set%20Union.md), or by counting: a connected graph with E ≥ V has a cycle.

---

## 5. Cycles in a Directed Graph

Here, "already visited" isn't sufficient. In 0 → 1 → 3 and 0 → 2 → 3, node 3 is reached twice, but there is no cycle. What matters is whether the node lies **on the current path**. For this, you need three colours:

![Only an edge to a grey node closes a cycle](diagrams/three-colours.svg)

<sub>Editable source: [`three-colours.drawio`](diagrams/three-colours.drawio)</sub>

| Colour | Meaning |
|---|---|
| White (0) | Not visited yet |
| **Grey (1)** | On the current path, not finished yet |
| Black (2) | Completely finished |

An edge to a **grey** node closes a cycle. An edge to a black one is harmless.

```cpp
bool cycleDirected(const vector<vector<int>>& g, int v, vector<int>& colour) {
    colour[v] = 1;                                      // on the path
    for (int w : g[v]) {
        if (colour[w] == 1) return true;                // back to the path: a cycle
        if (colour[w] == 0 && cycleDirected(g, w, colour)) return true;
    }
    colour[v] = 2;                                      // finished
    return false;
}
bool hasCycleDirected(const vector<vector<int>>& g) {
    vector<int> colour(g.size(), 0);
    for (int v = 0; v < g.size(); v++)
        if (colour[v] == 0 && cycleDirected(g, v, colour)) return true;
    return false;
}
```

This is exactly *Course Schedule*, and also how an operating system finds [deadlocks](../../Operating%20Systems/README.md). The alternative is [Kahn's algorithm](Topological%20Sort.md).

---

## 6. All Paths

Without a "visited" list but with undoing, i.e. [backtracking](../Recursion/Understand%20Backtracking.md). In a DAG, you don't even have to mark anything:

```cpp
void allPaths(const vector<vector<int>>& g, int v, vector<int>& path, vector<vector<int>>& out) {
    path.push_back(v);
    if (v == (int)g.size() - 1) out.push_back(path);
    for (int w : g[v]) allPaths(g, w, path, out);
    path.pop_back();
}
```

There can be exponentially many paths. If only the **number** is needed, use DP.

---

## 7. Copying a Graph

*Create a complete copy.* A map from the original to the copy solves two problems at once: it remembers what has been visited, and it finds the copy again:

```cpp
struct GraphNode { int val; vector<GraphNode*> neighbours; };

GraphNode* clone(GraphNode* n, unordered_map<GraphNode*, GraphNode*>& copy) {
    if (!n) return nullptr;
    if (copy.count(n)) return copy[n];
    GraphNode* c = copy[n] = new GraphNode{n->val, {}};         // store it BEFORE the recursion
    for (GraphNode* m : n->neighbours) c->neighbours.push_back(clone(m, copy));
    return c;
}
```

If you stored the copy only after the loop, a cycle would lead to an endless recursion.

---

## 8. Arrival and Departure

DFS gives every node a time of arrival and a time of departure. This is behind several algorithms:

- **Order of departure, reversed** → [topological sort](Topological%20Sort.md)
- **Lowest reachable arrival time** → [bridges](Bridges%20and%20Strongly%20Connected%20Components.md)
- **Is u an ancestor of v?** arrival(u) ≤ arrival(v) and departure(v) ≤ departure(u)

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Undirected cycle: forgetting the parent | Every edge would be a cycle |
| Directed cycle with only two states | Three colours |
| Looking for the shortest path with DFS | BFS |
| Very deep recursion | Your own stack |
| Starting only at node 0 | Loop over all nodes |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 733 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium |
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium |
| 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Medium |
| 1020 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | Medium |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard |
| 332 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | Hard |
| 827 | [Making A Large Island](https://leetcode.com/problems/making-a-large-island/) | Hard |

---

## Key Takeaways

- Go deep, then back. Recursion or stack.

- Components: start at every unvisited node.

- Undirected cycle: ignore the parent. Directed: grey means "on the path".

- Areas that aren't enclosed: start from the edge.

---

## Test yourself

<details>
<summary>1. Why isn't a simple "visited" list sufficient for cycles in directed graphs?</summary>

A node can be reached by two different paths without a cycle. What matters is whether it lies on the current path.
</details>

<details>
<summary>2. What does the colour grey mean?</summary>

The node is on the current recursion path and hasn't been finished yet.
</details>

<details>
<summary>3. Why does DFS not find the shortest path?</summary>

It follows the first path to the end, and this can be a detour.
</details>

<details>
<summary>4. How do you solve "surrounded regions" elegantly?</summary>

Start from the edge and mark everything reachable. The rest is surrounded.
</details>

<details>
<summary>5. When do you use your own stack instead of recursion?</summary>

When the depth could exceed the call stack, for example with long chains.
</details>

<details>
<summary>6. In a clone, why is the copy stored before the neighbours are visited?</summary>

So that a cycle finds the existing copy instead of recursing endlessly.
</details>

---

[← Prev: Breadth First Search](Breadth%20First%20Search.md) · [Subject index](../README.md) · [Next: Topological Sort →](Topological%20Sort.md)
