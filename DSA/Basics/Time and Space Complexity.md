# Time and Space Complexity

> **TL;DR:** Complexity describes how the running time or memory **grows** with the input size *n*, not how many seconds it takes. **Big-O** gives an upper bound and ignores constants and smaller terms. In a contest or interview, the limits tell you which complexity is needed: with n = 10⁵, an O(n²) solution is too slow, and O(n log n) is fine.

---

## 1. Why Not Simply Measure the Time?

Asha's program needs 2 seconds, Ben's needs 3. Is Asha's better? Perhaps she only has the faster laptop. And what happens if the input is ten times as large?

So we don't count seconds but **steps**, and we ask how the number of steps grows:

```cpp
bool hasDuplicateSlow(const vector<int>& a) {              // compares all pairs
    for (int i = 0; i < a.size(); i++)
        for (int j = i + 1; j < a.size(); j++)
            if (a[i] == a[j]) return true;
    return false;
}

bool hasDuplicateFast(const vector<int>& a) {              // remembers what it has seen
    unordered_set<int> seen;
    for (int x : a)
        if (!seen.insert(x).second) return true;
    return false;
}
```

| n | Pairs: n(n−1)/2 | One pass: n |
|--:|--:|--:|
| 10 | 45 | 10 |
| 1,000 | 499,500 | 1,000 |
| 100,000 | 4,999,950,000 | 100,000 |

With 100,000 elements, the first version needs several seconds and the second one a few milliseconds. No faster laptop can make up for that.

![How the number of steps grows for the common complexities](diagrams/growth-rates.svg)

<sub>Editable source: [`growth-rates.drawio`](diagrams/growth-rates.drawio)</sub>

---

## 2. Big-O

> f(n) = **O(g(n))** means: from some point on, f(n) is at most a constant times g(n).

Two simplifications follow from this:

- **Constants don't count.** 3n + 20 is O(n).
- **Only the fastest-growing term counts.** n² + 100n is O(n²).

| Symbol | Meaning | Read as |
|---|---|---|
| **O** | Upper bound | "grows at most like" |
| **Ω** | Lower bound | "grows at least like" |
| **Θ** | Both | "grows exactly like" |

In interviews, people say O and usually mean the tightest bound, so strictly speaking Θ.

**Best, average and worst case** are something else. They describe *which input* we look at. Linear search needs 1 step at best, n/2 on average, and n in the worst case. Each of these cases has its own O, Ω and Θ.

---

## 3. The Common Complexities

| Complexity | Name | Typical example | n = 10⁶ |
|---|---|---|---|
| O(1) | Constant | Array access, hash lookup (average) | 1 |
| O(log n) | Logarithmic | Binary search | 20 |
| O(n) | Linear | One loop | 10⁶ |
| O(n log n) | Linearithmic | Sorting | 2 · 10⁷ |
| O(n²) | Quadratic | Two nested loops | 10¹²: too slow |
| O(2ⁿ) | Exponential | All subsets | Impossible |
| O(n!) | Factorial | All permutations | Impossible |

**Why is halving logarithmic?** From 1,000,000 you reach 1 after about 20 halvings, because 2²⁰ ≈ 1,000,000. The base of the logarithm doesn't matter, as it is only a constant factor.

---

## 4. Reading the Complexity from Code

| Pattern | Complexity |
|---|---|
| One loop up to n | O(n) |
| Two loops **one after the other** | O(n + m) |
| Two loops **nested** | O(n · m) |
| `for (i = 1; i < n; i *= 2)` | O(log n) |
| Loop up to n, inside it halving | O(n log n) |
| `for i, for j < i` | n(n−1)/2 → O(n²) |

**The trap: nested doesn't always mean quadratic.** In this loop, `l` only ever moves forward:

```cpp
int l = 0;
for (int r = 0; r < n; r++) {
    while (/* window too large */) l++;        // over the whole run at most n times
}
```

`r` takes n steps, and `l` takes at most n steps **in total**. So this is O(n) and not O(n²). Don't ask "how often does the inner loop run per round?" but "how often does it run altogether?".

This way of counting is called **amortized** analysis. The best-known example is `push_back`: usually it costs one step, but if the vector is full, all elements are copied into a new one of double size. Spread over many calls, that is still O(1) for each.

---

## 5. Recursion

**Rule of thumb:** number of calls × work per call.

| Recurrence | Meaning | Result | Example |
|---|---|---|---|
| T(n) = T(n−1) + 1 | One call, one smaller | O(n) | Factorial |
| T(n) = T(n/2) + 1 | One call, half | O(log n) | Binary search |
| T(n) = 2T(n/2) + n | Two halves, linear merging | O(n log n) | Merge sort |
| T(n) = 2T(n/2) + 1 | Two halves, constant work | O(n) | Visiting a tree |
| T(n) = 2T(n−1) + 1 | Two calls, each only one smaller | O(2ⁿ) | All subsets |

![Each level of merge sort costs n, and there are log n levels](diagrams/merge-recursion-cost.svg)

<sub>Editable source: [`merge-recursion-cost.drawio`](diagrams/merge-recursion-cost.drawio)</sub>

**Master theorem** for T(n) = a·T(n/b) + n^d. Compare d with log_b a:

- d larger → O(n^d), because the work at the top dominates
- equal → O(n^d · log n), because every level costs the same
- d smaller → O(n^(log_b a)), because the many small calls dominate

---

## 6. Space

Count the **additional** memory, not the input itself:

- A few variables: O(1)
- A copy, a hash table: O(n)
- **Recursion:** each open call occupies space on the stack. A recursion with depth n needs O(n), even if you don't create any array. This is often forgotten.

---

## 7. What Do the Limits Tell You?

A computer manages roughly 10⁸ simple steps per second. This allows you to read the required complexity from the task:

| n up to | Sufficient | Typical technique |
|--:|---|---|
| 10–12 | O(n!) | Permutations |
| 20–25 | O(2ⁿ) | Subsets, bitmasks |
| 500 | O(n³) | Floyd–Warshall, partition DP |
| 5,000 | O(n²) | 2D DP, all pairs |
| 10⁵–10⁶ | O(n log n) | Sorting, heap, binary search |
| 10⁷–10⁸ | O(n) | Two pointers, prefix sums |
| 10¹⁸ | O(log n) | Binary search, fast exponentiation |

This is one of the most useful tables of all. If you read "n ≤ 20", think of subsets. If you read "n ≤ 10⁵", forget the double loop.

---

## Common Mistakes

| Mistake | Correct |
|---|---|
| "Two loops, so O(n²)" | Only if they are nested and both start anew each time |
| Forgetting hidden costs | `s.substr()`, `find` in a vector and copying a vector are O(n) |
| Passing a vector by value in a recursion | It is copied with every call. Use `const vector<int>&` |
| "Hash table: always O(1)" | On average. In the worst case O(n) |
| Not mentioning the stack | Recursion of depth n needs O(n) space |

---

## Key Takeaways

- Complexity describes growth, not seconds.

- Constants and smaller terms are dropped.

- Ask how often a loop runs in total. Two pointers are linear.

- Recursion: number of calls × work per call, plus the stack.

- The limits of the task tell you which complexity you need.

---

## Test yourself

<details>
<summary>1. What is the complexity of 5n² + 3n + 100?</summary>

O(n²). Constants and smaller terms don't count.
</details>

<details>
<summary>2. A loop doubles <code>i</code> until it reaches n. How often does it run?</summary>

About log₂ n times, so O(log n).
</details>

<details>
<summary>3. What does amortized O(1) mean for <code>push_back</code>?</summary>

A single call can be expensive (copying), but the average over many calls is constant.
</details>

<details>
<summary>4. What is the difference between the worst case and Big-O?</summary>

The worst case is about which input is considered. Big-O is an upper bound for the growth and can be given for every case.
</details>

<details>
<summary>5. n ≤ 100,000. Is an O(n²) solution fast enough?</summary>

No, that would be 10¹⁰ steps. You need about O(n log n).
</details>

<details>
<summary>6. A recursion has depth n and creates no arrays. How much additional space does it need?</summary>

O(n) for the call stack.
</details>

---

[Subject index](../README.md) · [Next: CPP STL for Interviews →](CPP%20STL%20for%20Interviews.md)
