# Disjoint Set Union (Union-Find)

> **TL;DR:** Answers "**do a and b belong to the same group?**" while groups are being merged, in practically **O(1)**. Each group is a small tree with a representative at the top. Two improvements make it fast: **path compression** and **union by size**. Uses: components when edges are added, cycles in undirected graphs, Kruskal, merging accounts.

---

## 1. The Idea

Friendships are formed all the time: Asha–Ben, Kiran–Meera, Ben–Kiran. In between, somebody asks: "Do Asha and Meera know each other indirectly?" You could start a BFS each time, O(V + E) per question. It is faster if every group has a **leader**. Two people belong together if they have the same leader.

![Merging two groups and shortening the paths](diagrams/union-find.svg)

<sub>Editable source: [`union-find.drawio`](diagrams/union-find.drawio)</sub>

- `find(x)`: go upwards to the leader.
- `unite(a, b)`: one leader is placed below the other.

---

## 2. The Code

```cpp
class DSU {
    vector<int> parent, size;
    int groups;
public:
    DSU(int n) : parent(n), size(n, 1), groups(n) { iota(parent.begin(), parent.end(), 0); }
    int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];       // shorten the path
        return x;
    }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;                       // already together
        if (size[a] < size[b]) swap(a, b);
        parent[b] = a;                                  // the smaller one below the larger one
        size[a] += size[b];
        groups--;
        return true;
    }
    bool same(int a, int b) { return find(a) == find(b); }
    int  sizeOf(int x)      { return size[find(x)]; }
    int  count() const      { return groups; }
};
```

```cpp
DSU d(5);                                               // Asha Ben Kiran Meera Ravi
d.unite(0, 1); d.unite(2, 3);
cout << d.same(0, 3) << " ";
d.unite(1, 2);
cout << d.same(0, 3) << " groups: " << d.count() << ", size: " << d.sizeOf(3) << "\n";
```

```text
0 1 groups: 2, size: 4
```

---

## 3. Why Two Improvements?

Without them, a long chain can form, and `find` takes O(n).

| | Effect |
|---|---|
| **Union by size** (or rank) | The smaller tree is placed below the larger one. The height is at most log₂ n |
| **Path compression** | After `find`, the nodes on the path are closer to the leader |
| Both together | O(α(n)) amortized |

α is the inverse Ackermann function. For all numbers that occur in practice, it is **at most 4**. In interviews, you can say "practically constant".

---

## 4. Cycles in an Undirected Graph

If both ends of a new edge already belong to the same group, there is already a path between them. The edge closes a cycle:

```cpp
pair<int, int> redundantConnection(int n, const vector<pair<int, int>>& edges) {
    DSU d(n);
    for (auto [a, b] : edges)
        if (!d.unite(a, b)) return {a, b};
    return {-1, -1};
}
```

This is the core of [Kruskal's algorithm](Minimum%20Spanning%20Tree.md). For **directed** graphs, it doesn't work, since the direction is ignored.

---

## 5. Groups by Any Property

*Merge accounts: two belong to the same person if they share an e-mail address.* The nodes are the accounts. Whoever sees an address for the second time is merged with its first owner:

```cpp
vector<vector<string>> mergeAccounts(const vector<vector<string>>& accounts) {
    DSU d(accounts.size());
    map<string, int> owner;
    for (int i = 0; i < accounts.size(); i++)
        for (int j = 1; j < accounts[i].size(); j++) {
            auto [it, isNew] = owner.insert({accounts[i][j], i});
            if (!isNew) d.unite(i, it->second);         // seen before: same person
        }
    map<int, vector<string>> people;
    for (auto& [mail, i] : owner) people[d.find(i)].push_back(mail);    // already sorted
    vector<vector<string>> out;
    for (auto& [leader, mails] : people) {
        out.push_back({accounts[leader][0]});
        out.back().insert(out.back().end(), mails.begin(), mails.end());
    }
    return out;
}
```

```cpp
vector<vector<string>> accounts = {{"Asha", "a@x", "a@y"}, {"Ben", "b@x"},
                                   {"Asha", "a@y", "a@z"}};
for (auto& person : mergeAccounts(accounts)) {
    for (auto& s : person) cout << s << " ";
    cout << "| ";
}
cout << "\n";
```

```text
Ben b@x | Asha a@x a@y a@z |
```

---

## 6. Adding Land: Number of Islands II

*Cells become land one after another. How many islands are there after each step?* DFS after each step would be too slow. With DSU: +1 for each new cell, −1 for each successful merging with a neighbour:

```cpp
vector<int> islandsAfterEachStep(int m, int n, const vector<pair<int, int>>& cells) {
    DSU d(m * n);
    vector<bool> land(m * n);
    vector<int> result;
    int count = 0;
    for (auto [r, c] : cells) {
        int id = r * n + c;                             // cell as a number
        if (!land[id]) {
            land[id] = true;
            count++;
            for (auto [x, y] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}})
                if (x >= 0 && y >= 0 && x < m && y < n && land[x * n + y])
                    count -= d.unite(id, x * n + y);
        }
        result.push_back(count);
    }
    return result;
}
```

---

## 7. Backwards in Time

DSU can only **merge**, not separate. If edges are **removed**, go through the events backwards: then removals become additions. This trick is useful for *bricks falling* and "when does the network break apart?".

---

## 8. DSU or DFS?

| Situation | Better |
|---|---|
| Graph is fixed, one question | DFS or BFS, O(V + E) |
| Edges are added, questions in between | **DSU** |
| Shortest path or the path itself | BFS (DSU knows only "yes" or "no") |
| Directed graph | DFS |
| Edges are to be processed in sorted order | **DSU** |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `parent[a] = b` without `find` | Always connect the **leaders** |
| Comparing `parent[a] == parent[b]` | Compare `find(a) == find(b)` |
| Counting groups with `parent[i]` | `find(i) == i`, or keep a counter |
| Reading the size of an ordinary node | Only the value of the leader is right |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium |
| 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium |
| 947 | [Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) | Medium |
| 990 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Medium |
| 1202 | [Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | Medium |
| 1319 | [Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium |
| 305 | [Number of Islands II](https://leetcode.com/problems/number-of-islands-ii/) 🔒 | Hard |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard |
| 827 | [Making A Large Island](https://leetcode.com/problems/making-a-large-island/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Same leader = same group.

- Path compression + union by size: practically O(1).

- `unite` returns false → the edge closes a cycle.

- Can only merge. For removals, go backwards.

---

## Test yourself

<details>
<summary>1. What does <code>find(x)</code> return?</summary>

The representative (leader) of the group that x belongs to.
</details>

<details>
<summary>2. What are the two optimizations and what do they achieve?</summary>

Path compression and union by size. Together, each operation is practically constant: O(α(n)).
</details>

<details>
<summary>3. How do you recognize a cycle with DSU?</summary>

If both ends of a new edge already have the same leader.
</details>

<details>
<summary>4. Why doesn't DSU work for cycles in directed graphs?</summary>

It ignores the direction. 0 → 1, 0 → 2, 1 → 2 would be reported as a cycle although it isn't one.
</details>

<details>
<summary>5. What do you do if edges are removed instead of added?</summary>

Process the events backwards, so that removing becomes adding.
</details>

---

[← Prev: Floyd Warshall](Floyd%20Warshall.md) · [Subject index](../README.md) · [Next: Minimum Spanning Tree →](Minimum%20Spanning%20Tree.md)
