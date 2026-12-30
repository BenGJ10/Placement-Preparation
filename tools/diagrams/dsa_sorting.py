"""Diagrams for DSA: Sorting Algorithms and Recursion."""
import math

from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"


def simple(OUT):
    d = Diagram("stable-vs-unstable", "Stable or not?", W, 350, "A list sorted by name is now sorted by mark. What happens to equal marks?")
    src = [("Asha", 8), ("Ben", 7), ("Kiran", 8), ("Meera", 7)]; col = {8: "class", 7: "interface"}
    for k, (x, n, l) in enumerate(((60, "before: by name", src), (400, "stable", [src[1], src[3], src[0], src[2]]), (740, "not stable", [src[3], src[1], src[0], src[2]]))):
        mid(d, x + 100, 92, n, 16, ("#0F172A", "#166534", "#991B1B")[k], "bold")
        for i, (a, m) in enumerate(l): chip(d, f"c{k}{i}", x, 108 + i * 46, 200, 38, f"{a}: {m}", col[m], 15)
    arr(d, (270, 196), (390, 196)); mid(d, 330, 184, "sort by mark", 13, HOT, "bold"); ok(d, 500, 318, "Ben before Meera, as before"); bad(d, 840, 318, "Meera is now before Ben"); d.write(OUT)

    d = Diagram("decision-tree-sorting", "Sorting three elements by comparing", W, 400, "Every comparison has two answers. The six possible orders need a tree with six leaves.")
    def q(id, x, y, t): chip(d, id, x - 50, y, 100, 38, t, "interface", 15)
    def lf(id, x, y, t): chip(d, id, x - 52, y, 104, 36, t, "sub", 14)
    L = [((500, 118), (270, 165)), ((500, 118), (730, 165)), ((270, 203), (130, 250)), ((270, 203), (400, 250)), ((730, 203), (600, 250)), ((730, 203), (870, 250)), ((400, 288), (330, 335)), ((400, 288), (470, 335)), ((600, 288), (540, 335)), ((600, 288), (680, 335))]
    for i, (a, b) in enumerate(L): d.line([a, b], color="#94A3B8", width=2); mid(d, (a[0] + b[0]) / 2 + (-16 if i % 2 == 0 else 16), (a[1] + b[1]) / 2 - 2, "yes" if i % 2 == 0 else "no", 12)
    q("q0", 500, 80, "a < b ?"); q("q1", 270, 165, "b < c ?"); q("q2", 730, 165, "a < c ?"); lf("l0", 130, 250, "a b c"); q("q3", 400, 250, "a < c ?"); q("q4", 600, 250, "b < c ?" if False else "a < c ?"); lf("l5", 870, 250, "c b a")
    d.boxes["q4"]["text"] = "?"; d.boxes.pop("q2"); d.boxes.pop("q4"); d.boxes.pop("l5")
    q("q2", 730, 165, "a < c ?"); lf("l1", 330, 335, "a c b"); lf("l2", 470, 335, "c a b"); lf("l5b", 600, 250, "b a c"); q("q5", 870, 250, "b < c ?"); lf("l3", 800, 335, "b c a"); lf("l4", 940, 335, "c b a")
    d.lines = d.lines[:8] + []; d.notes = d.notes[:8]
    for a, b, t in (((870, 288), (800, 335), "yes"), ((870, 288), (940, 335), "no")): d.line([a, b], color="#94A3B8", width=2); mid(d, (a[0] + b[0]) / 2 + (-16 if t == "yes" else 16), 310, t, 12)
    mid(d, 500, 388, "At least log₂(3!) = 2.58, so 3 comparisons in the worst case. In general: n log n.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("bubble-sort-pass", "Bubble sort: the first pass", W, 400, "Neighbours are compared. The larger one moves to the right, and the largest of all arrives at the end.")
    rows = (([5, 1, 4, 2, 8], 0, "5 > 1: swap"), ([1, 5, 4, 2, 8], 1, "5 > 4: swap"), ([1, 4, 5, 2, 8], 2, "5 > 2: swap"), ([1, 4, 2, 5, 8], 3, "5 < 8: stays"), ([1, 4, 2, 5, 8], None, "8 is in its final place"))
    for k, (a, i, t) in enumerate(rows):
        kin = {i: "interface", i + 1: "interface"} if i is not None else {4: "sub"}
        cells(d, f"r{k}", 200, 78 + k * 58, a, kin, 76, 44, size=18); d.note(620, 105 + k * 58, t, size=15, weight="bold", color="#166534" if i is None else "#334155")
    mid(d, 500, 384, "The next pass only has to go as far as the 5.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("selection-sort", "Selection sort", W, 380, "Find the smallest of the unsorted part and swap it to the front. Only one swap per round.")
    rows = (([64, 25, 12, 22, 11], 0, 4), ([11, 25, 12, 22, 64], 1, 2), ([11, 12, 25, 22, 64], 2, 3), ([11, 12, 22, 25, 64], 3, 3))
    for k, (a, i, m) in enumerate(rows):
        f = cells(d, f"r{k}", 160, 85 + k * 68, a, {**{j: "sub" for j in range(i)}, i: "class", m: "interface"}, 82, 46, size=18)
        d.note(610, 113 + k * 68, f"smallest: {a[m]}" + (f", swap with {a[i]}" if i != m else ", already right"), size=15, weight="bold", color="#334155")
    mid(d, 500, 366, "Green: sorted. Orange: smallest of the rest.", 13); d.write(OUT)

    d = Diagram("selection-not-stable", "Why selection sort is not stable", W, 270, "Two equal fives, marked a and b so that they can be told apart.")
    cells(d, "a", 90, 100, ["5a", "5b", "2"], {0: "class", 1: "interface", 2: "object"}, 96, 56, size=20); cells(d, "b", 610, 100, ["2", "5b", "5a"], {0: "sub", 1: "interface", 2: "class"}, 96, 56, size=20)
    arr(d, (392, 128), (598, 128)); mid(d, 495, 115, "swap 2 and 5a", 14, HOT, "bold"); d.line([(138, 158), (138, 182), (330, 182), (330, 158)], color=HOT, width=2.2); mid(d, 234, 204, "the 5a jumps over the 5b", 13, HOT, "bold"); bad(d, 754, 190, "5b is now in front of 5a", 15); d.write(OUT)

    d = Diagram("insertion-sort", "Insertion sort: insert the 5", W, 330, "The left part is always sorted. Larger elements move one place to the right and make room.")
    f = cells(d, "a", 100, 90, [3, 8, 5, 1], {0: "sub", 1: "sub", 2: "interface"}, 84, 48, size=19, label="", lw=10); d.note(500, 119, "take the 5 out", size=15, weight="bold")
    f = cells(d, "b", 100, 170, [3, "", 8, 1], {0: "sub", 1: "white", 2: "sub"}, 84, 48, size=19); d.note(500, 199, "8 > 5: move the 8 to the right. 3 < 5: stop", size=15, weight="bold"); d.line([(f(1), 166), (f(1), 152), (f(2), 152), (f(2), 167)], color=HOT, width=2.2, arrow=True)
    cells(d, "c", 100, 250, [3, 5, 8, 1], {0: "sub", 1: "interface", 2: "sub"}, 84, 48, size=19); d.note(500, 279, "put the 5 into the gap", size=15, weight="bold", color="#166534"); d.write(OUT)

    d = Diagram("insertion-crossover", "Small arrays: simple wins", W, 400, "A simple model: insertion sort needs about n²/4 steps, a recursive method about 2 · n log₂ n with its overhead.")
    x0, y0 = 90, 350; d.line([(x0, 80), (x0, y0), (880, y0)], color="#334155", width=2); d.note(30, 78, "steps", size=12); mid(d, 485, 385, "number of elements n", 12)
    X = lambda n: x0 + n * 10.5; Y = lambda v: y0 - v * .25
    d.poly([(X(n), Y(n * n / 4)) for n in range(1, 44)] + [(X(n), Y(2 * n * math.log2(n))) for n in range(43, 0, -1)], "#DCFCE7")
    d.line([(X(n), Y(n * n / 4)) for n in range(1, 66)], color=HOT, width=3); d.line([(X(n), Y(2 * n * math.log2(n))) for n in range(1, 74)], color=BLUE, width=3)
    d.line([(X(43.6), Y(475)), (X(43.6), y0)], dashed=True); mid(d, X(43.6), y0 + 17, "≈ 44 in this model", 12, "#0F172A", "bold"); d.note(X(65) + 8, 95, "insertion sort", size=14, color=HOT, weight="bold"); d.note(X(73) - 40, 195, "n log n method", size=14, color=BLUE, weight="bold")
    d.note(X(9), 200, "Here insertion sort is faster.", size=14, weight="bold", color="#166534"); d.note(X(9), 220, "std::sort switches at 16 elements.", size=13); d.write(OUT)


def fast(OUT):
    d = Diagram("merge-sort-tree", "Merge sort: divide, then merge", W, 470, "38 27 43 3 9 82 10. Blue: dividing. Green: merging sorted parts.")
    def part(p, x, y, vals, k): cells(d, p, x, y, vals, {}, 44, 36, size=14, base=k); return x + len(vals) * 22
    lv = [[(346, [38, 27, 43, 3, 9, 82, 10])], [(200, [38, 27, 43, 3]), (590, [9, 82, 10])], [(130, [38, 27]), (330, [43, 3]), (550, [9, 82]), (740, [10])]]
    up = [[(130, [27, 38]), (330, [3, 43]), (550, [9, 82]), (740, [10])], [(200, [3, 27, 38, 43]), (590, [9, 10, 82])], [(346, [3, 9, 10, 27, 38, 43, 82])]]
    c = {}
    for l, rs in enumerate(lv):
        for i, (x, v) in enumerate(rs): c[l, i] = part(f"d{l}{i}", x, 78 + l * 62, v, "class")
    singles = [38, 27, 43, 3, 9, 82]; sx = [130, 196, 330, 396, 550, 616]
    for i, (x, v) in enumerate(zip(sx, singles)): cell(d, f"s{i}", x, 264, 36, 34, v, "grey", 14)
    for l, rs in enumerate(up):
        for i, (x, v) in enumerate(rs): c[l + 3, i] = part(f"u{l}{i}", x, 326 + l * 48, v, "sub")
    ln = lambda a, y1, b, y2, col="#94A3B8": d.line([(a, y1), (b, y2)], color=col, width=1.8)
    for i in range(2): ln(c[0, 0], 114, c[1, i], 140)
    for i in range(4): ln(c[1, i // 2], 176, c[2, i], 202)
    for i in range(6): ln(c[2, i // 2], 238, sx[i] + 18, 264); ln(sx[i] + 18, 298, c[3, i // 2], 326, "#86EFAC")
    for i in range(4): ln(c[3, i], 362, c[4, i // 2], 374, "#86EFAC")
    for i in range(2): ln(c[4, i], 410, c[5, 0], 422, "#86EFAC")
    d.line([(762, 238), (762, 326)], color="#94A3B8", width=1.8); d.note(850, 160, "divide", size=16, weight="bold", color="#1E3A8A"); d.note(850, 395, "merge", size=16, weight="bold", color="#166534"); d.write(OUT)

    d = Diagram("merge-step", "Merging two sorted halves", W, 310, "Always take the smaller of the two front elements.")
    f = cells(d, "a", 60, 95, [3, 27, 38, 43], {0: "grey", 1: "interface"}, 70, 46, size=18); g = cells(d, "b", 420, 95, [9, 10, 82], {0: "grey", 1: "interface"}, 70, 46, size=18); ptr(d, f(1), 143, "i", n=18); ptr(d, g(1), 143, "j", n=18)
    h = cells(d, "c", 60, 225, [3, 9, "", "", "", "", ""], {0: "sub", 1: "sub"}, 80, 46, size=18); ptr(d, h(2), 223, "", GOOD, False, 22); d.note(h(2) + 12, 213, "k: 10 comes next", size=14, color=GOOD, weight="bold")
    d.box("n", 700, 90, 275, 120, "27 or 10?\n10 is smaller: take it, j moves on.\nIf both are equal, take the left one.\nThis keeps the method stable.", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("quick-sort-tree", "Quicksort: each pivot is final", W, 380, "4 9 2 7 5, pivot = last element. Smaller ones to the left, larger ones to the right.")
    cells(d, "a", 380, 80, [4, 9, 2, 7, 5], {4: "interface"}, 60, 42, size=17); cells(d, "l", 190, 165, [4, 2], {1: "interface"}, 60, 42, size=17); cell(d, "p", 500, 165, 60, 42, 5, "sub", 17); cells(d, "r", 690, 165, [7, 9], {1: "interface"}, 60, 42, size=17)
    for a, b in (((530, 122), (250, 165)), ((530, 122), (530, 165)), ((530, 122), (750, 165)), ((250, 207), (220, 245)), ((250, 207), (300, 245)), ((750, 207), (720, 245)), ((750, 207), (800, 245))): d.line([a, b], color="#94A3B8", width=2)
    cell(d, "x2", 190, 245, 60, 42, 2, "sub", 17); cell(d, "x4", 270, 245, 60, 42, 4, "white", 17); cell(d, "x7", 690, 245, 60, 42, 7, "white", 17); cell(d, "x9", 770, 245, 60, 42, 9, "sub", 17)
    cells(d, "z", 380, 315, [2, 4, 5, 7, 9], {}, 60, 42, size=17, base="sub"); d.note(30, 191, "smaller than 5", size=13, weight="bold"); d.note(840, 191, "larger than 5", size=13, weight="bold"); d.note(700, 341, "Nothing has to be merged.", size=14, weight="bold", color="#166534"); d.write(OUT)

    d = Diagram("lomuto", "Partitioning with one pass", W, 430, "Pivot 5 is on the right. i marks the border: everything to its left is smaller.")
    rows = (([4, 9, 2, 7, 5], 0, 0, "4 < 5: belongs to the left, i moves on"), ([4, 9, 2, 7, 5], 1, 1, "9 is not smaller: stays"), ([4, 9, 2, 7, 5], 1, 2, "2 < 5: swap with the 9, i moves on"), ([4, 2, 9, 7, 5], 2, 3, "7 is not smaller: stays"), ([4, 2, 5, 7, 9], None, None, "swap the pivot to place i: finished"))
    for k, (a, i, j, t) in enumerate(rows):
        y = 85 + k * 66; kin = {4: "abstract"} if i is not None else {0: "class", 1: "class", 2: "sub", 3: "red", 4: "red"}
        if i is not None:
            kin.update({q: "class" for q in range(i)}); kin.update({q: "red" for q in range(i, j)}); kin[j] = "interface"
        f = cells(d, f"r{k}", 120, y, a, kin, 72, 40, size=17); d.note(560, y + 26, t, size=15, weight="bold", color="#166534" if i is None else "#334155")
        if i is not None: d.note(f(j), y + 55, "j" if i != j else "i, j", size=12, color=HOT, weight="bold", anchor="middle")
        if i is not None and i != j: d.note(f(i), y + 55, "i", size=12, color=BLUE, weight="bold", anchor="middle")
    d.note(120, 418, "Blue: smaller. Red: not smaller. Violet: pivot.", size=13); d.write(OUT)

    d = Diagram("heap-as-array", "The tree is the array", W, 330, "No pointers: the children of index i are at 2i + 1 and 2i + 2.")
    v = [10, 5, 3, 4, 1]; q = btree(d, "t", v, 20, 105, 420, 70, {0: "interface", 1: "sub", 2: "sub"}, 22, size=16)
    for i, (x, y) in q.items(): d.note(x + 26, y - 12, str(i), size=12, color=GREY)
    f = cells(d, "a", 500, 150, v, {0: "interface", 1: "sub", 2: "sub"}, 86, 50, size=19, idx=True)
    for a, b, h, c in ((0, 1, 26, GOOD), (0, 2, 46, GOOD), (1, 3, 66, BLUE), (1, 4, 86, BLUE)): pass
    d.line([(f(0) - 12, 148), (f(0) - 12, 128), (f(1), 128), (f(1), 147)], color=GOOD, width=2, arrow=True); d.line([(f(0) - 12, 128), (f(0) - 12, 108), (f(2), 108), (f(2), 147)], color=GOOD, width=2, arrow=True)
    d.line([(f(1), 220), (f(1), 240), (f(3), 240), (f(3), 220)], color=BLUE, width=2, arrow=True); d.line([(f(1), 240), (f(1), 260), (f(4), 260), (f(4), 220)], color=BLUE, width=2, arrow=True)
    mid(d, 715, 300, "parent of i: (i − 1) / 2", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("heap-sort-steps", "Heap sort", W, 410, "Swap the largest to the end, make the heap one smaller, repair it.")
    for k, (a, n, t) in enumerate((([10, 5, 3, 4, 1], 5, "heap built: largest in front"), ([5, 4, 3, 1, 10], 4, "10 to the end, 1 sinks"), ([4, 1, 3, 5, 10], 3, "5 to the end, 1 sinks"), ([3, 1, 4, 5, 10], 2, "4 to the end"), ([1, 3, 4, 5, 10], 1, "3 to the end: finished"))):
        y = 85 + k * 60; cells(d, f"r{k}", 90, y, a, {i: ("interface" if i == 0 and k < 4 else "class" if i < n and k < 4 else "sub") for i in range(5)}, 66, 42, size=17); d.note(445, y + 27, t, size=15, weight="bold")
        btree(d, f"t{k}", a[:n] if k < 4 else [], 760, y + 6, 180, 26, {0: "interface"}, 11, size=11) if k in (0,) else None
    btree(d, "tt", [5, 4, 3, 1], 750, 220, 200, 60, {0: "interface"}, 17, size=14); mid(d, 850, 385, "the heap after the first step", 12)
    for i in range(5): d.boxes.pop(f"t0{i}", None)
    d.lines = [l for l in d.lines if not (l["points"][0][1] < 170 and l["points"][0][0] > 740)]
    d.note(90, 398, "Blue: heap. Orange: its largest element. Green: sorted.", size=13); d.write(OUT)


def linear(OUT):
    d = Diagram("counting-sort", "Counting sort", W, 430, "4 2 2 8 3 3 1. Not a single comparison between elements.")
    cells(d, "a", 170, 85, [4, 2, 2, 8, 3, 3, 1], {4: "class", 5: "interface"}, 68, 42, size=17, label="input"); cells(d, "c", 170, 170, [0, 1, 2, 2, 1, 0, 0, 0, 1], {3: "class"}, 68, 42, size=17, label="1  count", idx=True); cells(d, "s", 170, 255, [0, 1, 3, 5, 6, 6, 6, 6, 7], {3: "class"}, 68, 42, size=17, label="2  add up"); f = cells(d, "r", 170, 340, [1, 2, 2, 3, 3, 4, 8], {3: "class", 4: "interface"}, 68, 42, size=17, label="3  place", idx=True)
    d.line([(408, 299), (408, 318), (f(4), 318), (f(4), 338)], color=HOT, width=2.2, arrow=True); d.note(500, 322, "five elements are ≤ 3: the last 3 goes to place 5 − 1 = 4", size=14, color=HOT, weight="bold"); d.note(815, 196, "values 0 to 8", size=13)
    d.note(170, 415, "Go through the input from the back. Then equal elements keep their order.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("radix-sort", "Radix sort: digit by digit", W, 450, "Sort by units, then by tens, then by hundreds, each time stable.")
    cols = ([170, 45, 75, 90, 802, 24, 2, 66], [170, 90, 802, 2, 24, 45, 75, 66], [802, 2, 24, 45, 66, 170, 75, 90], [2, 24, 45, 66, 75, 90, 170, 802]); names = ("input", "by units", "by tens", "by hundreds"); dg = (None, 2, 1, 0)
    for k, (c, n) in enumerate(zip(cols, names)):
        x = 60 + k * 240; mid(d, x + 72, 90, n, 16, "#0F172A", "bold")
        for i, v in enumerate(c):
            for j, ch in enumerate(f"{v:03d}"): cell(d, f"c{k}{i}{j}", x + j * 48, 104 + i * 38, 48, 32, ch, "interface" if dg[k] == j else ("sub" if k == 3 else "white"), 15, bold=dg[k] == j or k == 3)
        if k < 3: arr(d, (x + 156, 250), (x + 228, 250))
    mid(d, 500, 432, "170 and 75 both have a 7 in the tens place. 170 stays in front, because it was in front before.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("bucket-sort", "Bucket sort", W, 380, "Ten values between 0 and 1. Bucket = first digit after the point.")
    a = [.78, .17, .39, .26, .72, .94, .21, .12, .23, .68]; cells(d, "a", 90, 80, a, {}, 82, 38, size=15, base="grey", label="input"); B = {}
    for v in a: B.setdefault(int(v * 10), []).append(v)
    for b in range(10):
        x = 90 + b * 82; cell(d, f"b{b}", x + 4, 270, 74, 30, b, "dark", 14)
        for j, v in enumerate(sorted(B.get(b, []))): cell(d, f"v{b}{j}", x + 8, 236 - j * 36, 66, 32, v, "class" if len(B[b]) == 1 else "interface", 14)
    d.note(80, 290, "bucket", size=13, weight="bold", anchor="end"); cells(d, "r", 90, 320, sorted(a), {}, 82, 38, size=15, base="sub", label="result"); d.note(90, 145, "distribute, sort each bucket (at most 3 elements), read from left to right", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("bucket-distribution", "Everything depends on the distribution", W, 320, "The same number of elements and buckets, but a very different effort.")
    for k, (x, t, h, c) in enumerate(((60, "even: O(n)", [1, 2, 1, 1, 2, 1, 1, 1], "sub"), (560, "everything in one bucket", [8, 0, 1, 0, 0, 1, 0, 0], "red"))):
        mid(d, x + 190, 88, t, 16, "#166534" if not k else "#991B1B", "bold")
        for b, n in enumerate(h):
            for j in range(n): cell(d, f"e{k}{b}{j}", x + b * 48, 232 - j * 19, 40, 16, "", c)
        d.line([(x - 8, 252), (x + 384, 252)], color="#334155", width=2)
    mid(d, 250, 285, "1 to 2 elements per bucket", 14); mid(d, 750, 285, "practically the whole sorting remains", 14); d.write(OUT)


def recursion(OUT):
    d = Diagram("call-stack", "factorial(4) on the call stack", W, 390, "Going down, the calls wait. Coming back, each one multiplies.")
    for k in range(4):
        n = 4 - k; x = 40 + k * 135
        for j in range(k + 1): chip(d, f"d{k}{j}", x, 290 - j * 46, 122, 40, f"factorial({4 - j})", "interface" if j == k and k < 3 else "sub" if j == k else "grey", 13)
    mid(d, 300, 350, "call after call: the stack grows", 14, "#9A3412", "bold"); d.note(445, 130, "base case", size=13, weight="bold", color="#166534")
    d.line([(600, 90), (600, 340)], color="#CBD5E1", dashed=True)
    for k, (t, v) in enumerate((("factorial(1)", "1"), ("factorial(2)", "2 · 1 = 2"), ("factorial(3)", "3 · 2 = 6"), ("factorial(4)", "4 · 6 = 24"))):
        y = 90 + k * 60; chip(d, f"r{k}", 640, y, 130, 40, t, "sub", 13); d.note(790, y + 26, "returns " + v, size=16, weight="bold", color="#166534")
        if k < 3: arr(d, (705, y + 40), (705, y + 58), GOOD)
    mid(d, 790, 350, "the results come back: the stack shrinks", 14, "#166534", "bold"); d.write(OUT)

    d = Diagram("fib-tree", "The calls of fib(5)", W, 420, "15 calls for only 6 different questions. The same colour means the same calculation.")
    calltree(d, "fib", 5, 60, 100, 50, 72, {5: "grey", 4: "class", 3: "interface", 2: "abstract", 1: "white", 0: "white"}, 64, size=13)
    d.box("n", 790, 85, 190, 60, "fib(3): 2 times\nfib(2): 3 times", **dict(WARN, size=14)); d.box("m", 790, 300, 190, 82, "Remember each result:\n6 calculations\ninstead of 15", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("subsets-tree", "All subsets of {1, 2, 3}", W, 400, "At each node, the current set is saved. Then add one of the later elements.")
    pos = {"{}": (500, 100), "{1}": (260, 185), "{2}": (570, 185), "{3}": (790, 185), "{1,2}": (150, 270), "{1,3}": (370, 270), "{2,3}": (570, 270), "{1,2,3}": (150, 355)}
    for a, b, t in (("{}", "{1}", "+1"), ("{}", "{2}", "+2"), ("{}", "{3}", "+3"), ("{1}", "{1,2}", "+2"), ("{1}", "{1,3}", "+3"), ("{2}", "{2,3}", "+3"), ("{1,2}", "{1,2,3}", "+3")):
        (x1, y1), (x2, y2) = pos[a], pos[b]; d.line([(x1, y1 + 18), (x2, y2 - 18)], color="#94A3B8", width=2); d.note((x1 + x2) / 2 + 10, (y1 + y2) / 2 + 2, t, size=13, color=HOT, weight="bold")
    for i, (n, (x, y)) in enumerate(pos.items()): chip(d, f"n{i}", x - 48, y - 18, 96, 36, n, "class" if i else "grey", 15)
    d.box("n", 700, 260, 270, 110, "Only later elements\n{2, 1} would be the same as {1, 2}.\nThe variable `start` prevents it.\n2³ = 8 nodes, 8 subsets", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("n-queens", "Four queens", W, 380, "Exactly one queen per row. The fields of a diagonal have something in common.")
    sol = [1, 3, 0, 2]; s = 56
    for r in range(4):
        for c in range(4): cell(d, f"q{r}{c}", 60 + c * s, 100 + r * s, s, s, "♛" if sol[r] == c else "", "sub" if sol[r] == c else ("grey" if (r + c) % 2 else "white"), 26, shape="rect")
    mid(d, 172, 352, "a solution: columns 1, 3, 0, 2", 14, "#166534", "bold")
    for k, (x, t, g) in enumerate(((390, "row − column", lambda r, c: r - c), (700, "row + column", lambda r, c: r + c))):
        for r in range(4):
            for c in range(4): cell(d, f"d{k}{r}{c}", x + c * s, 100 + r * s, s, s, str(g(r, c)).replace("-", "−"), "interface" if g(r, c) == (0 if not k else 3) else "white", 17)
        mid(d, x + 112, 352, f"{t} is constant " + ("↘" if not k else "↙"), 14, "#9A3412", "bold")
    d.write(OUT)

    d = Diagram("explicit-stack", "Preorder with your own stack", W, 370, "Take the top node, output it, push first the right child and then the left one.")
    btree(d, "t", [1, 2, 3, 4, 5], 20, 110, 300, 80, {}, 22, size=17)
    st = (([1], ""), ([3, 2], "1"), ([3, 5, 4], "1 2"), ([3, 5], "1 2 4"), ([3], "1 2 4 5"), ([], "1 2 4 5 3"))
    for k, (s_, o) in enumerate(st):
        x = 355 + k * 104
        for j, v in enumerate(s_): cell(d, f"s{k}{j}", x, 230 - j * 42, 72, 38, v, "interface" if j == len(s_) - 1 else "class", 16)
        d.line([(x - 6, 140), (x - 6, 272), (x + 78, 272), (x + 78, 140)], color="#334155", width=2); mid(d, x + 36, 300, o or "start", 14, "#166534" if o else GREY, "bold")
    d.note(355, 335, "below: the output so far. Orange: the top element, which is next.", size=13); d.write(OUT)


def build(root):
    s = root / "Sorting Algorithms" / "diagrams"
    simple(s); fast(s); linear(s); recursion(root / "Recursion" / "diagrams")
