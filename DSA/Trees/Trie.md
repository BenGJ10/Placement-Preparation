# Trie

> **TL;DR:** A trie (prefix tree) stores words **letter by letter** along the edges. Words with the same beginning share the path. Search, insert and *"is there a word with this beginning?"* cost **O(length of the word)**, regardless of how many words are stored. Typical uses: autocomplete, dictionaries, word search in a grid, and maximum XOR.

---

## 1. The Idea

You type "ca" on your mobile phone, and it suggests "car", "card" and "cat". A hash set can only find whole words. A trie follows the letters like a path:

![car, card, cat and dog share their beginnings](diagrams/trie.svg)

<sub>Editable source: [`trie.drawio`](diagrams/trie.drawio)</sub>

- Every edge stands for a letter.
- The **path from the root** to a node is a prefix.
- A mark says: *a word ends here*. Without it, you wouldn't know whether "ca" itself was inserted.

---

## 2. The Code

```cpp
class Trie {
    struct Node {
        array<Node*, 26> next{};                        // all nullptr
        bool isWord = false;
    };
    Node* root = new Node();
    Node* walk(const string& s) const {                 // follow the letters
        Node* n = root;
        for (char c : s) {
            n = n->next[c - 'a'];
            if (!n) return nullptr;
        }
        return n;
    }
public:
    void insert(const string& word) {
        Node* n = root;
        for (char c : word) {
            Node*& child = n->next[c - 'a'];
            if (!child) child = new Node();
            n = child;
        }
        n->isWord = true;
    }
    bool search(const string& word) const { Node* n = walk(word); return n && n->isWord; }
    bool startsWith(const string& prefix) const { return walk(prefix) != nullptr; }
};
```

```cpp
Trie t;
for (string w : {"car", "card", "cat", "dog"}) t.insert(w);
cout << t.search("ca") << t.startsWith("ca") << t.search("card") << t.startsWith("do") << "\n";
```

```text
0111
```

`search` and `startsWith` differ only in the mark.

**Deleting:** remove the mark. If you want to save memory, also delete the nodes on the way back that have no children and no mark.

---

## 3. Complexity

L = length of the word:

| | Trie | Hash set | Sorted array |
|---|---|---|---|
| Insert | O(L) | O(L) | O(n) |
| Find a word | O(L) | O(L) | O(L log n) |
| Words with a prefix | **O(L + matches)** | O(n · L) | O(L log n + matches) |
| Sorted output | ✓ | ✗ | ✓ |
| Memory | Large | Medium | **Small** |

**Memory is the weak point:** each node has 26 pointers, that's 208 bytes, even if only one is used. Solutions: `unordered_map<char, Node*>` instead of the array, or combining chains without branches into one edge (**radix tree**, which the Linux kernel and Redis use).

---

## 4. Autocomplete

Go to the node of the prefix and collect everything below it. If you go through the children from a to z, the result is automatically sorted:

```cpp
struct Node {
    array<Node*, 26> next{};
    bool isWord = false;
};
void add(Node* n, const string& w) {
    for (char c : w) {
        if (!n->next[c - 'a']) n->next[c - 'a'] = new Node();
        n = n->next[c - 'a'];
    }
    n->isWord = true;
}
void collect(Node* n, string& word, int limit, vector<string>& out) {
    if (!n || out.size() == limit) return;
    if (n->isWord) out.push_back(word);
    for (int i = 0; i < 26; i++) {
        word += char('a' + i);
        collect(n->next[i], word, limit, out);
        word.pop_back();
    }
}
vector<string> suggest(Node* root, string prefix, int limit) {
    for (char c : prefix) if (!(root = root->next[c - 'a'])) return {};
    vector<string> out;
    collect(root, prefix, limit, out);
    return out;
}
```

```cpp
Node* root = new Node();
for (string w : {"car", "card", "care", "cat", "dog"}) add(root, w);
for (auto& w : suggest(root, "car", 3)) cout << w << " ";
cout << "\n";
```

```text
car card care
```

Real search engines store the best suggestions directly in the node, so that nothing has to be collected.

---

## 5. Wildcards

*"c.t" fits cat and cut.* At a dot, try all children:

```cpp
bool matches(Node* n, const string& w, int i) {
    if (!n) return false;
    if (i == w.size()) return n->isWord;
    if (w[i] != '.') return matches(n->next[w[i] - 'a'], w, i + 1);
    for (Node* child : n->next)
        if (matches(child, w, i + 1)) return true;
    return false;
}
```

---

## 6. Word Search in a Grid

*Which of 10,000 words occur in the grid of letters?* If you search for each word separately, you walk the same paths again and again. With a trie, you search for **all** at once. As soon as no word begins with the current path, you stop:

```cpp
void explore(vector<string>& g, int r, int c, Node* n, string& path, set<string>& found) {
    if (r < 0 || c < 0 || r >= g.size() || c >= g[0].size() || g[r][c] == '#') return;
    char letter = g[r][c];
    n = n->next[letter - 'a'];
    if (!n) return;                                     // no word starts like this
    path += letter;
    if (n->isWord) found.insert(path);
    g[r][c] = '#';
    explore(g, r + 1, c, n, path, found);
    explore(g, r - 1, c, n, path, found);
    explore(g, r, c + 1, n, path, found);
    explore(g, r, c - 1, n, path, found);
    g[r][c] = letter;                                   // undo
    path.pop_back();
}
```

*Word Search II* is the most famous trie problem in interviews: trie + [backtracking](../Recursion/Understand%20Backtracking.md).

---

## 7. A Trie of Bits: Maximum XOR

*Which two numbers have the largest XOR?* Consider each number as a word of 0s and 1s, with the most important bit first. For each number, try to go in the **opposite** direction at every bit, since different bits give a 1:

![For 5 = 101, the opposite path is taken wherever possible](diagrams/xor-trie.svg)

<sub>Editable source: [`xor-trie.drawio`](diagrams/xor-trie.drawio)</sub>

```cpp
int findMaximumXOR(const vector<int>& a) {
    vector<array<int, 2>> next(1, {0, 0});              // nodes as indices, 0 = none
    int best = 0;
    for (int x : a) {
        int n = 0;
        for (int b = 30; b >= 0; b--) {                 // insert
            int bit = x >> b & 1;
            if (!next[n][bit]) {
                next[n][bit] = next.size();
                next.push_back({0, 0});
            }
            n = next[n][bit];
        }
        int m = 0, value = 0;
        for (int b = 30; b >= 0; b--) {                 // look for the best partner
            int bit = x >> b & 1;
            if (next[m][!bit]) { value |= 1 << b; m = next[m][!bit]; }
            else m = next[m][bit];
        }
        best = max(best, value);
    }
    return best;
}
```

O(31 · n) instead of O(n²). A higher bit is worth more than all lower ones together, so the greedy choice is right.

---

## 8. Where Is It Used?

- Autocomplete and spell checking
- Routers: the longest matching prefix of an IP address (see [Computer Networks](../../Computer%20Networks/README.md))
- T9 and input suggestions on mobile phones
- [Finding many patterns at once](../Strings%20and%20Hashing/String%20Pattern%20Matching.md) (Aho–Corasick)

---

## Common Mistakes

| Mistake | Better |
|---|---|
| No mark for the end of a word | "ca" would count as stored |
| `c - 'a'` with capital letters or digits | Check the alphabet, otherwise use a map |
| Trie although only whole words are searched for | A hash set is simpler |
| Not undoing the grid in Word Search II | Later paths are wrong |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy |
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium |
| 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium |
| 648 | [Replace Words](https://leetcode.com/problems/replace-words/) | Medium |
| 677 | [Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | Medium |
| 720 | [Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) | Medium |
| 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard |
| 336 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | Hard |

---

## Key Takeaways

- One edge per letter, common beginnings are shared.

- O(L) per operation, independent of the number of words.

- The mark at the end of a word is indispensable.

- Strong with prefixes, expensive in memory.

- Works with bits as well: maximum XOR.

---

## Test yourself

<details>
<summary>1. What can a trie do that a hash set can't?</summary>

Find words by their beginning in O(length), and output them in sorted order.
</details>

<details>
<summary>2. What is the difference between <code>search</code> and <code>startsWith</code>?</summary>

`search` also requires the mark for the end of a word.
</details>

<details>
<summary>3. How much does searching cost with a million words?</summary>

O(L), the length of the word searched for. The number of words doesn't matter.
</details>

<details>
<summary>4. Why does a trie help with Word Search II?</summary>

All words are searched for at the same time, and a path is abandoned as soon as no word begins like that.
</details>

<details>
<summary>5. How do you find the maximum XOR with a trie?</summary>

Store the numbers bit by bit from the highest one, and choose the opposite bit for each number whenever possible.
</details>

---

[← Prev: Balanced Trees (AVL and Red-Black)](Balanced%20Trees%20%28AVL%20and%20Red-Black%29.md) · [Subject index](../README.md) · [Next: Segment Tree and Fenwick Tree →](Segment%20Tree%20and%20Fenwick%20Tree.md)
