# Balanced Trees (AVL and Red-Black)

> **TL;DR:** An ordinary BST can degenerate into a chain. Balanced trees repair themselves with **rotations** after inserting and deleting, so the height always remains O(log n). **AVL**: the heights of both sides differ by at most 1, very flat. **Red-black**: less strict, therefore fewer rotations, used in `std::map` and Java's `TreeMap`. In interviews, understanding rotations and the comparison is enough. Hardly anyone asks for the complete code of a red-black tree.

---

## 1. The Problem

Insert 1, 2, 3, 4, 5, 6, 7 into a [BST](Binary%20Search%20Trees%20%28BST%29.md): each value goes to the right, and you get a list. Search: O(n). In practice, data often arrives sorted: by date, by number, by name.

---

## 2. The Tool: Rotation

A rotation changes the height without violating the order:

![A right rotation: the order remains A < x < B < y < C](diagrams/tree-rotation.svg)

<sub>Editable source: [`tree-rotation.drawio`](diagrams/tree-rotation.drawio)</sub>

Before and after it, inorder yields **A x B y C**. Only the subtree B changes its parent. A rotation costs O(1).

```cpp
struct Node {
    int key, height = 1;
    Node *left = nullptr, *right = nullptr;
    Node(int k) : key(k) {}
};
int height(Node* n)  { return n ? n->height : 0; }
int balance(Node* n) { return n ? height(n->left) - height(n->right) : 0; }
void update(Node* n) { n->height = 1 + max(height(n->left), height(n->right)); }

Node* rotateRight(Node* y) {
    Node* x = y->left;
    y->left = x->right;                                 // B changes its parent
    x->right = y;
    update(y);                                          // first the lower one
    update(x);
    return x;                                           // the new root
}
Node* rotateLeft(Node* x) {
    Node* y = x->right;
    x->right = y->left;
    y->left = x;
    update(x);
    update(y);
    return y;
}
```

---

## 3. AVL Trees

Named after **A**delson-**V**elsky and **L**andis (1962), the first balanced tree of all.

> **Condition:** in each node, the **balance** = height(left) − height(right) is −1, 0 or 1.

If it becomes ±2 after inserting, there are four cases:

![Four cases and their rotations](diagrams/avl-cases.svg)

<sub>Editable source: [`avl-cases.drawio`](diagrams/avl-cases.drawio)</sub>

| Case | Where was it inserted? | Repair |
|---|---|---|
| **LL** | Left of the left child | Rotate right |
| **RR** | Right of the right child | Rotate left |
| **LR** | Right of the left child | First the child to the left, then rotate right |
| **RL** | Left of the right child | First the child to the right, then rotate left |

**Memory aid:** a *straight* line needs one rotation. A *kink* is first straightened out and then rotated.

```cpp
Node* rebalance(Node* n) {
    update(n);
    if (balance(n) > 1) {                               // left side too high
        if (balance(n->left) < 0) n->left = rotateLeft(n->left);        // kink: LR
        return rotateRight(n);
    }
    if (balance(n) < -1) {                              // right side too high
        if (balance(n->right) > 0) n->right = rotateRight(n->right);    // kink: RL
        return rotateLeft(n);
    }
    return n;
}
Node* insert(Node* n, int key) {
    if (!n) return new Node(key);
    if (key < n->key) n->left = insert(n->left, key);
    else if (key > n->key) n->right = insert(n->right, key);
    else return n;
    return rebalance(n);                                // on the way back up
}
Node* erase(Node* n, int key) {
    if (!n) return nullptr;
    if (key < n->key) n->left = erase(n->left, key);
    else if (key > n->key) n->right = erase(n->right, key);
    else if (!n->left || !n->right) {
        Node* child = n->left ? n->left : n->right;
        delete n;
        return child;
    } else {
        Node* next = n->right;
        while (next->left) next = next->left;
        n->key = next->key;
        n->right = erase(n->right, next->key);
    }
    return rebalance(n);
}
```

Only one line has been added compared with the ordinary BST: `return rebalance(n)`.

```cpp
Node* root = nullptr;
for (int x = 1; x <= 1000; x++) root = insert(root, x);         // sorted: the worst case
cout << "height " << root->height << ", root " << root->key << "\n";
```

```text
height 10, root 512
```

An ordinary BST would have a height of 1,000 here.

**How high does it get at most?** About 1.44 · log₂ n. For a million nodes that's no more than about 28.

**When inserting,** at most one repair (one or two rotations) is necessary. **When deleting,** there can be one at every level up to the root.

---

## 4. Red-Black Trees

Here, each node has a colour. Five rules:

1. Each node is red or black.
2. The root is black.
3. The empty places (`nullptr`) count as black.
4. A red node has only **black** children (never two reds in a row).
5. Each path from a node down to the empty places contains the **same number of black** nodes.

![A red-black tree: the same number of black nodes on each path](diagrams/red-black-tree.svg)

<sub>Editable source: [`red-black-tree.drawio`](diagrams/red-black-tree.drawio)</sub>

**Why does this keep it flat?** The shortest path consists only of black nodes. The longest one alternates between red and black. According to rule 5, both have the same number of blacks, so the longest is **at most twice** as long as the shortest. This gives a height of at most 2 · log₂(n + 1).

### Inserting

A new node is always **red** (a black one would immediately violate rule 5). If the parent is red too, there are two repairs:

| The uncle (sibling of the parent) is | Repair |
|---|---|
| **Red** | Recolour: parent and uncle black, grandparent red. Continue at the grandparent |
| **Black** or empty | Rotate as with AVL, and swap colours. Finished |

Recolouring is very cheap. At most **two rotations** are needed for inserting and three for deleting.

---

## 5. AVL or Red-Black?

| | AVL | Red-black |
|---|---|---|
| Height at most | 1.44 log₂ n | 2 log₂ n |
| Search | A little faster | A little slower |
| Rotations when deleting | Up to O(log n) | At most 3 |
| Additional memory | Height or balance | 1 bit for the colour |
| Good for | Many reads | Many changes |
| Used in | Some databases in memory | `std::map`, `std::set`, Java `TreeMap`, Linux kernel |

All operations are O(log n) for both.

---

## 6. Relatives

| Structure | Idea | Use |
|---|---|---|
| **B / B+ tree** | Hundreds of keys per node, very flat | [Databases](../../DBMS/README.md), file systems |
| **Treap** | BST + random priorities as in a heap | Programming contests |
| **Splay tree** | What was searched for last moves to the root | Caches |
| **Skip list** | Linked lists with express lanes | Redis, concurrent maps |

---

## 7. In Interviews

You never have to implement a red-black tree. Use `set` or `map`. They can do everything that needs an order in O(log n):

```cpp
set<int> s = {10, 20, 30, 40};
auto it = s.lower_bound(25);                    // first one >= 25
cout << *it << " " << *prev(it) << " " << *s.begin() << " " << *s.rbegin() << "\n";
```

```text
30 20 10 40
```

What you should be able to do: explain why balance matters, draw a rotation, name the four AVL cases, and compare AVL with red-black.

`std::set` can't say "how many elements are smaller than x?" quickly. For that you need a [Fenwick tree](Segment%20Tree%20and%20Fenwick%20Tree.md) or the subtree size stored in each node.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Updating the heights in the wrong order after a rotation | First the node that is now lower |
| LR with only one rotation | A kink needs two |
| Forgetting to return the new root | `n->left = insert(...)` |
| "Red-black trees are perfectly balanced" | Only approximately: factor of at most 2 |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy |
| 109 | [Convert Sorted List to Binary Search Tree](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/) | Medium |
| 729 | [My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium |
| 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium |
| 220 | [Contains Duplicate III](https://leetcode.com/problems/contains-duplicate-iii/) | Hard |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard |
| 1206 | [Design Skiplist](https://leetcode.com/problems/design-skiplist/) | Hard |

---

## Key Takeaways

- Rotations change the height but not the order.

- AVL: difference at most 1. Four cases, one or two rotations.

- Red-black: no two reds in a row, the same number of blacks on every path.

- AVL searches a little faster, red-black changes a little faster.

- In practice: `std::set` and `std::map`.

---

## Test yourself

<details>
<summary>1. Why does a rotation keep the BST property?</summary>

The inorder sequence before and after it is the same. Only the middle subtree changes its parent.
</details>

<details>
<summary>2. When do you need a double rotation in an AVL tree?</summary>

When there is a kink: the insertion took place on the inner side (LR or RL).
</details>

<details>
<summary>3. Why is a new node red in a red-black tree?</summary>

A black one would increase the number of black nodes on only one path. A red one can at most violate the rule "no two reds in a row".
</details>

<details>
<summary>4. Why does <code>std::map</code> use a red-black tree and not an AVL tree?</summary>

Changes need fewer rotations, and the search is only slightly slower.
</details>

<details>
<summary>5. How high can a red-black tree with n nodes become?</summary>

At most 2 · log₂(n + 1).
</details>

---

[← Prev: Tree Views and Advanced Patterns](Tree%20Views%20and%20Advanced%20Patterns.md) · [Subject index](../README.md) · [Next: Trie →](Trie.md)
