# Counting Sort

> **TL;DR:** Doesn't compare but **counts** how often each value occurs. From the counts, the position of each element can be calculated directly. **O(n + k)**, where k is the range of values. Ideal for marks, ages or letters. Useless if k is huge. The version with **cumulative counts** is stable and is the building block of radix sort.

---

## 1. The Idea

A teacher has 1,000 answer sheets with marks from 0 to 10. Nobody would compare sheets with each other. You make 11 piles. Then you put the piles on top of each other, finished.

![Count, add up, and place](diagrams/counting-sort.svg)

<sub>Editable source: [`counting-sort.drawio`](diagrams/counting-sort.drawio)</sub>

---

## 2. The Simple Version

If only the numbers themselves are to be sorted, counting is sufficient:

```cpp
void countingSortSimple(vector<int>& a, int maxValue) {
    vector<int> count(maxValue + 1, 0);
    for (int x : a) count[x]++;
    int i = 0;
    for (int value = 0; value <= maxValue; value++)
        while (count[value]-- > 0) a[i++] = value;
}
```

But real data has more than a number: a mark belongs to a **student**. Writing out marks would lose the names. For that, you need the second version.

---

## 3. The Stable Version

**Cumulative counts** say how many elements are smaller than or equal to a value. From this follows the position.

{4, 2, 2, 8, 3, 3, 1}:

| Value | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Count | 0 | 1 | 2 | 2 | 1 | 0 | 0 | 0 | 1 |
| Added up | 0 | 1 | 3 | 5 | 6 | 6 | 6 | 6 | 7 |

"Added up at 3 = 5" means: five elements are ≤ 3. So the **last** 3 belongs at position 5 − 1 = 4.

```cpp
struct Student { string name; int mark; };

vector<Student> countingSort(const vector<Student>& a, int maxMark) {
    vector<int> count(maxMark + 1, 0);
    for (auto& s : a) count[s.mark]++;                             // 1. count
    for (int i = 1; i <= maxMark; i++) count[i] += count[i - 1];   // 2. add up
    vector<Student> result(a.size());
    for (int i = (int)a.size() - 1; i >= 0; i--)                   // 3. place, from the back
        result[--count[a[i].mark]] = a[i];
    return result;
}
```

```cpp
for (auto& s : countingSort({{"Zoya", 7}, {"Asha", 9}, {"Ben", 7}, {"Kiran", 5}}, 10))
    cout << s.name << " " << s.mark << ", ";
cout << "\n";
```

```text
Kiran 5, Zoya 7, Ben 7, Asha 9,
```

Zoya still stands before Ben, as in the input. The method is **stable**.

**Why from the back?** `count[x]` contains the end of the block for x. Whoever is placed first gets the last place. If you go from the back, the last one in the input is also the last one in the output. From the front, equal elements would be reversed.

---

## 4. Negative Numbers

Move everything by the minimum: index = x − min. The range is then max − min + 1.

```cpp
void countingSortRange(vector<int>& a) {
    if (a.empty()) return;
    auto [lo, hi] = minmax_element(a.begin(), a.end());
    int low = *lo;
    vector<int> count(*hi - low + 1, 0);
    for (int x : a) count[x - low]++;
    int i = 0;
    for (int v = 0; v < count.size(); v++)
        while (count[v]-- > 0) a[i++] = v + low;
}
```

---

## 5. Complexity

| | |
|---|---|
| Time | O(n + k) in every case |
| Memory | O(n + k) |
| Stable | Yes (with cumulative counts, from the back) |
| In place | No |

**When is it worth it?** If k is about as large as n or smaller:

| Data | k | Suitable? |
|---|--:|---|
| 10⁶ marks from 0 to 100 | 101 | ✓ Excellent |
| 10⁶ ages | 130 | ✓ |
| 1,000 phone numbers | 10¹⁰ | ✗ 40 GB for the counters |
| Decimal numbers | – | ✗ Can't be used as an index → [bucket sort](Bucket%20Sort.md) |
| Large integers | 2³² | ✗ → [radix sort](Radix%20Sort.md) |

**Why doesn't the n log n limit apply?** It holds for methods that only *compare*. Counting sort uses the value directly as an address, which is additional information.

---

## 6. The Principle Elsewhere

- **Sort Colors:** only three values, so count them (two passes).
- **Characters:** a string can be sorted in O(n) with 26 counters. This helps with [anagrams](../Strings%20and%20Hashing/Hashing.md).
- **H-Index:** citations above n are treated like n, so k = n.
- **Radix sort** uses the stable version for each digit.

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Placing from the front | Not stable. Radix sort then gives wrong results |
| Counter of size `max` instead of `max + 1` | The largest value is outside |
| Negative values as an index | Crash |
| Using it for a huge range | Memory is used up |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 561 | [Array Partition](https://leetcode.com/problems/array-partition/) | Easy |
| 1051 | [Height Checker](https://leetcode.com/problems/height-checker/) | Easy |
| 1122 | [Relative Sort Array](https://leetcode.com/problems/relative-sort-array/) | Easy |
| 1365 | [How Many Numbers Are Smaller Than the Current Number](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/) | Easy |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium |
| 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium |

---

## Key Takeaways

- Count, add up, place. Without a single comparison.

- O(n + k), so only for a small range of values.

- Stable, if you place from the back.

- Negative numbers: move by the minimum.

---

## Test yourself

<details>
<summary>1. What does k mean in O(n + k)?</summary>

The size of the range of possible values.
</details>

<details>
<summary>2. What do the cumulative counts tell you?</summary>

How many elements are smaller than or equal to a value, and therefore where its block ends.
</details>

<details>
<summary>3. Why do you go through the input from the back when placing?</summary>

So that equal elements keep their order. The block of a value is filled from its end.
</details>

<details>
<summary>4. Why is it unsuitable for 1,000 phone numbers?</summary>

The range has ten billion values, so the counter array would be far too large.
</details>

<details>
<summary>5. How can it be faster than O(n log n)?</summary>

It doesn't compare but uses the value as an index. The lower limit only applies to comparison-based methods.
</details>

---

[← Prev: Heap Sort](Heap%20Sort.md) · [Subject index](../README.md) · [Next: Radix Sort →](Radix%20Sort.md)
