"""Diagrams for DSA: Linked Lists, Stacks and Queues."""
from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"


def chain(d, p, x, y, vals, kinds=None, w=54, gap=42, h=40, end=True, both=False, base="class"):
    """A linked list. Returns i -> centre x."""
    kinds = kinds or {}
    for i, v in enumerate(vals):
        cx = x + i * (w + gap); cell(d, f"{p}{i}", cx, y, w, h, v, kinds.get(i, base), 17)
        if i < len(vals) - 1:
            if both: arr(d, (cx + w, y + h / 2 - 7), (cx + w + gap - 2, y + h / 2 - 7), "#475569"); arr(d, (cx + w + gap, y + h / 2 + 8), (cx + w + 2, y + h / 2 + 8), "#94A3B8")
            else: arr(d, (cx + w, y + h / 2), (cx + w + gap - 2, y + h / 2), "#475569")
        elif end: arr(d, (cx + w, y + h / 2), (cx + w + gap - 12, y + h / 2), "#475569"); d.note(cx + w + gap - 8, y + h / 2 + 5, "null", size=13, weight="bold")
    return lambda i: x + i * (w + gap) + w / 2


def lists(OUT):
    d = Diagram("array-vs-list", "Array and linked list in memory", W, 395, "The same four values: 7, 3, 9, 5.")
    f = cells(d, "a", 200, 95, [7, 3, 9, 5], {i: "class" for i in range(4)}, 90, 48, size=19, label="array", lw=14)
    for i in range(4): mid(d, f(i), 162, f"address {1000 + 4 * i}", 11, GREY)
    d.note(610, 116, "The place can be calculated:", size=14, weight="bold", color="#166534"); d.note(610, 136, "address = 1000 + 4 · i, so O(1)", size=14); d.note(186, 265, "list", size=13, weight="bold", color="#334155", anchor="end")
    p = [(200, 215, 7, 2040), (420, 285, 3, 5312), (600, 205, 9, 3088), (800, 290, 5, 7424)]
    for i, (x, y, v, ad) in enumerate(p):
        cell(d, f"v{i}", x, y, 50, 44, v, "interface", 18); cell(d, f"n{i}", x + 50, y, 60, 44, p[i + 1][3] if i < 3 else "null", "grey", 13); mid(d, x + 25, y + 60, str(ad), 11, GREY)
        if i < 3: arr(d, (x + 110, y + 22), (p[i + 1][0] - 2, p[i + 1][1] + 22))
    d.note(200, 380, "To reach the third element, follow the arrows from the start: O(n).", size=14, weight="bold", color="#9A3412"); d.write(OUT)

    d = Diagram("list-types", "Three kinds of linked lists", W, 370, "More pointers allow more, but they also have to be updated.")
    for k, (n, t) in enumerate((("singly", "only forwards"), ("doubly", "delete a known node in O(1)"), ("circular", "after the last comes the first"))):
        y = 95 + k * 88; d.note(40, y + 25, n, size=16, weight="bold", color="#0F172A"); f = chain(d, f"c{k}", 160, y, ["A", "B", "C", "D"], w=62, gap=64, end=k < 2, both=k == 1, base=("class", "sub", "interface")[k]); d.note(735, y + 25, t, size=14)
    y = 271; d.line([(f(3), y + 40), (f(3), y + 66), (f(0), y + 66), (f(0), y + 42)], color="#475569", width=2, arrow=True); d.write(OUT)

    d = Diagram("cycle-detection", "Why both meet at the start of the cycle", W, 420, "The slow pointer has walked a + b, the fast one 2(a + b). The difference is a whole number of rounds.")
    import math
    cx, cy, r = 640, 235, 110; n = 8; pt = lambda i: (cx + r * math.cos(math.pi + 2 * math.pi * i / n), cy + r * math.sin(math.pi + 2 * math.pi * i / n))
    xs = [(150 + i * 130, 235) for i in range(3)]
    for i in range(3): link(d, xs[i], xs[i + 1] if i < 2 else pt(0), 22)
    for i in range(n): link(d, pt(i), pt((i + 1) % n), 22, color=HOT if i < 5 else BLUE)
    for i, q in enumerate(xs): ball(d, f"a{i}", *q, "ABC"[i], "grey", 22)
    for i in range(n): ball(d, f"c{i}", *pt(i), "DEFGHIJK"[i], {0: "sub", 5: "abstract"}.get(i, "class"), 22)
    d.line([(150, 285), (515, 285)], color="#334155", width=2); mid(d, 330, 305, "a = 3 steps", 15, "#0F172A", "bold"); mid(d, cx, cy + 5, "b = 5 steps", 15, HOT, "bold"); d.note(478, 192, "start", size=14, weight="bold", color="#166534"); q = pt(5); d.note(q[0] + 32, q[1] + 24, "they meet here", size=14, weight="bold", color="#6D28D9")
    mid(d, 500, 400, "a + b = 8 = one round. So from I, another 3 steps lead to D, just like 3 steps from the head.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("reverse-list", "Reversing: turn one arrow after the other", W, 370, "Three pointers: prev (already reversed), head (now), next (so that the rest isn't lost).")
    for k, y in enumerate((100, 190, 280)):
        w, g, x = 64, 60, 90; X = lambda i: x + i * (w + g)
        for i in range(4):
            cell(d, f"n{k}{i}", X(i), y, w, 42, i + 1, "sub" if i < k else ("interface" if i == k else "class"), 18)
            if i < 3:
                if i < k - 0 and i + 1 <= k and i < k and (i + 1) < k + 0: arr(d, (X(i + 1), y + 21), (X(i) + w + 2, y + 21), GOOD)
                elif i >= k: arr(d, (X(i) + w, y + 21), (X(i + 1) - 2, y + 21), "#475569")
        for i, (t, c) in enumerate((("prev", GOOD), ("head", HOT), ("next", BLUE))):
            j = k - 1 + i
            if 0 <= j < 4: mid(d, X(j) + w / 2, y - 7, t, 13, c, "bold")
        d.note(620, y + 27, ("At the start, prev is null. Remember the 2, turn the arrow.", "1 already points to null. Remember the 3, let 2 point to 1.", "2 points to 1. Remember the 4, let 3 point to 2.")[k], size=13)
    mid(d, 500, 352, "At the end, head is null and prev is the new head.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("lru-cache", "LRU cache with three places", W, 370, "The hash map finds the node, the list knows the order. Both together: O(1).")
    d.group("m", "region", 30, 80, 200, 220, "Hash map"); d.group("l", "az", 300, 80, 670, 220, "Doubly linked list")
    f = chain(d, "n", 360, 160, ["C: 30", "A: 10", "B: 20"], {0: "sub", 2: "red"}, w=120, gap=70, h=46, end=False, both=True)
    for i, (k, t) in enumerate((("A", 1), ("B", 2), ("C", 0))): cell(d, f"k{i}", 60, 118 + i * 56, 60, 40, k, "class", 16); d.line([(120, 138 + i * 56), (298, 138 + i * 56)], color="#94A3B8", width=2, arrow=True); d.note(132, 130 + i * 56, "address", size=12)
    mid(d, f(0), 140, "used last", 14, "#166534", "bold"); mid(d, f(2), 140, "oldest", 14, "#991B1B", "bold"); d.line([(f(1), 208), (f(1), 250), (f(0) - 20, 250), (f(0) - 20, 210)], color=HOT, width=2.4, arrow=True); d.note(f(0) + 40, 270, "get(A): A moves to the front", size=14, color=HOT, weight="bold"); mid(d, 500, 340, "put(D): the cache is full, so B at the end has to go.", 15, "#0F172A", "bold"); d.write(OUT)


def memory(OUT):
    d = Diagram("stack-and-heap", "Where does what live?", W, 360, "Local variables on the stack, everything created with new on the heap.")
    d.group("s", "asg", 40, 80, 280, 240, "Stack: small, fast, automatic"); d.group("h", "az", 400, 80, 560, 240, "Heap: large, until delete")
    for i, (n, v) in enumerate((("head", "2040"), ("tail", "7424"), ("count", "3"))): cell(d, f"n{i}", 70, 120 + i * 60, 100, 42, n, "grey", 14); cell(d, f"v{i}", 170, 120 + i * 60, 110, 42, v, "interface", 15)
    p = [(440, 125, 1, "3088"), (620, 125, 2, "7424"), (800, 125, 3, "null")]
    for i, (x, y, v, nx) in enumerate(p):
        cell(d, f"h{i}", x, y, 46, 44, v, "class", 17); cell(d, f"x{i}", x + 46, y, 66, 44, nx, "grey", 13); mid(d, x + 55, y + 60, "address " + ("2040", "3088", "7424")[i], 11, GREY)
        if i < 2: arr(d, (x + 112, y + 22), (p[i + 1][0] - 2, y + 22))
    arr(d, (280, 141), (438, 146)); d.line([(280, 201), (360, 201), (360, 235), (855, 235), (855, 190)], color=HOT, width=2, arrow=True); d.note(425, 290, "They survive the function that created them.", size=14, weight="bold", color="#1E3A8A"); d.note(70, 308, "gone at the end of the function", size=13); d.write(OUT)

    d = Diagram("pointer-by-value", "Changing the head in a function", W, 390, "head = new Node{…} inside the function. Whose head is that?")
    for k, (x, t, c, k2) in enumerate(((20, "push(Node* head)", "#991B1B", "secure"), (510, "push(Node*& head)", "#166534", "region"))):
        d.group(f"g{k}", k2, x, 75, 470, 280, ""); mid(d, x + 235, 102, t, 17, c, "bold")
        cell(d, f"a{k}", x + 30, 130, 130, 44, "caller's head", "grey", 14); cell(d, f"o{k}", x + 330, 130, 100, 44, "node 5", "class", 14)
        if k == 0:
            arr(d, (x + 160, 152), (x + 328, 152), GREY); cell(d, "b0", x + 30, 230, 130, 44, "copy: head", "interface", 14); d.line([(x + 95, 176), (x + 95, 228)], color=GREY, dashed=True, arrow=True); d.note(x + 105, 205, "address is copied", size=12)
            arr(d, (x + 160, 252), (x + 328, 252)); 
        else:
            cell(d, "b1", x + 30, 230, 130, 44, "head: alias", "interface", 14); d.line([(x + 95, 228), (x + 95, 176)], color=GOOD, width=3); d.note(x + 105, 205, "the same variable", size=12, color="#166534", weight="bold")
            arr(d, (x + 160, 160), (x + 328, 245), GOOD)
        cell(d, f"n{k}", x + 330, 230, 100, 44, "new node", "sub", 14); arr(d, (x + 380, 230), (x + 380, 176), GREY)
        (bad if not k else ok)(d, x + 235, 325, "The caller still points to node 5." if not k else "The caller now points to the new node.", 15)
    d.write(OUT)


def stacks(OUT):
    d = Diagram("stack-lifo", "A stack", W, 340, "Everything happens at the top.")
    for k, (x, v, t) in enumerate(((60, [1, 2], "before"), (300, [1, 2, 3], "push(3)"), (540, [1, 2], "pop() → 3"), (780, [1], "pop() → 2"))):
        for j, q in enumerate(v): cell(d, f"c{k}{j}", x, 238 - j * 48, 130, 42, q, "interface" if j == len(v) - 1 else "class", 18)
        d.line([(x - 8, 118), (x - 8, 286), (x + 138, 286), (x + 138, 118)], color="#334155", width=2.4); mid(d, x + 65, 316, t, 16, "#0F172A", "bold")
        if k: arr(d, (x - 92, 200), (x - 20, 200))
    d.note(320, 100, "Orange: the top", size=13, color=HOT, weight="bold"); d.write(OUT)

    d = Diagram("bracket-stack", "Checking {[()]}", W, 340, "For each opening bracket, push the closing one that is expected.")
    st = (("{", ["}"]), ("[", ["}", "]"]), ("(", ["}", "]", ")"]), (")", ["}", "]"]), ("]", ["}"]), ("}", []))
    for k, (c, s) in enumerate(st):
        x = 50 + k * 158; cell(d, f"t{k}", x + 20, 80, 60, 40, c, "class" if k < 3 else "sub", 20)
        for j, q in enumerate(s): cell(d, f"s{k}{j}", x + 10, 238 - j * 42, 80, 38, q, "interface" if j == len(s) - 1 else "grey", 18)
        d.line([(x + 2, 145), (x + 2, 280), (x + 98, 280), (x + 98, 145)], color="#334155", width=2); mid(d, x + 50, 302, "push" if k < 3 else "fits: pop", 13)
    mid(d, 500, 328, "At the end, the stack is empty: the expression is correct.", 14, "#166534", "bold"); d.write(OUT)

    d = Diagram("queue-fifo", "A queue", W, 260, "Like at the ticket counter: whoever comes first is served first.")
    for i, n in enumerate(("Asha", "Ben", "Kiran", "Meera")): chip(d, f"q{i}", 270 + i * 120, 110, 110, 56, n, "sub" if i == 0 else "interface" if i == 3 else "class", 15)
    arr(d, (258, 138), (160, 138), GOOD); arr(d, (850, 138), (752, 138)); d.note(40, 134, "pop()", size=17, weight="bold", color="#166534"); d.note(40, 154, "at the front", size=13); d.note(862, 134, "push(Zoya)", size=17, weight="bold", color="#9A3412"); d.note(862, 154, "at the back", size=13); mid(d, 325, 196, "front", 14, "#166534", "bold"); mid(d, 685, 196, "back", 14, "#9A3412", "bold"); d.write(OUT)

    d = Diagram("circular-queue", "A circular buffer", W, 400, "Six places. The front has moved, and new elements use the freed places.")
    import math
    cx, cy, r = 230, 235, 105; pt = lambda i: (cx + r * math.sin(2 * math.pi * i / 6), cy - r * math.cos(2 * math.pi * i / 6)); v = ["F", "", "", "C", "D", "E"]
    d.ring(cx, cy, r, "#CBD5E1", False, 2)
    for i in range(6): ball(d, f"c{i}", *pt(i), v[i], "white" if not v[i] else "sub" if i == 3 else "interface" if i == 0 else "class", 28, 18); x, y = pt(i); mid(d, cx + (x - cx) * 1.42, cy + (y - cy) * 1.42 + 4, str(i), 13, GREY)
    f = cells(d, "a", 480, 130, v, {0: "interface", 3: "sub", 4: "class", 5: "class"}, 76, 50, size=19, idx=True); ptr(d, f(3), 200, "front = 3", GOOD); ptr(d, f(0), 200, "back = 0"); d.note(480, 290, "next place = (front + count) % 6 = (3 + 4) % 6 = 1", size=15, weight="bold", color="#0F172A"); d.note(480, 316, "After place 5 comes place 0 again. Nothing is moved.", size=14); d.write(OUT)

    d = Diagram("two-stacks-queue", "A queue from two stacks", W, 350, "Pouring turns the pile upside down, so the oldest element is on top.")
    def st(p, x, vals, t, base):
        for j, q in enumerate(vals): cell(d, f"{p}{j}", x, 228 - j * 46, 110, 40, q, base, 17)
        d.line([(x - 8, 120), (x - 8, 276), (x + 118, 276), (x + 118, 120)], color="#334155", width=2.2); mid(d, x + 55, 300, t, 15, "#0F172A", "bold")
    st("a", 70, [1, 2, 3], "in", "interface"); st("b", 250, [], "out (empty)", "sub"); arr(d, (425, 200), (545, 200)); mid(d, 485, 185, "pour", 15, HOT, "bold"); st("c", 580, [], "in (empty)", "interface"); st("e", 760, [3, 2, 1], "out", "sub"); d.note(890, 155, "pop() → 1", size=15, weight="bold", color="#166534"); d.note(70, 104, "push 1, 2, 3", size=14, weight="bold", color="#9A3412")
    mid(d, 500, 332, "Pour only when out is empty. Each element is moved at most once.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("monotonic-stack", "Next larger element", W, 370, "2 1 5 3 4. The stack contains everybody who is still waiting for somebody larger.")
    a = [2, 1, 5, 3, 4]; b = bars(d, "b", 60, 290, a, 62, 34, {2: "interface", 0: "grey", 1: "grey"}, 12)
    ptr(d, b(2), 116, "", HOT, False, 18); d.note(b(2) + 18, 104, "the 5 arrives", size=14, color=HOT, weight="bold")
    for i in (0, 1): d.line([(b(i), 290 - a[i] * 34 - 4), (b(i), 150 + i * 28), (b(2) - 33, 150 + i * 28)], color=GOOD, width=2.2, arrow=True)
    def stk(p, x, vals, t, k):
        for j, q in enumerate(vals): cell(d, f"{p}{j}", x, 212 - j * 44, 90, 38, q, k, 17)
        d.line([(x - 8, 120), (x - 8, 258), (x + 98, 258), (x + 98, 120)], color="#334155", width=2); mid(d, x + 45, 282, t, 14, "#0F172A", "bold")
    stk("s", 500, [2, 1], "waiting: 2, 1", "class"); arr(d, (620, 190), (720, 190)); stk("t", 745, [5], "waiting: 5", "interface"); mid(d, 670, 176, "5 releases both", 13, HOT, "bold")
    mid(d, 500, 342, "1 → 5 and 2 → 5 found in one go. Every element is pushed and popped only once: O(n).", 14, "#166534", "bold"); d.write(OUT)

    d = Diagram("histogram", "The largest rectangle", W, 370, "2 1 5 6 2 3. For the bar of height 5: how far does it reach to the left and to the right?")
    a = [2, 1, 5, 6, 2, 3]; b = bars(d, "b", 80, 300, a, 74, 32, {1: "red", 4: "red", 2: "sub", 3: "sub"}); 
    for i in range(6): mid(d, b(i), 320, f"index {i}", 12, GREY)
    d.line([(228, 140), (376, 140)], color=GOOD, width=3); mid(d, 302, 96, "5 · 2 = 10", 17, "#166534", "bold")
    d.box("n", 600, 90, 375, 200, "The bar with height 5 (index 2)\nleft: first smaller bar is index 1\nright: first smaller bar is index 4\n\nwidth = 4 − 1 − 1 = 2\narea = 5 · 2 = 10\n\nBoth borders are known at the moment\nin which the bar leaves the stack.", **dict(OKBOX, size=15)); d.write(OUT)


def build(root):
    o = root / "Linked Lists" / "diagrams"
    lists(o); memory(o); stacks(root / "Stacks and Queues" / "diagrams")
