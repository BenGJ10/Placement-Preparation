# Minimum Spanning Tree

> **TL;DR:** Connect all nodes as cheaply as possible. The result is a tree with **V − 1 edges**. **Kruskal**: sort all edges, take the cheapest unless it closes a cycle (Union-Find). **Prim**: start with one node and always add the cheapest edge to a new node (heap). Both are greedy and correct because of the **cut property**. Careful: an MST does **not** give the shortest paths.

---

## 1. The Problem

Lay cables between six villages so that each one has a connection. Every possible route has a price. No cycles are needed, because one edge of each cycle would be superfluous.

![The cheapest edges that connect everything](diagrams/mst.svg)

<sub>Editable source: [`mst.drawio`](diagrams/mst.drawio)</sub>

With V nodes, exactly V − 1 edges are necessary. If the weights are all different, there is only **one** minimum spanning tree.

---

## 2. Why Does Greedy Work Here?

**Cut property:** divide the nodes into any two groups. The cheapest edge between the two groups belongs to an MST.

**Proof by exchange:** suppose an MST doesn't use this edge e. It must still connect the groups with another edge f. Replace f with e. Everything stays connected, and it doesn't become more expensive.

**Cycle property:** the most expensive edge in a cycle is superfluous.

---

## 3. Kruskal

Sort the edges. Go through them, and take each one that connects two different groups:

```cpp
struct Edge { int a, b, weight; };

struct DSU {
    vector<int> parent;
    DSU(int n) : parent(n) { iota(parent.begin(), parent.end(), 0); }
    int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        parent[b] = a;
        return true;
    }
};

long long kruskal(int n, vector<Edge> edges) {
    sort(edges.begin(), edges.end(), [](auto& x, auto& y) { return x.weight < y.weight; });
    DSU groups(n);
    long long cost = 0;
    int used = 0;
    for (auto [a, b, w] : edges)
        if (groups.unite(a, b)) { cost += w; used++; }
    return used == n - 1 ? cost : -1;                   // -1: can't be connected
}
```

![Edge by edge: cheapest first, those closing a cycle are skipped](diagrams/kruskal-steps.svg)

<sub>Editable source: [`kruskal-steps.drawio`](diagrams/kruskal-steps.drawio)</sub>

**Time:** O(E log E) for sorting. [Union-Find](Disjoint%20Set%20Union.md) is practically free.

---

## 4. Prim

Grows from one node, like [Dijkstra](Dijkstra%20and%20Bellman%20Ford's%20Algos.md). The only difference: the heap doesn't contain the *distance from the start* but only the *weight of the edge*:

```cpp
long long prim(int n, const vector<Edge>& edges) {
    vector<vector<pair<int, int>>> g(n);
    for (auto [a, b, w] : edges) { g[a].push_back({b, w}); g[b].push_back({a, w}); }
    vector<bool> inTree(n);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> q;
    q.push({0, 0});                                     // (weight, node)
    long long cost = 0;
    int used = 0;
    while (!q.empty() && used < n) {
        auto [w, v] = q.top(); q.pop();
        if (inTree[v]) continue;                        // has already been connected more cheaply
        inTree[v] = true;
        cost += w;
        used++;
        for (auto [u, x] : g[v]) if (!inTree[u]) q.push({x, u});       // not cost + x!
    }
    return used == n ? cost : -1;
}
```

```cpp
vector<Edge> e = {{0, 1, 4}, {0, 2, 1}, {1, 2, 2}, {1, 3, 5}, {2, 3, 8}, {3, 4, 3}, {2, 4, 7}};
cout << kruskal(5, e) << " " << prim(5, e) << "\n";
```

```text
11 11
```

**For dense graphs** (*Min Cost to Connect All Points*: every point can be connected with every other one), use Prim without a heap in O(V²): for each node, remember the cheapest edge to the tree, and look for the smallest one linearly. This avoids generating all V² edges.

```cpp
int connectPoints(const vector<vector<int>>& p) {
    int n = p.size(), cost = 0;
    vector<int> cheapest(n, INT_MAX);
    vector<bool> inTree(n);
    cheapest[0] = 0;
    for (int k = 0; k < n; k++) {
        int v = -1;
        for (int i = 0; i < n; i++)
            if (!inTree[i] && (v == -1 || cheapest[i] < cheapest[v])) v = i;
        inTree[v] = true;
        cost += cheapest[v];
        for (int i = 0; i < n; i++)
            cheapest[i] = min(cheapest[i], abs(p[i][0] - p[v][0]) + abs(p[i][1] - p[v][1]));
    }
    return cost;
}
```

---

## 5. Kruskal or Prim?

| | Kruskal | Prim |
|---|---|---|
| Grows | In several places at once | From one node |
| Data structure | Sorting + Union-Find | Heap |
| Time | O(E log E) | O(E log V), dense: O(V²) |
| Good for | Sparse graphs, edge list | Dense graphs, adjacency list |
| Graph not connected | Gives a forest | Only one component |

---

## 6. MST Is Not the Same as Shortest Paths

![The MST minimizes the total, not the individual path](diagrams/mst-vs-shortest.svg)

<sub>Editable source: [`mst-vs-shortest.drawio`](diagrams/mst-vs-shortest.drawio)</sub>

In a triangle with edges A–B = 2, B–C = 2, A–C = 3, the MST takes A–B and B–C (sum 4). But the path from A to C in the MST is 4 long, although there is a direct one with 3.

| | MST | Shortest paths |
|---|---|---|
| Minimizes | **Sum of all edges** | Distance from the start to each node |
| Start node | Doesn't matter | Decisive |
| Example | Laying cables | Route planning |

---

## 7. Variants

- **Maximum spanning tree:** sort in descending order.
- **Virtual node:** *each house can dig a well (price) or be connected to another one (price)*. Introduce an additional node "water" that is connected to every house at the price of the well. Then it's an ordinary MST.
- **Grouping into k clusters:** stop Kruskal when k groups are left.
- **Largest edge as small as possible:** an MST also solves this (*bottleneck*).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Prim with `cost + x` in the heap | That would be Dijkstra |
| Not checking whether it is connected | Count the edges: V − 1 |
| Using an MST for shortest paths | Dijkstra |
| MST for directed graphs | Needs a different algorithm (Edmonds) |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1135 | [Connecting Cities With Minimum Cost](https://leetcode.com/problems/connecting-cities-with-minimum-cost/) 🔒 | Medium |
| 1319 | [Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard |
| 1168 | [Optimize Water Distribution in a Village](https://leetcode.com/problems/optimize-water-distribution-in-a-village/) 🔒 | Hard |
| 1489 | [Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | Hard |
| 1579 | [Remove Max Number of Edges to Keep Graph Fully Traversable](https://leetcode.com/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- V − 1 edges, everything connected, smallest sum.

- Kruskal: edges sorted + Union-Find. Prim: like Dijkstra, but only with the weight of the edge.

- Reason: the cheapest edge across a cut always belongs to it.

- An MST gives no shortest paths.

---

## Test yourself

<details>
<summary>1. How many edges does a spanning tree have with V nodes?</summary>

V − 1.
</details>

<details>
<summary>2. What does the cut property say?</summary>

If you divide the nodes into two groups, the cheapest edge between them belongs to a minimum spanning tree.
</details>

<details>
<summary>3. How do Prim and Dijkstra differ?</summary>

Prim sorts by the weight of the single edge, Dijkstra by the total distance from the start.
</details>

<details>
<summary>4. When do you prefer Prim?</summary>

For dense graphs, especially the version in O(V²) without a heap.
</details>

<details>
<summary>5. Does the MST contain the shortest path between two nodes?</summary>

Not necessarily. It minimizes the sum of all edges, not individual distances.
</details>

---

[← Prev: Disjoint Set Union](Disjoint%20Set%20Union.md) · [Subject index](../README.md) · [Next: Bridges and Strongly Connected Components →](Bridges%20and%20Strongly%20Connected%20Components.md)
