# Bridges and Strongly Connected Components

> **TL;DR:** A **bridge** is an edge without which the graph falls apart. An **articulation point** is such a node. Tarjan finds both with **one DFS**: compare the arrival time of a node with the earliest time that its subtree can reach (`low`). In directed graphs, a **strongly connected component** is a group in which everyone can reach everyone. Kosaraju finds them with two DFS passes. All O(V + E).

---

## 1. Bridges

*Which connection in a computer network must not fail?* The naive way is to remove each edge and check: O(E · (V + E)). One DFS is enough.

![Bridges and articulation points: the network's weak spots](diagrams/bridges.svg)

<sub>Editable source: [`bridges.drawio`](diagrams/bridges.drawio)</sub>

**Idea:** an edge is **no** bridge if there is a detour around it, i.e. if it lies in a cycle. During the DFS, each node gets two numbers:

- `time[v]`: when it was discovered
- `low[v]`: the earliest time that can be reached from the subtree of v by means of **one** edge back

If you go from v to the child w and find that `low[w] > time[v]`, then nobody below w can get back to v or above. So v–w is a **bridge**.

![low shows how far up a subtree can get](diagrams/low-link.svg)

<sub>Editable source: [`low-link.drawio`](diagrams/low-link.drawio)</sub>

```cpp
class CriticalParts {
    const vector<vector<int>>& g;
    vector<int> time, low;
    int clock = 0;
    void dfs(int v, int parent) {
        time[v] = low[v] = clock++;
        int children = 0;
        for (int w : g[v]) {
            if (w == parent) continue;                  // not back over the same edge
            if (time[w] != -1) {
                low[v] = min(low[v], time[w]);          // edge back upwards
                continue;
            }
            children++;
            dfs(w, v);
            low[v] = min(low[v], low[w]);
            if (low[w] > time[v]) bridges.push_back({min(v, w), max(v, w)});
            if (parent != -1 && low[w] >= time[v]) points.insert(v);
        }
        if (parent == -1 && children > 1) points.insert(v);     // the root is a special case
    }
public:
    vector<pair<int, int>> bridges;
    set<int> points;                                    // articulation points
    CriticalParts(const vector<vector<int>>& graph)
        : g(graph), time(graph.size(), -1), low(graph.size()) {
        for (int v = 0; v < g.size(); v++) if (time[v] == -1) dfs(v, -1);
        sort(bridges.begin(), bridges.end());
    }
};
```

```cpp
vector<vector<int>> g = {{1, 2}, {0, 2, 3}, {0, 1}, {1, 4, 5}, {3, 5}, {3, 4}};
CriticalParts c(g);
for (auto [a, b] : c.bridges) cout << "bridge " << a << "-" << b << "\n";
for (int v : c.points) cout << "point " << v << "\n";
```

```text
bridge 1-3
point 1
point 3
```

### Why `>` for bridges and `>=` for points?

- **Bridge:** if the subtree gets back to v itself (`low[w] == time[v]`), it lies in a cycle with v. The edge isn't a bridge.
- **Point:** if v is removed, "back to v" doesn't help any more. So here equality is sufficient.
- **Root:** it has nobody above it. It is critical exactly if it has at least two children in the DFS tree.

> If there can be **several edges** between two nodes, don't skip the parent *node* but the *edge* you came from.

---

## 2. Strongly Connected Components (SCC)

In a directed graph: a group in which **everyone can reach everyone else** and that is as large as possible.

![Three groups. Between the groups, there is only one way](diagrams/scc.svg)

<sub>Editable source: [`scc.drawio`](diagrams/scc.drawio)</sub>

If you shrink each group to one point, a **DAG** always remains. Otherwise two groups in a cycle would be one group.

**Uses:** circular dependencies between modules, groups of mutually linked web pages, 2-SAT.

### Kosaraju: two passes

1. DFS over the graph. Note the order in which the nodes are **finished**.
2. **Reverse** all edges. Go through the nodes in reverse order of finishing. Each DFS now finds exactly one group.

```cpp
class Kosaraju {
    vector<vector<int>> g, back;
    vector<bool> seen;
    vector<int> done;
    void first(int v) {
        seen[v] = true;
        for (int w : g[v]) if (!seen[w]) first(w);
        done.push_back(v);
    }
    void second(int v, int id) {
        group[v] = id;
        for (int w : back[v]) if (group[w] == -1) second(w, id);
    }
public:
    vector<int> group;                                  // number of the component
    int count = 0;
    Kosaraju(const vector<vector<int>>& graph)
        : g(graph), back(graph.size()), seen(graph.size()), group(graph.size(), -1) {
        for (int v = 0; v < g.size(); v++) for (int w : g[v]) back[w].push_back(v);
        for (int v = 0; v < g.size(); v++) if (!seen[v]) first(v);
        for (int i = (int)done.size() - 1; i >= 0; i--)
            if (group[done[i]] == -1) second(done[i], count++);
    }
};
```

```cpp
Kosaraju k({{1}, {2, 3}, {0}, {4}, {5}, {3, 6}, {}});
cout << k.count << " groups:";
for (int x : k.group) cout << " " << x;
cout << "\n";
```

```text
3 groups: 0 0 0 1 1 1 2
```

**Why does it work?** The node finished last lies in a group that no other group leads to (a "source"). In the reversed graph, there is no way out of this group. So the DFS visits exactly this group. Then the same applies to the rest.

**Tarjan's version** needs only one pass and uses `low` and a stack. In interviews, Kosaraju is easier to explain.

---

## 3. Comparison

| | Graph | Asks |
|---|---|---|
| [Component](Depth%20First%20Search.md) | Undirected | Who belongs together? |
| Bridge | Undirected | Which edge is indispensable? |
| Articulation point | Undirected | Which node is indispensable? |
| SCC | **Directed** | Who can reach whom in both directions? |

**How many edges must be added so that a directed graph becomes strongly connected?** Shrink the SCCs. Count the groups without incoming (a) and without outgoing edges (b). The answer is max(a, b), or 0 if there is only one group.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `low[v] = min(low[v], low[w])` for an edge back | For edges back, use `time[w]` (matters for points) |
| Forgetting the root for articulation points | Own rule: at least 2 children |
| SCC with only one DFS without `low` | Two passes with Kosaraju |
| Kosaraju: forgetting to reverse the edges | The groups would flow together |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1192 | [Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | Hard |
| 1489 | [Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | Hard |
| 1568 | [Minimum Number of Days to Disconnect Island](https://leetcode.com/problems/minimum-number-of-days-to-disconnect-island/) | Hard |
| 1591 | [Strange Printer II](https://leetcode.com/problems/strange-printer-ii/) | Hard |
| 2127 | [Maximum Employees to Be Invited to a Meeting](https://leetcode.com/problems/maximum-employees-to-be-invited-to-a-meeting/) | Hard |

---

## Key Takeaways

- Bridge: `low[child] > time[node]`. Point: `low[child] >= time[node]`.

- The root is a point if it has at least two DFS children.

- SCC: everyone reaches everyone. Shrunk, a DAG remains.

- Kosaraju: order of finishing, reverse the edges, second DFS.

---

## Test yourself

<details>
<summary>1. What does <code>low[v]</code> mean?</summary>

The earliest discovery time that can be reached from the subtree of v with at most one edge back.
</details>

<details>
<summary>2. When is the edge v–w a bridge?</summary>

If low[w] > time[v]. Then no way leads from w's subtree back to v or further up without this edge.
</details>

<details>
<summary>3. Why is the root a special case for articulation points?</summary>

It has nothing above it. It is critical only if several separate subtrees hang below it.
</details>

<details>
<summary>4. What is a strongly connected component?</summary>

A largest possible group of nodes in a directed graph in which everyone can reach everyone else.
</details>

<details>
<summary>5. Why does the second DFS in Kosaraju run on the reversed graph?</summary>

So that it can't leave the current group into groups that haven't been processed yet.
</details>

<details>
<summary>6. What kind of graph results if you shrink every SCC to one node?</summary>

A directed graph without cycles (DAG).
</details>

---

[← Prev: Minimum Spanning Tree](Minimum%20Spanning%20Tree.md) · [Subject index](../README.md) · [Next: How to identify and solve Graph problems →](How%20to%20identify%20and%20solve%20Graph%20problems.md)
