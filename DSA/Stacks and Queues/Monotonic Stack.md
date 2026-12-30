# Monotonic Stack

> **TL;DR:** A stack whose elements are always sorted. Before pushing a new element, you remove everything that violates the order, and in this very moment you know the answer for the removed ones: *the new element is their next larger one*. It solves "**next larger / smaller element**" for all positions together in **O(n)** instead of O(n²), and is the key to histograms, temperatures and rainwater.

---

## 1. The Problem

*For every number, find the first larger one to its right.* {2, 1, 5, 3, 4} → {5, 5, –, 4, –}

Searching to the right for every position is O(n²). But think of people standing in a row and looking to the right. Everyone waits to see somebody taller. If a new, taller person arrives, all the shorter ones who are waiting have found their answer at once and are no longer interesting.

> The stack contains the elements that are **still waiting** for their next larger one.

---

## 2. Next Larger Element

```cpp
vector<int> nextGreater(const vector<int>& a) {
    vector<int> result(a.size(), -1);
    stack<int> waiting;                                 // indices, values decreasing
    for (int i = 0; i < a.size(); i++) {
        while (!waiting.empty() && a[waiting.top()] < a[i]) {
            result[waiting.top()] = a[i];               // found!
            waiting.pop();
        }
        waiting.push(i);
    }
    return result;                                      // whoever is left has none
}
```

| i | a[i] | Removed (answer found) | Stack afterwards (values) |
|:-:|:-:|---|---|
| 0 | 2 | | 2 |
| 1 | 1 | | 2 1 |
| 2 | 5 | 1 → 5, 2 → 5 | 5 |
| 3 | 3 | | 5 3 |
| 4 | 4 | 3 → 4 | 5 4 |

```cpp
for (int x : nextGreater({2, 1, 5, 3, 4})) cout << x << " ";
cout << "\n";
```

```text
5 5 -1 4 -1
```

![The new element releases all smaller ones that are waiting](diagrams/monotonic-stack.svg)

<sub>Editable source: [`monotonic-stack.drawio`](diagrams/monotonic-stack.drawio)</sub>

**Why O(n)?** Every index is pushed exactly once and removed at most once. So the inner loop runs at most n times **in total**.

---

## 3. The Four Variants

| Wanted | Stack (from bottom to top) | Remove while |
|---|---|---|
| Next **larger** on the right | Decreasing | `a[top] < a[i]` |
| Next **smaller** on the right | Increasing | `a[top] > a[i]` |
| Next larger on the **left** | Decreasing | `a[top] <= a[i]`, then the answer is `top` |
| Next smaller on the **left** | Increasing | `a[top] >= a[i]`, then the answer is `top` |

**Memory aid:** the stack contains what is waiting. Those waiting for something *larger* are sorted in decreasing order, because otherwise one of them would already have found it.

**Store indices and not values.** From the index, you get the value, but also the distance.

**Daily Temperatures** (*how many days until it gets warmer?*) is exactly this problem. The answer is the difference of the indices:

```cpp
vector<int> daysUntilWarmer(const vector<int>& t) {
    vector<int> result(t.size(), 0);
    stack<int> waiting;
    for (int i = 0; i < t.size(); i++) {
        while (!waiting.empty() && t[waiting.top()] < t[i]) {
            result[waiting.top()] = i - waiting.top();
            waiting.pop();
        }
        waiting.push(i);
    }
    return result;
}
```

**Circular array:** go through it twice, with `a[i % n]`, and push only in the first round.

---

## 4. Largest Rectangle in a Histogram

*Bars with heights {2, 1, 5, 6, 2, 3}. What is the largest rectangle that fits in?*

For each bar: how far can a rectangle with **its** height extend to the left and right? Up to the next **smaller** bar on both sides. Both follow from the same increasing stack: when a bar is removed, the new one is its right border and the one below it in the stack its left border.

![The rectangle of height 5 is limited by the next smaller bars](diagrams/histogram.svg)

<sub>Editable source: [`histogram.drawio`](diagrams/histogram.drawio)</sub>

```cpp
int largestRectangle(vector<int> h) {
    h.push_back(0);                                     // removes everything at the end
    stack<int> st;                                      // indices, heights increasing
    int best = 0;
    for (int i = 0; i < h.size(); i++) {
        while (!st.empty() && h[st.top()] >= h[i]) {
            int height = h[st.top()]; st.pop();
            int left = st.empty() ? -1 : st.top();      // first smaller one on the left
            best = max(best, height * (i - left - 1));
        }
        st.push(i);
    }
    return best;
}
```

```cpp
cout << largestRectangle({2, 1, 5, 6, 2, 3}) << "\n";
```

```text
10
```

**Largest rectangle of ones in a matrix:** treat each row as the ground of a histogram and call the same function. O(rows · columns):

```cpp
int maximalRectangle(const vector<string>& m) {
    int best = 0;
    vector<int> h(m[0].size(), 0);
    for (const string& row : m) {
        for (int j = 0; j < row.size(); j++) h[j] = row[j] == '1' ? h[j] + 1 : 0;
        best = max(best, largestRectangle(h));
    }
    return best;
}
```

---

## 5. The Contribution of Each Element

*Sum of the minimums of all subarrays.* There are O(n²) subarrays. Turn the question round: **in how many subarrays is a[i] the minimum?** If the next smaller one on the left is L places away and on the right R places away, it is L · R.

```cpp
int sumOfMinimums(const vector<int>& a) {
    const int MOD = 1'000'000'007;
    int n = a.size();
    long long sum = 0;
    stack<int> st;
    for (int i = 0; i <= n; i++) {
        while (!st.empty() && (i == n || a[st.top()] >= a[i])) {
            int mid = st.top(); st.pop();
            int left = st.empty() ? -1 : st.top();
            sum = (sum + (long long)a[mid] * (mid - left) % MOD * (i - mid)) % MOD;
        }
        st.push(i);
    }
    return sum;
}
```

**Equal values:** on one side "smaller or equal" must end the range, on the other one only "smaller". Otherwise some subarrays would be counted twice. Here this follows from the procedure itself.

---

## 6. Remove Digits

*Remove k digits so that the number becomes as small as possible.* 1432219, k = 3 → 1219. Whenever a smaller digit comes, a larger one before it is a disadvantage:

```cpp
string removeKDigits(const string& s, int k) {
    string st;                                          // a string can be a stack too
    for (char c : s) {
        while (k > 0 && !st.empty() && st.back() > c) { st.pop_back(); k--; }
        st.push_back(c);
    }
    st.resize(st.size() - k);                           // still too many: remove at the end
    size_t start = st.find_first_not_of('0');
    return start == string::npos ? "0" : st.substr(start);
}
```

---

## 7. How Do I Recognize It?

- "Next / previous larger or smaller …"
- "How long until …", "how far can you see …"
- Rectangles below bars
- For each element: "in which range is it the smallest or largest?"
- "Smallest / largest sequence after removing k elements"

If the window has a **fixed size**, use a [monotonic deque](../Arrays/Sliding%20Window%20Patterns.md).

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Values instead of indices | Without an index, there is no distance |
| `<` and `<=` mixed up | Test with equal elements |
| The rest in the stack is forgotten | Put a sentinel (0) at the end or process it afterwards |
| Treating the empty stack wrongly | Left border = −1 |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy |
| 316 | [Remove Duplicate Letters](https://leetcode.com/problems/remove-duplicate-letters/) | Medium |
| 402 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Medium |
| 456 | [132 Pattern](https://leetcode.com/problems/132-pattern/) | Medium |
| 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium |
| 853 | [Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium |
| 901 | [Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium |
| 907 | [Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard |
| 85 | [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard |

---

## Key Takeaways

- The stack contains those who are still waiting for an answer.

- The new element answers the question for all that are removed.

- Each index in once, out once: O(n).

- Histogram: next smaller on both sides.

---

## Test yourself

<details>
<summary>1. Why is the monotonic stack O(n) in spite of the inner loop?</summary>

Every element is pushed once and removed at most once, so 2n operations in total.
</details>

<details>
<summary>2. Which order does the stack have for "next larger element"?</summary>

Decreasing from bottom to top.
</details>

<details>
<summary>3. Why do you store indices?</summary>

They give you the value as well as the distance.
</details>

<details>
<summary>4. How do you calculate the width of the rectangle for a removed bar?</summary>

Current index − index of the next element in the stack − 1.
</details>

<details>
<summary>5. What is the zero at the end of the histogram for?</summary>

It is smaller than all bars, so everything left in the stack is processed.
</details>

---

[← Prev: Queue and Deque](Queue%20and%20Deque.md) · [Subject index](../README.md) · [Next: Overview of Trees →](../Trees/Overview%20of%20Trees.md)
