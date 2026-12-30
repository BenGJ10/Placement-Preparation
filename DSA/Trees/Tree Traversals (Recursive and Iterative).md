# Tree Traversals (Recursive and Iterative)

> **TL;DR:** Four orders: **preorder** (node, left, right), **inorder** (left, node, right), **postorder** (left, right, node), and **level order** (level by level). The first three are depth-first and use a stack (or recursion), the last one uses a queue. Choose by *when you need the node*: before its children (copy), between them (sorted output of a BST), or after them (height, delete).

---

## 1. The Four Orders

![The same tree in four orders](diagrams/tree-traversals.svg)

<sub>Editable source: [`tree-traversals.drawio`](diagrams/tree-traversals.drawio)</sub>

| Order | Rule | For the tree in the picture |
|---|---|---|
| Preorder | **Node**, left, right | 1 2 4 5 3 6 |
| Inorder | Left, **node**, right | 4 2 5 1 3 6 |
| Postorder | Left, right, **node** | 4 5 2 6 3 1 |
| Level order | From top to bottom | 1 2 3 4 5 6 |

**Memory aid:** pre, in and post say **when the node itself** has its turn. Left always comes before right.

**By hand:** walk around the tree with a pencil, starting on the left of the root. You pass each node three times: on its left (preorder), below it (inorder) and on its right (postorder).

---

## 2. Recursively

The three functions differ in a single line:

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};

void preorder(TreeNode* n, vector<int>& out) {
    if (!n) return;
    out.push_back(n->val);                          // before
    preorder(n->left, out);
    preorder(n->right, out);
}
void inorder(TreeNode* n, vector<int>& out) {
    if (!n) return;
    inorder(n->left, out);
    out.push_back(n->val);                          // between
    inorder(n->right, out);
}
void postorder(TreeNode* n, vector<int>& out) {
    if (!n) return;
    postorder(n->left, out);
    postorder(n->right, out);
    out.push_back(n->val);                          // after
}
```

---

## 3. Level Order

A queue contains the nodes that are waiting. The inner loop processes exactly one level:

```cpp
vector<vector<int>> levelOrder(TreeNode* root) {
    vector<vector<int>> levels;
    queue<TreeNode*> q;
    if (root) q.push(root);
    while (!q.empty()) {
        levels.push_back({});
        for (int k = q.size(); k > 0; k--) {        // remember the size beforehand
            TreeNode* n = q.front(); q.pop();
            levels.back().push_back(n->val);
            if (n->left)  q.push(n->left);
            if (n->right) q.push(n->right);
        }
    }
    return levels;
}
```

![The queue during level order](diagrams/level-order-queue.svg)

<sub>Editable source: [`level-order-queue.drawio`](diagrams/level-order-queue.drawio)</sub>

```cpp
TreeNode* t = new TreeNode(1, new TreeNode(2, new TreeNode(4), new TreeNode(5)),
                              new TreeNode(3, nullptr, new TreeNode(6)));
auto show = [](auto f, TreeNode* t) {
    vector<int> out;
    f(t, out);
    for (int x : out) cout << x << " ";
    cout << "\n";
};
show(preorder, t);
show(inorder, t);
show(postorder, t);
for (auto& level : levelOrder(t)) { for (int x : level) cout << x << " "; cout << "| "; }
cout << "\n";
```

```text
1 2 4 5 3 6 
4 2 5 1 3 6 
4 5 2 6 3 1 
1 | 2 3 | 4 5 6 |
```

---

## 4. Without Recursion

"Now without recursion" is a popular follow-up question. The recursion is replaced by your own stack (why this works is explained in [Recursion to Iteration](../Recursion/Recursion%20to%20Iteration.md)).

### Preorder

```cpp
vector<int> preorderLoop(TreeNode* root) {
    vector<int> out;
    stack<TreeNode*> st;
    if (root) st.push(root);
    while (!st.empty()) {
        TreeNode* n = st.top(); st.pop();
        out.push_back(n->val);
        if (n->right) st.push(n->right);            // right first, so that left is on top
        if (n->left)  st.push(n->left);
    }
    return out;
}
```

### Inorder

```cpp
vector<int> inorderLoop(TreeNode* root) {
    vector<int> out;
    stack<TreeNode*> st;
    TreeNode* cur = root;
    while (cur || !st.empty()) {
        while (cur) { st.push(cur); cur = cur->left; }          // as far left as possible
        cur = st.top(); st.pop();
        out.push_back(cur->val);
        cur = cur->right;
    }
    return out;
}
```

![Inorder with a stack: go left, process, go right](diagrams/inorder-stack.svg)

<sub>Editable source: [`inorder-stack.drawio`](diagrams/inorder-stack.drawio)</sub>

This is the most important of the three. It is behind *BST Iterator*, *k-th smallest* and *Validate BST*.

### Postorder

The trick: postorder is "node, right, left" read backwards. So take preorder, swap the sides and reverse the result:

```cpp
vector<int> postorderReversed(TreeNode* root) {
    vector<int> out;
    stack<TreeNode*> st;
    if (root) st.push(root);
    while (!st.empty()) {
        TreeNode* n = st.top(); st.pop();
        out.push_back(n->val);
        if (n->left)  st.push(n->left);
        if (n->right) st.push(n->right);
    }
    reverse(out.begin(), out.end());
    return out;
}
```

If the node really must be *processed* after its children (for example when deleting), you need to know whether the right side is already done:

```cpp
vector<int> postorderLoop(TreeNode* root) {
    vector<int> out;
    stack<TreeNode*> st;
    TreeNode *cur = root, *last = nullptr;          // last: processed most recently
    while (cur || !st.empty()) {
        while (cur) { st.push(cur); cur = cur->left; }
        TreeNode* top = st.top();
        if (top->right && top->right != last) {
            cur = top->right;                       // first the right side
        } else {
            out.push_back(top->val);
            last = top;
            st.pop();
        }
    }
    return out;
}
```

---

## 5. Morris: Inorder with O(1) Memory

Neither a stack nor recursion. The idea: before going left, let the **last node of the left side** point back to the current node with its unused `right` pointer. That way you find the way back. On the second visit, the temporary pointer is removed again:

```cpp
vector<int> morris(TreeNode* root) {
    vector<int> out;
    for (TreeNode* cur = root; cur; ) {
        if (!cur->left) { out.push_back(cur->val); cur = cur->right; continue; }
        TreeNode* p = cur->left;
        while (p->right && p->right != cur) p = p->right;       // last one on the left side
        if (!p->right) { p->right = cur; cur = cur->left; }     // lay the thread
        else { p->right = nullptr; out.push_back(cur->val); cur = cur->right; }
    }
    return out;
}
```

O(n) time, because each edge is walked at most a few times.

---

## 6. Which Order for What?

| Task | Order | Why |
|---|---|---|
| Copy or save a tree | Preorder | The parent must exist first |
| Values of a BST in sorted order | **Inorder** | Everything smaller is on the left |
| Height, size, delete, evaluate an expression | **Postorder** | Needs the results of the children |
| Shortest way to a leaf, levels, views | Level order | Goes by distance |

**Memory:** DFS needs O(h), level order O(width). For a perfect tree, the last level contains n/2 nodes, so DFS is much more economical. For a degenerate tree, it's the other way round.

---

## 7. Rebuilding a Tree from Traversals

A single order isn't sufficient, but **inorder + preorder** (or + postorder) is, if all values are different. The first in preorder is the root. Its position in inorder separates left from right. The code is in [Tree Views and Advanced Patterns](Tree%20Views%20and%20Advanced%20Patterns.md).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `for (int i = 0; i < q.size(); i++)` in level order | The size changes. Save it first |
| Forgetting the empty root | `if (root) q.push(root)` |
| Pushing left before right in preorder | Reversed order |
| "Inorder is always sorted" | Only for a binary **search** tree |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | Easy |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy |
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | Medium |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium |
| 429 | [N-ary Tree Level Order Traversal](https://leetcode.com/problems/n-ary-tree-level-order-traversal/) | Medium |

---

## Key Takeaways

- Pre, in and post say when the node has its turn.

- DFS: stack or recursion, O(h) memory. Level order: queue, O(width).

- Iterative inorder should be learned by heart.

- Morris manages with O(1) memory.

---

## Test yourself

<details>
<summary>1. Which order gives the values of a BST in ascending order?</summary>

Inorder.
</details>

<details>
<summary>2. Which order do you use to delete a tree, and why?</summary>

Postorder. The children must be deleted before their parent, since otherwise their addresses are lost.
</details>

<details>
<summary>3. Why must the size of the queue be saved before the inner loop in level order?</summary>

Because the children of the next level are inserted in the meantime.
</details>

<details>
<summary>4. How can postorder be derived from a changed preorder?</summary>

Generate node, right, left and reverse the result.
</details>

<details>
<summary>5. Can a tree be rebuilt uniquely from preorder and postorder?</summary>

Not in general. If a node has only one child, you can't tell whether it is on the left or the right.
</details>

<details>
<summary>6. How does Morris manage without a stack?</summary>

It uses empty right pointers as temporary threads back to the ancestor.
</details>

---

[← Prev: Properties of Binary Trees](Properties%20of%20Binary%20Trees.md) · [Subject index](../README.md) · [Next: Binary Search Trees (BST) →](Binary%20Search%20Trees%20%28BST%29.md)
