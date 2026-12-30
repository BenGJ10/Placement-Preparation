# Dijkstra and Bellman–Ford

> **TL;DR:** **Dijkstra** always takes the closest unfinished node. Its distance is then **final**. With a heap O(E log V), but only for weights **≥ 0**. **Bellman–Ford** relaxes all edges V − 1 times. Slower (O(V · E)), but it copes with **negative** weights and detects **negative cycles** if something still improves in the V-th round.

---

## 1. Dijkstra: the Idea

Water flows from the start through pipes of different lengths. It reaches the closest node first, and from there it continues. At the moment the water arrives at a node, it is clear that there was no faster way.

![In each step, the closest node becomes final](diagrams/dijkstra-steps.svg)

<sub>Editable source: [`dijkstra-steps.drawio`](diagrams/dijkstra-steps.drawio)</sub>

**Why is the closest one final?** Every other path to it would first have to lead via a node that is at least as far away. Since no edge is negative, the path can't become shorter from there.

---

## 2. The Code

```cpp
using Graph = vector<vector<pair<int, int>>>;           // graph[u] = {(v, weight), ...}
const long long INF = 1e18;

vector<long long> dijkstra(const Graph& g, int start) {
    vector<long long> dist(g.size(), INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> q;
    dist[start] = 0;
    q.push({0, start});
    while (!q.empty()) {
        auto [d, u] = q.top(); q.pop();
        if (d > dist[u]) continue;                      // outdated entry
        for (auto [v, w] : g[u])
            if (d + w < dist[v]) {
                dist[v] = d + w;
                q.push({dist[v], v});
            }
    }
    return dist;
}
```

```cpp
//  0 -4- 1,  0 -1- 2,  2 -2- 1,  1 -1- 3,  2 -5- 3
Graph g(4);
auto edge = [&](int a, int b, int w) { g[a].push_back({b, w}); g[b].push_back({a, w}); };
edge(0, 1, 4); edge(0, 2, 1); edge(2, 1, 2); edge(1, 3, 1); edge(2, 3, 5);
for (auto d : dijkstra(g, 0)) cout << d << " ";
cout << "\n";
```

```text
0 3 1 4
```

| Step | Final | Distances (0, 1, 2, 3) |
|:-:|:-:|---|
| 1 | 0 | 0, 4, 1, ∞ |
| 2 | 2 | 0, **3**, 1, **6** |
| 3 | 1 | 0, 3, 1, **4** |
| 4 | 3 | 0, 3, 1, 4 |

**The line `if (d > dist[u]) continue;`** is important. `priority_queue` can't change entries. So the improved value is inserted additionally, and the old entry is skipped later. Without this line, the result is still correct, but it can become much slower.

**Complexity:** each edge produces at most one entry: O(E log E) = **O(E log V)**, because log E ≤ 2 log V. Without a heap (searching for the closest one linearly), O(V²). For very dense graphs, that's even better.

**If you need only one target,** stop as soon as it is taken out of the heap (not when it is inserted!).

---

## 3. Why Negative Weights Break It

Edges: A → B costs 2, A → C costs 3, C → B costs −2.

![Dijkstra finalizes B too early](diagrams/dijkstra-negative.svg)

<sub>Editable source: [`dijkstra-negative.drawio`](diagrams/dijkstra-negative.drawio)</sub>

Dijkstra takes B with 2 and considers it finished. But the path via C costs 3 − 2 = 1. The assumption "nothing can become shorter any more" is wrong.

**"Can't I add a constant to all weights?"** No. Paths with many edges would then be punished more than those with few, and the result would change.

---

## 4. Bellman–Ford

No cleverness, but robust: relax **all** edges, and repeat this **V − 1** times.

**Why V − 1?** A shortest path without a cycle has at most V − 1 edges. After round k, all shortest paths with at most k edges are correct.

```cpp
struct Edge { int from, to, weight; };

// returns false if a negative cycle can be reached from the start
bool bellmanFord(int n, const vector<Edge>& edges, int start, vector<long long>& dist) {
    dist.assign(n, INF);
    dist[start] = 0;
    for (int round = 1; round <= n; round++) {
        bool changed = false;
        for (auto [u, v, w] : edges)
            if (dist[u] < INF && dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                changed = true;
            }
        if (!changed) return true;                      // finished early
    }
    return false;                                       // still improving in round n: a cycle
}
```

```cpp
vector<long long> d;
bool ok = bellmanFord(3, {{0, 1, 2}, {0, 2, 3}, {2, 1, -2}}, 0, d);
cout << (ok ? "distances:" : "negative cycle");
for (auto x : d) cout << " " << x;
cout << "\n";
ok = bellmanFord(3, {{0, 1, 1}, {1, 2, -3}, {2, 1, 1}}, 0, d);
cout << (ok ? "distances" : "negative cycle") << "\n";
```

```text
distances: 0 1 3
negative cycle
```

![Each round extends the correct paths by one edge](diagrams/bellman-ford-rounds.svg)

<sub>Editable source: [`bellman-ford-rounds.drawio`](diagrams/bellman-ford-rounds.drawio)</sub>

**The infinity check `dist[u] < INF`** prevents an unreachable node from "improving" another one.

**SPFA** is a variant with a queue that only considers nodes that have changed. Usually faster, but the worst case remains O(V · E).

### Where do negative weights occur?

- Money: gain and loss
- **Currency arbitrage:** if you exchange money in a circle and end up with more. With −log(rate) as the weight, this is exactly a negative cycle.

The routing protocol RIP works on the same principle, see [Computer Networks](../../Computer%20Networks/README.md).

---

## 5. At Most k Stops

*Cheapest flight with at most k stops*, i.e. at most k + 1 edges. Bellman–Ford with k + 1 rounds fits exactly. But within a round, you may only use results of the **previous** round, otherwise a path would grow by several edges:

```cpp
int cheapestFlight(int n, const vector<Edge>& flights, int from, int to, int k) {
    vector<long long> dist(n, INF);
    dist[from] = 0;
    for (int round = 0; round <= k; round++) {
        vector<long long> before = dist;                // state of the previous round
        for (auto [u, v, w] : flights)
            if (before[u] < INF) dist[v] = min(dist[v], before[u] + w);
    }
    return dist[to] == INF ? -1 : dist[to];
}
```

**Why not simply Dijkstra?** The cheapest path to a stopover could have too many edges. A more expensive one with fewer edges would then be better, but Dijkstra would have thrown it away.

---

## 6. Counting Shortest Paths

If another path of the same length is found, add the numbers up:

```cpp
int countShortestPaths(const Graph& g, int from, int to) {
    const int MOD = 1'000'000'007;
    vector<long long> dist(g.size(), INF), ways(g.size(), 0);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> q;
    dist[from] = 0; ways[from] = 1;
    q.push({0, from});
    while (!q.empty()) {
        auto [d, u] = q.top(); q.pop();
        if (d > dist[u]) continue;                      // necessary here!
        for (auto [v, w] : g[u]) {
            if (d + w < dist[v]) { dist[v] = d + w; ways[v] = ways[u]; q.push({dist[v], v}); }
            else if (d + w == dist[v]) ways[v] = (ways[v] + ways[u]) % MOD;
        }
    }
    return ways[to];
}
```

---

## 7. Comparison

| | Dijkstra | Bellman–Ford |
|---|---|---|
| Strategy | Greedy: the closest first | DP: all edges, V − 1 rounds |
| Time | O(E log V) | O(V · E) |
| Negative weights | ✗ | ✓ |
| Detects negative cycles | ✗ | ✓ |
| Limited number of edges | Only with an extended state | ✓ directly |
| In networks | OSPF | RIP |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `{node, distance}` in the heap | The distance has to come first |
| Forgetting `greater<>` | The farthest would be on top |
| Marking as finished when inserting | Only when removing |
| With k stops: relaxing in the same array | Copy of the previous round |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium |
| 1514 | [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | Medium |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium |
| 1976 | [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) | Medium |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard |
| 882 | [Reachable Nodes In Subdivided Graph](https://leetcode.com/problems/reachable-nodes-in-subdivided-graph/) | Hard |
| 1928 | [Minimum Cost to Reach Destination in Time](https://leetcode.com/problems/minimum-cost-to-reach-destination-in-time/) | Hard |
| 2699 | [Modify Graph Edge Weights](https://leetcode.com/problems/modify-graph-edge-weights/) | Hard |

---

## Key Takeaways

- Dijkstra: the closest unfinished node is final. Only for weights ≥ 0.

- Skip outdated heap entries.

- Bellman–Ford: V − 1 rounds. An improvement in round V means a negative cycle.

- At most k edges: Bellman–Ford with k rounds and a copy.

---

## Test yourself

<details>
<summary>1. Why does Dijkstra fail with negative weights?</summary>

It considers the closest node final. A later negative edge could still make the path to it shorter.
</details>

<details>
<summary>2. Why does Bellman–Ford need V − 1 rounds?</summary>

A shortest path without a cycle has at most V − 1 edges, and each round makes at least one further edge of it correct.
</details>

<details>
<summary>3. How do you recognize a negative cycle?</summary>

If a distance still improves in the V-th round.
</details>

<details>
<summary>4. What does <code>if (d > dist[u]) continue;</code> do?</summary>

It skips outdated entries that remained in the heap after an improvement.
</details>

<details>
<summary>5. Why can't you just add a constant to all weights to get rid of negative ones?</summary>

Paths with more edges would get a greater surcharge, and another path could become the shortest.
</details>

<details>
<summary>6. Which algorithm is suitable for "at most k stops"?</summary>

Bellman–Ford with k + 1 rounds, using the results of the previous round only.
</details>

---

[← Prev: Shortest Path Algos](Shortest%20Path%20Algos.md) · [Subject index](../README.md) · [Next: Floyd Warshall →](Floyd%20Warshall.md)
