# Hashing

> **TL;DR:** A **hash function** calculates from a key the place where it is stored. So searching, inserting and deleting take **O(1) on average**. Two keys can get the same place: a **collision**, solved by **chaining** (lists) or **open addressing** (next free place). If the table becomes too full, it grows (**rehashing**). In interviews, hash tables answer three questions: *Have I seen it? How often? Where?*

---

## 1. The Idea

A cloakroom with 1,000 coats. Without numbers, the attendant has to look through all of them. With a number on each hook, one step is enough. A hash table does the same: it calculates the number of the hook from the key itself.

```text
index = hash(key) % number_of_buckets
```

![Keys are assigned to buckets, and collisions form a list](diagrams/hash-chaining.svg)

<sub>Editable source: [`hash-chaining.drawio`](diagrams/hash-chaining.drawio)</sub>

A good hash function

- always returns the same value for the same key,
- distributes keys evenly,
- is fast to calculate.

---

## 2. Collisions

There are infinitely many possible keys, but only a few places. So collisions can't be avoided. They even occur surprisingly early: among only 23 people, two share a birthday with a probability of more than 50%.

### Chaining

Each bucket contains a list. Colliding keys are attached to it. This is what `unordered_map` does.

```cpp
class HashMap {
    vector<list<pair<int,int>>> buckets;
    int count = 0;
    int index(int key) const { return (unsigned)key % buckets.size(); }

    void grow() {                                       // rehashing: everything gets a new place
        vector<list<pair<int,int>>> old(buckets.size() * 2);
        swap(old, buckets);
        for (auto& b : old)
            for (auto& e : b) buckets[index(e.first)].push_back(e);
    }
public:
    HashMap() : buckets(4) {}

    void put(int key, int value) {
        for (auto& e : buckets[index(key)])
            if (e.first == key) { e.second = value; return; }
        if (++count > buckets.size()) grow();
        buckets[index(key)].push_back({key, value});
    }
    int get(int key) const {
        for (auto& e : buckets[index(key)])
            if (e.first == key) return e.second;
        return -1;
    }
    void remove(int key) {
        count -= buckets[index(key)].remove_if([&](auto& e) { return e.first == key; });
    }
};
```

### Open addressing

Everything is in the array itself. If a place is occupied, you look for another one according to a fixed rule:

| Method | Next place | Problem |
|---|---|---|
| **Linear probing** | i + 1, i + 2, … | Occupied places form long blocks (*clustering*) |
| **Quadratic probing** | i + 1, i + 4, i + 9, … | May not reach every place |
| **Double hashing** | i + j · hash₂(key) | A second hash function |

![Linear probing: 22 finds its place occupied and moves on](diagrams/open-addressing.svg)

<sub>Editable source: [`open-addressing.drawio`](diagrams/open-addressing.drawio)</sub>

**Deleting needs care.** If you simply empty a place, later searches stop there too early. So it is marked as "deleted" (*tombstone*).

| | Chaining | Open addressing |
|---|---|---|
| Memory | Pointers for the lists | Only the array |
| Speed | Jumps in memory | Better for the CPU cache |
| Full table | Still works | Becomes very slow above about 70–80% |
| Example | C++ `unordered_map`, Java `HashMap` | Python `dict` |

---

## 3. Load Factor and Rehashing

> **Load factor** = number of entries / number of buckets

If it becomes too large (1.0 in C++, 0.75 in Java), the table doubles, and all entries are distributed anew. A single insertion then costs O(n), but on average it stays at O(1) (**amortized**).

**Worst case:** if all keys land in the same bucket, everything becomes O(n). In programming contests, there are even inputs that provoke this for `unordered_map`. Java turns long lists into red-black trees, so O(log n) remains.

---

## 4. The Three Uses in Interviews

### Have I seen it? → set

*Longest row of consecutive numbers, in any order. {100, 4, 200, 1, 3, 2} → 1, 2, 3, 4.* Sorting would be O(n log n). With a set, O(n) is possible, if you count only from the **beginning** of each row:

```cpp
int longestConsecutive(const vector<int>& a) {
    unordered_set<int> s(a.begin(), a.end());
    int best = 0;
    for (int x : s) {
        if (s.count(x - 1)) continue;                   // not the beginning of a row
        int length = 1;
        while (s.count(x + length)) length++;
        best = max(best, length);
    }
    return best;
}
```

### How often? → count map

```cpp
bool isAnagram(const string& s, const string& t) {
    int count[26] = {0};
    for (char c : s) count[c - 'a']++;
    for (char c : t) count[c - 'a']--;
    return all_of(begin(count), end(count), [](int x) { return x == 0; });
}
```

For small, known keys such as 26 letters, a normal **array** is the best hash table.

### Where, or with whom? → map to a position or a group

*Group words that consist of the same letters.* You need a **common key** for each group, such as the sorted word:

```cpp
vector<vector<string>> groupAnagrams(const vector<string>& words) {
    unordered_map<string, vector<string>> groups;
    for (const string& w : words) {
        string key = w;
        sort(key.begin(), key.end());                   // "eat", "tea" and "ate" → "aet"
        groups[key].push_back(w);
    }
    vector<vector<string>> result;
    for (auto& [key, group] : groups) result.push_back(group);
    return result;
}
```

The question "What do the elements of a group have in common?" is the key to many hash problems, literally.

---

## 5. Which Keys Are Possible?

In C++, `unordered_map` accepts numbers and strings, but not `pair` or `vector`, because there is no finished hash function for them. Solutions:

- Use `map<pair<int,int>, …>` (O(log n), often quite sufficient).
- Combine two numbers into one: `(long long)x * 1000000007 + y` or `row * columns + col`.
- Write your own hash function.

**A key must not change** while it is in the table. Otherwise it is in the wrong bucket and can't be found any more.

---

## 6. Hash Table or Tree?

| | `unordered_map` | `map` |
|---|---|---|
| Inside | Hash table | Red-black tree |
| Search, insert | O(1) average, O(n) worst | O(log n) guaranteed |
| Sorted | No | Yes |
| Next larger key | No | `lower_bound` |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `if (m[x])` for checking | Creates the entry. Use `m.count(x)` |
| Relying on the order | There is none |
| "Always O(1)" | On average. In the worst case O(n) |
| Hash map for 26 letters | `int count[26]` is faster |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy |
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy |
| 387 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | Easy |
| 706 | [Design HashMap](https://leetcode.com/problems/design-hashmap/) | Easy |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |
| 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium |

---

## Key Takeaways

- hash(key) % buckets → place. O(1) on average, O(n) in the worst case.

- Collisions: chaining or open addressing.

- A table that is too full is enlarged and redistributed.

- Seen? How often? Where? These are the three questions for a hash table.

- For grouping, look for the common key.

---

## Test yourself

<details>
<summary>1. Why can't collisions be avoided?</summary>

There are more possible keys than places in the table.
</details>

<details>
<summary>2. What is the difference between chaining and open addressing?</summary>

Chaining stores colliding entries in a list per bucket. Open addressing looks for another free place in the array.
</details>

<details>
<summary>3. What is the load factor?</summary>

The number of entries divided by the number of buckets. If it is too large, the table is enlarged.
</details>

<details>
<summary>4. Why is the search in a hash table O(n) in the worst case?</summary>

All keys could land in the same bucket.
</details>

<details>
<summary>5. Why does "longest consecutive sequence" count only from the beginning of a row?</summary>

Then every number is visited only a constant number of times, and the total effort stays O(n).
</details>

<details>
<summary>6. Why is a deleted place marked in open addressing?</summary>

An empty place would end later searches too early.
</details>

---

[← Prev: How to solve Array problems based on these patterns](../Arrays/How%20to%20solve%20Array%20problems%20based%20on%20these%20patterns.md) · [Subject index](../README.md) · [Next: String Pattern Matching →](String%20Pattern%20Matching.md)
