# Recursion to Iteration

> **TL;DR:** Every recursion can be rewritten as a loop, because the computer itself only uses a **stack** for it. Simple cases (one call at the end) become an ordinary loop. Branched ones need **your own stack**. It is worth it when the recursion would be too deep. For DP, turning it round (**bottom-up**) replaces the recursion completely.

---

## 1. Why at All?

- **Depth:** the call stack is usually only 1 to 8 MB in size. A linked list with a million elements makes a recursion crash. Your own stack is in the heap and may become gigabytes in size.
- **Speed:** no function calls, which often makes only a small difference.
- **Control:** you can pause, continue, or stop immediately. Iterators work like this.

Recursion is usually easier to read. So rewrite it only if there is a reason.

---

## 2. Case 1: One Call → Loop

If the function calls itself only once, a loop with one variable is enough:

```cpp
int sumRecursive(const vector<int>& a, int i) {
    if (i == a.size()) return 0;
    return a[i] + sumRecursive(a, i + 1);
}
int sumLoop(const vector<int>& a) {
    int sum = 0;                                    // was: the return value
    for (int i = 0; i < a.size(); i++) sum += a[i]; // was: the parameter
    return sum;
}
```

The rule: **parameters become variables, the base case becomes the end of the loop.**

**Tail recursion** can even be translated mechanically. Euclid's algorithm:

```cpp
int gcdRecursive(int a, int b) { return b == 0 ? a : gcdRecursive(b, a % b); }

int gcdLoop(int a, int b) {
    while (b != 0) {
        int next = a % b;                           // calculate all new values first
        a = b;
        b = next;
    }
    return a;
}
```

---

## 3. Case 2: Branched → Your Own Stack

In a tree, there are two calls. While the left side is being processed, somebody has to remember the right one. In the recursion, that's the call stack. In the loop, you do it yourself:

![Preorder with your own stack, step by step](diagrams/explicit-stack.svg)

<sub>Editable source: [`explicit-stack.drawio`](diagrams/explicit-stack.drawio)</sub>

```cpp
struct Node {
    int val;
    Node *left, *right;
    Node(int v, Node* l = nullptr, Node* r = nullptr) : val(v), left(l), right(r) {}
};

void preRecursive(Node* n, vector<int>& out) {
    if (!n) return;
    out.push_back(n->val);
    preRecursive(n->left, out);
    preRecursive(n->right, out);
}
vector<int> preLoop(Node* root) {
    vector<int> out;
    stack<Node*> st;
    if (root) st.push(root);
    while (!st.empty()) {
        Node* n = st.top(); st.pop();
        out.push_back(n->val);
        if (n->right) st.push(n->right);            // right first, so that left comes on top
        if (n->left)  st.push(n->left);
    }
    return out;
}
```

**The order is reversed**, because the last one pushed is the first one taken.

---

## 4. Case 3: Work After the Call

With inorder or postorder, there is still something to do **after** the first call. A simple stack of nodes doesn't know whether a node is visited for the first or the second time.

**Inorder** has an elegant solution: go left as far as possible, then process, then to the right:

```cpp
vector<int> inorderLoop(Node* root) {
    vector<int> out;
    stack<Node*> st;
    Node* cur = root;
    while (cur || !st.empty()) {
        while (cur) { st.push(cur); cur = cur->left; }      // the way down
        cur = st.top(); st.pop();
        out.push_back(cur->val);                            // between left and right
        cur = cur->right;
    }
    return out;
}
```

**The general method** works for every recursion: put a **note** on the stack about what still has to be done.

```cpp
vector<int> postorderLoop(Node* root) {
    vector<int> out;
    stack<pair<Node*, bool>> st;                            // (node, children done?)
    st.push({root, false});
    while (!st.empty()) {
        auto [n, done] = st.top(); st.pop();
        if (!n) continue;
        if (done) { out.push_back(n->val); continue; }
        st.push({n, true});                                 // later: process the node itself
        st.push({n->right, false});
        st.push({n->left, false});
    }
    return out;
}
```

```cpp
//        1
//      2   3
//     4 5
Node* t = new Node(1, new Node(2, new Node(4), new Node(5)), new Node(3));
auto print = [](const char* name, const vector<int>& v) {
    cout << name;
    for (int x : v) cout << " " << x;
    cout << "\n";
};
print("preorder: ", preLoop(t));
print("inorder:  ", inorderLoop(t));
print("postorder:", postorderLoop(t));
```

```text
preorder:  1 2 4 5 3
inorder:   4 2 5 1 3
postorder: 4 5 2 3 1
```

If you put the three `push` lines in another order, you get preorder or inorder. So this one pattern is enough for everything.

---

## 5. Case 4: DP → Turn It Round

A recursion with stored results goes from the large to the small. Turned round, you start with the smallest and fill a table. Then there is no stack at all:

```cpp
long long fibLoop(int n) {
    long long a = 0, b = 1;                                 // fib(0), fib(1)
    for (int i = 0; i < n; i++) { long long c = a + b; a = b; b = c; }
    return a;
}
```

The complete way from recursion to the table is described in [Recursion to Optimized DP](../Dynamic%20Programming/Recursion%20to%20Optimized%20DP.md).

---

## 6. Case 5: Backtracking

Subsets can be generated with a [bitmask](../Basics/Bit%20Manipulation.md), and permutations with `next_permutation`. For everything else, recursion remains the best choice. The depth is small anyway (at most about 20).

---

## 7. Overview

| Kind of recursion | Turns into | Example |
|---|---|---|
| One call, last action | `while` loop | gcd, binary search |
| One call, then more work | Loop with a variable | Sum, factorial |
| Several calls, work before them | Stack of nodes | Preorder, DFS |
| Several calls, work after them | Stack with a note | Postorder, topological sort |
| Overlapping calls | Table (bottom-up) | Fibonacci, knapsack |

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Changing variables one after another | With gcd: `a = b; b = a % b` uses the new a |
| Pushing left before right | Reversed order |
| Forgetting `empty()` before `top()` | Crash |
| Rewriting without a reason | Harder to read, hardly faster |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | Easy |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy |
| 589 | [N-ary Tree Preorder Traversal](https://leetcode.com/problems/n-ary-tree-preorder-traversal/) | Easy |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium |
| 341 | [Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/) | Medium |
| 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium |

---

## Key Takeaways

- The call stack is an ordinary stack. You can manage it yourself.

- One call → loop. Several calls → your own stack.

- Work after the call → put a note on the stack.

- Recursion with stored results → table from small to large.

---

## Test yourself

<details>
<summary>1. Why can every recursion be replaced by a loop?</summary>

The computer itself carries out recursion with a stack. You can manage the same stack yourself.
</details>

<details>
<summary>2. When is it worth it?</summary>

When the depth could become so great that the call stack overflows.
</details>

<details>
<summary>3. Why do you push the right child before the left one in preorder?</summary>

The stack returns the last one first. So the left child is processed first.
</details>

<details>
<summary>4. How do you handle work that takes place after the recursive calls?</summary>

You put the node on the stack a second time with a note that its children are done.
</details>

<details>
<summary>5. What mistake lurks in <code>a = b; b = a % b;</code>?</summary>

The second statement already uses the new value of a. The result must be calculated beforehand.
</details>

---

[← Prev: Understand Backtracking](Understand%20Backtracking.md) · [Subject index](../README.md) · [Next: Overview of Linked Lists →](../Linked%20Lists/Overview%20of%20Linked%20Lists.md)
