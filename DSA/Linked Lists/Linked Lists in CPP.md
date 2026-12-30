# Linked Lists in C++: Pointers and Memory

> **TL;DR:** A node lives in the **heap** and is created with `new`. A **pointer** contains its address. If you pass a pointer to a function, the function gets a **copy** of it, so it can change the node but not the caller's pointer. For that you need `Node*&` or a return value. Everything that was created with `new` has to be released with `delete` exactly **once**. Modern C++ does this with **smart pointers**.

---

## 1. Stack and Heap

![Local variables on the stack, nodes on the heap](diagrams/stack-and-heap.svg)

<sub>Editable source: [`stack-and-heap.drawio`](diagrams/stack-and-heap.drawio)</sub>

| | Stack | Heap |
|---|---|---|
| Contains | Local variables, parameters | Everything created with `new` |
| Lifetime | Until the end of the function | Until `delete` |
| Size | Small (1–8 MB) | Large |
| Speed | Very fast | Slower |

**Why must nodes be in the heap?** They have to survive the function that creates them:

```cpp
Node* wrong() {
    Node n{5, nullptr};
    return &n;                  // n dies here: the address points to nothing
}
```

---

## 2. Pointers

```cpp
int x = 10;
int* p = &x;                    // p contains the address of x
*p = 20;                        // go to the address and change the value
cout << x << "\n";
```

```text
20
```

| Notation | Meaning |
|---|---|
| `&x` | Address of x |
| `*p` | Value at the address |
| `p->next` | Short for `(*p).next` |
| `nullptr` | Points to nothing |

**`nullptr` instead of `NULL`:** `NULL` is in reality an integer 0. With two functions `f(long)` and `f(Node*)`, a call `f(NULL)` could choose the wrong one. `nullptr` is always a pointer.

---

## 3. Changing the Head in a Function

This is the most common source of errors in C++ list code:

```cpp
struct Node {
    int data;
    Node* next;
};

void pushWrong(Node* head, int v)   { head = new Node{v, head}; }     // changes only the copy
void pushRef(Node*& head, int v)    { head = new Node{v, head}; }     // reference to the pointer
Node* pushReturn(Node* head, int v) { return new Node{v, head}; }     // returns the new head
```

```cpp
Node* head = nullptr;
pushWrong(head, 1);
cout << (head == nullptr ? "still empty" : "changed") << "\n";
pushRef(head, 2);
head = pushReturn(head, 3);
cout << head->data << " " << head->next->data << "\n";
```

```text
still empty
3 2
```

![A copy of the pointer compared with a reference to it](diagrams/pointer-by-value.svg)

<sub>Editable source: [`pointer-by-value.drawio`](diagrams/pointer-by-value.drawio)</sub>

`head` is a variable that contains an address. With `Node* head`, the function gets a *copy* of this address. It can follow it and change the **node**, but the caller's **variable** remains the same.

**`Node**`** (pointer to a pointer) is the way to do it in C. In C++, take a reference.

---

## 4. Releasing Memory

For every `new`, there has to be exactly one `delete`:

```cpp
void clear(Node*& head) {
    while (head) {
        Node* next = head->next;                  // remember it BEFORE deleting
        delete head;
        head = next;
    }
}
Node* removeFirst(Node* head) {
    if (!head) return nullptr;
    Node* rest = head->next;
    delete head;
    return rest;
}
```

### What can go wrong

| Error | Cause | Consequence |
|---|---|---|
| **Memory leak** | `delete` forgotten | The program needs more and more memory |
| **Dangling pointer** | Access after `delete` | Anything can happen, often only much later |
| **Double delete** | Two pointers to the same node, both deleted | Crash |
| **Null pointer** | `p->next` with p == nullptr | Segmentation fault |
| **Uninitialized** | `Node* p; p->data` | p contains a random address |

**The typical dangling pointer:**

```cpp
delete cur;
cur = cur->next;        // cur has already been released!
```

**Finding such errors:** compile with `g++ -fsanitize=address -g`. The program then stops at the exact line. All examples in this subject were tested with it.

---

## 5. A Complete List

A class takes care of the memory itself. The **destructor** is called automatically at the end of the block (**RAII**):

```cpp
class LinkedList {
    struct N { int data; N* next; };
    N* head = nullptr;
    N* tail = nullptr;                                     // makes appending O(1)
    int count = 0;
public:
    LinkedList() = default;
    LinkedList(const LinkedList&) = delete;                // no copying: see below
    LinkedList& operator=(const LinkedList&) = delete;
    ~LinkedList() {
        while (head) { N* next = head->next; delete head; head = next; }
    }
    void append(int v) {
        N* n = new N{v, nullptr};
        if (tail) tail->next = n; else head = n;
        tail = n;
        count++;
    }
    bool remove(int v) {
        N* before = nullptr;
        for (N* n = head; n; before = n, n = n->next) {
            if (n->data != v) continue;
            (before ? before->next : head) = n->next;
            if (n == tail) tail = before;                  // easily forgotten
            delete n;
            count--;
            return true;
        }
        return false;
    }
    int size() const { return count; }
    void print() const {
        for (N* n = head; n; n = n->next) cout << n->data << " ";
        cout << "\n";
    }
};
```

```cpp
LinkedList l;
for (int x : {1, 2, 3, 4}) l.append(x);
l.remove(4);
l.append(5);
l.print();
```

```text
1 2 3 5
```

**Why is copying forbidden?** The automatically generated copy would only copy the pointers. Two lists would then share the same nodes, and both destructors would delete them: double delete. Whoever writes a destructor must also think about copying (**rule of three**; with moving, rule of five).

---

## 6. Smart Pointers

| | Owner | Use |
|---|---|---|
| `unique_ptr<T>` | Exactly one | Default. No additional cost |
| `shared_ptr<T>` | Several, with a counter | If ownership is really shared |
| `weak_ptr<T>` | None, only observes | Breaks cycles |
| `T*` | None | Fine for looking, as long as somebody else owns it |

```cpp
struct SafeNode {
    int data;
    unique_ptr<SafeNode> next;                             // owns its successor
};
```

If the first node dies, the whole chain is released automatically. Two pitfalls:

- **Very long lists:** releasing is recursive, one call per node. With very many nodes, the stack overflows. Then release in a loop.
- **Doubly linked with `shared_ptr`:** two neighbours keep each other alive and are never released. The way back must be a `weak_ptr` or a raw pointer.

**In interviews**, raw pointers are normal, as LeetCode uses them too. It makes a good impression to add: "In production code, I'd use `unique_ptr` or `std::list`."

---

## 7. What the Standard Library Offers

| Container | Kind |
|---|---|
| `std::forward_list` | Singly linked |
| `std::list` | Doubly linked, with `splice` for moving nodes in O(1) |

An iterator of a `list` remains valid when other elements are inserted or deleted. With `vector`, it doesn't. The LRU cache in the [overview](Overview%20of%20Linked%20Lists.md) makes use of that.

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy |
| 203 | [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) | Easy |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium |
| 237 | [Delete Node in a Linked List](https://leetcode.com/problems/delete-node-in-a-linked-list/) | Medium |
| 430 | [Flatten a Multilevel Doubly Linked List](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/) | Medium |
| 707 | [Design Linked List](https://leetcode.com/problems/design-linked-list/) | Medium |
| 1472 | [Design Browser History](https://leetcode.com/problems/design-browser-history/) | Medium |

---

## Key Takeaways

- Nodes live in the heap, so that they survive the function.

- A pointer is passed as a copy. Use `Node*&` or a return value to change the head.

- One `delete` for each `new`. Remember `next` before deleting.

- `-fsanitize=address` finds memory errors immediately.

- In real projects: `unique_ptr` or `std::list`.

---

## Test yourself

<details>
<summary>1. Why does <code>void push(Node* head, int v) { head = new Node{v, head}; }</code> not work?</summary>

`head` is a copy of the pointer. The caller's variable isn't changed.
</details>

<details>
<summary>2. What is a dangling pointer?</summary>

A pointer to memory that has already been released.
</details>

<details>
<summary>3. What is the difference between a memory leak and a dangling pointer?</summary>

Leak: memory is never released. Dangling: memory was released too early, and somebody still uses it.
</details>

<details>
<summary>4. Why do you use <code>nullptr</code> instead of <code>NULL</code>?</summary>

`NULL` is an integer and can select the wrong overloaded function. `nullptr` has its own pointer type.
</details>

<details>
<summary>5. What does the rule of three say?</summary>

Whoever defines a destructor, a copy constructor or a copy assignment usually needs all three.
</details>

<details>
<summary>6. Why mustn't a doubly linked list consist only of <code>shared_ptr</code>?</summary>

Neighbours refer to each other, so their counters never reach zero and the memory is never released.
</details>

---

[← Prev: Overview of Linked Lists](Overview%20of%20Linked%20Lists.md) · [Subject index](../README.md) · [Next: Stack →](../Stacks%20and%20Queues/Stack.md)
