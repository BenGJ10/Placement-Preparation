# Floyd–Warshall

> **TL;DR:** Finds the shortest paths between **all pairs** with three nested loops: *"Does it get shorter via k?"* O(V³) time and O(V²) memory, so for up to about 400–500 nodes. Copes with negative weights and recognizes negative cycles by `dist[i][i] < 0`. The most important detail: **k has to be the outermost loop**.

---

## 1. The Idea

You have a table with the direct connections between all cities. Now you allow a stopover in Delhi, and for each pair, you check whether it gets cheaper that way. Then additionally in Pune, then in Mumbai … When every city was allowed once, the table is finished.

![With each additional stopover, the table improves](diagrams/floyd-warshall.svg)

<sub>Editable source: [`floyd-warshall.drawio`](diagrams/floyd-warshall.drawio)</sub>

> After step k, `dist[i][j]` contains the shortest path that uses only the nodes **0..k** as stopovers.

It either doesn't use k, then the old value remains. Or it uses k exactly once, then it consists of i → k and k → j, and both parts are already known. That's [dynamic programming](../Dynamic%20Programming/Introduction%20to%20DP.md).

---

## 2. The Code

```cpp
const long long INF = 1e15;
using Matrix = vector<vector<long long>>;

void floydWarshall(Matrix& dist) {
    int n = dist.size();
    for (int k = 0; k < n; k++)                         // the stopover: outermost!
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (dist[i][k] < INF && dist[k][j] < INF)
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
}
```

**Beginning:** `dist[i][i] = 0`, direct edges get their weight, everything else is INF. If there are several edges between two nodes, take the cheapest.

```cpp
Matrix d = {{0,   3,   INF, 7},
            {8,   0,   2,   INF},
            {5,   INF, 0,   1},
            {2,   INF, INF, 0}};
floydWarshall(d);
for (auto& row : d) { for (auto x : row) cout << x << " "; cout << "\n"; }
```

```text
0 3 5 6 
5 0 2 3 
3 6 0 1 
2 5 7 0
```

For example 0 → 3: directly 7, but via 1 and 2: 3 + 2 + 1 = **6**.

### Why must k be on the outside?

If k were the innermost loop, a pair (i, j) would be decided once and for all, although the paths i → k and k → j aren't finished yet. The order of i and j, on the other hand, doesn't matter.

---

## 3. Reconstructing the Path

Remember in `next[i][j]` which node comes first on the way from i to j:

```cpp
vector<int> path(Matrix dist, int from, int to) {
    int n = dist.size();
    vector<vector<int>> next(n, vector<int>(n, -1));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) if (dist[i][j] < INF) next[i][j] = j;
    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (dist[i][k] + dist[k][j] < dist[i][j]) {
                    dist[i][j] = dist[i][k] + dist[k][j];
                    next[i][j] = next[i][k];            // first go towards k
                }
    if (next[from][to] == -1) return {};
    vector<int> p = {from};
    while (from != to) p.push_back(from = next[from][to]);
    return p;
}
```

---

## 4. Negative Cycles

After running, look at the diagonal. If the path from i to itself costs less than 0, i lies on a negative cycle:

```cpp
bool hasNegativeCycle(Matrix dist) {
    floydWarshall(dist);
    for (int i = 0; i < dist.size(); i++) if (dist[i][i] < 0) return true;
    return false;
}
```

---

## 5. Only Reachability: Transitive Closure

*Can you get from i to j at all?* The same three loops with `or` and `and`. With a `bitset`, 64 values at once are calculated:

```cpp
template <size_t N>
void transitiveClosure(vector<bitset<N>>& reach) {
    for (int k = 0; k < reach.size(); k++)
        for (int i = 0; i < reach.size(); i++)
            if (reach[i][k]) reach[i] |= reach[k];      // i gets everything that k reaches
}
```

*Course Schedule IV* ("is a a prerequisite of b?") is exactly this.

---

## 6. When Is It the Right Choice?

| | Floyd–Warshall | V times [Dijkstra](Dijkstra%20and%20Bellman%20Ford's%20Algos.md) |
|---|---|---|
| Time | O(V³) | O(V · E log V) |
| Negative weights | ✓ | ✗ |
| Dense graph | ✓ | Slower |
| Sparse graph | Slower | ✓ |
| Code | 5 lines | 20 lines |

**Signal in the constraints:** n ≤ 100 … 400 and a question about *all pairs*, or many queries.

*Find the city from which the fewest others can be reached within a distance limit:* calculate all distances, then count per row.

**Adding a single edge (u, v, w) later** costs only O(V²): `dist[i][j] = min(dist[i][j], dist[i][u] + w + dist[v][j])`.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| k as the innermost loop | k on the outside |
| INF = INT_MAX | INF + INF overflows. Use 1e9 or check |
| Forgetting the diagonal | `dist[i][i] = 0` |
| Used with V = 10⁴ | 10¹² steps |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Medium |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium |
| 1334 | [Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | Medium |
| 1462 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | Medium |
| 2976 | [Minimum Cost to Convert String I](https://leetcode.com/problems/minimum-cost-to-convert-string-i/) | Medium |
| 847 | [Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | Hard |
| 2642 | [Design Graph With Shortest Path Calculator](https://leetcode.com/problems/design-graph-with-shortest-path-calculator/) | Hard |

---

## Key Takeaways

- All pairs, three loops, O(V³).

- `dist[i][j]` with stopovers from 0..k. k on the outside.

- Negative weights are allowed. Negative cycle: diagonal < 0.

- With `or`/`and` instead of `min`/`+`: reachability.

---

## Test yourself

<details>
<summary>1. What does <code>dist[i][j]</code> mean after step k?</summary>

The length of the shortest path from i to j whose stopovers are all among the nodes 0 to k.
</details>

<details>
<summary>2. Why does k have to be the outermost loop?</summary>

To check the detour via k, the paths i → k and k → j with the previous stopovers must already be final.
</details>

<details>
<summary>3. How do you recognize a negative cycle?</summary>

A value on the diagonal is negative.
</details>

<details>
<summary>4. For which size is Floyd–Warshall suitable?</summary>

Up to about 400–500 nodes, because it needs V³ steps.
</details>

<details>
<summary>5. How do you change it so that it only determines reachability?</summary>

Replace min by or, and plus by and.
</details>

---

[← Prev: Dijkstra and Bellman Ford's Algos](Dijkstra%20and%20Bellman%20Ford%27s%20Algos.md) · [Subject index](../README.md) · [Next: Disjoint Set Union →](Disjoint%20Set%20Union.md)
