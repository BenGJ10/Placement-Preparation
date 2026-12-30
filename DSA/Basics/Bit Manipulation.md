# Bit Manipulation

> **TL;DR:** Numbers are rows of bits, and some problems become surprisingly short when you work with the bits directly. The most important tools: **`x & 1`** (odd?), **`x & (x - 1)`** (delete the lowest 1), **`x ^ x = 0`** (pairs cancel each other out) and **`1 << i`** (mask for bit i). A bitmask can represent a set of up to about 20 elements in a single `int`.

---

## 1. Binary Numbers

13 = 8 + 4 + 1 = 1101₂. The rightmost bit is number 0.

| Operator | Result is 1 if | 12 (1100) and 10 (1010) |
|---|---|---|
| `&` AND | Both are 1 | 1000 = 8 |
| `\|` OR | At least one is 1 | 1110 = 14 |
| `^` XOR | They differ | 0110 = 6 |
| `~` NOT | Inverts every bit | `~x` = −x − 1 |
| `<< k` | Shifts left | x · 2ᵏ |
| `>> k` | Shifts right | x / 2ᵏ |

Negative numbers are stored in **two's complement**: invert all bits and add 1. That's why −1 consists only of ones.

---

## 2. Working with a Single Bit

![Checking, setting, clearing and toggling a bit with a mask](diagrams/bit-masks.svg)

<sub>Editable source: [`bit-masks.drawio`](diagrams/bit-masks.drawio)</sub>

```cpp
bool isSet(int x, int i)  { return x >> i & 1; }
int  setBit(int x, int i) { return x | (1 << i); }
int  clearBit(int x, int i) { return x & ~(1 << i); }
int  toggleBit(int x, int i) { return x ^ (1 << i); }
```

**Mind the brackets.** `x & 1 == 0` is read as `x & (1 == 0)`, since comparisons bind more strongly than `&`. Write `(x & 1) == 0`.

---

## 3. The Trick x & (x − 1)

Subtracting 1 turns the lowest 1 into 0, and all zeros to its right into ones:

```text
x         = 1 0 1 1 0 0
x - 1     = 1 0 1 0 1 1
x & (x-1) = 1 0 1 0 0 0      the lowest 1 has disappeared
```

Two classic problems follow directly from this:

```cpp
bool isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;          // exactly one 1
}

int countOnes(unsigned n) {                      // Kernighan: as many rounds as there are ones
    int count = 0;
    while (n) { n &= n - 1; count++; }
    return count;
}
```

In C++, there are finished functions: `__builtin_popcount(x)` counts ones, and `__builtin_ctz(x)` counts the zeros at the end. The value of the lowest 1 is `x & -x`, which is needed for the [Fenwick tree](../Trees/Segment%20Tree%20and%20Fenwick%20Tree.md).

**All numbers from 0 to n at once:** `bits[i] = bits[i >> 1] + (i & 1)`. The number *i* has as many ones as i/2, plus its last bit.

---

## 4. XOR: What Appears Twice Disappears

XOR has three properties that make many problems trivial:

- a ^ a = 0
- a ^ 0 = a
- The order doesn't matter.

**"Every number appears twice, only one appears once. Find it, with O(1) memory."**

```cpp
int singleNumber(const vector<int>& a) {
    int x = 0;
    for (int v : a) x ^= v;                      // pairs cancel each other out
    return x;
}
```

![All pairs cancel, and the single number remains](diagrams/xor-pairs.svg)

<sub>Editable source: [`xor-pairs.drawio`](diagrams/xor-pairs.drawio)</sub>

**The harder version: two numbers appear once.** XOR of everything gives p ^ q, which isn't 0, because they differ. Take any bit in which they differ, and use it to divide all numbers into two groups. p and q end up in different groups, and all pairs stay together:

```cpp
pair<int,int> twoSingles(const vector<int>& a) {
    unsigned x = 0;
    for (int v : a) x ^= v;                      // p ^ q
    unsigned bit = x & -x;                       // lowest bit in which p and q differ
    int p = 0, q = 0;
    for (int v : a) (v & bit ? p : q) ^= v;
    return {min(p, q), max(p, q)};
}
```

```cpp
cout << singleNumber({4, 1, 2, 1, 2}) << "\n";
auto [p, q] = twoSingles({1, 2, 1, 3, 2, 5});
cout << p << " " << q << "\n";
```

```text
4
3 5
```

**The missing number** from 0 to n works in the same way: XOR all indices and all values.

---

## 5. A Bitmask Is a Set

With three elements {a, b, c}, each subset is a number from 0 to 7. Bit *i* says whether element *i* is included.

```cpp
vector<vector<int>> allSubsets(const vector<int>& a) {
    int n = a.size();
    vector<vector<int>> result;
    for (int mask = 0; mask < (1 << n); mask++) {
        vector<int> subset;
        for (int i = 0; i < n; i++)
            if (mask >> i & 1) subset.push_back(a[i]);
        result.push_back(subset);
    }
    return result;
}
```

| Set operation | With masks |
|---|---|
| Add *i* | `mask \| (1 << i)` |
| Contains *i*? | `mask >> i & 1` |
| Union, intersection | `a \| b`, `a & b` |
| All *n* elements | `(1 << n) - 1` |
| Size | `__builtin_popcount(mask)` |

This needs O(2ⁿ · n) time, so it is suitable for n up to about 20. It is the basis of [bitmask DP](../Dynamic%20Programming/DP%20on%20Trees%20and%20Bitmasks.md).

---

## 6. Fast Exponentiation

x¹³ = x⁸ · x⁴ · x¹, because 13 = 1101₂. So you square step by step and multiply only where there is a 1:

```cpp
long long power(long long x, long long n, long long mod) {
    long long result = 1 % mod;
    x %= mod;
    while (n > 0) {
        if (n & 1) result = result * x % mod;
        x = x * x % mod;
        n >>= 1;
    }
    return result;
}
```

Only O(log n) multiplications: for n = 10¹⁸, about 60 rounds.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `1 << 40` | `1LL << 40`: an `int` has only 32 bits |
| `if (x & 1 == 0)` | `if ((x & 1) == 0)` |
| Shifting negative numbers | Use `unsigned` |
| Testing for a power of two without `n > 0` | 0 would pass the test |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy |
| 231 | [Power of Two](https://leetcode.com/problems/power-of-two/) | Easy |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | Medium |
| 260 | [Single Number III](https://leetcode.com/problems/single-number-iii/) | Medium |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium |
| 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium |

---

## Key Takeaways

- `x & (x - 1)` deletes the lowest 1.

- XOR: equal numbers cancel each other out.

- A mask describes a subset. 2ⁿ masks are possible for n ≤ 20.

- Put bit operations in brackets when you compare.

---

## Test yourself

<details>
<summary>1. How do you check whether a number is a power of two?</summary>

`n > 0 && (n & (n - 1)) == 0`. It has exactly one 1.
</details>

<details>
<summary>2. Why does XOR find the number that appears only once?</summary>

Equal numbers give 0, and the order doesn't matter. All pairs disappear.
</details>

<details>
<summary>3. What does <code>x &amp; -x</code> return?</summary>

The value of the lowest 1 in x, for example 4 for 12 (1100).
</details>

<details>
<summary>4. How many subsets do 20 elements have, and can you try them all?</summary>

2²⁰, about one million. Yes, that's easily possible.
</details>

<details>
<summary>5. What is the complexity of fast exponentiation?</summary>

O(log n), because the exponent is halved in each round.
</details>

---

[← Prev: CPP STL for Interviews](CPP%20STL%20for%20Interviews.md) · [Subject index](../README.md) · [Next: Two Pointers Patterns →](../Arrays/Two%20Pointers%20Patterns.md)
