# String Pattern Matching

> **TL;DR:** Find a pattern of length *m* in a text of length *n*. Comparing at every position is O(n · m). **KMP** never goes back in the text: a table says how much of the pattern still fits after a mismatch, O(n + m). **Rabin–Karp** compares hash values of windows instead of characters. The **Z function** does something similar to KMP and is easier to remember. For palindromes, **expand from the centre**.

---

## 1. The Simple Way

```cpp
vector<int> findSimple(const string& text, const string& pattern) {
    vector<int> found;
    for (int i = 0; i + (int)pattern.size() <= (int)text.size(); i++)
        if (text.compare(i, pattern.size(), pattern) == 0) found.push_back(i);
    return found;
}
```

For normal texts, this is fast, because the first letter usually differs already. For "aaaa…aab" in "aaaa…a", every position is compared almost to the end: O(n · m).

**The waste:** if 5 characters matched and the 6th doesn't, we *know* these 5 characters. The simple method throws this knowledge away.

---

## 2. KMP: Never Go Back

Pattern **ABABC**, text **ABABABC**. After four matching characters (ABAB), the fifth doesn't fit:

```text
text:     A B A B A B C
pattern:  A B A B C              mismatch at C
              A B A B C          continue here: "AB" at the end is also the beginning
```

We don't need to start again at the second letter. The end of what we have read ("AB") is also the **beginning** of the pattern.

> **LPS table** (*longest proper prefix which is also suffix*): lps[i] = length of the longest beginning of the pattern that is also the end of pattern[0..i], without being all of it.

| i | 0 | 1 | 2 | 3 | 4 |
|---|:-:|:-:|:-:|:-:|:-:|
| pattern | A | B | A | B | C |
| lps | 0 | 0 | 1 | 2 | 0 |

![After a mismatch, the pattern moves as far as the table allows](diagrams/kmp-shift.svg)

<sub>Editable source: [`kmp-shift.drawio`](diagrams/kmp-shift.drawio)</sub>

```cpp
vector<int> buildLps(const string& p) {
    vector<int> lps(p.size(), 0);
    for (int i = 1, len = 0; i < p.size(); i++) {
        while (len > 0 && p[i] != p[len]) len = lps[len - 1];     // try the next shorter one
        if (p[i] == p[len]) len++;
        lps[i] = len;
    }
    return lps;
}

vector<int> kmp(const string& text, const string& p) {
    vector<int> lps = buildLps(p), found;
    for (int i = 0, matched = 0; i < text.size(); i++) {
        while (matched > 0 && text[i] != p[matched]) matched = lps[matched - 1];
        if (text[i] == p[matched]) matched++;
        if (matched == p.size()) {
            found.push_back(i - matched + 1);
            matched = lps[matched - 1];                           // look for the next one
        }
    }
    return found;
}
```

```cpp
for (int x : buildLps("ABABC")) cout << x << " ";
cout << "| found at";
for (int i : kmp("ABABABCABABC", "ABABC")) cout << " " << i;
cout << "\n";
```

```text
0 0 1 2 0 | found at 2 7
```

**Why O(n + m)?** `matched` increases by at most 1 per character. It can't decrease more often than it has increased.

The LPS table also solves other problems. *Does a string consist of a repeated part?* Yes, if `n % (n - lps[n-1]) == 0` and `lps[n-1] > 0`.

---

## 3. Z Function

> z[i] = how many characters from position i match the beginning of the string.

For "aabxaab": z = [–, 1, 0, 0, 3, 1, 0].

For searching, write pattern + separator + text. Wherever z[i] equals the length of the pattern, there is a match:

```cpp
vector<int> zFunction(const string& s) {
    int n = s.size();
    vector<int> z(n, 0);
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i < r) z[i] = min(r - i, z[i - l]);                   // already known from before
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) z[i]++;
        if (i + z[i] > r) { l = i; r = i + z[i]; }
    }
    return z;
}
vector<int> findWithZ(const string& text, const string& p) {
    vector<int> z = zFunction(p + '\x01' + text), found;          // a character that never occurs
    for (int i = p.size() + 1; i < z.size(); i++)
        if (z[i] == p.size()) found.push_back(i - p.size() - 1);
    return found;
}
```

---

## 4. Rabin–Karp: Compare Numbers

Treat a window of m characters as a number (a hash value). When the window moves, the number can be updated in O(1): take away the old character, shift, add the new one. Only if the numbers are equal do you compare the characters.

![The hash value is updated when the window moves](diagrams/rolling-hash.svg)

<sub>Editable source: [`rolling-hash.drawio`](diagrams/rolling-hash.drawio)</sub>

```cpp
vector<int> rabinKarp(const string& text, const string& p) {
    const long long B = 256, M = 1'000'000'007;
    int n = text.size(), m = p.size();
    vector<int> found;
    if (m > n) return found;
    long long hp = 0, ht = 0, top = 1;
    for (int i = 0; i < m - 1; i++) top = top * B % M;            // B^(m-1)
    for (int i = 0; i < m; i++) {
        hp = (hp * B + (unsigned char)p[i]) % M;
        ht = (ht * B + (unsigned char)text[i]) % M;
    }
    for (int i = 0; ; i++) {
        if (hp == ht && text.compare(i, m, p) == 0) found.push_back(i);      // check for real
        if (i + m >= n) break;
        ht = ((ht - (unsigned char)text[i] * top % M + M) * B + (unsigned char)text[i + m]) % M;
    }
    return found;
}
```

On average O(n + m), in the worst case O(n · m), if there are many false matches. Its strength: **many patterns** of the same length at once, and questions such as "longest repeated part" (binary search for the length + set of hash values).

---

## 5. Palindromes

*Longest palindromic substring.* A palindrome is symmetrical around its centre. There are 2n − 1 centres (on a letter or between two):

```cpp
string longestPalindrome(const string& s) {
    int start = 0, best = 0;
    auto expand = [&](int l, int r) {
        while (l >= 0 && r < s.size() && s[l] == s[r]) { l--; r++; }
        if (r - l - 1 > best) { best = r - l - 1; start = l + 1; }
    };
    for (int i = 0; i < s.size(); i++) {
        expand(i, i);                                             // odd length
        expand(i, i + 1);                                         // even length
    }
    return s.substr(start, best);
}
```

O(n²) time and O(1) memory, and easy to explain. There is also **Manacher's algorithm** with O(n). You should know that it exists. Hardly anybody asks for the code.

---

## 6. Comparison

| Method | Time | Memory | Strength |
|---|---|---|---|
| Simple | O(n · m) worst case | O(1) | Short texts |
| **KMP** | O(n + m) | O(m) | Guaranteed, periods |
| **Z function** | O(n + m) | O(n + m) | Easy to remember |
| **Rabin–Karp** | O(n + m) average | O(1) | Many patterns, duplicates |
| [Trie](../Trees/Trie.md) | O(length) per word | Large | Many words, prefixes |

`s.find(p)` is usually the simple method, very well optimized. In an interview you may use it, unless the search itself is the task.

---

## Common Mistakes

| Mistake | Better |
|---|---|
| Trusting equal hash values | Always compare the characters as well |
| Negative remainder in the rolling hash | `+ M` before the next `%` |
| `s = s + c` in a loop | Copies each time: O(n²). Use `s += c` |
| Forgetting even palindromes | Two kinds of centres |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy |
| 459 | [Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern/) | Easy |
| 796 | [Rotate String](https://leetcode.com/problems/rotate-string/) | Easy |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium |
| 187 | [Repeated DNA Sequences](https://leetcode.com/problems/repeated-dna-sequences/) | Medium |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Medium |
| 214 | [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) | Hard |
| 1044 | [Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) | Hard |
| 1392 | [Longest Happy Prefix](https://leetcode.com/problems/longest-happy-prefix/) | Hard |

---

## Key Takeaways

- KMP uses what is already known about the matched part and never goes back in the text.

- LPS: longest beginning that is also the end.

- Rabin–Karp compares numbers that can be updated in O(1). A match must be checked.

- Palindromes: expand from every centre, odd and even.

---

## Test yourself

<details>
<summary>1. What does lps[i] contain in KMP?</summary>

The length of the longest proper prefix of the pattern that is also a suffix of pattern[0..i].
</details>

<details>
<summary>2. Why is KMP O(n + m)?</summary>

The position in the text never goes back, and the number of matched characters can only fall as often as it has risen before.
</details>

<details>
<summary>3. Why must Rabin–Karp compare the characters again when the hash values are equal?</summary>

Different strings can have the same hash value.
</details>

<details>
<summary>4. How many centres does a string of length n have for palindromes?</summary>

2n − 1: n on a letter and n − 1 between two letters.
</details>

<details>
<summary>5. What is the LPS table of "AAAA"?</summary>

0, 1, 2, 3.
</details>

---

[← Prev: Hashing](Hashing.md) · [Subject index](../README.md) · [Next: Binary Search →](../Searching%20Algorithms/Binary%20Search.md)
