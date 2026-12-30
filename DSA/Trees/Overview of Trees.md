# Overview of Trees

> **TL;DR:** A tree stores data in a **hierarchy**: one root, and every other node has exactly one parent. n nodes have n − 1 edges, and between two nodes there is exactly one path. In a **binary tree**, each node has at most two children. Almost every tree problem follows one recipe: *ask both children for their answer and combine the two answers.*

---

## 1. Where Do Trees Occur?

Folders on your computer, the family tree, the structure of a web page, the organization chart of a company. Whenever something **contains** or **is above** something else, it's a tree.

![The terms: root, parent, child, leaf, depth, height](diagrams/tree-terms.svg)

<sub>Editable source: [`tree-terms.drawio`](diagrams/tree-terms.drawio)</sub>

---

## 2. Terms

| Term | Meaning | In the picture |
|---|---|---|
| **Root** | The only node without a parent | A |
| **Parent / child** | Directly above / below | B is the parent of D |
| **Siblings** | Same parent | D and E |
| **Leaf** | No children | D, F, G |
| **Ancestor** | On the way up to the root | B and A for D |
| **Subtree** | A node with everything below it | B, D, E, G |
| **Depth** of a node | Edges from the root to it | E: 2 |
| **Height** of a node | Edges down to the deepest leaf | B: 2 |
| **Level** | All nodes with the same depth | D, E, F |

> **Careful:** some books count edges, others count nodes. LeetCode's "Maximum Depth" counts **nodes**: a tree that consists only of the root has depth 1. Say in the interview which version you mean.

---

## 3. What Makes It a Tree?

For a graph with n nodes, these statements mean the same:

- It is connected and has no cycle.
- It is connected and has exactly n − 1 edges.
- Between any two nodes there is exactly one path.

One more edge creates a cycle. One fewer separates the tree into two parts.

---

## 4. Kinds of Trees

| Kind | Special feature | Lesson |
|---|---|---|
| Binary tree | At most two children | This one |
| Binary **search** tree | Left smaller, right larger | [BST](Binary%20Search%20Trees%20%28BST%29.md) |
| Balanced tree (AVL, red-black) | Height is always O(log n) | [Balanced Trees](Balanced%20Trees%20%28AVL%20and%20Red-Black%29.md) |
| Heap | Parent larger (or smaller) than its children | [Heap](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md) |
| Trie | One edge per letter | [Trie](Trie.md) |
| Segment tree | Each node is responsible for a range | [Segment Tree](Segment%20Tree%20and%20Fenwick%20Tree.md) |
| B+ tree | Many children, in databases | [DBMS](../../DBMS/README.md) |

---

## 5. A Binary Tree in C++

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};
```

LeetCode writes trees level by level as an array, with `null` for missing children: `[1, 2, 3, null, 4]`. This function builds the tree from it, so that you can test at home:

```cpp
const int NIL = INT_MIN;                                // stands for null

TreeNode* build(const vector<int>& a) {
    if (a.empty() || a[0] == NIL) return nullptr;
    TreeNode* root = new TreeNode(a[0]);
    queue<TreeNode*> q;
    q.push(root);
    for (int i = 1; i < a.size(); ) {
        TreeNode* n = q.front(); q.pop();
        if (a[i] != NIL) q.push(n->left = new TreeNode(a[i]));
        i++;
        if (i < a.size() && a[i] != NIL) q.push(n->right = new TreeNode(a[i]));
        i++;
    }
    return root;
}
```

### Storage in an array

A **complete** tree (all levels full, the last one filled from the left) needs no pointers: the children of i are at 2i + 1 and 2i + 2. A [heap](../Sorting%20Algorithms/Heap%20Sort.md) uses this. For uneven trees, it would waste a lot of space.

---

## 6. The Recipe

A binary tree is either empty, or a node with two smaller binary trees. This definition is recursive, so the solution usually is too:

```cpp
Answer solve(TreeNode* node) {
    if (!node) return answer for the empty tree;        // base case
    Answer l = solve(node->left);
    Answer r = solve(node->right);
    return combine(node->val, l, r);
}
```

```cpp
int countNodes(TreeNode* n) { return n ? countNodes(n->left) + countNodes(n->right) + 1 : 0; }
int sum(TreeNode* n)        { return n ? sum(n->left) + sum(n->right) + n->val : 0; }
int depth(TreeNode* n)      { return n ? max(depth(n->left), depth(n->right)) + 1 : 0; }
int leaves(TreeNode* n) {
    if (!n) return 0;
    if (!n->left && !n->right) return 1;
    return leaves(n->left) + leaves(n->right);
}
```

![Every node asks its children and combines the answers](diagrams/tree-recursion.svg)

<sub>Editable source: [`tree-recursion.drawio`](diagrams/tree-recursion.drawio)</sub>

```cpp
TreeNode* t = build({1, 2, 3, NIL, 4});
cout << countNodes(t) << " " << sum(t) << " " << depth(t) << " " << leaves(t) << "\n";
```

```text
4 10 3 2
```

Four functions, the same structure. Only the *base case* and the *combination* change. This is worth practising until it becomes automatic: before writing code, say in one sentence what the function returns for a subtree.

---

## 7. Two Directions for Information

**From bottom to top** (return value): height, sum, number, "is balanced?". The node needs the answers of its children.

**From top to bottom** (parameter): depth of the node, the path so far, permitted range of values. The child needs information from its parent.

```cpp
void withDepth(TreeNode* n, int d, map<int, vector<int>>& levels) {     // top to bottom
    if (!n) return;
    levels[d].push_back(n->val);
    withDepth(n->left, d + 1, levels);
    withDepth(n->right, d + 1, levels);
}
```

Difficult problems combine both.

---

## 8. Complexity

If every node is visited once with O(1) work: **O(n)** time. The memory is the recursion depth, i.e. the **height h**:

| Tree | Height | Recursion memory |
|---|---|---|
| Balanced | about log₂ n | O(log n) |
| Degenerate (every node has only one child) | n − 1 | O(n) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Forgetting the empty tree | `if (!node)` always first |
| Checking for a leaf without checking for `nullptr` before | First null, then leaf |
| Confusing depth and height | Depth: from above. Height: from below |
| Calling `depth()` again in every node | O(n²). Combine it into one pass |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy |
| 404 | [Sum of Left Leaves](https://leetcode.com/problems/sum-of-left-leaves/) | Easy |
| 617 | [Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees/) | Easy |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Medium |

---

## Key Takeaways

- One root, one parent per node, n − 1 edges, one path between two nodes.

- Recipe: base case for the empty tree, ask left and right, combine.

- Return value = information from below. Parameter = information from above.

- O(n) time, O(h) memory.

---

## Test yourself

<details>
<summary>1. How many edges does a tree with n nodes have?</summary>

n − 1. Every node except the root has exactly one edge to its parent.
</details>

<details>
<summary>2. What is the difference between depth and height?</summary>

Depth is measured from the root down to the node. Height from the node down to the deepest leaf.
</details>

<details>
<summary>3. Which case must every recursive tree function handle first?</summary>

The empty tree, `nullptr`.
</details>

<details>
<summary>4. How much memory does a recursion on a tree need?</summary>

O(h). For a degenerate tree that's O(n).
</details>

<details>
<summary>5. Which kind of tree can be stored in an array without gaps?</summary>

A complete binary tree, for example a heap.
</details>

---

[← Prev: Monotonic Stack](../Stacks%20and%20Queues/Monotonic%20Stack.md) · [Subject index](../README.md) · [Next: Properties of Binary Trees →](Properties%20of%20Binary%20Trees.md)
