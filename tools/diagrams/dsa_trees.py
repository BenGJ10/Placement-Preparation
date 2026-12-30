"""Diagrams for DSA: Trees, Heaps and Greedy."""
from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"


def trees(OUT):
    d = Diagram("tree-terms", "The terms of a tree", W, 390, "Every node except the root has exactly one parent.")
    q = btree(d, "t", ["A", "B", "C", "D", "E", "F", None, None, None, None, "G"], 60, 105, 560, 82, {0: "interface", 3: "sub", 5: "sub", 10: "sub"}, 23, size=17)
    for l in range(4): d.line([(40, 105 + l * 82), (640, 105 + l * 82)], color="#E2E8F0", dashed=True); d.note(655, 110 + l * 82, f"depth {l}", size=13)
    d.note(q[0][0] + 32, 98, "root", size=14, weight="bold", color="#9A3412"); d.note(q[5][0] + 32, q[5][1] - 8, "leaf", size=14, weight="bold", color="#166534")
    d.box("n", 740, 90, 235, 250, "Looking at B\nparent: A\nchildren: D and E\nsibling: C\nancestor: A\nsubtree: B, D, E, G\ndepth: 1 (from above)\nheight: 2 (down to G)\n\nGreen: leaves", **dict(BLUEBOX, size=14)); d.write(OUT)

    d = Diagram("tree-recursion", "Asking the children", W, 370, "depth(node) = max(left, right) + 1. The answers come from the bottom to the top.")
    q = btree(d, "t", [1, 2, 3, None, 4], 60, 110, 480, 85, {}, 23, size=17); ans = {0: 3, 1: 2, 2: 1, 4: 1}
    for i, (x, y) in q.items(): d.note(x + 30, y + 6, f"returns {ans[i]}", size=14, weight="bold", color="#166534")
    d.box("n", 640, 90, 335, 200, "Always the same recipe\n1. Empty tree: return 0\n2. l = answer of the left child\n3. r = answer of the right child\n4. combine them: max(l, r) + 1\n\nFor the sum: l + r + value\nFor the number of nodes: l + r + 1", **dict(OKBOX, size=14)); mid(d, 300, 350, "Node 1 only sees two numbers: 2 and 1. It doesn't need to know more.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("tree-levels", "Each level has twice as many places", W, 380, "Counting starts at level 0.")
    btree(d, "t", list(range(1, 16)), 20, 100, 640, 74, {}, 19, size=14)
    for l in range(4): d.note(690, 106 + l * 74, f"level {l}: 2{'⁰¹²³'[l]} = {2 ** l} node" + ("s" if l else ""), size=15, weight="bold", color="#1E3A8A"); d.note(860, 106 + l * 74, f"together {2 ** (l + 1) - 1}", size=14)
    mid(d, 500, 362, "The last level alone (8) has more nodes than all the others together (7).", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("tree-shapes", "Five shapes", W, 330, "Look at the gaps and at the number of children.")
    S = (("Full", "0 or 2 children", [1, 1, 1, None, None, 1, 1], "class"), ("Complete", "filled from the left", [1, 1, 1, 1, 1, 1], "sub"), ("Perfect", "no gaps at all", [1] * 7, "interface"), ("Balanced", "heights differ by at most 1", [1, 1, 1, None, 1, None, 1], "abstract"))
    for k, (n, t, v, c) in enumerate(S): d.group(f"g{k}", "plain", 15 + k * 196, 75, 188, 230, n); btree(d, f"t{k}", ["" if z else None for z in v], 22 + k * 196, 130, 174, 58, {}, 13, c); mid(d, 109 + k * 196, 288, t, 12.5 if k < 3 else 11)
    d.group("g4", "plain", 799, 75, 186, 230, "Degenerate"); pts = [(840 + i * 30, 125 + i * 42) for i in range(4)]
    for i in range(3): link(d, pts[i], pts[i + 1], 13, arrow=False, color="#94A3B8")
    for i, q in enumerate(pts): ball(d, f"z{i}", *q, "", "red", 13)
    mid(d, 892, 288, "really a list", 12.5); d.write(OUT)

    d = Diagram("tree-traversals", "The same tree in four orders", W, 390, "Pre, in and post say when the node itself has its turn.")
    btree(d, "t", [1, 2, 3, 4, 5, None, 6], 20, 120, 380, 88, {}, 24, size=18)
    for k, (n, r, o, c, h) in enumerate((("Preorder", "node, left, right", "124536", "class", 0), ("Inorder", "left, node, right", "425136", "sub", 3), ("Postorder", "left, right, node", "452631", "interface", 5), ("Level order", "row by row", "123456", "abstract", 0))):
        y = 85 + k * 72; d.note(440, y + 18, n, size=16, weight="bold", color="#0F172A"); d.note(440, y + 38, r, size=13); cells(d, f"o{k}", 610, y, o, {h: "white"}, 54, 44, size=18, base=c)
    d.note(440, 375, "White: the place of the root (1).", size=13); d.write(OUT)

    d = Diagram("level-order-queue", "Level order with a queue", W, 370, "Take from the front, add the children at the back. One round = one level.")
    btree(d, "t", [1, 2, 3, 4, 5, None, 6], 20, 115, 340, 85, {0: "interface", 1: "class", 2: "class", 3: "sub", 4: "sub", 6: "sub"}, 23, size=17)
    for k, (q, o, t) in enumerate((("1", "–", "at the beginning"), ("23", "1", "round 1: takes 1, adds 2 and 3"), ("456", "2 3", "round 2: takes 2 and 3, adds 4, 5, 6"), ("", "4 5 6", "round 3: takes all three, nothing is added"))):
        y = 85 + k * 66; d.line([(420, y - 2), (610, y - 2)], color="#334155", width=2); d.line([(420, y + 44), (610, y + 44)], color="#334155", width=2)
        for i, v in enumerate(q): cell(d, f"q{k}{i}", 428 + i * 58, y, 52, 42, v, ("interface", "class", "sub")[k] if q else "grey", 17)
        d.note(635, y + 18, t, size=14, weight="bold", color="#0F172A"); d.note(635, y + 38, f"output: {o}", size=13)
    d.write(OUT)

    d = Diagram("inorder-stack", "Inorder without recursion", W, 380, "Go left and push everything. Pop = output. Then go to the right.")
    btree(d, "t", [1, 2, 3, 4, 5], 20, 110, 300, 82, {}, 23, size=17)
    for k, (s, o, t) in enumerate((("124", "", "go left"), ("12", "4", "pop 4"), ("1", "4 2", "pop 2,\ngo to 5"), ("15", "4 2", "push 5"), ("1", "4 2 5", "pop 5"), ("", "4 2 5 1", "pop 1,\ngo to 3"), ("", "4 2 5 1 3", "push and\npop 3"))):
        x = 345 + k * 92
        for j, v in enumerate(s): cell(d, f"s{k}{j}", x, 218 - j * 40, 66, 36, v, "interface" if j == len(s) - 1 else "class", 16)
        d.line([(x - 5, 130), (x - 5, 258), (x + 71, 258), (x + 71, 130)], color="#334155", width=2); mid(d, x + 33, 282, o or "–", 13, "#166534", "bold")
        for i, l in enumerate(t.split("\n")): mid(d, x + 33, 306 + i * 16, l, 12)
    d.note(345, 360, "Green: the output so far. It is 4 2 5 1 3 at the end.", size=13); d.write(OUT)


def bst(OUT):
    V = [8, 3, 10, 1, 6, None, 14, None, None, 4, 7]
    d = Diagram("bst-search", "Searching for 7", W, 400, "Smaller: to the left. Larger: to the right. Each comparison discards one side.")
    q = btree(d, "t", V, 30, 110, 560, 82, {0: "interface", 1: "interface", 4: "interface", 10: "sub", 2: "grey", 6: "grey", 3: "grey", 9: "grey"}, 23, hot=(1, 4, 10), size=16)
    for k, t in enumerate(("7 < 8: go left", "7 > 3: go right", "7 > 6: go right", "found after 4 steps")): d.note(660, 116 + k * 82, t, size=16, weight="bold", color="#166534" if k == 3 else "#9A3412")
    d.note(660, 388, "Grey: was never looked at.", size=13); d.write(OUT)

    d = Diagram("bst-invalid", "Not a binary search tree", W, 330, "Every child is on the correct side of its parent, and still something is wrong.")
    q = btree(d, "t", [5, 1, 8, None, None, 4, 9], 40, 110, 420, 82, {5: "red"}, 24, hot=(5,), hotc=BAD, size=18); d.note(q[5][0] - 130, q[5][1] + 6, "4 < 5 !", size=16, weight="bold", color="#991B1B")
    d.box("n", 540, 95, 430, 170, "The whole right side of 5 must be larger than 5\n4 < 8, so it is correct for its parent.\nBut 4 < 5, and it lies to the right of 5.\n\nTherefore pass a range downwards:\nfor this place, (5, 8) is permitted.", **dict(BADBOX, size=15)); d.write(OUT)

    d = Diagram("bst-shapes", "The order of insertion decides on the shape", W, 370, "The same five values.")
    mid(d, 230, 92, "4, 2, 6, 1, 3", 17, "#166534", "bold"); btree(d, "a", [4, 2, 6, 1, 3], 50, 135, 360, 80, {}, 23, "sub", size=17); mid(d, 230, 345, "height 2: at most 3 comparisons", 14)
    mid(d, 720, 92, "1, 2, 3, 4, 6", 17, "#991B1B", "bold"); p = [(560 + i * 80, 125 + i * 45) for i in range(5)]
    for i in range(4): link(d, p[i], p[i + 1], 21, arrow=False, color="#94A3B8")
    for i, v in enumerate((1, 2, 3, 4, 6)): ball(d, f"b{i}", *p[i], v, "red", 21, 16)
    mid(d, 720, 345, "height 4: as slow as a list", 14); d.write(OUT)

    d = Diagram("bst-delete", "Three cases when deleting", W, 440, "Red: the node to be deleted. Green: what takes its place.")
    for k, (n, v, k1, v2, k2, t) in enumerate((("Leaf", [8, 3, 10, 1, 6], {3: "red"}, [8, 3, 10, None, 6], {}, "simply remove it"), ("One child", [8, 3, 10, None, 6], {1: "red", 4: "sub"}, [8, 6, 10], {1: "sub"}, "the child moves up"), ("Two children", [8, 3, 12, None, None, 10, 14], {0: "red", 5: "sub"}, [10, 3, 12, None, None, None, 14], {0: "sub"}, "smallest one on the right side"))):
        x = 15 + k * 327; d.group(f"g{k}", "plain", x, 72, 316, 344, n)
        btree(d, f"a{k}", v, x + 20, 118, 276, 46, k1, 17, size=14); btree(d, f"b{k}", v2, x + 20, 270, 276, 46, k2, 17, size=14); arr(d, (x + 158, 222), (x + 158, 246)); mid(d, x + 158, 405, t, 13, "#166534", "bold")
    d.write(OUT)


def problems(OUT):
    d = Diagram("tree-diameter", "Diameter: one value goes up, another one is remembered", W, 420, "At node 2, the path bends: 1 + 2 = 3 edges. The parent can only extend one arm.")
    v = [1, 2, 3, 4, 5, None, None, None, None, None, 7]; q = btree(d, "t", v, 40, 110, 480, 82, {1: "interface", 3: "sub", 4: "sub", 10: "sub"}, 23, hot=(3, 4, 10), hotc=GOOD, size=17)
    d.note(q[1][0] - 112, q[1][1] + 24, "left arm 1", size=13, weight="bold", color="#166534"); d.note(q[1][0] + 34, q[1][1] + 24, "right arm 2", size=13, weight="bold", color="#166534")
    d.box("n", 570, 95, 405, 100, "Updated: best = max(best, 1 + 2) = 3\nThis path is a candidate for the answer.\nIt bends, so nobody can extend it.", **dict(OKBOX, size=15)); d.box("m", 570, 215, 405, 100, "Returned: max(1, 2) + 1 = 3 nodes\nThe longer arm including node 2.\nThe parent continues to count with it.", **dict(WARN, size=15)); mid(d, 500, 404, "At node 1: 3 + 1 = 4 edges, namely 7 → 5 → 2 → 1 → 3. That is the final answer.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("tree-lca", "Lowest common ancestor of 6 and 4", W, 400, "Every node reports upwards what it has found below it.")
    q = btree(d, "t", [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 40, 110, 560, 82, {1: "sub", 3: "interface", 10: "interface"}, 23, hot=(3, 4, 10), size=17)
    d.note(q[3][0] - 78, q[3][1] + 6, "\"6\"", size=15, weight="bold", color="#9A3412"); d.note(q[10][0] + 32, q[10][1] + 6, "\"4\"", size=15, weight="bold", color="#9A3412"); d.note(q[1][0] - 172, q[1][1] - 14, "both sides report", size=14, weight="bold", color="#166534"); d.note(q[1][0] - 172, q[1][1] + 4, "→ this is the LCA", size=14, weight="bold", color="#166534")
    d.box("n", 660, 100, 315, 180, "What a node returns\nnothing found: null\nis p or q itself: itself\nreport from one side: pass it on\nreports from both sides: itself\n\nNode 1 finds nothing: null", **dict(BLUEBOX, size=14)); d.write(OUT)

    d = Diagram("tree-views", "Rows and columns", W, 420, "Left child: column − 1. Right child: column + 1.")
    q = btree(d, "t", [1, 2, 3, 4, 5, 6, 7], 60, 120, 560, 90, {}, 24, size=18); X = {-2: 130, -1: 200, 0: 340, 1: 480, 2: 550}
    pos = {0: (340, 120), 1: (240, 210), 2: (440, 210), 3: (140, 300), 4: (322, 300), 5: (358, 300), 6: (540, 300)}
    d.boxes.clear(); d.lines.clear()
    for c in range(-2, 3): d.line([(340 + c * 100, 90), (340 + c * 100, 350)], color="#CBD5E1", dashed=True); mid(d, 340 + c * 100, 372, str(c).replace("-", "−"), 14, GREY, "bold")
    d.note(60, 377, "column", size=12)
    for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)): link(d, pos[a], pos[b], 24, arrow=False, color="#94A3B8")
    for i, p in pos.items(): ball(d, f"n{i}", *p, i + 1, "sub" if i in (0, 2, 6) else "class", 18 if i in (4, 5) else 24, 17)
    d.box("a", 640, 85, 335, 74, "Right view: 1 3 7 (green)\nthe last one of each level", **dict(OKBOX, size=14)); d.box("b", 640, 172, 335, 74, "Top view: 4 2 1 3 7\nthe first one of each column", **dict(BLUEBOX, size=14)); d.box("c", 640, 259, 335, 74, "Bottom view: 4 2 6 3 7\nthe last one of each column", **dict(WARN, size=14)); d.note(640, 372, "5 and 6 share column 0.", size=13); d.write(OUT)

    d = Diagram("distance-k", "All nodes with distance 2 from node 5", W, 400, "With links to the parents, you can also go upwards. Then a BFS starts at the target.")
    q = btree(d, "t", [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 40, 110, 560, 82, {1: "interface", 0: "class", 3: "class", 4: "class", 2: "sub", 9: "sub", 10: "sub", 5: "grey", 6: "grey"}, 23, size=17)
    d.line([(q[1][0] + 8, q[1][1] - 24), (q[0][0] - 28, q[0][1] - 8)], color=HOT, width=2.6, arrow=True); d.note(190, 118, "up as well", size=13, color=HOT, weight="bold")
    for i, (k, t) in enumerate((("interface", "start: 5"), ("class", "distance 1: 3, 6, 2"), ("sub", "distance 2: 1, 7, 4"), ("grey", "farther away"))): cell(d, f"l{i}", 680, 105 + i * 50, 32, 32, "", k); d.note(726, 127 + i * 50, t, size=16, weight="bold" if i == 2 else "normal")
    d.write(OUT)

    d = Diagram("tree-build", "Rebuilding a tree", W, 390, "Preorder names the root, inorder divides the rest into left and right.")
    cells(d, "p", 170, 90, [3, 9, 20, 15, 7], {0: "interface", 1: "class", 2: "sub", 3: "sub", 4: "sub"}, 66, 44, size=17, label="preorder"); f = cells(d, "i", 170, 190, [9, 3, 15, 20, 7], {1: "interface", 0: "class", 2: "sub", 3: "sub", 4: "sub"}, 66, 44, size=17, label="inorder")
    d.line([(203, 136), (203, 160), (f(1), 160), (f(1), 188)], color=HOT, width=2.4, arrow=True); d.note(f(1) + 12, 176, "the first in preorder is the root", size=13, color=HOT, weight="bold"); mid(d, f(0), 254, "left", 14, "#1E3A8A", "bold"); mid(d, f(3), 254, "right", 14, "#166534", "bold")
    btree(d, "t", [3, 9, 20, None, None, 15, 7], 570, 105, 400, 85, {0: "interface", 1: "class", 2: "sub", 5: "sub", 6: "sub"}, 23, size=17); d.note(80, 310, "Right side, the same again: preorder 20 15 7, inorder 15 20 7.", size=14, weight="bold", color="#0F172A"); d.note(80, 334, "The root is 20, 15 is on the left, 7 on the right.", size=14); d.write(OUT)


def balanced(OUT):
    d = Diagram("tree-rotation", "Right rotation", W, 380, "x moves up, y moves down, and B changes its parent.")
    def tri(id, x, y, t, k): 
        c = {"class": ("#DBEAFE", "#3B82F6"), "sub": ("#DCFCE7", "#22C55E"), "object": ("#FEF9C3", "#EAB308")}[k]; d.poly([(x, y), (x - 38, y + 72), (x + 38, y + 72)], *c); mid(d, x, y + 52, t, 18, "#0F172A", "bold")
    for a, b in (((270, 115), (180, 190)), ((270, 115), (350, 172)), ((180, 190), (110, 247)), ((180, 190), (250, 247)), ((730, 115), (640, 172)), ((730, 115), (820, 190)), ((820, 190), (750, 247)), ((820, 190), (890, 247))): d.line([a, b], color="#94A3B8", width=2)
    ball(d, "y", 270, 115, "y", "interface", 25, 19); ball(d, "x", 180, 190, "x", "abstract", 25, 19); tri("a", 110, 247, "A", "class"); tri("b", 250, 247, "B", "object"); tri("c", 350, 172, "C", "sub")
    ball(d, "x2", 730, 115, "x", "abstract", 25, 19); ball(d, "y2", 820, 190, "y", "interface", 25, 19); tri("a2", 640, 172, "A", "class"); tri("b2", 750, 247, "B", "object"); tri("c2", 890, 247, "C", "sub")
    arr(d, (425, 190), (560, 190)); mid(d, 492, 175, "rotate right", 15, HOT, "bold"); mid(d, 500, 362, "Inorder is the same on both sides: A x B y C", 16, "#166534", "bold"); d.write(OUT)

    d = Diagram("avl-cases", "The four cases in an AVL tree", W, 410, "Red: the balance is +2 or −2 here. Orange: the new node.")
    sh = {"LL": [(70, 0), (35, 55), (0, 110)], "RR": [(0, 0), (35, 55), (70, 110)], "LR": [(70, 0), (10, 55), (45, 110)], "RL": [(0, 0), (60, 55), (25, 110)]}
    for k, (n, lab, t) in enumerate((("LL", "321", "rotate right"), ("RR", "123", "rotate left"), ("LR", "312", "left at the child,\nthen right"), ("RL", "132", "right at the child,\nthen left"))):
        x = 15 + k * 245; d.group(f"g{k}", "plain", x, 72, 236, 312, f"{n}: {'straight line' if k < 2 else 'kink'}"); p = [(x + 82 + a, 118 + b) for a, b in sh[n]]
        for i in range(2): link(d, p[i], p[i + 1], 18, arrow=False, color="#94A3B8")
        for i in range(3): ball(d, f"n{k}{i}", *p[i], lab[i], ("red", "class", "interface")[i], 18, 15)
        for i, l in enumerate(t.split("\n")): mid(d, x + 118, 266 + i * 16, l, 13, HOT, "bold")
        btree(d, f"r{k}", [2, 1, 3], x + 38, 316, 160, 42, {}, 16, "sub", size=14)
    d.write(OUT)

    d = Diagram("red-black-tree", "A red-black tree", W, 400, "No two reds in a row. Every path down contains the same number of black nodes.")
    q = btree(d, "t", [13, 8, 17, 1, 11, 15, 25, None, 6, None, None, None, None, 22, 27], 30, 110, 640, 78, {0: "dark", 1: "red", 2: "red", 3: "dark", 4: "dark", 5: "dark", 6: "dark", 8: "red", 13: "red", 14: "red"}, 22, size=15)
    d.box("n", 700, 95, 275, 230, "Black nodes on each path: 2\n13 → 8 → 1 → 6:  13 and 1\n13 → 8 → 11:  13 and 11\n13 → 17 → 25 → 22:  13 and 25\n\nThe shortest path: only black\nThe longest: red and black in turn\n→ at most twice as long", **dict(INFO, size=14)); d.write(OUT)

    d = Diagram("trie", "A trie with car, card, cat and dog", W, 430, "Every edge is a letter. Double border and green: a word ends here.")
    P_ = {"": (300, 105), "c": (180, 175), "d": (460, 175), "ca": (180, 245), "do": (460, 245), "car": (100, 315), "cat": (260, 315), "dog": (460, 315), "card": (100, 385)}
    for k in P_:
        if k: a, b = P_[k[:-1]], P_[k]; link(d, a, b, 22, arrow=False, label=k[-1], off=(-13 if b[0] <= a[0] else 13, 2), lcolor=HOT, color="#94A3B8", size=17)
    for i, (k, p) in enumerate(P_.items()):
        w = k in ("car", "card", "cat", "dog"); ball(d, f"n{i}", *p, k if k else "root", "sub" if w else "class" if k else "grey", 23, 13); d.boxes[f"n{i}"]["double"] = w
    d.box("n", 600, 95, 370, 100, "search(\"ca\") → false\nThe path exists, but no word ends there.", **dict(BADBOX, size=15)); d.box("m", 600, 215, 370, 80, "startsWith(\"ca\") → true\nThe path exists. That is enough.", **dict(OKBOX, size=15)); d.note(600, 340, "4 words with 13 letters need only 8 edges.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("xor-trie", "The best partner for 5 = 101", W, 380, "Stored: 2 = 010, 3 = 011, 4 = 100, 6 = 110. For each bit, the opposite one is wanted.")
    P_ = {"": (290, 105), "0": (150, 180), "1": (430, 180), "01": (150, 255), "10": (360, 255), "11": (500, 255), "010": (90, 330), "011": (210, 330), "100": (360, 330), "110": (500, 330)}; hot = ("0", "01", "010")
    for k in P_:
        if k: a, b = P_[k[:-1]], P_[k]; link(d, a, b, 20, arrow=False, label=k[-1], off=(-13 if b[0] <= a[0] else 13, 2), lcolor=HOT if k in hot else GREY, color=HOT if k in hot else "#94A3B8", width=3.4 if k in hot else 1.8, size=16)
    for i, (k, p) in enumerate(P_.items()): ball(d, f"n{i}", *p, int(k, 2) if len(k) == 3 else "", "interface" if k == "010" else "class" if len(k) == 3 else "grey", 20, 16)
    for i, t in enumerate(("bit 1 of 5 is 1 → take the 0  ✓", "bit 2 of 5 is 0 → take the 1  ✓", "bit 3 of 5 is 1 → take the 0  ✓")): d.note(590, 186 + i * 75, t, size=15, weight="bold", color="#166534")
    d.note(590, 118, "5 ^ 2 = 101 ^ 010 = 111 = 7", size=18, weight="bold", color="#0F172A"); d.write(OUT)


def ranges(OUT):
    d = Diagram("segment-tree", "A segment tree for sums", W, 420, "Array: 2 1 5 3 4 6. Asked for: the sum from index 1 to 4.")
    N = {"0-5": (500, 105, 21), "0-2": (270, 185, 8), "3-5": (730, 185, 13), "0-1": (170, 265, 3), "2-2": (370, 265, 5), "3-4": (630, 265, 7), "5-5": (830, 265, 6), "0-0": (110, 345, 2), "1-1": (230, 345, 1), "3-3": (570, 345, 3), "4-4": (690, 345, 4)}
    for a, b in (("0-5", "0-2"), ("0-5", "3-5"), ("0-2", "0-1"), ("0-2", "2-2"), ("3-5", "3-4"), ("3-5", "5-5"), ("0-1", "0-0"), ("0-1", "1-1"), ("3-4", "3-3"), ("3-4", "4-4")): d.line([N[a][:2], N[b][:2]], color="#94A3B8", width=1.8)
    for k, (x, y, v) in N.items(): chip(d, "n" + k, x - 48, y - 23, 96, 46, f"{v}\n[{k.replace('-', ', ')}]" if k[0] != k[2] else f"{v}\n[{k[0]}]", "sub" if k in ("1-1", "2-2", "3-4") else "grey" if k in ("0-0", "5-5", "3-3", "4-4") else "class", 13)
    mid(d, 500, 402, "Three finished nodes are enough: 1 + 5 + 7 = 13", 16, "#166534", "bold"); d.write(OUT)

    d = Diagram("fenwick-tree", "Fenwick tree: who is responsible for what?", W, 400, "t[i] stores the sum of the block that ends at i. Its length is the lowest set bit, i & −i.")
    x0, w = 130, 92
    for i in range(1, 9):
        l = i & -i; lv = l.bit_length() - 1; cell(d, f"b{i}", x0 + (i - l) * w + 3, 88 + lv * 48, l * w - 6, 38, f"t[{i}]" + ("" if l == 1 else f" = {i - l + 1} to {i}"), "interface" if i in (4, 6) else "class", 14)
    cells(d, "a", x0, 290, [2, 1, 5, 3, 4, 6, 7, 2], {}, w, 40, size=16, label="value"); 
    for i in range(1, 9): mid(d, x0 + (i - .5) * w, 348, f"{i} = {i:04b}", 12)
    for k, t in enumerate((1, 2, 4, 8)): d.note(118, 112 + k * 48, f"length {t}", size=12, anchor="end")
    mid(d, 500, 382, "sum(6) = t[6] + t[4]. From 6 = 0110, remove the lowest bit: 0100 = 4, then 0.", 15, "#9A3412", "bold"); d.write(OUT)

    d = Diagram("lazy-propagation", "Lazy propagation: add 3 to [0, 1]", W, 370, "The note +3 stays at the node. The children only learn about it when somebody asks.")
    for k, (x, t, c, note) in enumerate(((30, "after the update", ("+3", "", ""), (9, 2, 1)), (520, "query [0, 0]: pass the note on", ("", "+3", "+3"), (9, 5, 4)))):
        mid(d, x + 225, 92, t, 16, "#0F172A", "bold"); P_ = ((x + 280, 130, 17 if k == 0 else 17, "[0, 3]"), (x + 150, 210, note[0], "[0, 1]"), (x + 390, 210, 8, "[2, 3]"), (x + 80, 295, note[1], "[0]"), (x + 220, 295, note[2], "[1]"))
        for a, b in ((0, 1), (0, 2), (1, 3), (1, 4)): d.line([P_[a][:2], P_[b][:2]], color="#94A3B8", width=1.8)
        for i, (px, py, v, r) in enumerate(P_): chip(d, f"n{k}{i}", px - 42, py - 23, 84, 46, f"{v}\n{r}", ("class", "interface", "class", "red" if False else "grey", "grey")[i] if k == 0 else ("class", "class", "class", "sub", "sub")[i], 14)
        if k == 0: d.box("note", P_[1][0] - 120, 192, 66, 30, "+3", **C(WARN, size=15)); d.note(P_[3][0] - 60, 345, "old values, nobody has asked yet", size=13)
        else: d.note(P_[3][0] - 60, 345, "2 + 3 = 5 and 1 + 3 = 4", size=13, weight="bold", color="#166534")
    d.write(OUT)


def heaps(OUT):
    d = Diagram("heap-push-pop", "Inserting and removing in a min-heap", W, 400, "Rising: compare with the parent. Sinking: compare with the smaller child.")
    d.group("g0", "plain", 15, 72, 480, 305, "push(1): put it at the end, let it rise"); d.group("g1", "plain", 505, 72, 480, 305, "pop(): the last one goes to the top and sinks")
    btree(d, "a", [2, 4, 3, 7, 5, 1], 25, 125, 220, 66, {5: "interface"}, 18, size=15); arr(d, (245, 200), (272, 200)); btree(d, "b", [1, 4, 2, 7, 5, 3], 270, 125, 220, 66, {0: "interface"}, 18, hot=(2, 5), size=15); mid(d, 255, 345, "1 < 3: swap, 1 < 2: swap", 14, "#9A3412", "bold")
    btree(d, "c", [3, 4, 2, 7, 5], 515, 125, 220, 66, {0: "interface", 2: "sub"}, 18, size=15); arr(d, (735, 200), (762, 200)); btree(d, "e", [2, 4, 3, 7, 5], 760, 125, 220, 66, {2: "interface"}, 18, hot=(2,), size=15); mid(d, 745, 345, "smaller child is 2: swap with it", 14, "#9A3412", "bold"); d.write(OUT)

    d = Diagram("top-k-heap", "The 3 largest elements of a stream", W, 340, "Min-heap with 3 places. The weakest of the best is on top.")
    for k, (h, x, t, c) in enumerate((([5, 8, 9], 3, "3 < 5: not good enough", "red"), ([5, 8, 9], 7, "7 > 5: the 5 has to go", "sub"), ([7, 8, 9], None, "the new weakest is 7", None))):
        gx = 30 + k * 325; btree(d, f"t{k}", h, gx, 140, 190, 78, {0: "interface"}, 24, size=18); mid(d, gx + 145, 290, t, 15, "#991B1B" if k == 0 else "#166534", "bold")
        if x: ball(d, f"x{k}", gx + 215, 110, x, c, 22, 17); d.line([(gx + 192, 118), (gx + 123, 136)], color=BAD if k == 0 else GOOD, width=2, arrow=True, dashed=k == 0)
    d.note(30, 325, "Whoever wants to get in has to beat the last one on the list.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("k-way-merge", "Merging three sorted lists", W, 330, "The heap contains only the front element of each list.")
    L = ([1, 4, 5], [1, 3, 4], [2, 6]); hd = (1, 0, 0)
    for k, l in enumerate(L): cells(d, f"l{k}", 100, 90 + k * 62, l, {**{i: "grey" for i in range(hd[k])}, hd[k]: "interface"}, 62, 44, size=17, label=f"list {k + 1}"); arr(d, (100 + (hd[k] + 1) * 62 if False else 290, 112 + k * 62), (440, 175), GREY)
    btree(d, "h", [1, 4, 2], 445, 135, 200, 75, {}, 23, "interface", size=17); mid(d, 545, 258, "heap: 3 elements", 13); arr(d, (650, 170), (715, 170)); cells(d, "r", 725, 148, [1, 1, 2], {0: "sub", 1: "sub"}, 62, 44, size=17, base="white"); d.note(725, 215, "Next is the 1 from list 2.", size=14, weight="bold", color="#166534"); d.note(725, 235, "After it, its successor 3", size=13); d.note(725, 252, "enters the heap.", size=13)
    mid(d, 500, 312, "Every element enters the heap once: O(N log k).", 14, "#0F172A", "bold"); d.boxes["r1"]["dashed"] = True; d.boxes["r2"]["text"] = ""; d.write(OUT)

    d = Diagram("two-heaps", "The median between two heaps", W, 340, "Numbers so far: 1 2 5 8. The smaller half on the left, the larger half on the right.")
    d.group("g0", "az", 40, 80, 400, 190, "Max-heap: smaller half"); d.group("g1", "asg", 560, 80, 400, 190, "Min-heap: larger half")
    ball(d, "a", 330, 145, 2, "class", 28, 20); ball(d, "b", 200, 215, 1, "class", 28, 20); link(d, (330, 145), (200, 215), 28, arrow=False); ball(d, "c", 670, 145, 5, "interface", 28, 20); ball(d, "e", 800, 215, 8, "interface", 28, 20); link(d, (670, 145), (800, 215), 28, arrow=False)
    d.line([(362, 145), (450, 145)], color=GOOD, width=2.4, arrow=True); d.line([(638, 145), (550, 145)], color=GOOD, width=2.4, arrow=True); mid(d, 500, 150, "3.5", 22, "#166534", "bold"); mid(d, 500, 172, "(2 + 5) / 2", 13)
    mid(d, 500, 312, "The left heap has the same number of elements or one more. With an odd number, its top is the median.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("greedy-coins", "Always take the largest coin?", W, 330, "The same strategy, two different sets of coins.")
    for k, (x, t, cs, g, b, kind) in enumerate(((30, "Coins 50, 20, 10. Amount 60", "", (50, 10), (50, 10), "region"), (510, "Coins 4, 3, 1. Amount 6", "", (4, 1, 1), (3, 3), "secure"))):
        d.group(f"g{k}", kind, x, 75, 460, 225, t); d.note(x + 25, 145, "greedy", size=15, weight="bold"); d.note(x + 25, 215, "best", size=15, weight="bold")
        for i, v in enumerate(g): ball(d, f"a{k}{i}", x + 130 + i * 62, 140, v, "sub" if k == 0 else "red", 26, 17)
        for i, v in enumerate(b): ball(d, f"b{k}{i}", x + 130 + i * 62, 210, v, "sub", 26, 17)
        d.note(x + 330, 146, f"{len(g)} coins", size=15); d.note(x + 330, 216, f"{len(b)} coins", size=15); (ok if k == 0 else bad)(d, x + 230, 278, "greedy is right" if k == 0 else "greedy is wrong: use DP", 15)
    d.write(OUT)

    d = Diagram("activity-selection", "As many events as possible", W, 380, "Sorted by their end. Take an event if it begins after the last one taken has ended.")
    ev = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (8, 11)]; tk = (0, 3, 5); X = lambda t: 110 + t * 66
    for t in range(0, 12): d.line([(X(t), 85), (X(t), 330)], color="#E2E8F0"); mid(d, X(t), 350, str(t), 12, GREY)
    for i, (a, b) in enumerate(ev): cell(d, f"e{i}", X(a), 90 + i * 40, (b - a) * 66, 32, f"{a} – {b}", "sub" if i in tk else "red", 14); d.note(X(b) + 10, 111 + i * 40, "taken" if i in tk else "overlaps", size=12, color="#166534" if i in tk else "#991B1B", weight="bold")
    d.note(110, 372, "The one that ends first leaves the most room for the others.", size=14, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("jump-game", "As few jumps as possible", W, 320, "Array 2 3 1 1 4. The number says how far you may jump at most.")
    f = cells(d, "a", 150, 130, [2, 3, 1, 1, 4], {0: "interface", 1: "class", 2: "class", 3: "sub", 4: "sub"}, 120, 56, size=20, idx=True)
    d.line([(f(0), 126), (f(0), 100), (f(1), 100), (f(1), 127)], color=HOT, width=2.4, arrow=True); d.line([(f(1), 100), (f(1) + 20, 84), (f(4), 84), (f(4), 127)], color=BLUE, width=2.4, arrow=True); mid(d, f(0) + 60, 93, "jump 1", 13, HOT, "bold"); mid(d, f(3), 78, "jump 2", 13, BLUE, "bold")
    for x1, x2, t, c in ((270, 510, "reachable with 1 jump", BLUE), (510, 750, "reachable with 2 jumps", GOOD)): d.line([(x1 + 4, 222), (x2 - 4, 222)], color=c, width=4); mid(d, (x1 + x2) / 2, 245, t, 14, c, "bold")
    mid(d, 500, 296, "From section 1, the farthest reach is index 1 + 3 = 4. How exactly you get there doesn't matter.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("interval-overlap", "Do two intervals overlap?", W, 330, "It is easier to ask when they do not.")
    def iv(id, x, y, w, t, k): cell(d, id, x, y, w, 34, t, k, 14)
    d.group("g0", "region", 25, 75, 300, 220, "No overlap"); iv("a", 45, 115, 110, "A", "class"); iv("b", 190, 155, 110, "B", "interface"); mid(d, 175, 230, "one ends before", 14); mid(d, 175, 250, "the other begins", 14)
    d.group("g1", "secure", 340, 75, 635, 220, "Overlap: three kinds, one rule")
    iv("c", 360, 115, 120, "A", "class"); iv("e", 420, 155, 120, "B", "interface"); iv("f", 570, 115, 180, "A", "class"); iv("g", 615, 155, 80, "B", "interface"); iv("h", 850, 115, 105, "A", "class"); iv("i", 790, 155, 110, "B", "interface")
    mid(d, 657, 235, "A.start < B.end  and  B.start < A.end", 17, "#0F172A", "bold"); mid(d, 657, 262, "common part: from max(starts) to min(ends)", 14); d.write(OUT)

    d = Diagram("merge-intervals", "Merging intervals", W, 350, "[1,3] [2,6] [8,10] [15,18], sorted by start.")
    X = lambda t: 80 + t * 47
    for t in range(0, 19): d.line([(X(t), 85), (X(t), 290)], color="#EEF2F7"); mid(d, X(t), 308, str(t), 11, GREY)
    for i, (a, b, y) in enumerate(((1, 3, 95), (2, 6, 137), (8, 10, 95), (15, 18, 95))): cell(d, f"i{i}", X(a), y, (b - a) * 47, 34, f"{a} – {b}", "interface" if i < 2 else "class", 14)
    for i, (a, b) in enumerate(((1, 6), (8, 10), (15, 18))): cell(d, f"r{i}", X(a), 235, (b - a) * 47, 38, f"{a} – {b}", "sub", 15)
    arr(d, (X(3.5), 178), (X(3.5), 230)); d.note(X(4), 208, "2 ≤ 3: extend the last one to max(3, 6)", size=14, color=HOT, weight="bold"); mid(d, 500, 336, "8 > 6: no overlap, so a new interval begins.", 14); d.write(OUT)

    d = Diagram("sweep-line", "How many rooms at the same time?", W, 400, "Meetings 9–11, 10–12, 10–14, 11–13. +1 at every start, −1 at every end.")
    X = lambda t: 120 + (t - 9) * 160
    for t in range(9, 15): d.line([(X(t), 80), (X(t), 335)], color="#E2E8F0"); mid(d, X(t), 385, f"{t}:00", 13, GREY)
    for i, (a, b) in enumerate(((9, 11), (10, 12), (10, 14), (11, 13))): cell(d, f"m{i}", X(a), 88 + i * 38, (b - a) * 160, 32, f"{a} – {b}", "class", 14)
    for a, b, n in ((9, 10, 1), (10, 11, 3), (11, 12, 3), (12, 13, 2), (13, 14, 1)): cell(d, f"c{a}", X(a), 350 - n * 32, 160, n * 32, n, "interface" if n == 3 else "grey", 17)
    d.note(20, 330, "at the same", size=12); d.note(20, 345, "time", size=12); d.note(X(12) + 60, 262, "3 rooms are needed", size=16, weight="bold", color="#9A3412"); d.write(OUT)


def build(root):
    t = root / "Trees" / "diagrams"
    trees(t); bst(t); problems(t); balanced(t); ranges(t); heaps(root / "Heaps and Greedy" / "diagrams")
