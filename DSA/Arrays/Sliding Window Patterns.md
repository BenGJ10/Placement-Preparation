# Sliding Window Patterns

> **TL;DR:** For questions about **contiguous** parts of an array or string. Instead of recalculating every part, you move a window: a new element comes in on the right, and old ones go out on the left. **Fixed** size or **variable** with a condition. Everything is O(n), because each element enters once and leaves at most once. **Requirement:** making the window larger must change the condition only in one direction. With negative numbers, sums don't fulfil this.

---

## 1. Fixed Size

*Largest sum of k neighbouring elements.* If you add up each group separately, that's O(n · k). But two neighbouring windows differ in only two elements:

![One element enters, one leaves](diagrams/fixed-window.svg)

<sub>Editable source: [`fixed-window.drawio`](diagrams/fixed-window.drawio)</sub>

```cpp
int maxSumOfK(const vector<int>& a, int k) {
    int sum = 0, best = INT_MIN;
    for (int r = 0; r < a.size(); r++) {
        sum += a[r];                          // comes in
        if (r >= k) sum -= a[r - k];          // goes out
        if (r >= k - 1) best = max(best, sum);
    }
    return best;
}
```

```cpp
cout << maxSumOfK({2, 1, 5, 1, 3, 2}, 3) << "\n";       // 5 + 1 + 3
```

```text
9
```

---

## 2. Variable Size: the Longest

*Longest substring without repeated characters.* The window grows on the right. If it becomes **invalid**, it shrinks from the left until it is valid again:

```cpp
int longestUnique(const string& s) {
    vector<int> count(256, 0);
    int l = 0, best = 0;
    for (int r = 0; r < s.size(); r++) {
        count[(unsigned char)s[r]]++;
        while (count[(unsigned char)s[r]] > 1)          // invalid: this character appears twice
            count[(unsigned char)s[l++]]--;
        best = max(best, r - l + 1);                    // valid here
    }
    return best;
}
```

![The window for "abcabcbb" step by step](diagrams/variable-window.svg)

<sub>Editable source: [`variable-window.drawio`](diagrams/variable-window.drawio)</sub>

**Why is it O(n) in spite of the loop inside a loop?** `l` moves forward at most n times in the *whole* run.

### The template

```cpp
int l = 0;
for (int r = 0; r < n; r++) {
    add(a[r]);
    while (window is invalid) remove(a[l++]);
    update the answer with [l..r];            // LONGEST: here, after repairing
}
```

### With at most k different characters

Only the condition changes:

```cpp
int longestWithKDistinct(const string& s, int k) {
    unordered_map<char, int> count;
    int l = 0, best = 0;
    for (int r = 0; r < s.size(); r++) {
        count[s[r]]++;
        while (count.size() > k) {
            if (--count[s[l]] == 0) count.erase(s[l]);
            l++;
        }
        best = max(best, r - l + 1);
    }
    return best;
}
```

---

## 3. Variable Size: the Shortest

*Shortest subarray with a sum of at least the target (positive numbers).* Now it is the other way round: the window shrinks **as long as it is valid**, and the answer is updated inside the loop:

```cpp
int minLength(const vector<int>& a, int target) {
    int l = 0, sum = 0, best = INT_MAX;
    for (int r = 0; r < a.size(); r++) {
        sum += a[r];
        while (sum >= target) {                         // valid: can it be shorter?
            best = min(best, r - l + 1);
            sum -= a[l++];
        }
    }
    return best == INT_MAX ? 0 : best;
}
```

| Asked for | Shrink | Update |
|---|---|---|
| **Longest** | While **invalid** | After the loop |
| **Shortest** | While **valid** | Inside the loop |

### The hard classic: minimum window substring

*Shortest part of s that contains all characters of t.* `missing` counts how many characters are still needed:

```cpp
string minWindow(const string& s, const string& t) {
    vector<int> need(128, 0);
    for (char c : t) need[c]++;
    int missing = t.size(), l = 0, start = 0, best = INT_MAX;
    for (int r = 0; r < s.size(); r++) {
        if (need[s[r]]-- > 0) missing--;                // this character was needed
        while (missing == 0) {                          // everything is there
            if (r - l + 1 < best) { best = r - l + 1; start = l; }
            if (++need[s[l++]] > 0) missing++;          // lost a needed character
        }
    }
    return best == INT_MAX ? "" : s.substr(start, best);
}
```

```cpp
cout << minWindow("ADOBECODEBANC", "ABC") << "\n";
```

```text
BANC
```

---

## 4. Counting Subarrays

*How many subarrays have at most k different numbers?* If [l..r] is valid, all shorter ones that end at r are valid too. That's exactly **r − l + 1** of them.

For "**exactly** k", there is a wonderful trick:

> exactly(k) = atMost(k) − atMost(k − 1)

```cpp
long long atMost(const vector<int>& a, int k) {
    unordered_map<int, int> count;
    long long total = 0;
    for (int l = 0, r = 0; r < a.size(); r++) {
        count[a[r]]++;
        while (count.size() > k) {
            if (--count[a[l]] == 0) count.erase(a[l]);
            l++;
        }
        total += r - l + 1;                             // all subarrays ending at r
    }
    return total;
}
long long exactlyK(const vector<int>& a, int k) { return atMost(a, k) - atMost(a, k - 1); }
```

**Why not directly?** "Exactly k" isn't monotonic. If the window grows, it can become valid and then invalid again. "At most k" is.

**Product less than k** (positive numbers) works in the same way:

```cpp
int productLessThanK(const vector<int>& a, int k) {
    if (k <= 1) return 0;
    long long product = 1;
    int total = 0;
    for (int l = 0, r = 0; r < a.size(); r++) {
        product *= a[r];
        while (product >= k) product /= a[l++];
        total += r - l + 1;
    }
    return total;
}
```

---

## 5. Maximum in Every Window

The sum can be updated easily, but a maximum can't: if it leaves the window, what is the second largest? A **monotonic deque** contains only candidates that can still become the maximum:

```cpp
vector<int> windowMaximum(const vector<int>& a, int k) {
    deque<int> d;                                       // indices, values decreasing
    vector<int> result;
    for (int r = 0; r < a.size(); r++) {
        while (!d.empty() && a[d.back()] <= a[r]) d.pop_back();    // smaller and older: useless
        d.push_back(r);
        if (d.front() <= r - k) d.pop_front();                     // left the window
        if (r >= k - 1) result.push_back(a[d.front()]);
    }
    return result;
}
```

```cpp
for (int x : windowMaximum({1, 3, -1, -3, 5, 3, 6, 7}, 3)) cout << x << " ";
cout << "\n";
```

```text
3 3 5 5 6 7
```

An older and smaller element will never be the maximum again, as the newer, larger one stays in the window longer. The principle is explained in [Monotonic Stack](../Stacks%20and%20Queues/Monotonic%20Stack.md).

---

## 6. When Does It Not Work?

*Subarray with the sum k, and there are **negative** numbers.* If the sum is too large, you would shrink the window. But perhaps a negative number comes next and makes it right again. Nothing can be ruled out safely.

→ Use [prefix sums with a hash map](Prefix%20Sum%20Patterns.md).

| Task | Positive numbers | With negative numbers |
|---|---|---|
| Sum exactly k | Sliding window | Prefix sum + hash map |
| Shortest with sum ≥ k | Sliding window | Prefix sum + monotonic deque |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Updating the longest while the window is invalid | First repair, then update |
| `if` instead of `while` when shrinking | Sometimes several elements have to go |
| Sum with negative numbers | Prefix sums |
| Leaving entries with 0 in the map | `count.size()` would be wrong. Delete them |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium |
| 340 | [Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) 🔒 | Medium |
| 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium |
| 713 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Medium |
| 795 | [Number of Subarrays with Bounded Maximum](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/) | Medium |
| 904 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium |
| 1004 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard |
| 992 | [Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | Hard |

🔒 = needs a LeetCode subscription

---

## Key Takeaways

- Contiguous part + condition → sliding window.

- Longest: shrink while invalid. Shortest: shrink while valid.

- exactly(k) = atMost(k) − atMost(k − 1).

- Every element enters once and leaves at most once: O(n).

- Sums with negative numbers need prefix sums.

---

## Test yourself

<details>
<summary>1. Why is a sliding window O(n) although there is a loop inside a loop?</summary>

The left border moves forward at most n times in the whole run.
</details>

<details>
<summary>2. What is the difference between looking for the longest and the shortest window?</summary>

For the longest, you shrink while the window is invalid. For the shortest, you shrink while it is valid and update the answer inside the loop.
</details>

<details>
<summary>3. Why does the technique fail for sums with negative numbers?</summary>

A larger window can have a smaller sum. So you can't conclude from a sum that is too large that the left end has to move.
</details>

<details>
<summary>4. How do you count subarrays with exactly k different values?</summary>

atMost(k) − atMost(k − 1).
</details>

<details>
<summary>5. Why does the deque for the window maximum contain only decreasing values?</summary>

An older, smaller element can never become the maximum as long as a newer, larger one is in the window.
</details>

---

[← Prev: Two Pointers Patterns](Two%20Pointers%20Patterns.md) · [Subject index](../README.md) · [Next: Prefix Sum Patterns →](Prefix%20Sum%20Patterns.md)
