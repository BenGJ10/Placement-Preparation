# Stack

> **TL;DR:** **Last in, first out** (LIFO), like a pile of plates. `push`, `pop` and `top` are O(1). A stack is the right tool whenever something has to be **nested** or **undone**: brackets, function calls, undo, expressions, depth-first search. Signal: *"The most recent open thing must be closed first."*

---

## 1. The Idea

![Push and pop at the same end](diagrams/stack-lifo.svg)

<sub>Editable source: [`stack-lifo.drawio`](diagrams/stack-lifo.drawio)</sub>

| Operation | Meaning | Time |
|---|---|---|
| `push(x)` | Put on top | O(1) |
| `pop()` | Take from the top (returns nothing in C++) | O(1) |
| `top()` | Look at the top | O(1) |
| `empty()` | Is it empty? | O(1) |

You can't get at the elements in the middle. This restriction is intentional: the program becomes easier to understand.

### Implementation

With an array, the end is the top. That's all:

```cpp
class Stack {
    vector<int> data;
    void check() const { if (data.empty()) throw runtime_error("stack is empty"); }
public:
    void push(int x)   { data.push_back(x); }
    void pop()         { check(); data.pop_back(); }
    int  top() const   { check(); return data.back(); }
    bool empty() const { return data.empty(); }
};
```

With a linked list, the **head** is the top: inserting and deleting at the front is O(1). In practice, you use `std::stack`.

---

## 2. Brackets

*Is `{[()]}` correct?* The bracket opened **last** has to be closed **first**. That's exactly LIFO:

```cpp
bool validBrackets(const string& s) {
    stack<char> expected;
    for (char c : s) {
        if (c == '(') expected.push(')');
        else if (c == '[') expected.push(']');
        else if (c == '{') expected.push('}');
        else {
            if (expected.empty() || expected.top() != c) return false;
            expected.pop();
        }
    }
    return expected.empty();                    // nothing may remain open
}
```

![The stack while checking the brackets](diagrams/bracket-stack.svg)

<sub>Editable source: [`bracket-stack.drawio`](diagrams/bracket-stack.drawio)</sub>

The trick: put the *expected closing* bracket on the stack. Then a simple comparison is enough.

---

## 3. Min Stack

*A stack that also returns its smallest element in O(1).* When you remove the minimum, you need to know what the minimum was **before**. So store the current minimum along with each element:

```cpp
class MinStack {
    stack<pair<int, int>> st;                   // (value, minimum up to here)
public:
    void push(int x) { st.push({x, st.empty() ? x : min(x, st.top().second)}); }
    void pop()       { st.pop(); }
    int  top()       { return st.top().first; }
    int  getMin()    { return st.top().second; }
};
```

---

## 4. Evaluating Expressions

### Postfix (reverse Polish notation)

`3 4 + 2 *` means (3 + 4) · 2. No brackets, no precedence. Numbers go onto the stack, and an operator takes the top two:

```cpp
int evalPostfix(const vector<string>& tokens) {
    stack<int> st;
    for (const string& t : tokens) {
        if (t.size() > 1 || isdigit((unsigned char)t[0])) { st.push(stoi(t)); continue; }
        int b = st.top(); st.pop();             // the SECOND operand is on top
        int a = st.top(); st.pop();
        st.push(t == "+" ? a + b : t == "-" ? a - b : t == "*" ? a * b : a / b);
    }
    return st.top();
}
```

Pay attention to the order for `-` and `/`.

### Infix to postfix

This is how compilers work (**shunting-yard algorithm**, Dijkstra). Operators wait on a stack until one with lower or equal precedence comes:

```cpp
int precedence(char c) { return c == '^' ? 3 : c == '*' || c == '/' ? 2 : c == '(' ? 0 : 1; }

string toPostfix(const string& s) {
    string out;
    stack<char> ops;
    auto move = [&] { out += ops.top(); ops.pop(); };
    for (char c : s) {
        if (isalnum((unsigned char)c)) out += c;
        else if (c == '(') ops.push(c);
        else if (c == ')') {
            while (ops.top() != '(') move();
            ops.pop();                                          // the bracket itself disappears
        } else {
            int p = precedence(c) + (c == '^');                 // ^ is calculated from the right
            while (!ops.empty() && precedence(ops.top()) >= p) move();
            ops.push(c);
        }
    }
    while (!ops.empty()) move();
    return out;
}
```

```cpp
for (string s : {"a+b*(c^d-e)", "a-b-c", "a^b^c"}) cout << toPostfix(s) << "\n";
```

```text
abcd^e-*+
ab-c-
abc^^
```

a − b − c means (a − b) − c, but a^b^c means a^(b^c). That's why `^` has its own rule.

---

## 5. Decode String

*`3[a2[c]]` → `accaccacc`.* Nested again, so a stack. When a bracket opens, save what you have so far. When it closes, continue there:

```cpp
string decode(const string& s) {
    stack<pair<string, int>> saved;             // (text so far, repetitions)
    string cur;
    int number = 0;
    for (char c : s) {
        if (isdigit((unsigned char)c)) number = number * 10 + (c - '0');
        else if (c == '[') { saved.push({cur, number}); cur.clear(); number = 0; }
        else if (c == ']') {
            auto [before, times] = saved.top(); saved.pop();
            string part = cur;
            cur = before;
            while (times--) cur += part;
        } else cur += c;
    }
    return cur;
}
```

---

## 6. Where Do Stacks Appear?

| Area | What is on the stack? |
|---|---|
| Function calls | Return address and local variables |
| Undo in an editor | The last actions |
| Back button of the browser | The visited pages |
| [Depth-first search](../Graphs/Depth%20First%20Search.md) | The path so far |
| "Next larger element" | Candidates → [Monotonic Stack](Monotonic%20Stack.md) |

---

## Common Mistakes

| Mistake | Better |
|---|---|
| `top()` or `pop()` on an empty stack | Check `empty()` first. In C++, it is undefined behaviour |
| Brackets: only counting | `([)]` has the right numbers and is still wrong |
| Forgetting the end | Something may remain on the stack |
| Operands swapped | The top element is the second operand |

---

## Practice

| # | Problem | Difficulty |
|--:|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy |
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy |
| 1047 | [Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Easy |
| 71 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium |
| 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium |
| 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium |
| 735 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium |
| 1249 | [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium |
| 32 | [Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard |

---

## Key Takeaways

- LIFO: the last in is the first out. All operations O(1).

- Nested structures and "undo" → stack.

- Brackets: push the expected closing one.

- Min stack: store the minimum up to here with each element.

---

## Test yourself

<details>
<summary>1. What does LIFO mean?</summary>

Last in, first out. The element added last is removed first.
</details>

<details>
<summary>2. Why isn't it enough to count opening and closing brackets?</summary>

With several kinds, the order matters. `([)]` has correct counts but wrong nesting.
</details>

<details>
<summary>3. How does a min stack return the minimum in O(1) even after removing elements?</summary>

Each entry also stores the minimum of all elements up to it.
</details>

<details>
<summary>4. What is the value of the postfix expression <code>5 1 2 + 4 * + 3 -</code>?</summary>

14: 1 + 2 = 3, times 4 = 12, plus 5 = 17, minus 3 = 14.
</details>

<details>
<summary>5. Where does the computer itself use a stack?</summary>

For function calls: parameters, local variables and return addresses.
</details>

---

[← Prev: Linked Lists in CPP](../Linked%20Lists/Linked%20Lists%20in%20CPP.md) · [Subject index](../README.md) · [Next: Queue and Deque →](Queue%20and%20Deque.md)
