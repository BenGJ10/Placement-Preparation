# Problems on Binary Trees

> **TL;DR:** Most problems are one **postorder** pass: get the answers from left and right, combine them, return something to the parent. The decisive trick: what you **return** is often different from what is **asked for**. With the diameter, you return the *height*, but the *longest path* is updated on the side. Once you have understood this, you can solve diameter, maximum path sum, balance and many more.

---

## 1. Ask These Questions First

1. Does the node need something from its **children** (height, sum)? → Return value, postorder.
2. Does the child need something from its **ancestors** (path so far, limits)? → Parameter, preorder.
3. Does the question refer to **levels** or the shortest distance? → [Level order](Tree%20Traversals%20%28Recursive%20and%20Iterative%29.md).
4. Does the answer lie on a path that **bends** at a node? → Return one value, update another one.

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};
```

---

## 2. Simple Questions to the Children

**Same tree, mirror image, invert:**

```cpp
bool same(TreeNode* a, TreeNode* b) {
    if (!a || !b) return a == b;                        // both empty?
    return a->val == b->val && same(a->left, b->left) && same(a->right, b->right);
}
bool mirror(TreeNode* a, TreeNode* b) {
    if (!a || !b) return a == b;
    return a->val == b->val && mirror(a->left, b->right) && mirror(a->right, b->left);
}
bool symmetric(TreeNode* root) { return !root || mirror(root->left, root->right); }

TreeNode* invert(TreeNode* n) {
    if (!n) return nullptr;
    TreeNode* oldLeft = n->left;
    n->left = invert(n->right);
    n->right = invert(oldLeft);
    return n;
}
```

**Minimum depth** has a trap: a node with only one child is **not** a leaf. So `min(0, r) + 1` would be wrong:

```cpp
int minDepth(TreeNode* n) {
    if (!n) return 0;
    if (!n->left)  return minDepth(n->right) + 1;
    if (!n->right) return minDepth(n->left) + 1;
    return min(minDepth(n->left), minDepth(n->right)) + 1;
}
```

---

## 3. Diameter: Return One Thing, Remember Another

*The longest path between any two nodes (in edges). It doesn't have to go through the root.*

At each node: the longest path that **bends here** is height(left) + height(right). But the parent can't use a path that bends. It only needs the **longer arm**.

![The bending path is counted here, only the longer arm goes up](diagrams/tree-diameter.svg)

<sub>Editable source: [`tree-diameter.drawio`](diagrams/tree-diameter.drawio)</sub>

```cpp
int arm(TreeNode* n, int& best) {                       // returns the height in nodes
    if (!n) return 0;
    int l = arm(n->left, best), r = arm(n->right, best);
    best = max(best, l + r);                            // path with its highest point here
    return max(l, r) + 1;                               // for the parent
}
int diameter(TreeNode* root) {
    int best = 0;
    arm(root, best);
    return best;
}
```

### Maximum path sum: the same with values

An arm with a negative sum does harm. Leave it out: `max(0, …)`.

```cpp
int bestArm(TreeNode* n, int& best) {
    if (!n) return 0;
    int l = max(0, bestArm(n->left, best));
    int r = max(0, bestArm(n->right, best));
    best = max(best, n->val + l + r);
    return n->val + max(l, r);
}
int maxPathSum(TreeNode* root) {
    int best = INT_MIN;                                 // all values could be negative
    bestArm(root, best);
    return best;
}
```

```cpp
TreeNode* t = new TreeNode(-10, new TreeNode(9),
                                new TreeNode(20, new TreeNode(15), new TreeNode(7)));
cout << diameter(t) << " " << maxPathSum(t) << "\n";
```

```text
3 42
```

The best path is 15 → 20 → 7. It doesn't go through the root.

> **Remember:** *returned* is what the parent can extend. *Updated* is what could be the final answer.

---

## 4. Lowest Common Ancestor

*The deepest node that has both p and q below it (or is one of them).*

![The first node that gets an answer from both sides](diagrams/tree-lca.svg)

<sub>Editable source: [`tree-lca.drawio`](diagrams/tree-lca.drawio)</sub>

Each node reports upwards: "I have found p or q." If a node gets a report from **both** sides, it is the answer. If only one side reports, pass that on.

```cpp
TreeNode* lca(TreeNode* n, TreeNode* p, TreeNode* q) {
    if (!n || n == p || n == q) return n;
    TreeNode* l = lca(n->left, p, q);
    TreeNode* r = lca(n->right, p, q);
    if (l && r) return n;                               // one on each side
    return l ? l : r;
}
```

If p lies above q, the search stops at p and never sees q. That's fine as long as both really exist in the tree. In a [BST](Binary%20Search%20Trees%20%28BST%29.md), it's even simpler.

**Distance between two nodes** = depth(p) + depth(q) − 2 · depth(LCA).

---

## 5. Path Sums

**From the root to a leaf:** pass on what is still missing.

```cpp
bool hasPathSum(TreeNode* n, int target) {
    if (!n) return false;
    if (!n->left && !n->right) return n->val == target; // only leaves count
    return hasPathSum(n->left, target - n->val) || hasPathSum(n->right, target - n->val);
}
```

**All such paths:** [backtracking](../Recursion/Understand%20Backtracking.md) on the tree:

```cpp
void allPaths(TreeNode* n, int rest, vector<int>& path, vector<vector<int>>& out) {
    if (!n) return;
    path.push_back(n->val);
    if (!n->left && !n->right && rest == n->val) out.push_back(path);
    allPaths(n->left, rest - n->val, path, out);
    allPaths(n->right, rest - n->val, path, out);
    path.pop_back();                                    // undo
}
```

**Any path downwards** (may start and end anywhere): this is *Subarray Sum Equals K* on a tree. Use [prefix sums with a hash map](../Arrays/Prefix%20Sum%20Patterns.md) along the current path:

```cpp
int countPaths(TreeNode* n, long long sum, int k, unordered_map<long long, int>& seen) {
    if (!n) return 0;
    sum += n->val;
    int count = seen.count(sum - k) ? seen[sum - k] : 0;
    seen[sum]++;
    count += countPaths(n->left, sum, k, seen) + countPaths(n->right, sum, k, seen);
    seen[sum]--;                                        // this node leaves the path
    return count;
}
int pathSum(TreeNode* root, int k) {
    unordered_map<long long, int> seen = {{0, 1}};
    return countPaths(root, 0, k, seen);
}
```

---

## 6. Changing the Tree

**Flatten to a linked list** in preorder. The idea: the last node of the left side is followed by the right side.

```cpp
void flatten(TreeNode* n) {
    for (; n; n = n->right) {
        if (!n->left) continue;
        TreeNode* last = n->left;
        while (last->right) last = last->right;
        last->right = n->right;                         // hang the right side behind it
        n->right = n->left;
        n->left = nullptr;
    }
}
```

---

## 7. Overview

| Problem | Returned | Updated on the side |
|---|---|---|
| Height | Height | – |
| Balanced | Height or −1 | – |
| Diameter | Longer arm | l + r |
| Maximum path sum | Best arm (≥ 0 counts) | val + l + r |
| LCA | Found node | – |
| Longest path with equal values | Arm with an equal value | l + r |
| House Robber III | Two values: with / without this node | – → [DP on Trees](../Dynamic%20Programming/DP%20on%20Trees%20and%20Bitmasks.md) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Returning the diameter to the parent | Return the arm, update the diameter |
| Height calculated separately in every node | O(n²). Do everything in one pass |
| `best = 0` with negative values | Start with `INT_MIN` |
| Path sum: `if (!n) return target == 0` | Counts nodes with one child as leaves |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium |
| 687 | [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) | Medium |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard |

---

## Key Takeaways

- Postorder: children first, then combine.

- Distinguish between *returning* (for the parent) and *updating* (for the answer).

- LCA: the first node that gets a report from both sides.

- Paths from anywhere: prefix sums along the current path.

---

## Test yourself

<details>
<summary>1. Why does the diameter function return the height and not the diameter?</summary>

The parent can only extend an arm that goes straight down. A path that bends can't be extended.
</details>

<details>
<summary>2. Why <code>max(0, …)</code> in the maximum path sum?</summary>

An arm with a negative sum would make the path worse, so it is left out.
</details>

<details>
<summary>3. How does the LCA function recognize the answer?</summary>

It gets a result other than null from both the left and the right side.
</details>

<details>
<summary>4. What is the trap in minimum depth?</summary>

A node with only one child isn't a leaf. The missing side must not count as depth 0.
</details>

<details>
<summary>5. How do you count paths with sum k that start anywhere?</summary>

With prefix sums in a hash map along the current path, removing each entry again on the way back.
</details>

---

[← Prev: Binary Search Trees (BST)](Binary%20Search%20Trees%20%28BST%29.md) · [Subject index](../README.md) · [Next: Tree Views and Advanced Patterns →](Tree%20Views%20and%20Advanced%20Patterns.md)
