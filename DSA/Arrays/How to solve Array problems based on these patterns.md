# How to Solve Array Problems

> **TL;DR:** Don't look for a trick, look for the **pattern**. Four questions lead to it: Is it about a **contiguous** part? Is the array **sorted**, or may I sort it? Are there **negative** numbers? How large is **n**? This lesson shows the way from the task to the pattern, a procedure for the interview, and three problems solved step by step.

---

## 1. From the Task to the Pattern

![Decision tree for array problems](diagrams/array-decision.svg)

<sub>Editable source: [`array-decision.drawio`](diagrams/array-decision.drawio)</sub>

| The task says | Pattern | Lesson |
|---|---|---|
| "Sorted", pair, triple | Two pointers | [Two Pointers](Two%20Pointers%20Patterns.md) |
| "In place", remove, move | Read and write pointer | [Two Pointers](Two%20Pointers%20Patterns.md) |
| Longest / shortest **contiguous** part with a condition | Sliding window | [Sliding Window](Sliding%20Window%20Patterns.md) |
| Subarray with sum k, negative numbers possible | Prefix sum + hash map | [Prefix Sum](Prefix%20Sum%20Patterns.md) |
| Many questions about range sums | Prefix sum | [Prefix Sum](Prefix%20Sum%20Patterns.md) |
| Many range **updates** | Difference array | [Difference Array](Difference%20Array.md) |
| Largest sum of a part | Kadane | [Classic Algorithms](Kadane%20and%20Classic%20Array%20Algorithms.md) |
| Pair with a sum, **indices** wanted, unsorted | Hash map | [Hashing](../Strings%20and%20Hashing/Hashing.md) |
| "Next larger element" | Monotonic stack | [Monotonic Stack](../Stacks%20and%20Queues/Monotonic%20Stack.md) |
| k-th largest, top k | Heap or quickselect | [Heap](../Heaps%20and%20Greedy/Heap%20and%20Priority%20Queue.md) |
| "Minimize the maximum" | Binary search on the answer | [Binary Search on Answer](../Searching%20Algorithms/Binary%20Search%20on%20Answer.md) |
| Intervals, overlaps | Sort by start or end | [Intervals](../Heaps%20and%20Greedy/Intervals.md) |

---

## 2. A Procedure for the Interview

1. **Repeat the task in your own words** and go through an example.
2. **Ask about the limits:** How large is n? Negative numbers? Duplicates? Can the array be empty? May I change it?
3. **Name the simple solution** and its complexity: "All pairs, O(n²)."
4. **Look for the waste.** What is calculated repeatedly? What could be ruled out?
5. **Choose the pattern** and explain *why* it is correct.
6. **Write the code**, and speak while doing so.
7. **Go through it by hand** with a small example, then with the edge cases.
8. **State time and memory.**

Step 4 is the most important one. Most patterns do nothing but avoid repeated work:

| Waste | Remedy |
|---|---|
| The same sum again and again | Prefix sum |
| Neighbouring windows from scratch | Sliding window |
| Searching for a partner | Hash map or sorting |
| Comparisons whose result is already certain | Two pointers |

---

## 3. Example 1: Two Sum

*Unsorted, find the indices of two numbers with the sum target.*

- **Simple:** all pairs, O(n²).
- **Waste:** for each x, we search the whole array for target − x.
- **Remedy:** remember what has been seen.

```cpp
vector<int> twoSum(const vector<int>& a, int target) {
    unordered_map<int, int> position;
    for (int i = 0; i < a.size(); i++) {
        auto it = position.find(target - a[i]);
        if (it != position.end()) return {it->second, i};
        position[a[i]] = i;
    }
    return {};
}
```

**Why not sort and use two pointers?** Sorting destroys the indices. If only the *values* or yes/no were asked for, it would be a good solution with O(1) memory.

---

## 4. Example 2: Longest Part with at Most k Zeros

*An array of 0s and 1s. You may turn k zeros into ones. How long can a row of ones become?*

Translate: *longest contiguous part with at most k zeros*. "Longest" + "contiguous" + "at most" → sliding window:

```cpp
int longestOnes(const vector<int>& a, int k) {
    int l = 0, zeros = 0, best = 0;
    for (int r = 0; r < a.size(); r++) {
        zeros += a[r] == 0;
        while (zeros > k) zeros -= a[l++] == 0;
        best = max(best, r - l + 1);
    }
    return best;
}
```

The art was the translation and not the code.

---

## 5. Example 3: the Same Question, Another Condition

*Shortest part with a sum of at least k.*

| Condition in the task | Solution | Complexity |
|---|---|---|
| Only **positive** numbers | Sliding window | O(n) |
| Many different k, positive numbers | Prefix sums (sorted!) + binary search | O(log n) per start |
| **Negative** numbers too | Prefix sums + monotonic deque | O(n) |

One word in the task ("positive") decides on the technique. So always read the limits first.

---

## 6. Edge Cases to Test

- Empty array, one element, two elements
- All equal
- Already sorted, sorted backwards
- Only negative numbers
- The answer is at the very beginning or at the very end
- There is no solution
- Very large values: overflow

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Starting to write immediately | First the example, limits and simple solution |
| Sliding window with negative numbers | Prefix sums |
| Sorting although indices are needed | Hash map, or sort pairs (value, index) |
| `int` for sums | `long long` |
| Being silent for five minutes | Think aloud |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy |
| 1299 | [Replace Elements with Greatest Element on Right Side](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/) | Easy |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium |
| 1004 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium |
| 1423 | [Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/) | Medium |
| 862 | [Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard |

---

## Key Takeaways

- Contiguous? Sorted? Negative? How large? These four questions lead to the pattern.

- Name the simple solution first, then look for the repeated work.

- Many problems become easy once they are translated.

- Test edge cases before you say "done".

---

## Test yourself

<details>
<summary>1. Which pattern suits "longest contiguous part with at most k …"?</summary>

A sliding window with variable size.
</details>

<details>
<summary>2. Why does the original Two Sum use a hash map and not two pointers?</summary>

The array isn't sorted and the indices are asked for. Sorting would destroy them.
</details>

<details>
<summary>3. The task contains negative numbers and asks for a subarray with sum k. What do you use?</summary>

Prefix sums with a hash map.
</details>

<details>
<summary>4. What should you do before writing code in an interview?</summary>

Clarify the limits, go through an example, and name the simple solution with its complexity.
</details>

<details>
<summary>5. How do you find the improvement over the simple solution?</summary>

Look for work that is done repeatedly or comparisons whose result is already certain.
</details>

---

[← Prev: Kadane and Classic Array Algorithms](Kadane%20and%20Classic%20Array%20Algorithms.md) · [Subject index](../README.md) · [Next: Hashing →](../Strings%20and%20Hashing/Hashing.md)
