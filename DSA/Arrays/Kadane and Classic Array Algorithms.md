# Kadane and Classic Array Algorithms

> **TL;DR:** Some array algorithms are so famous that interviewers expect you to know them. **Kadane:** maximum subarray sum in O(n). **Boyer–Moore:** majority element with O(1) memory. **Next permutation**, **rotation by reversing**, **cyclic sort** and **the matrix as its own memory**. Behind each of them there is an idea that also helps elsewhere.

---

## 1. Kadane: Largest Sum of a Contiguous Part

*{−2, 1, −3, 4, −1, 2, 1, −5, 4}: which part has the largest sum?*

At each element, there are only **two possibilities**: continue the previous part, or start anew here. You start anew if what you have brought along is negative, because it only does harm.

> best sum ending here = max(x, best sum ending at the previous one + x)

```cpp
int maxSubarray(const vector<int>& a) {
    int here = a[0], best = a[0];
    for (int i = 1; i < a.size(); i++) {
        here = max(a[i], here + a[i]);          // start anew or continue
        best = max(best, here);
    }
    return best;
}
```

```cpp
cout << maxSubarray({-2, 1, -3, 4, -1, 2, 1, -5, 4}) << " " << maxSubarray({-3, -1, -2}) << "\n";
```

```text
6 -1
```

![At each element: continue or start anew](diagrams/kadane.svg)

<sub>Editable source: [`kadane.drawio`](diagrams/kadane.drawio)</sub>

**Begin with `a[0]` and not with 0.** Otherwise the result for only negative numbers would be 0, although an empty part usually isn't allowed.

This is a small [dynamic program](../Dynamic%20Programming/Introduction%20to%20DP.md) whose table consists of only one variable.

### Variations

**Which part is it?** Remember the start when you begin anew, and copy it when `best` improves.

**Largest product:** a negative number turns the smallest product into the largest. So keep both:

```cpp
int maxProduct(const vector<int>& a) {
    int high = a[0], low = a[0], best = a[0];
    for (int i = 1; i < a.size(); i++) {
        if (a[i] < 0) swap(high, low);
        high = max(a[i], high * a[i]);
        low  = min(a[i], low * a[i]);
        best = max(best, high);
    }
    return best;
}
```

**Circular array:** either the best part doesn't cross the end (normal Kadane), or it does. Then the part that is *left out* is contiguous and has the **smallest** sum: total − minimum.

```cpp
int maxCircular(const vector<int>& a) {
    int total = 0, maxHere = 0, minHere = 0, best = INT_MIN, worst = INT_MAX;
    for (int x : a) {
        maxHere = max(x, maxHere + x);  best = max(best, maxHere);
        minHere = min(x, minHere + x);  worst = min(worst, minHere);
        total += x;
    }
    if (best < 0) return best;                  // all negative: don't leave out everything
    return max(best, total - worst);
}
```

**Best Time to Buy and Sell Stock** is related: remember the lowest price so far, and check the profit each day.

---

## 2. Boyer–Moore: the Majority

*One element appears in more than half of the positions. Find it without additional memory.*

Imagine an election in which each supporter of the candidate and one opponent leave the room together. If the candidate has more than half of the votes, somebody of theirs is left over at the end.

```cpp
int majority(const vector<int>& a) {
    int candidate = 0, votes = 0;
    for (int x : a) {
        if (votes == 0) candidate = x;
        votes += (x == candidate) ? 1 : -1;
    }
    return candidate;                       // if a majority isn't guaranteed: count again
}
```

![Different votes cancel each other out](diagrams/boyer-moore.svg)

<sub>Editable source: [`boyer-moore.drawio`](diagrams/boyer-moore.drawio)</sub>

**Important:** if it isn't certain that there is a majority, you must check the candidate in a second pass. For {1, 2, 3}, the algorithm returns 3.

---

## 3. Next Permutation

*The next larger arrangement of the digits.* From 1 3 5 4 2 to 1 4 2 3 5:

1. From the right, look for the first number that is **smaller than its right neighbour**: 3. (To its right, everything is falling, so nothing more can be increased there.)
2. From the right, look for the first **larger** one: 4. Swap: 1 4 5 3 2.
3. **Reverse** everything to the right of the position: 1 4 2 3 5.

```cpp
void nextPermutation(vector<int>& a) {
    int i = (int)a.size() - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;
    if (i >= 0) {
        int j = (int)a.size() - 1;
        while (a[j] <= a[i]) j--;
        swap(a[i], a[j]);
    }
    reverse(a.begin() + i + 1, a.end());                 // i = -1: everything, start again
}
```

---

## 4. Rotate by Reversing

*Move everything k places to the right, without a second array.* Reverse three times:

```text
1 2 3 4 5 6 7        k = 3
7 6 5 4 3 2 1        everything
5 6 7 4 3 2 1        the first k
5 6 7 1 2 3 4        the rest
```

```cpp
void rotateRight(vector<int>& a, int k) {
    k %= a.size();                                       // k can be larger than n
    reverse(a.begin(), a.end());
    reverse(a.begin(), a.begin() + k);
    reverse(a.begin() + k, a.end());
}
```

---

## 5. The Array as Its Own Hash Table

*Find the smallest missing positive number in O(n) with O(1) memory.* The answer lies between 1 and n + 1. So put each number x where it belongs, at index x − 1 (**cyclic sort**):

```cpp
int firstMissingPositive(vector<int> a) {
    int n = a.size();
    for (int i = 0; i < n; i++)
        while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] != a[i])
            swap(a[i], a[a[i] - 1]);
    for (int i = 0; i < n; i++)
        if (a[i] != i + 1) return i + 1;
    return n + 1;
}
```

It is O(n) in spite of the inner loop, because each swap puts at least one number in its final place.

---

## 6. Matrices

**Rotate by 90°:** transpose (mirror at the diagonal), then reverse each row.

![Transpose and then reverse each row](diagrams/matrix-rotate.svg)

<sub>Editable source: [`matrix-rotate.drawio`](diagrams/matrix-rotate.drawio)</sub>

```cpp
void rotateMatrix(vector<vector<int>>& m) {
    int n = m.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) swap(m[i][j], m[j][i]);
    for (auto& row : m) reverse(row.begin(), row.end());
}
```

**Spiral:** four borders that move inwards:

```cpp
vector<int> spiral(const vector<vector<int>>& m) {
    int top = 0, bottom = (int)m.size() - 1, left = 0, right = (int)m[0].size() - 1;
    vector<int> out;
    while (top <= bottom && left <= right) {
        for (int j = left; j <= right; j++) out.push_back(m[top][j]);
        top++;
        for (int i = top; i <= bottom; i++) out.push_back(m[i][right]);
        right--;
        if (top <= bottom) {                                       // is there still a row?
            for (int j = right; j >= left; j--) out.push_back(m[bottom][j]);
            bottom--;
        }
        if (left <= right) {                                       // is there still a column?
            for (int i = bottom; i >= top; i--) out.push_back(m[i][left]);
            left++;
        }
    }
    return out;
}
```

**Set matrix zeroes:** use the first row and the first column as notes for which rows and columns have to be cleared. This needs no additional memory.

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy |
| 31 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium |
| 189 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium |
| 229 | [Majority Element II](https://leetcode.com/problems/majority-element-ii/) | Medium |
| 442 | [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | Medium |
| 918 | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium |
| 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard |

---

## Key Takeaways

- Kadane: a negative past is thrown away.

- Boyer–Moore: different votes cancel each other out. Check the candidate if necessary.

- Next permutation: find the drop, swap, reverse the rest.

- Three reversals rotate an array.

- If the values lie between 1 and n, the array can be its own hash table.

---

## Test yourself

<details>
<summary>1. What does Kadane decide at each element?</summary>

Whether to continue the previous part or to start anew. It starts anew if the previous sum is negative.
</details>

<details>
<summary>2. Why do you need the smallest product too for the maximum product?</summary>

Multiplied by a negative number, the smallest product becomes the largest.
</details>

<details>
<summary>3. When does Boyer–Moore need a second pass?</summary>

When it isn't guaranteed that there is a majority.
</details>

<details>
<summary>4. How do you rotate an array by k places with O(1) memory?</summary>

Reverse everything, then the first k elements, then the rest.
</details>

<details>
<summary>5. Why is the smallest missing positive number at most n + 1?</summary>

With n positions, at best the numbers from 1 to n can be there.
</details>

---

[← Prev: Difference Array](Difference%20Array.md) · [Subject index](../README.md) · [Next: How to solve Array problems based on these patterns →](How%20to%20solve%20Array%20problems%20based%20on%20these%20patterns.md)
