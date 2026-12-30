# Properties of Binary Trees

> **TL;DR:** Level *l* has at most **2ˡ** nodes, and a tree of height *h* (in edges) at most **2ʰ⁺¹ − 1**. So n nodes need at least a height of **⌊log₂ n⌋**. In every binary tree: **leaves = nodes with two children + 1**. Remember four shapes: full, complete, perfect, degenerate. These formulas are a favourite in online tests.

---

## 1. How Many Nodes Fit In?

Every level can have twice as many nodes as the one above:

![Each level doubles the number of nodes](diagrams/tree-levels.svg)

<sub>Editable source: [`tree-levels.drawio`](diagrams/tree-levels.drawio)</sub>

| Level l | At most 2ˡ | Altogether 2ˡ⁺¹ − 1 |
|:-:|--:|--:|
| 0 | 1 | 1 |
| 1 | 2 | 3 |
| 2 | 4 | 7 |
| 3 | 8 | 15 |
| 10 | 1,024 | 2,047 |
| 20 | 1,048,576 | 2,097,151 |

(Height and level counted in **edges**, the root has level 0.)

**The other way round:** n nodes need at least the height ⌊log₂ n⌋. A million elements fit into a tree with a height of 19. That's why search trees are fast: 20 steps instead of a million.

**Interesting:** in a perfect tree, the last level alone contains more nodes than all the others together (8 compared with 7). More than half of the nodes are leaves. That's the reason why [building a heap is O(n)](../Sorting%20Algorithms/Heap%20Sort.md).

---

## 2. Leaves and Nodes with Two Children

> n₀ = n₂ + 1

n₀ = leaves, n₂ = nodes with two children. This applies to **every** binary tree, no matter how crooked it is.

**Proof:** count the edges twice. Every node except the root has an edge upwards: n₀ + n₁ + n₂ − 1. Counted from above, each node has as many edges downwards as it has children: n₁ + 2 · n₂. Both are equal, and it follows that n₀ = n₂ + 1.

**Consequence for full trees** (0 or 2 children): with i inner nodes, there are i + 1 leaves and altogether 2i + 1 nodes, i.e. always an **odd** number.

**Example:** in a knockout tournament with 64 teams (leaves), 63 matches (inner nodes) are played.

---

## 3. The Shapes

![Full, complete, perfect, balanced and degenerate](diagrams/tree-shapes.svg)

<sub>Editable source: [`tree-shapes.drawio`](diagrams/tree-shapes.drawio)</sub>

| Shape | Condition | Height |
|---|---|---|
| **Full** | Each node has 0 or 2 children | From ⌊log₂ n⌋ up to (n − 1)/2 |
| **Complete** | All levels full, except possibly the last. This is filled **from the left** | ⌊log₂ n⌋ |
| **Perfect** | All levels completely full | log₂(n + 1) − 1 |
| **Balanced** | In every node, the heights of the two sides differ by at most 1 | O(log n) |
| **Degenerate** | Each inner node has only one child | n − 1 |

- Every perfect tree is complete, full and balanced.
- A complete tree doesn't have to be full: the last inner node may have only a left child.
- A degenerate tree is in reality a linked list.

---

## 4. The Most Frequent Checks

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};

bool isFull(TreeNode* n) {
    if (!n) return true;
    if (!n->left != !n->right) return false;                    // exactly one child
    return isFull(n->left) && isFull(n->right);
}

bool isComplete(TreeNode* root) {                               // level by level
    queue<TreeNode*> q;
    q.push(root);
    bool gap = false;
    while (!q.empty()) {
        TreeNode* n = q.front(); q.pop();
        if (!n) { gap = true; continue; }
        if (gap) return false;                                  // a node after a gap
        q.push(n->left);
        q.push(n->right);
    }
    return true;
}
```

### Balanced, in O(n)

The obvious solution calls `height` in each node, and that is O(n²) in the worst case. It is better if one function returns **two** pieces of information: the height, or −1 for "not balanced":

```cpp
int check(TreeNode* n) {
    if (!n) return 0;
    int l = check(n->left);
    if (l == -1) return -1;                                     // stop early
    int r = check(n->right);
    if (r == -1 || abs(l - r) > 1) return -1;
    return max(l, r) + 1;
}
bool isBalanced(TreeNode* root) { return check(root) != -1; }
```

This trick (return several things in one pass) appears again in [Problems on Binary Trees](Problems%20on%20Binary%20Trees.md).

---

## 5. Counting Nodes in a Complete Tree in Less Than O(n)

Measure the height on the far left and on the far right. If they are equal, the subtree is **perfect**, and the formula gives the number at once. Otherwise, ask both children. At least one of them is always perfect:

```cpp
int countComplete(TreeNode* n) {
    if (!n) return 0;
    int l = 0, r = 0;
    for (TreeNode* x = n; x; x = x->left)  l++;
    for (TreeNode* x = n; x; x = x->right) r++;
    if (l == r) return (1 << l) - 1;                            // perfect
    return 1 + countComplete(n->left) + countComplete(n->right);
}
```

O(log² n): log n levels with log n steps each.

---

## 6. How Many Different Trees Are There?

With n nodes (only the shape counts), there are

> Cₙ = (2n)! / ((n + 1)! · n!) → 1, 1, 2, 5, 14, 42, 132 …

These are the **Catalan numbers**. Why? If i nodes are on the left, n − 1 − i are on the right. Added up over all i: Cₙ = Σ Cᵢ · Cₙ₋₁₋ᵢ.

They are also the answer to: number of **binary search trees** with the keys 1..n, number of correct bracket expressions with n pairs, and number of ways to multiply n + 1 matrices.

```cpp
long long catalan(int n) {
    vector<long long> c(n + 1, 0);
    c[0] = 1;
    for (int k = 1; k <= n; k++)
        for (int left = 0; left < k; left++) c[k] += c[left] * c[k - 1 - left];
    return c[n];
}
```

---

## 7. Formula Sheet

| Question | Answer (height in edges) |
|---|---|
| Maximum number of nodes at level l | 2ˡ |
| Maximum number of nodes for height h | 2ʰ⁺¹ − 1 |
| Minimum number of nodes for height h | h + 1 |
| Minimum height for n nodes | ⌊log₂ n⌋ |
| Edges | n − 1 |
| `nullptr` pointers in the tree | n + 1 |
| Leaves | Nodes with two children + 1 |
| Different shapes with n nodes | Catalan number Cₙ |

**Why n + 1 null pointers?** n nodes have 2n pointers, and n − 1 of them are used.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Mixing height in edges and in nodes | State which one you use. In nodes: 2ʰ − 1 |
| Confusing complete and full | Complete: filled from the left. Full: 0 or 2 children |
| Checking balance only at the root | It must hold in **every** node |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Medium |
| 894 | [All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees/) | Medium |
| 958 | [Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | Medium |

---

## Key Takeaways

- Each level doubles: 2ˡ nodes, 2ʰ⁺¹ − 1 in total.

- Leaves = nodes with two children + 1.

- Balanced means O(log n) height, degenerate means n − 1.

- Balance check in O(n): return the height, or −1.

---

## Test yourself

<details>
<summary>1. How many nodes does a binary tree of height 4 (edges) have at most?</summary>

2⁵ − 1 = 31.
</details>

<details>
<summary>2. A binary tree has 10 nodes with two children. How many leaves are there?</summary>

11.
</details>

<details>
<summary>3. What is the difference between a full and a complete tree?</summary>

Full: every node has 0 or 2 children. Complete: all levels are full, and the last is filled from the left.
</details>

<details>
<summary>4. Why does a full tree always have an odd number of nodes?</summary>

i inner nodes and i + 1 leaves make 2i + 1.
</details>

<details>
<summary>5. How many binary search trees are there with the keys 1, 2, 3?</summary>

Five, the third Catalan number.
</details>

<details>
<summary>6. How do you check in O(n) whether a tree is balanced?</summary>

One function returns the height, or −1 as soon as a subtree isn't balanced.
</details>

---

[← Prev: Overview of Trees](Overview%20of%20Trees.md) · [Subject index](../README.md) · [Next: Tree Traversals (Recursive and Iterative) →](Tree%20Traversals%20%28Recursive%20and%20Iterative%29.md)
