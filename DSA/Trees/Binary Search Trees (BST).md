# Binary Search Trees (BST)

> **TL;DR:** For **every** node: everything on the left is smaller, everything on the right is larger. So with each comparison, you discard one side. Search, insert and delete are **O(h)**, which means O(log n) if the tree is balanced and O(n) if it is degenerate. **Inorder is sorted**, and this solves half of all BST problems.

---

## 1. The Idea

A sorted array allows binary search, but inserting costs O(n). A linked list allows fast inserting, but no fast search. The BST combines both: *binary search with arrows*.

![Searching for 7: at each node, one half is discarded](diagrams/bst-search.svg)

<sub>Editable source: [`bst-search.drawio`](diagrams/bst-search.drawio)</sub>

**The condition applies to the entire subtree**, not only to the direct children. This is the most common misunderstanding:

![Each child is on the correct side of its parent, but this isn't a BST](diagrams/bst-invalid.svg)

<sub>Editable source: [`bst-invalid.drawio`](diagrams/bst-invalid.drawio)</sub>

---

## 2. Searching and Inserting

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};

TreeNode* search(TreeNode* n, int x) {
    while (n && n->val != x) n = x < n->val ? n->left : n->right;
    return n;
}

TreeNode* insert(TreeNode* n, int x) {
    if (!n) return new TreeNode(x);                     // free place found
    if (x < n->val) n->left = insert(n->left, x);
    else if (x > n->val) n->right = insert(n->right, x);
    return n;                                           // equal: already there
}
```

A new value always becomes a **leaf**. The shape therefore depends on the order of insertion: 4, 2, 6, 1, 3 gives a balanced tree. 1, 2, 3, 4, 6 gives a chain.

![The same values, inserted in different orders](diagrams/bst-shapes.svg)

<sub>Editable source: [`bst-shapes.drawio`](diagrams/bst-shapes.drawio)</sub>

---

## 3. Deleting

This is the most frequently asked operation, since there are three cases:

![The three cases of deleting](diagrams/bst-delete.svg)

<sub>Editable source: [`bst-delete.drawio`](diagrams/bst-delete.drawio)</sub>

| Case | What to do |
|---|---|
| **Leaf** | Simply remove it |
| **One child** | The child takes its place |
| **Two children** | Copy the value of the **inorder successor** (smallest on the right side), then delete that one |

**Why the successor?** It is larger than everything on the left and smaller than everything else on the right. So the order remains intact. And it has at most one child (no left one, otherwise it wouldn't be the smallest), so its deletion is one of the simple cases. The predecessor (largest on the left) works just as well.

```cpp
TreeNode* erase(TreeNode* n, int x) {
    if (!n) return nullptr;
    if (x < n->val) n->left = erase(n->left, x);
    else if (x > n->val) n->right = erase(n->right, x);
    else if (!n->left || !n->right) {                   // leaf or one child
        TreeNode* child = n->left ? n->left : n->right;
        delete n;
        return child;
    } else {                                            // two children
        TreeNode* next = n->right;
        while (next->left) next = next->left;
        n->val = next->val;
        n->right = erase(n->right, next->val);
    }
    return n;
}
```

---

## 4. Checking Whether It Is a BST

Pass a permitted range downwards. When you go left, the upper limit becomes smaller. When you go right, the lower limit becomes larger:

```cpp
bool valid(TreeNode* n, long long low = LLONG_MIN, long long high = LLONG_MAX) {
    if (!n) return true;
    if (n->val <= low || n->val >= high) return false;
    return valid(n->left, low, n->val) && valid(n->right, n->val, high);
}
```

`long long`, because the values could be `INT_MIN` or `INT_MAX`.

**Alternative:** inorder must be strictly increasing. Just remember the previous value.

---

## 5. Problems That Use the Order

**K-th smallest:** inorder, and stop at the k-th node. O(h + k):

```cpp
int kthSmallest(TreeNode* root, int k) {
    stack<TreeNode*> st;
    while (true) {
        while (root) { st.push(root); root = root->left; }
        root = st.top(); st.pop();
        if (--k == 0) return root->val;
        root = root->right;
    }
}
```

If this is asked for frequently, store the **size** of its subtree in each node. Then it's O(h).

**Lowest common ancestor:** the first node at which the two paths separate, i.e. whose value lies between p and q:

```cpp
TreeNode* lca(TreeNode* n, int p, int q) {
    while (true) {
        if (p < n->val && q < n->val) n = n->left;
        else if (p > n->val && q > n->val) n = n->right;
        else return n;                                  // the paths separate here
    }
}
```

**Next larger value (inorder successor):** whenever you go left, the current node is a candidate:

```cpp
int successor(TreeNode* n, int x) {                     // -1: there is none
    int answer = -1;
    while (n) {
        if (n->val > x) { answer = n->val; n = n->left; }
        else n = n->right;
    }
    return answer;
}
```

**From a sorted array to a balanced tree:** the middle becomes the root, both halves become the sides:

```cpp
TreeNode* fromSorted(const vector<int>& a, int low, int high) {
    if (low > high) return nullptr;
    int mid = low + (high - low) / 2;
    return new TreeNode(a[mid], fromSorted(a, low, mid - 1), fromSorted(a, mid + 1, high));
}
```

```cpp
TreeNode* t = fromSorted({1, 3, 4, 6, 7, 8, 10}, 0, 6);
cout << "root " << t->val << ", 3rd smallest " << kthSmallest(t, 3)
     << ", LCA(1, 4) = " << lca(t, 1, 4)->val << ", after 4 comes " << successor(t, 4) << "\n";
```

```text
root 6, 3rd smallest 4, LCA(1, 4) = 3, after 4 comes 6
```

---

## 6. Balanced or Not

| | Balanced | Degenerate |
|---|---|---|
| Height for 10⁶ nodes | 19 | 999,999 |
| Search, insert, delete | O(log n) | O(n) |
| Arises from | Random order | **Sorted** input |

An ordinary BST has no protection against this. [Balanced trees](Balanced%20Trees%20%28AVL%20and%20Red-Black%29.md) repair themselves by rotations. `std::set` and `std::map` use such a tree.

---

## 7. BST or Hash Table?

| | BST (balanced) | [Hash table](../Strings%20and%20Hashing/Hashing.md) |
|---|---|---|
| Search | O(log n) | O(1) on average |
| Sorted output | ✓ O(n) | ✗ |
| Next larger, minimum, range | ✓ O(log n) | ✗ |
| Worst case | O(log n) | O(n) |

If only "is it there?" matters, take a hash table. If the **order** plays a role, take a tree.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Comparing only with the direct children in `valid` | Pass the range |
| `INT_MIN` as the lower limit | Use `long long` or pointers |
| Forgetting `n->left = insert(...)` | The new node isn't attached |
| "BST operations are O(log n)" | O(h). Only balanced trees guarantee O(log n) |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy |
| 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Easy |
| 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy |
| 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Easy |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium |
| 669 | [Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium |
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium |
| 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium |

---

## Key Takeaways

- Left smaller, right larger, for the **whole** subtree.

- Everything costs O(h). Balanced: O(log n).

- Deleting with two children: replace by the inorder successor.

- Inorder is sorted: k-th smallest, validity, successor.

---

## Test yourself

<details>
<summary>1. Why is the inorder traversal of a BST sorted?</summary>

For each node, all smaller values (left) come before it and all larger ones (right) after it. This applies recursively.
</details>

<details>
<summary>2. What do you do when deleting a node with two children?</summary>

Replace its value by that of the smallest node in the right subtree and delete that node.
</details>

<details>
<summary>3. Why isn't it enough to compare each node with its children when validating?</summary>

A deeper node could violate the limit of an ancestor.
</details>

<details>
<summary>4. When do the operations become O(n)?</summary>

When the tree is degenerate, for example after inserting sorted values.
</details>

<details>
<summary>5. When do you prefer a BST to a hash table?</summary>

When order matters: sorted output, minimum, next larger element, or ranges.
</details>

---

[← Prev: Tree Traversals (Recursive and Iterative)](Tree%20Traversals%20%28Recursive%20and%20Iterative%29.md) · [Subject index](../README.md) · [Next: Problems on Binary Trees →](Problems%20on%20Binary%20Trees.md)
