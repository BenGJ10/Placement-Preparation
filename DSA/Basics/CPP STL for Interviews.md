# C++ STL for Interviews

> **TL;DR:** The Standard Template Library gives you finished data structures and algorithms. Six containers solve almost everything: `vector`, `string`, `unordered_map`/`unordered_set`, `map`/`set`, `stack`/`queue`/`deque` and `priority_queue`. Know the **cost** of each operation and how to write a **comparator**. This saves ten minutes in every interview.

All programs in this section begin with these two lines, which are left out in the examples:

```cpp
#include <bits/stdc++.h>   // everything at once (GCC); for practice, not for real projects
using namespace std;
```

---

## 1. Which Container?

![Which container fits which question](diagrams/stl-choice.svg)

<sub>Editable source: [`stl-choice.drawio`](diagrams/stl-choice.drawio)</sub>

| Container | Inside | Access | Insert | Search | Sorted? |
|---|---|---|---|---|:-:|
| `vector` | Array that grows | O(1) by index | O(1) at the end, O(n) elsewhere | O(n) | No |
| `deque` | Blocks | O(1) | O(1) at both ends | O(n) | No |
| `list` | Doubly linked list | O(n) | O(1) at a known position | O(n) | No |
| `unordered_map/set` | Hash table | | O(1) average | O(1) average | No |
| `map`, `set` | Red-black tree | | O(log n) | O(log n) | **Yes** |
| `priority_queue` | Heap | O(1) for the largest | O(log n) | – | Only the top |

---

## 2. vector and string

```cpp
vector<int> a = {5, 2, 8};
a.push_back(1);
sort(a.begin(), a.end());                              // 1 2 5 8
reverse(a.begin(), a.end());                           // 8 5 2 1
a.pop_back();                                          // 8 5 2
vector<vector<int>> grid(3, vector<int>(4, 0));        // 3 rows, 4 columns, all 0

cout << a.size() << " " << a.back() << " " << *max_element(a.begin(), a.end()) << "\n";
cout << accumulate(a.begin(), a.end(), 0LL) << "\n";   // 0LL: sum as long long

string s = "placement";
cout << s.substr(0, 5) << " " << s.find("me") << "\n";
cout << stoi("42") + 1 << " " << to_string(7) + "x" << "\n";
```

```text
3 2 8
15
place 5
43 7x
```

- `substr(position, length)`: the second parameter is a **length**, not an end. It copies, so it costs O(length).
- `s.find(x) == string::npos` means "not found".
- `a.size()` is unsigned. With an empty vector, `a.size() - 1` is not −1 but a gigantic number. Write `(int)a.size() - 1`.

---

## 3. map and set

```cpp
unordered_map<string, int> count;
for (string w : {"dog", "cat", "dog"}) count[w]++;      // a missing key starts at 0
cout << count["dog"] << " " << count.count("cow") << "\n";

map<int, string> sorted = {{30, "c"}, {10, "a"}, {20, "b"}};
for (auto& [key, value] : sorted) cout << key << value << " ";    // always in order
cout << "\n";
auto it = sorted.lower_bound(15);                       // first key >= 15
cout << it->first << "\n";

multiset<int> m = {3, 1, 3};
m.erase(m.find(3));                                     // removes only ONE 3
cout << m.size() << "\n";
```

```text
2 0
10a 20b 30c 
20
2
```

**A trap:** `count["cow"]` creates the entry if it doesn't exist. For mere checking, use `count.count(x)` or `contains(x)` (C++20). And `m.erase(3)` on a multiset removes **all** 3s.

**When `map` and not `unordered_map`?** When you need order: the smallest key, the next larger one, a range. Otherwise the hash version is usually faster.

---

## 4. stack, queue, deque, priority_queue

```cpp
stack<int> st;  st.push(1);  st.push(2);  cout << st.top() << " ";       // last in, first out
queue<int> q;   q.push(1);   q.push(2);   cout << q.front() << " ";      // first in, first out
deque<int> d;   d.push_back(1); d.push_front(0); cout << d.front() << " " << d.back() << "\n";

priority_queue<int> maxHeap;                                             // largest on top
priority_queue<int, vector<int>, greater<int>> minHeap;                  // smallest on top
for (int x : {5, 1, 9}) { maxHeap.push(x); minHeap.push(x); }
cout << maxHeap.top() << " " << minHeap.top() << "\n";
```

```text
2 1 0 1
9 1
```

`pop()` returns nothing. Read `top()` or `front()` first. And always check `empty()` before.

---

## 5. Sorting with Your Own Rule

A comparator answers one question: **does `a` come before `b`?**

```cpp
vector<pair<string, int>> people = {{"Zoya", 21}, {"Asha", 25}, {"Ben", 21}};
sort(people.begin(), people.end(), [](const auto& a, const auto& b) {
    if (a.second != b.second) return a.second > b.second;     // older first
    return a.first < b.first;                                 // same age: by name
});
for (auto& [name, age] : people) cout << name << age << " ";
cout << "\n";
```

```text
Asha25 Ben21 Zoya21
```

**Never use `<=` or `>=`.** For equal elements, the comparator has to return `false`. Otherwise the program can crash, because the sorting algorithm relies on it.

**In a `priority_queue`, the rule is reversed.** There, the comparator says who is *less* important. `greater<int>` therefore gives the smallest element first:

```cpp
auto farther = [](const pair<int,int>& a, const pair<int,int>& b) { return a.first > b.first; };
priority_queue<pair<int,int>, vector<pair<int,int>>, decltype(farther)> pq(farther);
pq.push({7, 1});  pq.push({3, 2});
cout << pq.top().first << "\n";                               // the smallest distance is on top
```

```text
3
```

---

## 6. Useful Algorithms

| Function | Does | Cost |
|---|---|---|
| `sort(b, e)` | Sorts (introsort, not stable) | O(n log n) |
| `stable_sort(b, e)` | Keeps the order of equal elements | O(n log n) |
| `lower_bound(b, e, x)` | First position with a value ≥ x (sorted!) | O(log n) |
| `upper_bound(b, e, x)` | First position with a value > x | O(log n) |
| `nth_element(b, b+k, e)` | The k-th element is in the right place | O(n) average |
| `next_permutation(b, e)` | Next arrangement | O(n) |
| `unique(b, e)` | Moves neighbouring duplicates to the end | O(n) |
| `accumulate(b, e, 0LL)` | Sum | O(n) |
| `__gcd(a, b)`, `gcd(a, b)` | Greatest common divisor | O(log n) |
| `iota(b, e, 0)` | Fills with 0, 1, 2, … | O(n) |

```cpp
vector<int> v = {3, 1, 3, 2, 1};
sort(v.begin(), v.end());
v.erase(unique(v.begin(), v.end()), v.end());                  // sorted without duplicates
for (int x : v) cout << x << " ";
cout << "| first >= 2 at index " << lower_bound(v.begin(), v.end(), 2) - v.begin() << "\n";
```

```text
1 2 3 | first >= 2 at index 1
```

For `set` and `map`, use the member function `s.lower_bound(x)`. The free function would need O(n) there, because a tree has no random access.

---

## 7. Numbers

| Type | Range | Use |
|---|---|---|
| `int` | ±2.1 · 10⁹ | Default |
| `long long` | ±9.2 · 10¹⁸ | Sums and products |

**Overflow** is one of the most common causes of wrong answers. `int a = 100000; a * a` doesn't fit. The conversion must happen **before** the multiplication: `1LL * a * a`.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `void f(vector<int> a)` | `const vector<int>& a`: no copy |
| Deleting from a container while iterating | `it = m.erase(it)` |
| `if (map[key])` for checking | `map.count(key)` |
| `endl` in a loop | `"\n"`: `endl` also flushes the output each time |
| Comparator with `<=` | Always strict: `<` or `>` |

---

## Key Takeaways

- `vector` is the default. Hash containers for searching, trees for order, heaps for the smallest or largest.

- A comparator must be strict.

- In a `priority_queue`, the comparator works the other way round.

- Pass large objects by reference and calculate sums as `long long`.

---

## Test yourself

<details>
<summary>1. When do you choose <code>map</code> instead of <code>unordered_map</code>?</summary>

When you need the keys in order, for example the smallest or the next larger one.
</details>

<details>
<summary>2. How do you create a min-heap?</summary>

`priority_queue<int, vector<int>, greater<int>>`.
</details>

<details>
<summary>3. Why mustn't a comparator use <code>&lt;=</code>?</summary>

For equal elements it must return false. Otherwise the behaviour of `sort` is undefined.
</details>

<details>
<summary>4. What happens with <code>a.size() - 1</code> for an empty vector?</summary>

`size()` is unsigned, so the result is a huge positive number.
</details>

<details>
<summary>5. What is the difference between <code>lower_bound</code> and <code>upper_bound</code>?</summary>

`lower_bound` finds the first element ≥ x, `upper_bound` the first one > x.
</details>

<details>
<summary>6. Why <code>accumulate(..., 0LL)</code>?</summary>

The type of the start value determines the type of the sum. With `0`, the sum could overflow.
</details>

---

[← Prev: Time and Space Complexity](Time%20and%20Space%20Complexity.md) · [Subject index](../README.md) · [Next: Bit Manipulation →](Bit%20Manipulation.md)
