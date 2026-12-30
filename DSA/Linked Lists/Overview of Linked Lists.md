# Overview of Linked Lists

> **TL;DR:** Each element (**node**) contains a value and the address of the next one. Inserting and deleting at a **known** place is O(1), access by index is O(n). Four techniques solve almost all problems: the **dummy node**, **fast and slow pointers**, **reversing** and **merging**. Draw the arrows before you write the code.

---

## 1. Array and List

In an array, the elements stand side by side. If you insert something at the front, everybody has to move. In a list, the elements are scattered all over the memory, and each one only knows its successor, like a treasure hunt in which every note tells you where the next one is.

![Array side by side, linked list with arrows](diagrams/array-vs-list.svg)

<sub>Editable source: [`array-vs-list.drawio`](diagrams/array-vs-list.drawio)</sub>

| | Array / `vector` | Linked list |
|---|---|---|
| i-th element | **O(1)** | O(n) |
| Insert at the front | O(n) | **O(1)** |
| Insert after a known node | O(n) | **O(1)** |
| Search | O(n), O(log n) if sorted | O(n) |
| Memory per element | Only the value | Value + 1 or 2 pointers |
| CPU cache | Very good | Bad |

In practice, `vector` is almost always faster, because the CPU likes to read neighbouring memory. Lists are strong when you already **hold** a node and want to move it, as in the LRU cache below.

---

## 2. Kinds

![Singly, doubly and circular linked](diagrams/list-types.svg)

<sub>Editable source: [`list-types.drawio`](diagrams/list-types.drawio)</sub>

| Kind | Pointers | Special feature |
|---|---|---|
| **Singly** linked | `next` | Only forwards |
| **Doubly** linked | `prev`, `next` | Delete a known node in O(1), go back |
| **Circular** | The last one points to the first | Round robin, playlists |

---

## 3. Basic Operations

```cpp
struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}
};

ListNode* build(const vector<int>& a) {
    ListNode dummy(0), *tail = &dummy;
    for (int x : a) tail = tail->next = new ListNode(x);
    return dummy.next;
}
string show(ListNode* head) {
    string s;
    for (ListNode* n = head; n; n = n->next) s += to_string(n->val) + " ";
    return s;
}
```

**Insert after node p.** The order is decisive: first connect the new node, then change the old arrow. The other way round, the rest of the list is lost.

```cpp
void insertAfter(ListNode* p, int value) {
    p->next = new ListNode(value, p->next);
}
```

### The dummy node

Deleting the first element is a special case, because there is no predecessor. An additional node in front of the head removes this special case:

```cpp
ListNode* removeAll(ListNode* head, int value) {
    ListNode dummy(0, head);
    ListNode* p = &dummy;                                // p always stands BEFORE the candidate
    while (p->next) {
        if (p->next->val == value) {
            ListNode* gone = p->next;
            p->next = gone->next;
            delete gone;
        } else {
            p = p->next;
        }
    }
    return dummy.next;
}
```

**Rule:** if the head could change, take a dummy node.

---

## 4. Fast and Slow Pointers

**Middle of the list:** one pointer takes one step, the other one two. When the fast one is at the end, the slow one is in the middle.

```cpp
ListNode* middle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) { slow = slow->next; fast = fast->next->next; }
    return slow;                                 // with an even number: the second middle one
}
```

**Is there a cycle?** On a circular track, the faster runner laps the slower one. If they meet, there is a cycle. If the fast one reaches the end, there isn't.

```cpp
ListNode* cycleStart(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next; fast = fast->next->next;
        if (slow == fast) {                              // cycle found
            slow = head;
            while (slow != fast) { slow = slow->next; fast = fast->next; }
            return slow;                                 // here it begins
        }
    }
    return nullptr;
}
```

![Why both meet at the start of the cycle](diagrams/cycle-detection.svg)

<sub>Editable source: [`cycle-detection.drawio`](diagrams/cycle-detection.drawio)</sub>

**Why does the second part work?** Let *a* be the distance to the start of the cycle and *b* the distance from there to the meeting point. The slow one has walked a + b, the fast one 2(a + b). The difference a + b is a multiple of the cycle length. So whoever walks *a* further steps from the meeting point arrives exactly at the start, and so does somebody who starts at the head.

**n-th node from the end:** let the first pointer start n steps earlier. When it arrives at the end, the second one is exactly n places before it:

```cpp
ListNode* removeNthFromEnd(ListNode* head, int n) {
    ListNode dummy(0, head), *first = &dummy, *second = &dummy;
    for (int i = 0; i <= n; i++) first = first->next;    // one more: second stops BEFORE it
    while (first) { first = first->next; second = second->next; }
    ListNode* gone = second->next;
    second->next = gone->next;
    delete gone;
    return dummy.next;
}
```

---

## 5. Reversing

Turn every arrow round. For this, you need three pointers, because after turning, the way forward is lost:

![The arrow of each node is turned to its predecessor](diagrams/reverse-list.svg)

<sub>Editable source: [`reverse-list.drawio`](diagrams/reverse-list.drawio)</sub>

```cpp
ListNode* reverseList(ListNode* head) {
    ListNode* prev = nullptr;
    while (head) {
        ListNode* next = head->next;                     // 1. remember the way
        head->next = prev;                               // 2. turn the arrow
        prev = head;                                     // 3. move on
        head = next;
    }
    return prev;
}
ListNode* reverseRecursive(ListNode* head) {
    if (!head || !head->next) return head;
    ListNode* newHead = reverseRecursive(head->next);    // the rest is reversed (trust!)
    head->next->next = head;                             // my successor points to me
    head->next = nullptr;
    return newHead;
}
```

```cpp
cout << show(reverseList(build({1, 2, 3, 4}))) << "| ";
cout << show(reverseRecursive(build({1, 2, 3}))) << "\n";
```

```text
4 3 2 1 | 3 2 1
```

**Palindrome in O(1) memory** combines two techniques: find the middle, reverse the second half, compare.

```cpp
bool isPalindrome(ListNode* head) {
    ListNode* right = reverseList(middle(head));
    for (ListNode* left = head; right; left = left->next, right = right->next)
        if (left->val != right->val) return false;
    return true;
}
```

---

## 6. Merging

```cpp
ListNode* mergeTwo(ListNode* a, ListNode* b) {
    ListNode dummy(0), *tail = &dummy;
    while (a && b) {
        ListNode*& smaller = a->val <= b->val ? a : b;
        tail = tail->next = smaller;
        smaller = smaller->next;
    }
    tail->next = a ? a : b;                              // attach the rest
    return dummy.next;
}
```

Together with "middle", this gives [merge sort for lists](../Sorting%20Algorithms/Merge%20Sort.md). For k lists, use a [heap](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md).

---

## 7. LRU Cache

*A memory for k entries. If it is full, the entry that hasn't been used for the longest time is removed. Everything in O(1).*

- **Hash map:** finds the entry immediately.
- **Doubly linked list:** knows the order. The newest at the front, the oldest at the back. Moving a known node is O(1).

![Hash map for finding, list for the order](diagrams/lru-cache.svg)

<sub>Editable source: [`lru-cache.drawio`](diagrams/lru-cache.drawio)</sub>

```cpp
class LRUCache {
    int capacity;
    list<pair<int, int>> order;                                      // (key, value), newest first
    unordered_map<int, list<pair<int, int>>::iterator> where;
public:
    LRUCache(int c) : capacity(c) {}
    int get(int key) {
        auto it = where.find(key);
        if (it == where.end()) return -1;
        order.splice(order.begin(), order, it->second);              // move to the front
        return it->second->second;
    }
    void put(int key, int value) {
        if (where.count(key)) {
            get(key);                                                // moves it to the front
            order.front().second = value;
            return;
        }
        if (order.size() == capacity) {
            where.erase(order.back().first);
            order.pop_back();                                        // the oldest goes
        }
        order.push_front({key, value});
        where[key] = order.begin();
    }
};
```

This is one of the most frequently asked design questions of all.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Losing the rest when inserting | First connect the new node |
| `fast->next->next` without checking | `while (fast && fast->next)` |
| Special treatment for the head | Dummy node |
| Forgetting the end when reversing | The first one must point to `nullptr` |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy |
| 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy |
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium |
| 328 | [Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | Medium |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard |

---

## Key Takeaways

- Fast changes at a known place, slow access.

- Dummy node, if the head can change.

- Fast and slow: middle, cycle, n-th from the end.

- Reversing needs three pointers.

- LRU cache = hash map + doubly linked list.

---

## Test yourself

<details>
<summary>1. Why is access to the i-th element O(n)?</summary>

The nodes are scattered in memory. You have to follow the arrows from the beginning.
</details>

<details>
<summary>2. What is a dummy node good for?</summary>

It gives the first element a predecessor, so inserting and deleting at the head isn't a special case.
</details>

<details>
<summary>3. How do you find the start of a cycle?</summary>

Let both pointers meet, put one at the head, and move both one step at a time. They meet at the start of the cycle.
</details>

<details>
<summary>4. Which three pointers do you need for reversing?</summary>

The predecessor, the current node and the next one.
</details>

<details>
<summary>5. Why does the LRU cache need a doubly linked list?</summary>

To move or remove a known node in O(1), you need its predecessor.
</details>

<details>
<summary>6. When is a vector better than a list?</summary>

Almost always, especially for index access and iteration, because neighbouring memory is read much faster.
</details>

---

[← Prev: Recursion to Iteration](../Recursion/Recursion%20to%20Iteration.md) · [Subject index](../README.md) · [Next: Linked Lists in CPP →](Linked%20Lists%20in%20CPP.md)
