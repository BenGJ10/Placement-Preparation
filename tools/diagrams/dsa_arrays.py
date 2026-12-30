"""Diagrams for DSA: Basics, Arrays, Strings and Hashing, Searching Algorithms."""
import math

from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"


def basics(OUT):
    d = Diagram("growth-rates", "How the number of steps grows", W, 440, "The same input size, six kinds of algorithms. The steeper the curve, the sooner it becomes unusable.")
    x0, y0, sx, sy = 80, 390, 17.5, 2.9
    d.line([(x0, 85), (x0, y0), (650, y0)], color="#334155", width=2); mid(d, 365, 418, "input size n"); d.note(30, 80, "steps", size=12)
    for name, f, c, lx, ly in (("O(2ⁿ)", lambda n: 2 ** n, "#7F1D1D", 178, 100), ("O(n²)", lambda n: n * n, BAD, 290, 100), ("O(n log n)", lambda n: n * math.log2(max(n, 1)), HOT, 485, 130), ("O(n)", lambda n: n, "#CA8A04", 605, 292), ("O(log n)", lambda n: math.log2(max(n, 1)), GOOD, 610, 366), ("O(1)", lambda n: 1, BLUE, 672, 391)):
        pts = []
        for k in range(10, 311):
            n = k / 10; v = f(n)
            if v > 104: break
            pts.append((x0 + n * sx, y0 - v * sy))
        d.line(pts, color=c, width=3); mid(d, lx, ly, name, 13, c, "bold")
    table(d, "t", 700, 100, [120, 150], [["1", "always 1"], ["log n", "20"], ["n", "1 million"], ["n log n", "20 million"], ["n²", "10¹² ≈ hours"], ["2ⁿ", "never"]], head=["Growth", "n = 1 million"], h=34, size=13); d.write(OUT)

    d = Diagram("merge-recursion-cost", "Why merge sort costs n log n", W, 400, "Halving 8 elements: every level handles all 8 of them, and there are log₂ 8 = 3 levels of merging.")
    ys = (85, 160, 235, 310)
    for l, y in enumerate(ys):
        k = 1 << l; w = 640 / k
        for i in range(k):
            cell(d, f"b{l}_{i}", 40 + i * w + 5, y, w - 10, 42, 8 // k, "class" if l < 3 else "sub", 16)
            if l: d.line([(40 + (i // 2) * w * 2 + w, ys[l - 1] + 42), (40 + i * w + w / 2, y)], color="#94A3B8", width=1.8)
        d.note(710, y + 26, (f"{k} × {8 // k} = 8 steps" if l < 3 else "single elements: sorted"), size=14, weight="bold", color="#1E3A8A" if l < 3 else "#166534")
    d.line([(910, 95), (910, 275)], color=HOT, width=2.4, arrow=True); d.note(922, 180, "3 levels", size=13, color=HOT, weight="bold"); d.note(922, 198, "= log₂ 8", size=13, color=HOT)
    mid(d, 360, 380, "8 steps per level × 3 levels = 24 = n · log₂ n", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("stl-choice", "Which container do I need?", W, 440, "Start with the question. If nothing special is required, take a vector.")
    q = (("Is there a rule for who comes out?", 85), ("Do I search by a key or value?", 205), ("Do I need an order while searching?", 325))
    for i, (t, y) in enumerate(q): chip(d, f"q{i}", 30, y, 270, 56, t, "interface", 13)
    arr(d, (165, 141), (165, 203), GREY); d.note(175, 178, "no", size=12); arr(d, (165, 261), (165, 323), GREY); d.note(175, 298, "yes", size=12)
    opts = ((85, (("stack", "last in, first out", "abstract"), ("queue", "first in, first out", "abstract"), ("priority_queue", "largest first", "abstract"))), (205, (("vector", "index, add at the end", "class"), ("deque", "both ends", "class"))), (325, (("unordered_map / set", "no: O(1)", "sub"), ("map / set", "yes: sorted, O(log n)", "sub"))))
    for r, (y, os) in enumerate(opts):
        arr(d, (300, y + 28), (348, y + 28), GREY); 
        for i, (n, t, k) in enumerate(os): chip(d, f"o{r}{i}", 352 + i * 212, y, 200, 56, f"{n}\n{t}", k, 13)
    d.note(306, 107, "yes", size=12); d.note(306, 227, "no", size=12)
    d.note(780, 238, "by index or simply in order", size=12); d.note(780, 358, "smallest, next larger, ranges", size=12); d.write(OUT)

    d = Diagram("bit-masks", "Four operations on one bit", W, 330, "x = 10110010, the bit i = 4 (counted from the right, starting at 0). The mask is 1 << 4.")
    x = "10110010"; m = "00010000"
    for k, (n, ex, res, note) in enumerate((("Check", "x >> 4 & 1", "00000001", "is it set?  1"), ("Set", "x | (1 << 4)", "10110010", "was 1 already"), ("Clear", "x & ~(1 << 4)", "10100010", "becomes 0"), ("Toggle", "x ^ (1 << 4)", "10100010", "turns into the opposite"))):
        gx = 20 + k * 242; d.group(f"g{k}", "plain", gx, 75, 234, 225, n); d.note(gx + 117, 118, ex, size=15, weight="bold", color="#1E3A8A", anchor="middle")
        cells(d, f"x{k}", gx + 29, 130, x, {3: "interface"}, 22, 30, size=14, label="x"); mm = "11101111" if k == 2 else m
        cells(d, f"m{k}", gx + 29, 168, mm, {3: "object"}, 22, 30, size=14, label="m"); cells(d, f"r{k}", gx + 29, 218, res, {(7 if k == 0 else 3): "sub"}, 22, 30, size=14, label="="); mid(d, gx + 117, 278, note, 13)
    d.write(OUT)

    d = Diagram("xor-pairs", "XOR: pairs disappear", W, 290, "x ^ x = 0 and x ^ 0 = x. The order doesn't matter.")
    f = cells(d, "a", 90, 90, [4, 1, 2, 1, 2], {0: "sub", 1: "class", 3: "class", 2: "abstract", 4: "abstract"}, 60, 48, size=20)
    d.line([(f(1), 138), (f(1), 158), (f(3), 158), (f(3), 138)], color=BLUE, width=2); d.line([(f(2), 138), (f(2), 176), (f(4), 176), (f(4), 138)], color=PURPLE, width=2)
    mid(d, 240, 205, "1 ^ 1 = 0  and  2 ^ 2 = 0", 15); ok(d, 240, 240, "4 ^ 0 ^ 0 = 4", 18)
    table(d, "t", 480, 85, [110, 110, 110, 130], [["4", "000", "100", "100"], ["1", "100", "001", "101"], ["2", "101", "010", "111"], ["1", "111", "001", "110"], ["2", "110", "010", "100 = 4"]], head=["Number", "before", "binary", "after"], h=29, size=14, hot={(4, 3)}, mono=False); d.write(OUT)


def arrays(OUT):
    d = Diagram("two-pointers-sum", "Two numbers with the sum 14", W, 360, "Sorted array. Every step excludes one element for good.")
    a = [1, 3, 4, 6, 8, 11]
    for k, (l, r, t, c) in enumerate(((0, 5, "1 + 11 = 12: too small.\nThe 1 already has the largest partner, so discard it.", None), (1, 5, "3 + 11 = 14: found.", GOOD))):
        y = 90 + k * 130; f = cells(d, f"a{k}", 60, y, a, {**({0: "grey"} if k else {}), l: "interface" if not k else "sub", r: "interface" if not k else "sub"}, 62, 48, size=18)
        ptr(d, f(l), y + 50, "l"); ptr(d, f(r), y + 50, "r", BLUE)
        for j, line in enumerate(t.split("\n")): d.note(480, y + 25 + j * 20, line, size=14, color=c or "#334155", weight="bold" if not j else "normal")
    d.note(60, 340, "Too small: l moves right. Too large: r moves left. At most n steps.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("trapping-rain-water", "Trapping rain water", W, 370, "Heights 0 1 0 2 1 0 1 3 2 1 2 1. Above each bar: min(highest on the left, highest on the right) − height.")
    h = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]; wt = [0, 0, 1, 0, 1, 2, 1, 0, 0, 1, 0, 0]; x, b, u, w = 60, 300, 58, 46
    for i, (v, q) in enumerate(zip(h, wt)):
        if v: cell(d, f"b{i}", x + i * w, b - v * u, w, v * u, v, "grey", 14)
        if q: cell(d, f"w{i}", x + i * w, b - (v + q) * u, w, q * u, f"+{q}", "class", 14)
        mid(d, x + (i + .5) * w, b + 18, str(i), 11, GREY)
    d.line([(x - 8, b), (x + 12 * w + 8, b)], color="#334155", width=2); mid(d, 336, 345, "Water: 1 + 1 + 2 + 1 + 1 = 6", 16, "#1E3A8A", "bold")
    d.box("n", 660, 100, 315, 190, "Bar 5 (height 0)\nhighest on the left: 2\nhighest on the right: 3\nwater: min(2, 3) − 0 = 2\n\nThe lower wall decides. So the side with\nthe smaller maximum can be calculated.", **dict(BLUEBOX, size=14)); d.write(OUT)

    d = Diagram("read-write-pointers", "Remove duplicates in place", W, 330, "read goes through everything. write marks the place for the next new value.")
    for k, (a, rd, wr, kin, t) in enumerate((([1, 1, 2, 2, 3], 2, 1, {0: "sub"}, "read finds a new value: the 2"), ([1, 2, 2, 2, 3], 4, 2, {0: "sub", 1: "sub"}, "write the 2, write moves on. Next new value: 3"), ([1, 2, 3, 2, 3], None, 3, {0: "sub", 1: "sub", 2: "sub"}, "finished: the first 3 places are the result"))):
        y = 100 + k * 76; f = cells(d, f"a{k}", 160, y, a, kin, 56, 40, size=17, label=f"step {k + 1}")
        if rd is not None: ptr(d, f(rd), y - 2, "", BLUE, False, 16); d.note(f(rd) + 8, y - 8, "read", size=12, color=BLUE, weight="bold")
        d.note(480, y + 25, t, size=14, weight="bold" if k == 2 else "normal", color="#166534" if k == 2 else "#334155"); ptr(d, f(wr), y + 42, "", HOT, True, 16); d.note(f(wr) + 10, y + 56, "write", size=12, color=HOT, weight="bold")
    d.write(OUT)

    d = Diagram("fixed-window", "A window of size 3 moves on", W, 300, "Two neighbouring windows share all elements except two.")
    a = [2, 1, 5, 1, 3, 2]
    for k, t in ((0, "2 + 1 + 5 = 8"), (1, "8 − 2 + 1 = 7"), (2, "7 − 1 + 3 = 9 → the largest")):
        y = 85 + k * 68; kin = {i: "class" for i in range(k, k + 3)}
        if k: kin[k - 1] = "red"; kin[k + 2] = "sub"
        cells(d, f"a{k}", 60, y, a, kin, 62, 46, size=18); d.note(470, y + 30, t, size=17, weight="bold", color="#166534" if k == 2 else "#0F172A")
    for i, (k, t) in enumerate((("red", "goes out"), ("sub", "comes in"), ("class", "stays"))): cell(d, f"l{i}", 740, 95 + i * 45, 28, 28, "", k); d.note(778, 114 + i * 45, t, size=14)
    d.write(OUT)

    d = Diagram("variable-window", "Longest part without a repeated character", W, 430, 'The word is "abcabcbb". r takes in a character. If it is there twice, l moves until it is unique again.')
    s = "abcabcbb"; rows = ((0, 2, "3 different characters: length 3"), (1, 3, "a came again: l behind the old a"), (2, 4, "b came again"), (3, 5, "c came again"), (5, 6, "b came again: l jumps behind the old b"), (7, 7, "b came again"))
    for k, (l, r, t) in enumerate(rows):
        y = 78 + k * 54; cells(d, f"a{k}", 60, y, s, {i: ("sub" if not k else "class") for i in range(l, r + 1)}, 48, 40, size=17); d.note(470, y + 25, t, size=14, weight="bold" if not k else "normal"); d.note(880, y + 25, f"length {r - l + 1}", size=14, weight="bold", color="#166534" if r - l == 2 else "#334155")
    mid(d, 500, 417, "l and r only ever move to the right: at most 2n steps.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("prefix-sum", "The sum of any range with one subtraction", W, 320, "P[i] is the sum of the first i elements. P[0] = 0.")
    f = cells(d, "a", 146, 95, [3, 1, 4, 1, 5, 9], {2: "sub", 3: "sub", 4: "sub"}, 86, 46, size=18, label="a", lw=60); g = cells(d, "p", 103, 185, [0, 3, 4, 8, 9, 14, 23], {2: "red", 5: "class"}, 86, 46, size=18, idx=True, label="P")
    for i in range(6): d.line([(f(i), 141), (g(i + 1), 185)], color="#CBD5E1", width=1.8, arrow=True)
    mid(d, 400, 290, "a[2] + a[3] + a[4]  =  P[5] − P[2]  =  14 − 4  =  10", 18, "#0F172A", "bold")
    d.box("n", 740, 95, 235, 136, "Like stones on a road\nKilometre 14 minus\nkilometre 4: the way\nbetween them is 10.", **dict(BLUEBOX, size=14)); d.write(OUT)

    d = Diagram("prefix-hashmap", "Two equal prefix sums", W, 300, "If the running sum returns to an earlier value, everything in between adds up to 0.")
    f = cells(d, "a", 176, 100, [3, 4, -7, 5, 2], {0: "sub", 1: "sub", 2: "sub"}, 92, 46, size=18, label="a", lw=60); g = cells(d, "p", 130, 185, [0, 3, 7, 0, 5, 7], {0: "interface", 3: "interface"}, 92, 46, size=18, label="P")
    d.line([(g(0), 233), (g(0), 258), (g(3), 258), (g(3), 233)], color=HOT, width=2.4); mid(d, g(1.5), 280, "equal: 3 + 4 − 7 = 0", 15, HOT, "bold")
    d.box("n", 720, 95, 255, 160, "Looking for the sum k\nAt every prefix P: how often\ndid P − k occur before?\n\nThe hash map counts it.\nIt starts with {0: 1}.", **dict(WARN, size=14)); d.write(OUT)

    d = Diagram("prefix-2d", "The sum of a rectangle", W, 330, "P stores the sum from the top left corner. The corner is subtracted twice, so add it once again.")
    for k, (t, area) in enumerate((("whole", lambda r, c: True), ("− top", lambda r, c: r < 2), ("− left", lambda r, c: c < 2), ("+ corner", lambda r, c: r < 2 and c < 2))):
        x = 35 + k * 190; grid(d, f"g{k}", x, 85, [[""] * 5 for _ in range(4)], 32, 38, {(r, c): ("sub" if k == 0 and r >= 2 and c >= 2 else ("class" if k == 0 else "object" if k == 3 else "red")) for r in range(4) for c in range(5) if area(r, c)})
        mid(d, x + 80, 262, t, 16, "#0F172A", "bold")
        if k < 3: mid(d, x + 175, 168, "−" if k < 2 else "+", 24, HOT, "bold")
    cell(d, "r", 805, 125, 150, 76, "wanted\nrectangle", "sub", 15); mid(d, 792, 170, "=", 24, HOT, "bold"); mid(d, 500, 303, "P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1]", 16, "#1E3A8A", "bold"); d.write(OUT)

    d = Diagram("difference-array", "Many updates of whole ranges", W, 370, "+5 on [1, 3] and +2 on [2, 5]. Only the beginning and the end of each range change.")
    rows = (("+5 on [1, 3]", ["0", "+5", "0", "0", "−5", "0", "0"], {1: "sub", 4: "red"}), ("+2 on [2, 5]", ["0", "+5", "+2", "0", "−5", "0", "−2"], {1: "sub", 2: "sub", 4: "red", 6: "red"}), ("running sum", ["0", "5", "7", "7", "2", "2", "0"], {i: "class" for i in range(6)}))
    for k, (n, v, kin) in enumerate(rows): f = cells(d, f"r{k}", 170, 85 + k * 84, v, kin, 74, 46, size=18, label=n, idx=k == 2)
    arr(d, (200, 234), (640, 234), BLUE); d.note(655, 238, "add up from left to right", size=13, color=BLUE, weight="bold")
    d.box("n", 745, 85, 230, 118, "Begin of the range: + x\nEnd + 1: − x\n\n2 steps per update,\nhowever long the range is.", **dict(WARN, size=14)); mid(d, 428, 345, "Finished array: 0 5 7 7 2 2", 16, "#1E3A8A", "bold"); d.write(OUT)

    d = Diagram("difference-2d", "Add 3 to a rectangle", W, 340, "Rows 1 to 2, columns 1 to 3. Four corners change, then two running sums do the rest.")
    A = [["0"] * 5 for _ in range(4)]; A[1][1] = "+3"; A[1][4] = "−3"; A[3][1] = "−3"; A[3][4] = "+3"
    B = [["0"] * 5, ["0", "3", "3", "3", "0"], ["0"] * 5, ["0", "−3", "−3", "−3", "0"]]; D = [["0"] * 5, ["0", "3", "3", "3", "0"], ["0", "3", "3", "3", "0"], ["0"] * 5]
    for k, (t, M) in enumerate((("four corners", A), ("add up each row →", B), ("add up each column ↓", D))):
        x = 45 + k * 325; grid(d, f"g{k}", x, 90, M, 50, 46, {(r, c): "sub" if not M[r][c].startswith("−") else "red" for r in range(4) for c in range(5) if M[r][c] != "0"}, 16); mid(d, x + 125, 302, t, 15, "#0F172A", "bold")
        if k < 2: arr(d, (x + 258, 182), (x + 318, 182))
    d.write(OUT)

    d = Diagram("array-decision", "Which pattern fits?", W, 470, "Four questions lead to the pattern.")
    qs = ("Is a contiguous part wanted?", "Fixed length, or condition with\nonly positive numbers?", "Is it sorted, or may I sort it?", "Does each element ask for its\nnext larger or smaller one?")
    pos = ((370, 80, 260), (90, 190, 280), (630, 190, 280), (630, 300, 280))
    for i, ((x, y, w), t) in enumerate(zip(pos, qs)): chip(d, f"q{i}", x, y, w, 54, t, "interface", 13, header=False)
    d.line([(370, 107), (230, 107), (230, 188)], color=GREY, arrow=True, width=2); d.note(270, 100, "yes", size=13, weight="bold"); d.line([(630, 107), (770, 107), (770, 188)], color=GREY, arrow=True, width=2); d.note(690, 100, "no", size=13, weight="bold")
    for i, (x, t, n, k) in enumerate(((40, "Sliding window", "yes", "sub"), (240, "Prefix sum +\nhash map", "no", "sub"))): chip(d, f"a{i}", x, 300, 180, 54, t, k, 14); d.line([(x + 90, 246), (x + 90, 298)], color=GREY, arrow=True, width=2); d.note(x + 98, 278, n, size=13, weight="bold")
    chip(d, "a2", 445, 190, 150, 54, "Two pointers,\nbinary search", "sub", 14); arr(d, (628, 217), (598, 217), GREY); d.note(602, 208, "yes", size=12, weight="bold"); arr(d, (770, 244), (770, 298), GREY); d.note(778, 278, "no", size=13, weight="bold")
    chip(d, "a3", 445, 300, 150, 54, "Monotonic stack", "sub", 14); arr(d, (628, 327), (598, 327), GREY); d.note(602, 318, "yes", size=12, weight="bold"); arr(d, (770, 354), (770, 398), GREY); d.note(778, 382, "no", size=13, weight="bold"); chip(d, "a4", 630, 400, 280, 46, "Hash map, heap, greedy or DP", "class", 14)
    d.note(40, 405, "Many updates of ranges, one query at the end:", size=13); d.note(40, 425, "difference array", size=14, weight="bold", color="#166534"); d.write(OUT)

    d = Diagram("kadane", "Continue or start anew?", W, 350, "If the sum so far is negative, it only does harm: start again at the current element.")
    a = [-2, 1, -3, 4, -1, 2, 1, -5, 4]; cur = [-2, 1, -2, 4, 3, 5, 6, 1, 5]; best = [-2, 1, 1, 4, 4, 5, 6, 6, 6]; fm = lambda v: str(v).replace("-", "−")
    f = cells(d, "a", 160, 85, [fm(v) for v in a], {i: "sub" for i in range(3, 7)}, 74, 46, size=18, label="a", lw=14); cells(d, "c", 160, 165, [fm(v) for v in cur], {0: "interface", 1: "interface", 3: "interface"}, 74, 46, size=18, label="ends here", lw=14); cells(d, "b", 160, 245, [fm(v) for v in best], {6: "class"}, 74, 46, size=18, label="best so far", lw=14)
    d.note(840, 192, "orange: start", size=13, color=HOT, weight="bold"); d.note(840, 210, "anew", size=13, color=HOT, weight="bold"); d.note(840, 112, "green: result", size=13, color="#166534", weight="bold"); mid(d, 493, 328, "4 − 1 + 2 + 1 = 6", 17, "#166534", "bold"); d.write(OUT)

    d = Diagram("boyer-moore", "Finding the majority by cancelling", W, 300, "2 2 1 1 1 2 2. Each vote for another number cancels one vote for the candidate.")
    a = [2, 2, 1, 1, 1, 2, 2]; cand = [2, 2, 2, 2, 1, 1, 2]; cnt = [1, 2, 1, 0, 1, 0, 1]
    cells(d, "a", 160, 85, a, {i: "class" if v == 2 else "interface" for i, v in enumerate(a)}, 84, 46, size=18, label="number", lw=14); cells(d, "c", 160, 150, cand, {i: "class" if v == 2 else "interface" for i, v in enumerate(cand)}, 84, 40, size=16, label="candidate", lw=14); cells(d, "n", 160, 200, cnt, {3: "red", 5: "red"}, 84, 40, size=16, label="counter", lw=14)
    d.note(770, 215, "0: the next number", size=13, color="#991B1B", weight="bold"); d.note(770, 233, "becomes the candidate", size=13, color="#991B1B"); mid(d, 454, 275, "The majority can't be cancelled completely. 2 remains.", 15, "#1E3A8A", "bold"); d.write(OUT)

    d = Diagram("matrix-rotate", "Rotate by 90° clockwise", W, 300, "Two simple steps instead of one complicated one.")
    kin = {(0, 0): "class", (0, 1): "class", (0, 2): "class"}
    grid(d, "a", 70, 90, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 62, 50, kin, 20); grid(d, "b", 405, 90, [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 62, 50, {(i, 0): "class" for i in range(3)}, 20); grid(d, "c", 740, 90, [[7, 4, 1], [8, 5, 2], [9, 6, 3]], 62, 50, {(i, 2): "class" for i in range(3)}, 20)
    for x, t, s in ((330, "transpose", "rows → columns"), (665, "reverse", "each row")): arr(d, (x - 62, 165), (x + 62, 165)); mid(d, x, 150, t, 14, HOT, "bold"); mid(d, x, 185, s, 12)
    for x, t in ((163, "before"), (498, "mirrored at the diagonal"), (833, "rotated")): mid(d, x, 268, t, 14, "#0F172A", "bold")
    d.write(OUT)


def strings(OUT):
    d = Diagram("hash-chaining", "Collisions become a short list", W, 360, "index = hash(key) % 5. Two keys with the same index share a bucket.")
    ks = (("Asha", 3), ("Ben", 0), ("Kiran", 3), ("Meera", 1), ("Zoya", 3))
    for i, (n, b) in enumerate(ks): chip(d, f"k{i}", 40, 80 + i * 52, 110, 38, n, "interface" if b == 3 else "class", 14); d.line([(150, 99 + i * 52), (242, 206)], color="#CBD5E1", width=1.8)
    d.box("h", 240, 170, 130, 72, "hash function\n% 5", **C(CODE, size=13)); 
    ent = {0: ["Ben"], 1: ["Meera"], 3: ["Asha", "Kiran", "Zoya"]}
    for b in range(5):
        y = 80 + b * 52; cell(d, f"b{b}", 480, y, 50, 38, b, "dark", 15); arr(d, (372, 206), (478, y + 19), HOT if b == 3 else "#CBD5E1")
        for j, n in enumerate(ent.get(b, [])): chip(d, f"e{b}{j}", 575 + j * 135, y, 100, 38, n, "interface" if b == 3 else "class", 14); arr(d, (530 if not j else 540 + j * 135, y + 19), (573 + j * 135, y + 19), GREY)
        if b not in ent: d.note(575, y + 24, "empty", size=13)
    d.note(575, 345, "To find Zoya: go to bucket 3 and compare three names.", size=14, weight="bold", color="#9A3412"); d.write(OUT)

    d = Diagram("open-addressing", "Linear probing", W, 320, "index = key % 10. All entries stay in the array itself.")
    f = cells(d, "a", 60, 110, ["", 11, 12, 22, "", 15, "", 37, "", ""], {1: "class", 2: "class", 3: "sub", 5: "class", 7: "class"}, 80, 52, size=18, idx=True)
    d.note(60, 88, "insert 22:   22 % 10 = 2", size=16, weight="bold", color="#0F172A"); ptr(d, f(2), 186, "occupied by 12", BAD); d.line([(f(2) + 58, 232), (f(3) + 12, 232), (f(3) + 12, 190)], color=GOOD, width=2.4, arrow=True); d.note(f(3) + 24, 226, "next place is free: 3", size=13, color=GOOD, weight="bold")
    d.note(60, 292, "Searching follows the same path and stops at the first empty place. So deleted places need a mark.", size=14); d.write(OUT)

    d = Diagram("kmp-shift", "KMP: never go back in the text", W, 390, "Text ABABABC, pattern ABABC. After a mismatch, the table says how much already fits.")
    t = "ABABABC"; p = "ABABC"; w = 58
    for k, (off, good_, b, note) in enumerate(((0, 4, 4, "4 characters fit, then A ≠ C.\nlps[3] = 2: the last two (AB) are\nalso the beginning of the pattern."), (2, 5, None, "Move the pattern by 4 − 2 = 2.\nThe first AB doesn't have to be\ncompared again. Found!"))):
        y = 85 + k * 150; cells(d, f"t{k}", 80, y, t, {}, w, 40, size=17, label="text", base="grey"); cells(d, f"p{k}", 80 + off * w, y + 48, p, {i: ("red" if i == b else ("interface" if (k == 0 and i in (2, 3)) or (k == 1 and i < 2) else "sub")) for i in range(5)}, w, 40, size=17)
        for j, line in enumerate(note.split("\n")): d.note(540, y + 28 + j * 22, line, size=15, weight="bold" if j == 0 else "normal", color="#0F172A" if j == 0 else "#545B64")
    d.note(80, 372, "Orange = the same two letters. They are the reason why nothing has to be compared twice.", size=13, color=HOT, weight="bold"); d.write(OUT)

    d = Diagram("rolling-hash", "The hash value rolls along", W, 310, "Digits as characters, base 10: easy to follow. Looking for 415 in 314152.")
    s = "314152"
    for k, (h, t) in enumerate((("314", "314 ≠ 415"), ("141", "(314 − 3·100) · 10 + 1 = 141"), ("415", "(141 − 1·100) · 10 + 5 = 415 → equal: compare the characters"))):
        y = 85 + k * 66; kin = {i: "class" for i in range(k, k + 3)}
        if k: kin[k - 1] = "red"; kin[k + 2] = "sub"
        cells(d, f"a{k}", 50, y, s, kin, 56, 44, size=18); d.note(420, y + 28, t, size=16, weight="bold", color="#166534" if k == 2 else "#334155")
    mid(d, 500, 292, "Take away the old character, shift, add the new one: O(1), however long the pattern is.", 14, "#0F172A", "bold"); d.write(OUT)


def searching(OUT):
    d = Diagram("binary-search", "Searching for 23", W, 390, "In each step, the middle decides which half can be forgotten.")
    a = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for k, (lo, hi, m, t) in enumerate(((0, 9, 4, "16 < 23: everything up to here is too small"), (5, 9, 7, "56 > 23: everything from here on is too large"), (5, 6, 5, "found at index 5"))):
        y = 80 + k * 98; kin = {i: "grey" for i in range(10) if not lo <= i <= hi}; kin[m] = "sub" if k == 2 else "interface"
        f = cells(d, f"a{k}", 40, y, a, kin, 56, 44, size=17, idx=k == 2); d.note(630, y + 28, t, size=14, weight="bold", color="#166534" if k == 2 else "#334155")
        if k < 2: ptr(d, f(m), y + 46, "", HOT, n=14); d.note(f(m) + 10, y + 62, "mid", size=12, color=HOT, weight="bold")
    mid(d, 500, 376, "10 → 5 → 2 elements. For a million elements, 20 steps are enough.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("lower-upper-bound", "lower_bound and upper_bound", W, 270, "Looking for 3 in {1, 2, 3, 3, 3, 5, 8}.")
    f = cells(d, "a", 150, 100, [1, 2, 3, 3, 3, 5, 8], {2: "sub", 3: "sub", 4: "sub"}, 80, 50, size=19, idx=True)
    ptr(d, f(2), 172, "lower_bound = 2", HOT, n=20); ptr(d, f(5), 172, "upper_bound = 5", BLUE, n=20); mid(d, f(2), 224, "first one ≥ 3", 12); mid(d, f(5), 224, "first one > 3", 12)
    d.box("n", 745, 95, 230, 130, "Follows from both\nfirst 3:  index 2\nlast 3:  index 5 − 1 = 4\nnumber of 3s:  5 − 2 = 3", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("rotated-search", "Searching in a rotated array", W, 320, "4 5 6 7 0 1 2, looking for 0. One half is always sorted, and there you can decide.")
    f = cells(d, "a", 60, 90, [4, 5, 6, 7, 0, 1, 2], {0: "class", 1: "class", 2: "class", 3: "interface", 4: "sub"}, 66, 48, size=19); ptr(d, f(3), 140, "mid", n=18)
    d.line([(60, 180), (324, 180)], color=BLUE, width=3); mid(d, 180, 202, "4 ≤ 7: this half is sorted", 13, BLUE, "bold"); d.note(560, 105, "Is 0 between 4 and 7? No.", size=15, weight="bold", color="#0F172A"); d.note(560, 128, "So it must be on the right.", size=15)
    f = cells(d, "b", 60, 235, [4, 5, 6, 7, 0, 1, 2], {**{i: "grey" for i in range(4)}, 4: "sub", 5: "interface"}, 66, 48, size=19); d.note(f(5), 302, "mid", size=13, color=HOT, weight="bold", anchor="middle")
    d.note(560, 255, "0 ≤ 1: the left half (0, 1) is sorted.", size=15, weight="bold", color="#0F172A"); d.note(560, 278, "0 lies in it: go left and find it.", size=15); d.write(OUT)

    d = Diagram("answer-space", "Searching for the answer itself", W, 300, "Koko eats k bananas per hour. Piles 3 6 7 11, 8 hours. Which is the smallest sufficient k?")
    f = cells(d, "k", 70, 100, list(range(1, 12)), {i: "red" if i < 3 else "sub" for i in range(11)}, 76, 50, size=19, label="k", lw=14)
    for i in range(11): mid(d, f(i), 175, "✗" if i < 3 else "✓", 20, BAD if i < 3 else GOOD, "bold")
    d.line([(298, 88), (298, 190)], color=HOT, width=3); mid(d, 298, 210, "one border", 14, HOT, "bold"); mid(d, 180, 240, "too slow: more than 8 hours", 14, "#991B1B", "bold"); mid(d, 610, 240, "fast enough", 14, "#166534", "bold"); mid(d, 500, 278, "Binary search finds the first ✓. The check for one k costs O(n).", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("split-array", "Split into at most 2 parts", W, 320, "7 2 5 10 8. Is a limit for the sum of each part sufficient? Fill greedily, begin a new part when it is full.")
    x = 60; u = 24
    for k, (lim, parts, res) in enumerate(((17, ((7, 2, 5), (10,), (8,)), "3 parts: the limit is too small"), (18, ((7, 2, 5), (10, 8)), "2 parts: 18 is sufficient, and the smallest"))):
        y = 90 + k * 100; d.note(60, y + 28, f"limit {lim}", size=16, weight="bold", color="#0F172A"); cx = 170
        for pi, pt in enumerate(parts):
            for j, v in enumerate(pt): cell(d, f"c{k}{pi}{j}", cx, y, v * 13, 46, v, ("class", "interface", "abstract")[pi], 16); cx += v * 13
            mid(d, cx - sum(pt) * 6.5, y + 64, f"= {sum(pt)}", 13); cx += 24
        d.note(655, y + 28, res, size=15, weight="bold", color="#166534" if k else "#991B1B")
    mid(d, 500, 300, "Binary search between the largest element (10) and the total sum (32).", 14, "#0F172A", "bold"); d.write(OUT)


def build(root):
    o = lambda s: root / s / "diagrams"
    basics(o("Basics")); arrays(o("Arrays")); strings(o("Strings and Hashing")); searching(o("Searching Algorithms"))
