# DP on Trees and Bitmasks

> **TL;DR:** **Tree DP:** each node calculates its answer from those of its children (postorder), often with two states: *with* or *without* this node. **Bitmask DP:** the state is a **set**, stored as a number. `dp[mask]` or `dp[mask][last]`. It solves problems with n ≤ about 20, such as the travelling salesman, in O(2ⁿ · n²) instead of O(n!).

---

## Part 1: Trees

### 1. With or Without Me?

*House Robber III: the houses form a tree. Parent and child may not both be robbed.*

Each node reports two numbers to its parent:

- **with** me: my value + children **without** themselves
- **without** me: for each child, whichever is better

![Each node reports two numbers to its parent](diagrams/tree-dp.svg)

<sub>Editable source: [`tree-dp.drawio`](diagrams/tree-dp.drawio)</sub>

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};

pair<int, int> robTree(TreeNode* n) {                   // (with n, without n)
    if (!n) return {0, 0};
    auto [lWith, lWithout] = robTree(n->left);
    auto [rWith, rWithout] = robTree(n->right);
    return {n->val + lWithout + rWithout,
            max(lWith, lWithout) + max(rWith, rWithout)};
}
```

```cpp
TreeNode* t = new TreeNode(3, new TreeNode(2, nullptr, new TreeNode(3)),
                              new TreeNode(3, nullptr, new TreeNode(1)));
auto [with, without] = robTree(t);
cout << max(with, without) << "\n";
```

```text
7
```

O(n), and no hash map is necessary because everything is returned.

This is the **largest independent set** in a tree. In general graphs it's NP-hard, in trees easy.

### 2. General Trees

With an adjacency list, pass the parent along so that you don't go back up. *How many nodes does each subtree have, and what is the sum of the distances from each node to all others?*

The second question seems to require O(n²). The trick is called **rerooting**: calculate the answer for one root, then move the root along an edge. If you go from v to its child w, the size(w) nodes below w get closer by 1, and all n − size(w) others get further away by 1:

> answer(w) = answer(v) − size(w) + (n − size(w))

![If the root moves to the child, some get closer and others further away](diagrams/rerooting.svg)

<sub>Editable source: [`rerooting.drawio`](diagrams/rerooting.drawio)</sub>

```cpp
class SumOfDistances {
    const vector<vector<int>>& g;
    vector<int> size;
    void down(int v, int parent, int depth) {
        size[v] = 1;
        answer[0] += depth;                             // for root 0
        for (int w : g[v]) if (w != parent) { down(w, v, depth + 1); size[v] += size[w]; }
    }
    void move(int v, int parent) {
        for (int w : g[v]) if (w != parent) {
            answer[w] = answer[v] - size[w] + ((int)g.size() - size[w]);
            move(w, v);
        }
    }
public:
    vector<int> answer;
    SumOfDistances(const vector<vector<int>>& graph) : g(graph), size(graph.size()),
                                                       answer(graph.size(), 0) {
        down(0, -1, 0);
        move(0, -1);
    }
};
```

```cpp
vector<vector<int>> g = {{1, 2}, {0}, {0, 3, 4, 5}, {2}, {2}, {2}};
for (int x : SumOfDistances(g).answer) cout << x << " ";
cout << "\n";
```

```text
8 12 6 10 10 10
```

*Diameter* and *maximum path sum* are also tree DP → [Problems on Binary Trees](../Trees/Problems%20on%20Binary%20Trees.md).

---

## Part 2: Bitmasks

### 3. A Set as a Number

If n is small (≤ 20), "which elements have already been used?" fits into a single number: bit i = 1 means that element i is included. The basics are in [Bit Manipulation](../Basics/Bit%20Manipulation.md).

| Operation | Code |
|---|---|
| Contains i? | `mask >> i & 1` |
| Add i | `mask \| 1 << i` |
| Everything | `(1 << n) - 1` |
| Number | `__builtin_popcount(mask)` |

**When does it help?** If the order in which the elements were used doesn't matter, only *which* ones. Then n! orders become 2ⁿ sets:

| n | n! | 2ⁿ · n² |
|--:|--:|--:|
| 10 | 3.6 million | 102,400 |
| 15 | 1.3 trillion | 7.4 million |
| 20 | 2.4 · 10¹⁸ | 419 million |

### 4. Travelling Salesman

*Visit all cities once and return, as cheaply as possible.*

State: (visited cities, current city). How you got there doesn't matter for the rest:

![From the visited set and the current city, try every next one](diagrams/tsp-bitmask.svg)

<sub>Editable source: [`tsp-bitmask.drawio`](diagrams/tsp-bitmask.drawio)</sub>

```cpp
int tsp(const vector<vector<int>>& dist) {
    int n = dist.size(), all = (1 << n) - 1;
    const int INF = 1e9;
    vector<vector<int>> dp(1 << n, vector<int>(n, INF));
    dp[1][0] = 0;                                       // only city 0 visited, we are there
    for (int mask = 1; mask <= all; mask++)
        for (int v = 0; v < n; v++) {
            if (dp[mask][v] == INF) continue;
            for (int w = 0; w < n; w++) {
                if (mask >> w & 1) continue;            // was there already
                int next = mask | 1 << w;
                dp[next][w] = min(dp[next][w], dp[mask][v] + dist[v][w]);
            }
        }
    int best = INF;
    for (int v = 0; v < n; v++) best = min(best, dp[all][v] + dist[v][0]);
    return best;
}
```

```cpp
cout << tsp({{0, 10, 15, 20}, {10, 0, 35, 25}, {15, 35, 0, 30}, {20, 25, 30, 0}}) << "\n";
```

```text
80
```

**Why does the simple order of the masks work?** Adding an element always makes the number larger. So all smaller masks are already finished.

### 5. Assignment

*n people, n tasks, cost[i][j]. Each person gets exactly one task, as cheaply as possible.* The number of ones in the mask tells you whose turn it is. So one dimension is enough:

```cpp
int assignment(const vector<vector<int>>& cost) {
    int n = cost.size();
    vector<int> dp(1 << n, 1e9);
    dp[0] = 0;
    for (int mask = 0; mask < 1 << n; mask++) {
        int person = __builtin_popcount(mask);          // the next person
        for (int task = 0; task < n; task++)
            if (!(mask >> task & 1))
                dp[mask | 1 << task] = min(dp[mask | 1 << task], dp[mask] + cost[person][task]);
    }
    return dp.back();
}
```

### 6. Dividing into Equal Groups

*Can the numbers be divided into k groups with equal sums?* `dp[mask]` = how full the current group is after using the numbers in the mask (or −1 if impossible):

```cpp
bool canPartitionKSubsets(const vector<int>& a, int k) {
    int total = accumulate(a.begin(), a.end(), 0), n = a.size();
    if (total % k) return false;
    int target = total / k;
    vector<int> dp(1 << n, -1);
    dp[0] = 0;
    for (int mask = 0; mask < 1 << n; mask++) {
        if (dp[mask] < 0) continue;
        for (int i = 0; i < n; i++)
            if (!(mask >> i & 1) && dp[mask] + a[i] <= target)
                dp[mask | 1 << i] = (dp[mask] + a[i]) % target;         // full: start again at 0
    }
    return dp.back() == 0;
}
```

---

## 7. Digit DP in Brief

*How many numbers up to N have a certain property?* Build the number digit by digit. The state is (position, **still tight on N?**, information about the property). "Tight" means that all digits so far are the same as in N, so the next one can't be larger.

*How many numbers from 1 to N contain no 4?*

```cpp
int withoutFour(const string& n, int pos, bool tight, vector<vector<int>>& memo) {
    if (pos == n.size()) return 1;
    int& m = memo[pos][tight];
    if (m != -1) return m;
    m = 0;
    for (int d = 0; d <= (tight ? n[pos] - '0' : 9); d++)
        if (d != 4) m += withoutFour(n, pos + 1, tight && d == n[pos] - '0', memo);
    return m;
}
int countWithoutFour(int n) {
    string s = to_string(n);
    vector<vector<int>> memo(s.size(), vector<int>(2, -1));
    return withoutFour(s, 0, true, memo) - 1;           // leave out the 0
}
```

With this method, N can have 18 digits.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Tree DP: calling the function for grandchildren again | Return both values as a pair |
| Bitmask with n = 30 | 2³⁰ states are too many |
| `1 << i & mask == 0` | Brackets: `!(mask >> i & 1)` |
| Digit DP: forgetting `tight` | Numbers larger than N would be counted |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium |
| 526 | [Beautiful Arrangement](https://leetcode.com/problems/beautiful-arrangement/) | Medium |
| 698 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Medium |
| 1245 | [Tree Diameter](https://leetcode.com/problems/tree-diameter/) 🔒 | Medium |
| 2305 | [Fair Distribution of Cookies](https://leetcode.com/problems/fair-distribution-of-cookies/) | Medium |
| 233 | [Number of Digit One](https://leetcode.com/problems/number-of-digit-one/) | Hard |
| 834 | [Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) | Hard |
| 847 | [Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | Hard |
| 902 | [Numbers At Most N Given Digit Set](https://leetcode.com/problems/numbers-at-most-n-given-digit-set/) | Hard |
| 943 | [Find the Shortest Superstring](https://leetcode.com/problems/find-the-shortest-superstring/) | Hard |
| 968 | [Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | Hard |
| 1879 | [Minimum XOR Sum of Two Arrays](https://leetcode.com/problems/minimum-xor-sum-of-two-arrays/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Tree: postorder, each node returns several values.

- Rerooting: from the answer for one root to all others in O(n).

- Bitmask: the set as a state, n ≤ 20.

- Digit DP: position + tight + property.

---

## Test yourself

<details>
<summary>1. What does each node return in House Robber III?</summary>

Two values: the best result with this node and the best without it.
</details>

<details>
<summary>2. When is a bitmask suitable as a state?</summary>

If n is small (up to about 20) and only the set of elements used matters, not their order.
</details>

<details>
<summary>3. What complexity does the travelling salesman have with DP?</summary>

O(2ⁿ · n²) time and O(2ⁿ · n) memory.
</details>

<details>
<summary>4. Why can you go through the masks in ascending order?</summary>

Adding an element always gives a larger number, so all predecessors are already calculated.
</details>

<details>
<summary>5. What is the formula for rerooting with distances?</summary>

answer(child) = answer(parent) − size(child) + (n − size(child)).
</details>

<details>
<summary>6. What does "tight" mean in digit DP?</summary>

All digits so far agree with N, so the next digit may be at most the one in N.
</details>

---

[← Prev: Partition DP](Partition%20DP.md) · [Subject index](../README.md)
