# Radix Sort

> **TL;DR:** Sorts numbers **digit by digit**, starting with the **last** one, each time with a **stable** counting sort. After the first digit (the most important one) has had its turn, everything is sorted. **O(d · (n + b))** with d digits and base b. For 32-bit integers and base 256, that is only 4 passes. Without stability in every pass, it doesn't work.

---

## 1. The Idea

In the past, punched cards were sorted by machines: first by the units digit, stack the piles, then by the tens digit, stack again, then by the hundreds digit. In the end, everything was in order. It seems strange to begin with the *least* important digit, but that's exactly the trick.

![Three passes: units, tens, hundreds](diagrams/radix-sort.svg)

<sub>Editable source: [`radix-sort.drawio`](diagrams/radix-sort.drawio)</sub>

---

## 2. Going Through It

{170, 45, 75, 90, 802, 24, 2, 66}:

| Sorted by | Order afterwards |
|---|---|
| Units | 170, 90, 802, 2, 24, 45, 75, 66 |
| Tens | 802, 2, 24, 45, 66, 170, 75, 90 |
| Hundreds | 2, 24, 45, 66, 75, 90, 170, 802 |

**Why does it work?** Look at 170 and 75 in the second pass: both have a 7 in the tens place. The order from the first pass (170 before 75, because 0 < 5) must be **kept**. That's exactly what *stable* means. After pass i, the numbers are sorted by their last i digits.

---

## 3. The Code

```cpp
void sortByDigit(vector<int>& a, long long place) {             // place = 1, 10, 100 ...
    int count[10] = {0};
    vector<int> out(a.size());
    for (int x : a) count[x / place % 10]++;
    for (int d = 1; d < 10; d++) count[d] += count[d - 1];
    for (int i = (int)a.size() - 1; i >= 0; i--)                // from the back: stable
        out[--count[a[i] / place % 10]] = a[i];
    a = out;
}
void radixSort(vector<int>& a) {                                // numbers >= 0
    if (a.empty()) return;
    int largest = *max_element(a.begin(), a.end());
    for (long long place = 1; largest / place > 0; place *= 10) sortByDigit(a, place);
}
```

```cpp
vector<int> a = {170, 45, 75, 90, 802, 24, 2, 66};
for (int place : {1, 10, 100}) {
    sortByDigit(a, place);
    for (int x : a) cout << x << " ";
    cout << "\n";
}
```

```text
170 90 802 2 24 45 75 66 
802 2 24 45 66 170 75 90 
2 24 45 66 75 90 170 802
```

---

## 4. Base 256: Bytes Instead of Digits

Computers calculate in base 2. If you take 8 bits as one "digit", an `int` has only 4 digits, and shifting is faster than dividing. Negative numbers can be handled by flipping the sign bit:

```cpp
void radixSort256(vector<int>& a) {
    vector<int> out(a.size());
    for (int shift = 0; shift < 32; shift += 8) {
        int count[256] = {0};
        auto digit = [&](int x) { return ((unsigned)x ^ 0x80000000u) >> shift & 255; };
        for (int x : a) count[digit(x)]++;
        for (int d = 1; d < 256; d++) count[d] += count[d - 1];
        for (int i = (int)a.size() - 1; i >= 0; i--) out[--count[digit(a[i])]] = a[i];
        swap(a, out);
    }
}
```

**Why does XOR help?** In two's complement, negative numbers have a 1 at the very front and would come after the positive ones. After flipping this bit, the order is right.

---

## 5. Complexity

**O(d · (n + b))** time and O(n + b) memory.

| Base b | Passes for 32 bits | Counters |
|--:|--:|--:|
| 10 | 10 | 10 |
| 256 | **4** | 256 |
| 65,536 | 2 | 65,536 |

A larger base means fewer passes but more counters, which at some point no longer fit into the CPU cache. 256 is a common compromise.

**Is it faster than O(n log n)?** For n = 10⁷ integers, log₂ n is about 23. Four passes are clearly less. But each pass writes all over the memory, so `sort()` remains better for small n.

---

## 6. LSD and MSD

| | LSD (last digit first) | MSD (first digit first) |
|---|---|---|
| Procedure | All elements in every pass | Divide by the first digit, then each group separately |
| Suited to | Numbers of the same length | Strings of different lengths |
| Can stop early | No | Yes, if a group has only one element |
| Must be stable | **Yes** | Not between the groups |

For words, MSD corresponds to the way you would look something up in a dictionary.

---

## 7. Comparison of the Three Without Comparisons

| | [Counting](Counting%20Sort.md) | Radix | [Bucket](Bucket%20Sort.md) |
|---|---|---|---|
| Looks at | The whole value | One digit at a time | The range of the value |
| Suitable for | Small range | Integers, fixed-length strings | Evenly distributed decimals |
| Time | O(n + k) | O(d(n + b)) | O(n) on average |

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Unstable sorting per digit | Wrong result |
| Starting LSD with the most important digit | Wrong result |
| `int place` | Overflow at place = 10¹⁰ |
| Forgetting negative numbers | They end up in the wrong place |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 164 | [Maximum Gap](https://leetcode.com/problems/maximum-gap/) | Medium |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | Medium |

*Maximum Gap* requires linear time and is the classic application.

---

## Key Takeaways

- Digit by digit, last digit first, stable each time.

- After pass i, the last i digits are sorted.

- O(d · (n + b)). With base 256, an `int` needs 4 passes.

- Negative numbers: flip the sign bit.

---

## Test yourself

<details>
<summary>1. Why does LSD radix sort begin with the last digit?</summary>

Later passes by more important digits keep the order of the previous ones, so in the end the most important digit decides, and in case of a tie the previous ones.
</details>

<details>
<summary>2. Why must the sorting per digit be stable?</summary>

Otherwise, for equal digits, the order obtained in earlier passes would be lost.
</details>

<details>
<summary>3. How many passes does a 32-bit integer need with base 256?</summary>

Four, one for each byte.
</details>

<details>
<summary>4. When is MSD the better choice?</summary>

For strings of different lengths, or when groups become small early.
</details>

<details>
<summary>5. What is the complexity for n numbers with d digits in base b?</summary>

O(d · (n + b)).
</details>

---

[← Prev: Counting Sort](Counting%20Sort.md) · [Subject index](../README.md) · [Next: Bucket Sort →](Bucket%20Sort.md)
