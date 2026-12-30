# Introduction to Recursion

> **TL;DR:** A function calls itself with a **smaller** problem until it becomes trivial. It needs two parts: a **base case** (when to stop) and a **recursive step** (how the solution follows from a smaller one). The trick for writing it: **trust** that the smaller call works. Each open call occupies space on the **stack**, so the depth costs memory.

---

## 1. The Idea

You stand in a long queue and want to know your position. Instead of counting everybody, you ask the person in front of you: "What's your number?" That person asks the next one, and so on. The one at the very front says "1". Then the answers come back: 2, 3, 4 … Everybody only adds 1.

- **Base case:** the person at the front knows the answer.
- **Recursive step:** my number = number of the person in front + 1.

```cpp
long long factorial(int n) {
    if (n <= 1) return 1;                       // base case
    return n * factorial(n - 1);                // smaller problem
}
```

```cpp
cout << factorial(5) << "\n";
```

```text
120
```

---

## 2. What Happens in the Memory?

Each call gets its own **stack frame** with its own variables. The calls pile up until the base case is reached, and are then processed backwards:

![The calls pile up and return their results in reverse order](diagrams/call-stack.svg)

<sub>Editable source: [`call-stack.drawio`](diagrams/call-stack.drawio)</sub>

```text
factorial(4)
  4 * factorial(3)
        3 * factorial(2)
              2 * factorial(1)      base case: 1
              2 * 1 = 2
        3 * 2 = 6
  4 * 6 = 24
```

**Two consequences:**

- The depth n costs O(n) memory.
- Without a base case (or with too great a depth, roughly 10⁵ and more), the stack is full: **stack overflow**.

---

## 3. How to Write a Recursion

1. **What does the function return?** Describe it in one sentence. "`sum(i)` returns the sum of the elements from i on."
2. **Base case:** for which input is the answer obvious?
3. **Trust:** assume that the call with the smaller problem already returns the right result.
4. **Combine:** how do I get my answer from it?

The third step is the hardest one. Don't try to follow all levels in your head. If the base case is right and one step is right, everything is right. It is the same reasoning as in mathematical induction.

**Example: reverse a string.** `rev(s)` returns the reversed string. Empty → empty. Otherwise: reverse everything after the first letter (trust!) and attach the first letter at the end.

```cpp
string rev(const string& s) {
    if (s.empty()) return "";
    return rev(s.substr(1)) + s[0];
}
```

(Beautiful, but O(n²), because `substr` copies each time. With two indices, it is O(n).)

---

## 4. Before or After the Call?

What stands **before** the recursive call is executed on the way down. What stands **after** it, on the way back:

```cpp
void down(int n) { if (n == 0) return; cout << n << " "; down(n - 1); }
void up(int n)   { if (n == 0) return; up(n - 1); cout << n << " "; }
```

```cpp
down(3); cout << "| "; up(3); cout << "\n";
```

```text
3 2 1 | 1 2 3
```

This small difference explains, among other things, preorder and postorder in [trees](../Trees/Tree%20Traversals%20%28Recursive%20and%20Iterative%29.md).

---

## 5. Several Calls: the Recursion Tree

```cpp
long long fib(int n) {
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}
```

![The tree for fib(5): equal calls are calculated repeatedly](diagrams/fib-tree.svg)

<sub>Editable source: [`fib-tree.drawio`](diagrams/fib-tree.drawio)</sub>

`fib(5)` calls `fib(3)` twice and `fib(2)` three times. The number of calls grows exponentially, about O(1.6ⁿ). `fib(50)` would need tens of billions of calls.

**Time = number of nodes × work per node. Memory = depth of the tree** (not the number of nodes!). For `fib(n)`, that is O(n) memory, because only one path is open at a time.

If the same calls occur repeatedly, store the results. This is the step to [dynamic programming](../Dynamic%20Programming/Introduction%20to%20DP.md).

---

## 6. Fewer Levels Through Halving

*xⁿ.* Naively: x · x · x … with n steps. Better: x¹⁰ = (x⁵)².

```cpp
double power(double x, long long n) {
    if (n < 0) return 1 / power(x, -n);
    if (n == 0) return 1;
    double half = power(x, n / 2);              // calculate only once!
    return n % 2 ? half * half * x : half * half;
}
```

Depth log₂ n. If you wrote `power(x, n/2) * power(x, n/2)`, the advantage would be gone: two calls with half the size give O(n) again.

### Towers of Hanoi

Move n discs from A to C, where a larger one must never lie on a smaller one. With trust, it's three lines: move n − 1 discs to B, move the largest to C, move the n − 1 discs from B to C.

```cpp
void hanoi(int n, char from, char to, char via, int& moves) {
    if (n == 0) return;
    hanoi(n - 1, from, via, to, moves);
    moves++;                                    // disc n: from -> to
    hanoi(n - 1, via, to, from, moves);
}
```

2ⁿ − 1 moves. Nobody could write this solution down without recursion so easily.

---

## 7. Tail Recursion

If the recursive call is the **very last** action, nothing has to be remembered. Some compilers then turn it into a loop, so that no stack is used:

| | Code | After the call |
|---|---|---|
| Not a tail recursion | `return n * f(n - 1);` | Multiply |
| Tail recursion | `return f(n - 1, n * result);` | Nothing |

GCC does this with `-O2`, but the C++ standard doesn't guarantee it. Java and Python don't do it at all.

---

## 8. Where Is It Used?

| Area | Example |
|---|---|
| Trees and graphs | Traversals, depth, [DFS](../Graphs/Depth%20First%20Search.md) |
| Divide and conquer | [Merge sort](../Sorting%20Algorithms/Merge%20Sort.md), quicksort |
| Trying everything | [Backtracking](Understand%20Backtracking.md) |
| Nested structures | Folders, JSON, expressions |
| Dynamic programming | Memoization |

For a simple loop from 1 to n, a loop is better. Recursion is worth it when the problem itself is **branched** or nested.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Base case missing or never reached | Stack overflow |
| Problem doesn't become smaller | The same |
| Forgetting `return` before the call | The result is lost |
| Passing large objects by value | Every call copies |
| Following every level in your head | Confusion. Trust the smaller call |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy |
| 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy |
| 24 | [Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | Medium |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium |
| 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium |
| 779 | [K-th Symbol in Grammar](https://leetcode.com/problems/k-th-symbol-in-grammar/) | Medium |
| 1823 | [Find the Winner of the Circular Game](https://leetcode.com/problems/find-the-winner-of-the-circular-game/) | Medium |

---

## Key Takeaways

- Base case + smaller problem + trust.

- Before the call: on the way down. After the call: on the way back.

- Time = nodes of the recursion tree × work. Memory = depth.

- Repeated equal calls are a signal for dynamic programming.

---

## Test yourself

<details>
<summary>1. Which two parts does every recursion need?</summary>

A base case, and a step that makes the problem smaller.
</details>

<details>
<summary>2. How much memory does a recursion of depth n need?</summary>

At least O(n) for the stack frames.
</details>

<details>
<summary>3. Why is naive Fibonacci so slow?</summary>

The same values are calculated again and again. The number of calls grows exponentially.
</details>

<details>
<summary>4. What is a tail recursion?</summary>

The recursive call is the last action of the function, so that nothing remains to be done afterwards.
</details>

<details>
<summary>5. Why must <code>power(x, n/2)</code> be stored in a variable?</summary>

Two calls would calculate the same thing twice, and O(log n) would become O(n).
</details>

<details>
<summary>6. How do you check a recursion without following all levels?</summary>

Check the base case and one step, assuming that the smaller call is correct. This is induction.
</details>

---

[← Prev: Bucket Sort](../Sorting%20Algorithms/Bucket%20Sort.md) · [Subject index](../README.md) · [Next: Understand Backtracking →](Understand%20Backtracking.md)
