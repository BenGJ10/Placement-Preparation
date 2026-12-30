# Two Pointers Patterns

> **TL;DR:** Two indices move through an array in a coordinated way and replace a double loop: O(n) instead of O(n²). There are three basic forms: **towards each other** (sorted array, palindrome), **in the same direction** (read and write pointer) and **fast and slow** (linked list). It works whenever each step can safely **rule out** something.

---

## 1. The Problem

*Given a sorted array, find two numbers with the sum 14.*

Trying all pairs is O(n²). But the array is **sorted**, and this information is worth something. Look at the smallest and the largest number:

| l | r | Sum | Conclusion |
|:-:|:-:|--:|---|
| 1 | 11 | 12 | Too small. The 1 already has the largest possible partner, so it can never work: `l++` |
| 3 | 11 | 14 | Found |

![The two pointers move towards each other](diagrams/two-pointers-sum.svg)

<sub>Editable source: [`two-pointers-sum.drawio`](diagrams/two-pointers-sum.drawio)</sub>

```cpp
pair<int,int> twoSumSorted(const vector<int>& a, int target) {
    int l = 0, r = (int)a.size() - 1;
    while (l < r) {
        int sum = a[l] + a[r];
        if (sum == target) return {l, r};
        if (sum < target) l++;                 // a[l] is too small for every partner
        else r--;                              // a[r] is too large for every partner
    }
    return {-1, -1};
}
```

```cpp
auto [l, r] = twoSumSorted({1, 3, 4, 6, 8, 11}, 14);
cout << l << " " << r << "\n";
```

```text
1 5
```

**Why isn't anything missed?** Each step throws away one element, and only if it is certain that it can't be part of a solution. This argument is what interviewers want to hear.

---

## 2. Towards Each Other: More Examples

### Container with the most water

Two lines hold water up to the height of the **shorter** one. If you move the taller one inwards, the width decreases and the height can't increase. So always move the **shorter** one:

```cpp
int maxArea(const vector<int>& h) {
    int l = 0, r = (int)h.size() - 1, best = 0;
    while (l < r) {
        best = max(best, (r - l) * min(h[l], h[r]));
        if (h[l] < h[r]) l++; else r--;
    }
    return best;
}
```

### Trapping rain water

How much water remains between the bars? Above each bar, the water stands as high as the smaller of the two highest walls to its left and right. If the left maximum is smaller, it alone decides, whatever comes further to the right:

![The water above each bar is limited by the lower wall](diagrams/trapping-rain-water.svg)

<sub>Editable source: [`trapping-rain-water.drawio`](diagrams/trapping-rain-water.drawio)</sub>

```cpp
int trap(const vector<int>& h) {
    int l = 0, r = (int)h.size() - 1, leftMax = 0, rightMax = 0, water = 0;
    while (l < r) {
        if (h[l] < h[r]) {
            leftMax = max(leftMax, h[l]);
            water += leftMax - h[l++];
        } else {
            rightMax = max(rightMax, h[r]);
            water += rightMax - h[r--];
        }
    }
    return water;
}
```

### Palindrome

```cpp
bool isPalindrome(const string& s) {
    int l = 0, r = (int)s.size() - 1;
    while (l < r) {
        if (!isalnum((unsigned char)s[l])) l++;                // skip spaces and punctuation
        else if (!isalnum((unsigned char)s[r])) r--;
        else if (tolower(s[l++]) != tolower(s[r--])) return false;
    }
    return true;
}
```

---

## 3. Sort First: 3Sum

*Find all triples with the sum 0, without duplicates.* Fix the first number and solve "two sum" for the rest. This gives O(n²) instead of O(n³):

```cpp
vector<vector<int>> threeSum(vector<int> a) {
    sort(a.begin(), a.end());
    vector<vector<int>> result;
    int n = a.size();
    for (int i = 0; i < n - 2; i++) {
        if (a[i] > 0) break;                                   // three positive numbers: never 0
        if (i > 0 && a[i] == a[i - 1]) continue;               // same first number: skip
        int l = i + 1, r = n - 1;
        while (l < r) {
            int sum = a[i] + a[l] + a[r];
            if (sum < 0) l++;
            else if (sum > 0) r--;
            else {
                result.push_back({a[i], a[l], a[r]});
                while (l < r && a[l] == a[l + 1]) l++;         // skip duplicates
                while (l < r && a[r] == a[r - 1]) r--;
                l++; r--;
            }
        }
    }
    return result;
}
```

```cpp
for (auto& t : threeSum({-1, 0, 1, 2, -1, -4}))
    cout << t[0] << " " << t[1] << " " << t[2] << "\n";
```

```text
-1 -1 2
-1 0 1
```

Most mistakes in this problem come from the duplicates and not from the pointers.

---

## 4. Same Direction: Read and Write

One pointer **reads** everything, the other one marks where the next good element is **written**. This changes an array in place:

![The read pointer runs ahead, the write pointer collects](diagrams/read-write-pointers.svg)

<sub>Editable source: [`read-write-pointers.drawio`](diagrams/read-write-pointers.drawio)</sub>

```cpp
int removeDuplicates(vector<int>& a) {              // sorted array, returns the new length
    int write = 0;
    for (int x : a)
        if (write == 0 || x != a[write - 1]) a[write++] = x;
    return write;
}

void moveZeroes(vector<int>& a) {
    int write = 0;
    for (int read = 0; read < a.size(); read++)
        if (a[read] != 0) swap(a[write++], a[read]);
}
```

The write pointer can never overtake the read pointer, so nothing is overwritten that is still needed.

---

## 5. Three Pointers: the Dutch National Flag

*Sort an array of 0s, 1s and 2s in a single pass.*

```cpp
void sortColors(vector<int>& a) {
    int low = 0, mid = 0, high = (int)a.size() - 1;
    while (mid <= high) {
        if (a[mid] == 0) swap(a[low++], a[mid++]);
        else if (a[mid] == 1) mid++;
        else swap(a[mid], a[high--]);               // don't move mid: the new value is unknown
    }
}
```

At any time: left of `low` there are only 0s, between `low` and `mid` only 1s, and right of `high` only 2s. The area in between hasn't been looked at. **Why isn't `mid` increased in the last case?** What came from the right side hasn't been checked yet. From the left side, only a 1 can come, and that is known.

---

## 6. Two Sorted Arrays

Merge b into a, where a has enough space at the end. From the front, you would overwrite values. **From the back**, there is always free space:

```cpp
void mergeInto(vector<int>& a, int m, const vector<int>& b) {
    int i = m - 1, j = (int)b.size() - 1, k = m + (int)b.size() - 1;
    while (j >= 0)
        a[k--] = (i >= 0 && a[i] > b[j]) ? a[i--] : b[j--];
}
```

---

## 7. How Do I Recognize It?

| Sign | Form |
|---|---|
| Sorted array, pair or triple | Towards each other |
| Palindrome, reverse | Towards each other |
| "In place", "without additional memory" | Read and write |
| Linked list: middle, cycle | [Fast and slow](../Linked%20Lists/Overview%20of%20Linked%20Lists.md) |
| Contiguous subarray with a condition | [Sliding window](Sliding%20Window%20Patterns.md) |

If the array isn't sorted and you need the original **indices** (as in the original Two Sum), sorting doesn't help. Then use a [hash map](../Strings%20and%20Hashing/Hashing.md).

---

## Common Mistakes

| Mistake | Consequence |
|---|---|
| Forgetting to sort | The reasoning "too small for everybody" is wrong |
| `l <= r` instead of `l < r` for pairs | An element is combined with itself |
| Skipping duplicates only once | Repeated triples |
| Sum of large numbers in an `int` | Overflow |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy |
| 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | Medium |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard |

---

## Key Takeaways

- Two pointers turn O(n²) into O(n), because every step safely rules something out.

- Towards each other: sorted data. Same direction: change in place.

- With 3Sum: sort, fix one, two pointers for the rest, skip duplicates.

- Always be able to explain why a pointer may move.

---

## Test yourself

<details>
<summary>1. Why may you increase <code>l</code> if the sum is too small?</summary>

`a[r]` is the largest remaining partner. If even that isn't enough, `a[l]` can't be part of any solution.
</details>

<details>
<summary>2. Which line do you move in "container with most water", and why?</summary>

The shorter one. With the taller one, the width shrinks while the height remains limited by the shorter one.
</details>

<details>
<summary>3. Why isn't <code>mid</code> increased after swapping with <code>high</code> in the Dutch flag?</summary>

The value that came from the right hasn't been examined yet.
</details>

<details>
<summary>4. Why do you merge two sorted arrays from the back?</summary>

The free space is at the end, so no value that is still needed is overwritten.
</details>

<details>
<summary>5. What is the complexity of 3Sum with two pointers?</summary>

O(n²) time. Sorting with O(n log n) doesn't matter in comparison.
</details>

---

[← Prev: Bit Manipulation](../Basics/Bit%20Manipulation.md) · [Subject index](../README.md) · [Next: Sliding Window Patterns →](Sliding%20Window%20Patterns.md)
