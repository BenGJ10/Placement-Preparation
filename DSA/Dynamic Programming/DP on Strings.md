# DP on Strings

> **TL;DR:** Two strings → a table `dp[i][j]` for the **first i characters** of one and the **first j characters** of the other. Compare the last characters: if they are **equal**, both move on diagonally. If they are **different**, try the possibilities. **LCS** (longest common subsequence) and **edit distance** are the two master problems. Palindromes, supersequences and `diff` follow from them.

---

## 1. Longest Common Subsequence (LCS)

*What is the longest sequence that occurs in both, in the same order (gaps allowed)?* "abcde" and "ace" → "ace", 3.

Look at the **last** characters:

- **Equal:** they belong together. 1 + the solution without both.
- **Different:** at least one of them isn't needed. Try both and take the better one.

> dp[i][j] = dp[i−1][j−1] + 1, if a[i−1] == b[j−1]
> dp[i][j] = max(dp[i−1][j], dp[i][j−1]) otherwise

![Equal: diagonally + 1. Different: the larger of above and left](diagrams/lcs-table.svg)

<sub>Editable source: [`lcs-table.drawio`](diagrams/lcs-table.drawio)</sub>

```cpp
vector<vector<int>> lcsTable(const string& a, const string& b) {
    vector<vector<int>> dp(a.size() + 1, vector<int>(b.size() + 1, 0));
    for (int i = 1; i <= a.size(); i++)
        for (int j = 1; j <= b.size(); j++)
            dp[i][j] = a[i - 1] == b[j - 1] ? dp[i - 1][j - 1] + 1
                                            : max(dp[i - 1][j], dp[i][j - 1]);
    return dp;
}
int lcs(const string& a, const string& b) { return lcsTable(a, b)[a.size()][b.size()]; }
```

**Why n + 1 rows?** Row 0 means "empty string", which is the base case: 0. That's why character i is at index i − 1.

### The sequence itself

From the bottom right, go back: diagonally if equal, otherwise to the larger neighbour.

```cpp
string lcsString(const string& a, const string& b) {
    auto dp = lcsTable(a, b);
    string s;
    for (int i = a.size(), j = b.size(); i > 0 && j > 0; ) {
        if (a[i - 1] == b[j - 1]) { s += a[i - 1]; i--; j--; }
        else if (dp[i - 1][j] >= dp[i][j - 1]) i--;
        else j--;
    }
    return string(s.rbegin(), s.rend());
}
```

```cpp
cout << lcs("abcde", "ace") << " " << lcsString("AGGTAB", "GXTXAYB") << "\n";
```

```text
3 GTAB
```

`git diff` works like this: lines in the LCS are unchanged, everything else was deleted or added.

---

## 2. What Follows from LCS

| Problem | Solution |
|---|---|
| Longest palindromic subsequence of s | LCS(s, reversed s) |
| Minimum insertions to get a palindrome | n − longest palindromic subsequence |
| Delete characters until both are equal | n + m − 2 · LCS |
| Shortest common supersequence (length) | n + m − LCS |
| Is s a subsequence of t? | LCS = \|s\|, but simpler with two pointers |

**The supersequence itself:** like the way back with LCS, but take **all** characters with you, common ones only once:

```cpp
string shortestSupersequence(const string& a, const string& b) {
    auto dp = lcsTable(a, b);
    string s;
    int i = a.size(), j = b.size();
    while (i > 0 && j > 0) {
        if (a[i - 1] == b[j - 1]) { s += a[--i]; j--; }
        else if (dp[i - 1][j] >= dp[i][j - 1]) s += a[--i];
        else s += b[--j];
    }
    while (i > 0) s += a[--i];                          // what remains
    while (j > 0) s += b[--j];
    return string(s.rbegin(), s.rend());
}
```

---

## 3. Longest Common Substring

**Without** gaps. If the characters are different, the run breaks off: 0. The answer is the **largest** entry in the whole table, and not the last one:

```cpp
int longestCommonSubstring(const string& a, const string& b) {
    vector<vector<int>> dp(a.size() + 1, vector<int>(b.size() + 1, 0));
    int best = 0;
    for (int i = 1; i <= a.size(); i++)
        for (int j = 1; j <= b.size(); j++)
            if (a[i - 1] == b[j - 1]) best = max(best, dp[i][j] = dp[i - 1][j - 1] + 1);
    return best;
}
```

| | Subsequence | Substring |
|---|---|---|
| Gaps | Allowed | Not allowed |
| Different characters | `max(above, left)` | `0` |
| Answer | Bottom right | Maximum of the table |

---

## 4. Edit Distance

*How many insertions, deletions and replacements turn "horse" into "ros"?* → 3

![Three possibilities correspond to three neighbouring cells](diagrams/edit-distance.svg)

<sub>Editable source: [`edit-distance.drawio`](diagrams/edit-distance.drawio)</sub>

| Operation | Cell | Meaning |
|---|---|---|
| Replace | Diagonal | Both one character shorter |
| Delete from a | Above | a one character shorter |
| Insert into a | Left | The character of b is taken care of |

```cpp
int editDistance(const string& a, const string& b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1));
    for (int i = 0; i <= n; i++) dp[i][0] = i;          // delete everything
    for (int j = 0; j <= m; j++) dp[0][j] = j;          // insert everything
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            dp[i][j] = a[i - 1] == b[j - 1]
                     ? dp[i - 1][j - 1]                 // nothing to do
                     : 1 + min({dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]});
    return dp[n][m];
}
```

```cpp
cout << editDistance("horse", "ros") << " " << editDistance("kitten", "sitting") << "\n";
```

```text
3 3
```

**Used in** spell checking ("Did you mean …?"), comparison of DNA, and plagiarism detection.

---

## 5. Counting Subsequences

*How many times does "rabbit" occur as a subsequence in "rabbbit"?* → 3

If the characters are equal, there are two possibilities: **use** this one, or hope for an earlier one. The numbers are added:

```cpp
int numDistinct(const string& s, const string& t) {
    vector<unsigned long long> dp(t.size() + 1, 0);
    dp[0] = 1;                                          // the empty string occurs once
    for (char c : s)
        for (int j = t.size(); j >= 1; j--)             // backwards, each character once
            if (c == t[j - 1]) dp[j] += dp[j - 1];
    return dp[t.size()];
}
```

---

## 6. Palindromes

**Is s[i..j] a palindrome?** Equal at the edges, and the inside is a palindrome. So you need i + 1 before i: go **backwards** with i.

```cpp
vector<vector<char>> palindromeTable(const string& s) {
    int n = s.size();
    vector<vector<char>> pal(n, vector<char>(n, false));
    for (int i = n - 1; i >= 0; i--)
        for (int j = i; j < n; j++)
            pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
    return pal;
}
```

**The longest palindromic substring** is easier without a table: expand from each of the 2n − 1 centres. O(n²) time, O(1) memory:

```cpp
string longestPalindrome(const string& s) {
    int start = 0, best = 0, n = s.size();
    for (int c = 0; c < 2 * n - 1; c++) {               // even c: letter, odd c: gap
        int l = c / 2, r = l + c % 2;
        while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }
        if (r - l - 1 > best) { best = r - l - 1; start = l + 1; }
    }
    return s.substr(start, best);
}
```

![From each centre, expand as long as both sides are equal](diagrams/palindrome-expand.svg)

<sub>Editable source: [`palindrome-expand.drawio`](diagrams/palindrome-expand.drawio)</sub>

**Cut into as few palindromes as possible:** `cuts[j]` = fewest cuts for the first j + 1 characters:

```cpp
int minCut(const string& s) {
    auto pal = palindromeTable(s);
    int n = s.size();
    vector<int> cuts(n);
    for (int j = 0; j < n; j++) {
        if (pal[0][j]) { cuts[j] = 0; continue; }
        cuts[j] = j;
        for (int i = 1; i <= j; i++)
            if (pal[i][j]) cuts[j] = min(cuts[j], cuts[i - 1] + 1);
    }
    return cuts[n - 1];
}
```

```cpp
cout << longestPalindrome("babad") << " " << longestPalindrome("cbbd") << "\n";
cout << minCut("aab") << " cut\n";
```

```text
bab bb
1 cut
```

---

## 7. Patterns with Wildcards

*`?` = any one character, `*` = any number of characters.*

```cpp
bool wildcard(const string& s, const string& p) {
    int n = s.size(), m = p.size();
    vector<vector<char>> dp(n + 1, vector<char>(m + 1, false));
    dp[0][0] = true;
    for (int j = 1; j <= m && p[j - 1] == '*'; j++) dp[0][j] = true;    // * can be empty
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            if (p[j - 1] == '*') dp[i][j] = dp[i][j - 1] || dp[i - 1][j];   // empty, or one more
            else dp[i][j] = dp[i - 1][j - 1] && (p[j - 1] == '?' || p[j - 1] == s[i - 1]);
    return dp[n][m];
}
```

With *Regular Expression Matching*, `*` refers to the character **before** it. The idea remains the same.

---

## 8. Overview

| Problem | Equal | Different |
|---|---|---|
| LCS | diagonal + 1 | max(above, left) |
| Longest common substring | diagonal + 1 | 0 |
| Edit distance | diagonal | 1 + min(3 neighbours) |
| Number of subsequences | diagonal + above | above |
| Wildcards | diagonal | false |

All O(n · m). With one or two rows, the memory can be reduced to O(m), but then the sequence itself can't be reconstructed any more.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `a[i] == b[j]` in the table with n + 1 | `a[i - 1] == b[j - 1]` |
| Edit distance: first row and column 0 | i and j |
| Subsequence and substring mixed up | Ask whether gaps are allowed |
| Palindrome table with i forwards | i + 1 must be ready first |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium |
| 516 | [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | Medium |
| 583 | [Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings/) | Medium |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Medium |
| 718 | [Maximum Length of Repeated Subarray](https://leetcode.com/problems/maximum-length-of-repeated-subarray/) | Medium |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard |
| 44 | [Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | Hard |
| 115 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard |
| 132 | [Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/) | Hard |
| 1092 | [Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/) | Hard |
| 1312 | [Minimum Insertion Steps to Make a String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/) | Hard |

---

## Key Takeaways

- dp[i][j] for the first i and the first j characters.

- Compare the last characters: equal → diagonal.

- LCS solves palindromes, supersequences and minimum deletions.

- Edit distance: replace, delete, insert = three neighbours.

---

## Test yourself

<details>
<summary>1. What does dp[i][j] mean in LCS?</summary>

The length of the longest common subsequence of the first i characters of a and the first j characters of b.
</details>

<details>
<summary>2. How do you find the longest palindromic subsequence?</summary>

LCS of the string and its reverse.
</details>

<details>
<summary>3. What is the difference in the code between a common subsequence and a common substring?</summary>

With a substring, the value is 0 if the characters differ, and the answer is the maximum of the whole table.
</details>

<details>
<summary>4. To which operations do the three neighbouring cells in edit distance correspond?</summary>

Diagonal: replace. Above: delete. Left: insert.
</details>

<details>
<summary>5. Why does the table have n + 1 rows?</summary>

Row 0 stands for the empty string and provides the base case.
</details>

<details>
<summary>6. Why do you go backwards with i in the palindrome table?</summary>

s[i..j] depends on s[i+1..j−1], so row i + 1 must be finished first.
</details>

---

[← Prev: DP on Subsequences](DP%20on%20Subsequences.md) · [Subject index](../README.md) · [Next: Longest Increasing Subsequence →](Longest%20Increasing%20Subsequence.md)
