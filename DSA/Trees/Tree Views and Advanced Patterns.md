# Tree Views and Advanced Patterns

> **TL;DR:** For views, give each node **coordinates**: the row is the depth, the column is −1 for left and +1 for right. Right view = last of each level, top view = first of each column. Further patterns: **zigzag**, **width with positions**, **distance k** (treat the tree as a graph), **rebuilding from two traversals** and **serializing**.

---

## 1. Left and Right View

*What do you see if you stand on the right of the tree?* The last node of each level.

![Rows and columns: every view follows from them](diagrams/tree-views.svg)

<sub>Editable source: [`tree-views.drawio`](diagrams/tree-views.drawio)</sub>

```cpp
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int v, TreeNode* l = nullptr, TreeNode* r = nullptr) : val(v), left(l), right(r) {}
};

void rightView(TreeNode* n, int depth, vector<int>& out) {
    if (!n) return;
    if (depth == out.size()) out.push_back(n->val);         // first one at this depth
    rightView(n->right, depth + 1, out);                    // right side first
    rightView(n->left, depth + 1, out);
}
```

For the left view, swap the two calls. With level order, it is the last (or first) node of each level.

> **Careful:** the right view isn't simply "always go right". If the left side is deeper, you see nodes from there.

---

## 2. Vertical Order, Top View and Bottom View

The root has column 0, the left child column − 1, the right child column + 1.

```cpp
vector<vector<int>> verticalOrder(TreeNode* root) {
    map<int, vector<int>> columns;                          // sorted by column
    queue<pair<TreeNode*, int>> q;
    if (root) q.push({root, 0});
    while (!q.empty()) {
        auto [n, c] = q.front(); q.pop();
        columns[c].push_back(n->val);
        if (n->left)  q.push({n->left, c - 1});
        if (n->right) q.push({n->right, c + 1});
    }
    vector<vector<int>> out;
    for (auto& [c, values] : columns) out.push_back(values);
    return out;
}
```

- **Top view:** the first one of each column.
- **Bottom view:** the last one of each column.

**Why level order and not DFS?** DFS could reach a deeper node of a column before a higher one. With a queue, the higher ones automatically come first.

```cpp
TreeNode* t = new TreeNode(1, new TreeNode(2, new TreeNode(4), new TreeNode(5)),
                              new TreeNode(3, new TreeNode(6), new TreeNode(7)));
vector<int> right;
rightView(t, 0, right);
cout << "right: ";  for (int x : right) cout << x << " ";
cout << "\ntop: ";  for (auto& c : verticalOrder(t)) cout << c.front() << " ";
cout << "\ncolumns: ";
for (auto& c : verticalOrder(t)) { for (int x : c) cout << x << " "; cout << "| "; }
cout << "\n";
```

```text
right: 1 3 7 
top: 4 2 1 3 7 
columns: 4 | 2 | 1 5 6 | 3 | 7 |
```

*Vertical Order Traversal* on LeetCode (987) also requires nodes in the **same** cell to be sorted by value. Then collect (column, row, value) and sort.

---

## 3. Zigzag and Width

**Zigzag:** level order, but every second level is reversed.

```cpp
vector<vector<int>> zigzag(TreeNode* root) {
    vector<vector<int>> out;
    queue<TreeNode*> q;
    if (root) q.push(root);
    while (!q.empty()) {
        int size = q.size();
        vector<int> level(size);
        for (int i = 0; i < size; i++) {
            TreeNode* n = q.front(); q.pop();
            level[out.size() % 2 ? size - 1 - i : i] = n->val;      // fill in directly
            if (n->left)  q.push(n->left);
            if (n->right) q.push(n->right);
        }
        out.push_back(level);
    }
    return out;
}
```

**Maximum width** (gaps count): give the nodes numbers as in a heap: 2i and 2i + 1. The width of a level is last − first + 1. So that the numbers don't overflow, begin each level at 0 again:

```cpp
int maxWidth(TreeNode* root) {
    long long best = 0;
    queue<pair<TreeNode*, unsigned long long>> q;
    if (root) q.push({root, 0});
    while (!q.empty()) {
        unsigned long long first = q.front().second, pos = first;
        for (int k = q.size(); k > 0; k--) {
            TreeNode* n;
            tie(n, pos) = q.front(); q.pop();
            unsigned long long p = pos - first;                     // starts at 0 again
            if (n->left)  q.push({n->left, 2 * p});
            if (n->right) q.push({n->right, 2 * p + 1});
        }
        best = max(best, (long long)(pos - first + 1));
    }
    return best;
}
```

---

## 4. Boundary

*All nodes on the edge, anticlockwise:* root, left edge (without leaves), all leaves from left to right, right edge from bottom to top (without leaves).

Three separate functions are easier than one clever one:

```cpp
bool isLeaf(TreeNode* n) { return !n->left && !n->right; }
void collectLeaves(TreeNode* n, vector<int>& out) {
    if (!n) return;
    if (isLeaf(n)) out.push_back(n->val);
    collectLeaves(n->left, out);
    collectLeaves(n->right, out);
}
vector<int> boundary(TreeNode* root) {
    vector<int> out;
    if (!root) return out;
    if (!isLeaf(root)) out.push_back(root->val);
    for (TreeNode* n = root->left; n && !isLeaf(n); n = n->left ? n->left : n->right)
        out.push_back(n->val);
    collectLeaves(root, out);
    vector<int> up;
    for (TreeNode* n = root->right; n && !isLeaf(n); n = n->right ? n->right : n->left)
        up.push_back(n->val);
    out.insert(out.end(), up.rbegin(), up.rend());
    return out;
}
```

---

## 5. All Nodes with Distance k

From a node, you can go down **and up**. But a tree only has arrows downwards. So first store the parents. Then the tree becomes an undirected graph, and a [BFS](../Graphs/Breadth%20First%20Search.md) solves the rest:

![With arrows to the parents, the tree becomes a graph](diagrams/distance-k.svg)

<sub>Editable source: [`distance-k.drawio`](diagrams/distance-k.drawio)</sub>

```cpp
vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
    unordered_map<TreeNode*, TreeNode*> parent;
    function<void(TreeNode*, TreeNode*)> link = [&](TreeNode* n, TreeNode* p) {
        if (!n) return;
        parent[n] = p;
        link(n->left, n);
        link(n->right, n);
    };
    link(root, nullptr);

    queue<TreeNode*> q;
    unordered_set<TreeNode*> seen = {target};
    for (q.push(target); !q.empty() && k > 0; k--) {
        for (int c = q.size(); c > 0; c--) {
            TreeNode* n = q.front(); q.pop();
            for (TreeNode* m : {n->left, n->right, parent[n]})
                if (m && seen.insert(m).second) q.push(m);
        }
    }
    vector<int> out;
    for (; !q.empty(); q.pop()) out.push_back(q.front()->val);
    return out;
}
```

"How long does it take until the whole tree has burned down, if the fire starts at this node?" is the same BFS. The answer is the number of rounds.

---

## 6. Building a Tree from Two Traversals

*Preorder = {3, 9, 20, 15, 7}, inorder = {9, 3, 15, 20, 7}*

![The first in preorder is the root and divides the inorder](diagrams/tree-build.svg)

<sub>Editable source: [`tree-build.drawio`](diagrams/tree-build.drawio)</sub>

1. The first one in preorder (3) is the root.
2. In inorder, 9 is to its left, and {15, 20, 7} to its right.
3. Continue with both sides in the same way.

With a hash map for the positions in inorder, it's O(n):

```cpp
class Builder {
    unordered_map<int, int> where;
    int next = 0;                                           // next root in preorder
    TreeNode* make(const vector<int>& pre, int low, int high) {
        if (low > high) return nullptr;
        TreeNode* n = new TreeNode(pre[next++]);
        int mid = where[n->val];
        n->left  = make(pre, low, mid - 1);             // left first: that's how preorder goes
        n->right = make(pre, mid + 1, high);
        return n;
    }
public:
    TreeNode* build(const vector<int>& pre, const vector<int>& in) {
        for (int i = 0; i < in.size(); i++) where[in[i]] = i;
        return make(pre, 0, (int)in.size() - 1);
    }
};
```

With **postorder**, take the roots from the back and build the **right** side first. **Preorder + postorder** isn't unique.

---

## 7. Serialize and Deserialize

*Turn a tree into text and back again.* Preorder is enough here, **if the empty places are written down as well**:

```cpp
string serialize(TreeNode* n) {
    if (!n) return "# ";
    return to_string(n->val) + " " + serialize(n->left) + serialize(n->right);
}
TreeNode* read(istringstream& in) {
    string word;
    in >> word;
    if (word == "#") return nullptr;
    TreeNode* n = new TreeNode(stoi(word));
    n->left = read(in);                                     // same order as when writing
    n->right = read(in);
    return n;
}
TreeNode* deserialize(const string& s) {
    istringstream in(s);
    return read(in);
}
```

```cpp
TreeNode* t = Builder().build({3, 9, 20, 15, 7}, {9, 3, 15, 20, 7});
string s = serialize(t);
cout << s << "\n" << (serialize(deserialize(s)) == s ? "identical" : "different") << "\n";
```

```text
3 9 # # 20 15 # # 7 # # 
identical
```

---

## 8. Choosing a Pattern

| Question | Pattern |
|---|---|
| View from the side | Level order or DFS with depth |
| View from above, columns | Level order with column + `map` |
| Zigzag, average per level | Level order by levels |
| Distance, "burn" | Store parents, then BFS |
| Width | Positions 2i, 2i + 1 |
| Build | Root from pre/postorder, division from inorder |
| Transmit or store | Preorder with a sign for empty |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Top view with DFS without comparing the depth | Level order |
| Overflow in the width | Begin each level at 0 |
| Leaves counted twice in the boundary | Leave them out on both edges |
| Forgetting the visited nodes with distance k | You go back and forth between parent and child |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Medium |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium |
| 513 | [Find Bottom Left Tree Value](https://leetcode.com/problems/find-bottom-left-tree-value/) | Medium |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Medium |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium |
| 2385 | [Amount of Time for Binary Tree to Be Infected](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/) | Medium |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard |
| 987 | [Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard |

---

## Key Takeaways

- Row = depth, column = ±1. All views follow from this.

- Level order ensures that higher nodes come first.

- With pointers to the parents, a tree becomes a graph.

- Preorder with marked gaps is enough to save a tree.

---

## Test yourself

<details>
<summary>1. How do you determine the top view?</summary>

Level order with column numbers. The first node in each column is visible.
</details>

<details>
<summary>2. Why isn't the right view simply the path along the right children?</summary>

If the left side is deeper, you see its nodes at the lower levels.
</details>

<details>
<summary>3. How do you find all nodes with distance k?</summary>

Store the parent of each node and then run a BFS from the target in all three directions.
</details>

<details>
<summary>4. Which two traversals determine a binary tree uniquely?</summary>

Inorder together with preorder or postorder, if all values are different.
</details>

<details>
<summary>5. Why is one traversal enough for serializing?</summary>

Because the empty places are also written down, so that the structure is preserved.
</details>

---

[← Prev: Problems on Binary Trees](Problems%20on%20Binary%20Trees.md) · [Subject index](../README.md) · [Next: Balanced Trees (AVL and Red-Black) →](Balanced%20Trees%20%28AVL%20and%20Red-Black%29.md)
