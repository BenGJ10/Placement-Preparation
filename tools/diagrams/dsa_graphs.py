"""Diagrams for DSA: Graphs."""
import math

from algo import *
from gen import Diagram

SUBJECT_DIR = "DSA"
SOFT = "#94A3B8"


def intro(OUT):
    d = Diagram("graph-kinds", "Three kinds of graphs", W, 330, "The same four nodes.")
    for k, (n, t, dirc, lab) in enumerate((("Undirected", "friendship: both ways", False, ("", "", "", "")), ("Directed", "follows: one way only", True, ("", "", "", "")), ("Weighted", "distance in km", False, (4, 1, 7, 3)))):
        x = 20 + k * 325; d.group(f"g{k}", "plain", x, 72, 312, 235, n); N = {"A": (x + 70, 135), "B": (x + 240, 125), "C": (x + 85, 235), "D": (x + 235, 230)}
        graph(d, f"n{k}", N, [("A", "B", dict(label=lab[0])), ("A", "C", dict(label=lab[1], off=(-14, 4))), ("B", "C", dict(label=lab[2], off=(6, -10))), ("C", "D", dict(label=lab[3]))], {}, 22, dirc, ("class", "abstract", "interface")[k], 16); mid(d, x + 156, 290, t, 14)
    d.write(OUT)

    d = Diagram("graph-storage", "One graph, two ways of storing it", W, 350, "Four nodes, four undirected edges.")
    graph(d, "n", {"0": (80, 120), "1": (240, 110), "2": (90, 260), "3": (250, 250)}, [("0", "1"), ("0", "2"), ("1", "2"), ("2", "3")], {}, 24, size=17)
    adj = ("1 2", "0 2", "0 1 3", "2"); mid(d, 480, 92, "adjacency list", 16, "#0F172A", "bold")
    for i, a in enumerate(adj):
        cell(d, f"h{i}", 360, 108 + i * 48, 44, 40, i, "dark", 16); arr(d, (404, 128 + i * 48), (434, 128 + i * 48), GREY); cells(d, f"l{i}", 438, 108 + i * 48, a.split(), {}, 48, 40, size=16, base="sub")
    M = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]; mid(d, 800, 92, "adjacency matrix", 16, "#0F172A", "bold"); grid(d, "m", 700, 126, M, 50, 42, {(r, c): "interface" for r in range(4) for c in range(4) if M[r][c]}, 16, range(4), range(4))
    mid(d, 470, 330, "memory: V + 2E entries", 14, "#166534", "bold"); mid(d, 800, 330, "memory: V · V entries", 14, "#9A3412", "bold"); d.write(OUT)

    d = Diagram("bipartite", "Two colours, neighbours must differ", W, 340, "Colour the neighbours alternately. It fails with a cycle of odd length.")
    ring_ = lambda cx, cy, r, n: [(cx + r * math.sin(2 * math.pi * i / n), cy - r * math.cos(2 * math.pi * i / n)) for i in range(n)]
    for k, (cx, n) in enumerate(((260, 4), (740, 5))):
        p = ring_(cx, 185, 85, n)
        for i in range(n): c = k and i == n - 1; link(d, p[i], p[(i + 1) % n], 24, BAD if c else SOFT, 4 if c else 2, arrow=False)
        for i, q in enumerate(p): ball(d, f"n{k}{i}", *q, i, "class" if i % 2 == 0 else "interface", 24, 17)
    ok(d, 260, 315, "4 nodes in a cycle: works", 15); bad(d, 740, 315, "5 nodes: 4 and 0 have the same colour", 15); d.write(OUT)

    d = Diagram("bfs-waves", "BFS spreads in waves", W, 410, "Start: S. The rings show the distance.")
    for r, c in ((300, "#F8FAFC"), (205, "#F1F5F9"), (110, "#E2E8F0")): pass
    cx, cy = 330, 235
    for r, f in ((165, "#F0FDF4"), (110, "#FFF7ED"), (55, "#EFF6FF")): d.ring(cx, cy, r, "#CBD5E1", True, 1.6, f)
    pt = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))); N = {"S": (cx, cy), "A": pt(80, 200), "B": pt(80, 320), "C": pt(80, 80), "D": pt(138, 170), "E": pt(138, 250), "F": pt(138, 350), "G": pt(138, 45)}
    K = {"S": "dark", "A": "class", "B": "class", "C": "class", "D": "interface", "E": "interface", "F": "interface", "G": "interface"}
    graph(d, "n", N, [("S", "A"), ("S", "B"), ("S", "C"), ("A", "D"), ("A", "E"), ("B", "F"), ("C", "G")], K, 20)
    for i, (t, q, k) in enumerate((("distance 0", "S", "dark"), ("distance 1", "A B C", "class"), ("distance 2", "D E F G", "interface"))):
        y = 105 + i * 62; d.note(580, y + 27, t, size=15, weight="bold"); cells(d, f"q{i}", 690, y, q.split(), {}, 52, 42, size=17, base=k)
    d.box("n", 580, 300, 390, 80, "The queue contains the waves one after another\nFirst everything with distance 1, then everything with\ndistance 2. So the first arrival is the shortest path.", **dict(OKBOX, size=14)); d.write(OUT)

    d = Diagram("multi-source-bfs", "Two sources at the same time", W, 340, "Rotten oranges (0) infect their neighbours every minute. The number says when.")
    G = [[0, 1, 2, 3, 3], [1, 2, 3, 3, 2], [2, 3, 3, 2, 1], [3, 3, 2, 1, 0]]; K = ("red", "interface", "object", "sub"); grid(d, "g", 60, 90, G, 72, 52, {(r, c): K[G[r][c]] for r in range(4) for c in range(5)}, 20)
    for i, (k, t) in enumerate((("red", "start: both are in the queue at the beginning"), ("interface", "after 1 minute"), ("object", "after 2 minutes"), ("sub", "after 3 minutes: finished"))): cell(d, f"l{i}", 480, 98 + i * 52, 32, 32, i, k, 15); d.note(526, 120 + i * 52, t, size=16, weight="bold" if i == 0 else "normal")
    mid(d, 500, 326, "Only one BFS, and each cell is visited once, however many sources there are.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("dfs-order", "DFS goes deep first", W, 390, "0 is connected with 1 and 2, 1 with 3 and 4, 4 with 5, and 5 with 2.")
    N = {"0": (270, 110), "1": (150, 185), "2": (400, 185), "3": (80, 270), "4": (220, 270), "5": (320, 340)}
    graph(d, "n", N, [("0", "1", dict(color=HOT, width=3, arrow=True)), ("0", "2", dict(dashed=True, arrow=False)), ("1", "3", dict(color=HOT, width=3, arrow=True)), ("1", "4", dict(color=HOT, width=3, arrow=True)), ("4", "5", dict(color=HOT, width=3, arrow=True)), ("5", "2", dict(color=HOT, width=3, arrow=True))], {}, 23, size=17)
    for n, o, dx, dy in (("0", "1st", 38, -8), ("1", "2nd", -62, -8), ("3", "3rd", -20, 42), ("4", "4th", -62, 24), ("5", "5th", 34, 14), ("2", "6th", 34, 4)): d.note(N[n][0] + dx, N[n][1] + dy, o, size=14, weight="bold", color="#9A3412")
    d.box("n", 520, 95, 450, 130, "Order: 0 1 3 4 5 2\n3 is a dead end: back to 1, and then to 4.\n2 is reached via 5, although it is a direct neighbour of 0.\nSo DFS does not find the shortest path.", **dict(WARN, size=14)); d.box("m", 520, 245, 450, 90, "Orange: the edges that DFS uses\nThey form a tree. The dashed edge 0 – 2 leads to a node\nthat has already been visited.", **dict(BLUEBOX, size=14)); d.write(OUT)

    d = Diagram("islands", "Counting islands", W, 350, "Go through all cells. At each piece of land that hasn't been visited, start a DFS that sinks the whole island.")
    G = ["11000", "11000", "00100", "00011"]; K = {(0, 0): "interface", (0, 1): "interface", (1, 0): "interface", (1, 1): "interface", (2, 2): "sub", (3, 3): "abstract", (3, 4): "abstract"}; grid(d, "g", 60, 90, [list(r) for r in G], 72, 54, {**{(r, c): "class" for r in range(4) for c in range(5)}, **K}, 18, bold=True)
    for i, (k, t, s) in enumerate((("interface", "1st start: cell (0, 0)", "sinks 4 cells"), ("sub", "2nd start: cell (2, 2)", "sinks 1 cell"), ("abstract", "3rd start: cell (3, 3)", "sinks 2 cells"))): cell(d, f"l{i}", 480, 100 + i * 62, 36, 36, i + 1, k, 16); d.note(532, 116 + i * 62, t, size=16, weight="bold", color="#0F172A"); d.note(532, 136 + i * 62, s, size=13)
    ok(d, 640, 312, "3 starts = 3 islands", 17); d.write(OUT)

    d = Diagram("three-colours", "A cycle in a directed graph", W, 370, "White: not visited. Grey: on the current path. Black: finished.")
    d.group("g0", "region", 20, 75, 470, 270, "No cycle"); d.group("g1", "secure", 510, 75, 470, 270, "Cycle")
    N = {"0": (90, 200), "1": (230, 135), "2": (230, 265), "3": (370, 200)}; graph(d, "a", N, [("0", "1"), ("1", "3"), ("0", "2", dict(color=HOT, width=3)), ("2", "3", dict(color=HOT, width=3))], {"0": "grey", "2": "grey", "1": "dark", "3": "dark"}, 25, True, size=17); mid(d, 255, 325, "2 → 3: black, so already finished. Harmless.", 14, "#166534", "bold")
    N = {"0": (580, 200), "1": (720, 135), "2": (860, 200), "3": (720, 265)}; graph(d, "b", N, [("0", "1"), ("1", "2"), ("2", "3"), ("3", "0", dict(color=BAD, width=4))], {k: "grey" for k in "0123"}, 25, True, size=17); mid(d, 745, 325, "3 → 0: grey, so still on the path. Cycle!", 14, "#991B1B", "bold"); d.write(OUT)


def order(OUT):
    d = Diagram("topological-order", "Getting dressed in the right order", W, 330, "If you arrange the nodes in topological order, all arrows point to the right.")
    names = ("socks", "underwear", "shirt", "trousers", "belt", "shoes"); X = lambda i: 40 + i * 160
    for i, n in enumerate(names): chip(d, f"n{i}", X(i), 170, 118, 46, n, "sub" if i in (0, 1, 2) else "class", 15)
    for a, b, h, c in ((0, 5, 100, BLUE), (1, 3, 140, HOT), (3, 5, 128, HOT)): d.line([(X(a) + 70, 168), (X(a) + 70, h), (X(b) + 40 + (20 if a == 0 else 0), h), (X(b) + 40 + (20 if a == 0 else 0), 168)], color=c, width=2.2, arrow=True)
    for a, b, h in ((3, 4, 240), (2, 4, 262)): d.line([(X(a) + 60, 217), (X(a) + 60, h), (X(b) + (40 if a == 3 else 75), h), (X(b) + (40 if a == 3 else 75), 219)], color=GOOD, width=2.2, arrow=True)
    mid(d, 500, 308, "Green nodes need nothing before them. Other orders are possible too, such as shirt first.", 14, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("kahn-steps", "Kahn's algorithm", W, 440, "The small number is the in-degree: how many requirements are still open.")
    E = (("A", "C"), ("B", "C"), ("B", "D"), ("C", "E"), ("D", "E")); st = (({}, {"A": 0, "B": 0, "C": 2, "D": 1, "E": 2}, "A and B are ready", "–"), ({"A", "B"}, {"C": 0, "D": 0, "E": 2}, "C and D are now ready", "A B"), ({"A", "B", "C", "D"}, {"E": 0}, "only E is left", "A B C D"))
    for k, (gone, deg, t, o) in enumerate(st):
        x = 15 + k * 326; d.group(f"g{k}", "plain", x, 72, 316, 260, f"Step {k + 1}"); N = {"A": (x + 55, 145), "B": (x + 55, 260), "C": (x + 160, 145), "D": (x + 160, 260), "E": (x + 262, 202)}
        for a, b in E: g = a in gone; link(d, N[a], N[b], 22, "#E2E8F0" if g else "#64748B", 2)
        for n, p in N.items(): g = n in gone; ball(d, f"n{k}{n}", *p, n, "grey" if g else ("sub" if deg[n] == 0 else "class"), 22, 16, g); (None if g else d.note(p[0] + 18, p[1] - 20, str(deg[n]), size=14, weight="bold", color="#166534" if deg[n] == 0 else "#991B1B"))
        mid(d, x + 158, 318, t, 14, "#166534", "bold"); mid(d, x + 158, 360, f"result so far: {o}", 14)
    mid(d, 500, 402, "Result: A B C D E. If nodes were left over whose number never reaches 0, there would be a cycle.", 14, "#0F172A", "bold"); d.write(OUT)


def shortest(OUT):
    d = Diagram("shortest-path-choice", "Which shortest path algorithm?", W, 420, "Look at the weights first.")
    rows = (("All edges cost the same", "BFS", "O(V + E)", "sub"), ("Only 0 and 1", "0–1 BFS with a deque", "O(V + E)", "sub"), ("Different, but never negative", "Dijkstra with a heap", "O(E log V)", "class"), ("Negative ones too, or at most k edges", "Bellman–Ford", "O(V · E)", "interface"), ("No cycles at all (DAG)", "one pass in topological order", "O(V + E)", "sub"), ("Between all pairs, V ≤ 400", "Floyd–Warshall", "O(V³)", "abstract"))
    for i, (q, a, t, k) in enumerate(rows): y = 82 + i * 53; chip(d, f"q{i}", 60, y, 330, 42, q, "grey", 14); arr(d, (392, y + 21), (468, y + 21)); chip(d, f"a{i}", 472, y, 300, 42, a, k, 15); d.note(800, y + 27, t, size=16, weight="bold", color="#334155")
    d.write(OUT)

    d = Diagram("relaxation", "Relaxing an edge", W, 310, "Is it cheaper to reach v via u?")
    for k, x in enumerate((60, 540)):
        N = {"S": (x + 40, 190), "u": (x + 190, 110), "v": (x + 340, 190)}; hot = k == 1
        graph(d, f"n{k}", N, [("S", "u", dict(label=5, off=(-10, -10), color=HOT if hot else SOFT, width=3 if hot else 2)), ("u", "v", dict(label=3, off=(12, -10), color=HOT if hot else SOFT, width=3 if hot else 2)), ("S", "v", dict(label=12, off=(0, 22), color=SOFT))], {"v": "sub" if hot else "interface", "S": "dark"}, 26, True, size=17)
        d.note(x + 228, 104, "dist = 5", size=14, weight="bold"); d.note(x + 310, 246, "dist = 12" if not hot else "dist = 8", size=16, weight="bold", color="#166534" if hot else "#9A3412")
    arr(d, (455, 165), (530, 165)); mid(d, 500, 288, "5 + 3 = 8 is less than 12: improve dist[v], and remember u as the predecessor.", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("zero-one-bfs", "0–1 BFS: a deque instead of a heap", W, 310, "The deque stays sorted by distance, because there are only the distances d and d + 1 in it.")
    v = ["2", "2", "2", "3", "3"]; f = cells(d, "a", 330, 130, v, {0: "interface", 1: "class", 2: "class", 3: "abstract", 4: "abstract"}, 70, 52, size=19); ptr(d, f(0), 186, "taken next: distance 2", HOT, n=22)
    arr(d, (215, 156), (324, 156), GOOD); arr(d, (790, 156), (686, 156), BLUE); d.note(40, 146, "cost 0:", size=16, weight="bold", color="#166534"); d.note(40, 168, "distance 2, to the front", size=14); d.note(800, 146, "cost 1:", size=16, weight="bold", color="#1E3A8A"); d.note(800, 168, "distance 3, to the back", size=14)
    mid(d, 500, 285, "Everything in O(V + E), without the log factor of a heap.", 15, "#0F172A", "bold"); d.write(OUT)

    P_ = {"0": (45, 95), "1": (150, 45), "2": (150, 145), "3": (255, 95)}
    d = Diagram("dijkstra-steps", "Dijkstra step by step", W, 410, "Green: final. Orange: taken in this step. The number is the best distance known so far.")
    st = (("0", (), {"0": 0, "1": 4, "2": 1, "3": "∞"}, "take 0"), ("2", ("0",), {"0": 0, "1": 3, "2": 1, "3": 6}, "take 2: 1 + 2 < 4"), ("1", ("0", "2"), {"0": 0, "1": 3, "2": 1, "3": 4}, "take 1: 3 + 1 < 6"))
    for k, (cur, fin, dist, t) in enumerate(st):
        x = 10 + k * 328; d.group(f"g{k}", "plain", x, 72, 320, 270, f"Step {k + 1}: {t}"); N = {n: (x + a + 10, 105 + b) for n, (a, b) in P_.items()}
        E = (("0", "1", 4, (-8, -8)), ("0", "2", 1, (-8, 18)), ("2", "1", 2, (12, 5)), ("1", "3", 1, (8, -8)), ("2", "3", 5, (8, 18)))
        for a, b, w, off in E: link(d, N[a], N[b], 22, HOT if a == cur and b not in fin or (b == cur and a not in fin and a != "0") else SOFT, 3 if a == cur else 2, arrow=False, label=w, off=off, lcolor="#334155", size=14)
        for n, p in N.items(): ball(d, f"n{k}{n}", *p, n, "interface" if n == cur else "sub" if n in fin else "class", 22, 16); mid(d, p[0], p[1] + (-28 if n == "1" else 40), str(dist[n]), 17, "#166534" if n in fin or n == cur else "#9A3412", "bold")
    mid(d, 500, 380, "Finally 3 is taken with distance 4. Shortest path: 0 → 2 → 1 → 3 = 1 + 2 + 1.", 15, "#0F172A", "bold"); d.write(OUT)

    d = Diagram("dijkstra-negative", "Why Dijkstra needs weights ≥ 0", W, 330, "A → B costs 2, A → C costs 3, C → B costs −2.")
    N = {"A": (90, 190), "B": (330, 120), "C": (330, 265)}; graph(d, "n", N, [("A", "B", dict(label=2, off=(0, -10))), ("A", "C", dict(label=3, off=(0, 22), color=GOOD, width=3)), ("C", "B", dict(label="−2", off=(20, 5), color=GOOD, width=3))], {"A": "dark", "B": "red"}, 27, True, size=18)
    d.box("n", 460, 95, 510, 82, "Dijkstra\nB is the closest one with 2, so it is declared final.\nLater improvements are not expected any more.", **dict(BADBOX, size=15)); d.box("m", 460, 195, 510, 82, "In reality\nA → C → B = 3 − 2 = 1. That is shorter than 2.\nBellman–Ford finds it.", **dict(OKBOX, size=15)); d.write(OUT)

    d = Diagram("bellman-ford-rounds", "Bellman–Ford: one more edge per round", W, 370, "S → A → B → C, processed in an unfavourable order (last edge first).")
    N = {"S": (170, 115), "A": (340, 115), "B": (510, 115), "C": (680, 115)}; graph(d, "n", N, [("S", "A", dict(label=4)), ("A", "B", dict(label="−1")), ("B", "C", dict(label=3))], {"S": "dark"}, 24, True, size=17)
    T = (("start", "0", "∞", "∞", "∞"), ("round 1", "0", "4", "∞", "∞"), ("round 2", "0", "4", "3", "∞"), ("round 3", "0", "4", "3", "6"))
    for r, row_ in enumerate(T):
        d.note(60, 192 + r * 44, row_[0], size=14, weight="bold", anchor="start")
        for c, v in enumerate(row_[1:]): cell(d, f"c{r}{c}", 130 + c * 170, 168 + r * 44, 80, 36, v, "sub" if c <= r else "grey", 16)
    d.box("n", 760, 168, 215, 168, "V − 1 = 3 rounds\nThe longest shortest\npath has 3 edges.\n\nDoes round 4 still\nimprove something?\nThen: negative cycle.", **dict(WARN, size=14)); d.write(OUT)

    d = Diagram("floyd-warshall", "Floyd–Warshall: one more stopover at a time", W, 380, "dist[i][j] when only the nodes 0 to k are allowed as stopovers. Green: just improved.")
    I = "∞"; M0 = [[0, 3, I, 7], [8, 0, 2, I], [5, I, 0, 1], [2, I, I, 0]]; import copy
    val = lambda v: 10 ** 9 if v == I else v; mats = [M0]
    for k in range(4):
        m = copy.deepcopy(mats[-1])
        for i in range(4):
            for j in range(4):
                s = val(m[i][k]) + val(m[k][j]); m[i][j] = s if s < val(m[i][j]) else m[i][j]
        mats.append(m)
    for q, (a, t) in enumerate(((0, "direct edges only"), (1, "+ stopover 0"), (2, "+ stopover 1"), (4, "+ stopovers 2 and 3"))):
        x = 45 + q * 240; prev = mats[{0: 0, 1: 0, 2: 1, 4: 2}[a]]; mid(d, x + 92, 100, t, 14, "#0F172A", "bold"); grid(d, f"m{q}", x, 130, mats[a], 46, 40, {(i, j): "sub" if mats[a][i][j] != prev[i][j] else "white" for i in range(4) for j in range(4)}, 16, range(4), range(4))
    mid(d, 500, 340, "0 → 3 costs 7 directly. With the stopovers 1 and 2: 3 + 2 + 1 = 6.", 15, "#166534", "bold"); d.write(OUT)


def structure(OUT):
    d = Diagram("union-find", "Union-Find: who is your leader?", W, 390, "Each group is a tree. The node at the top is the leader.")
    d.group("g0", "plain", 15, 72, 480, 295, "unite(A, D): the smaller group goes below the larger one"); d.group("g1", "plain", 505, 72, 480, 295, "find(F): afterwards, the path is shorter")
    N = {"A": (150, 140), "B": (80, 220), "C": (220, 220), "D": (380, 220), "E": (380, 300)}; graph(d, "a", N, [("B", "A"), ("C", "A"), ("E", "D"), ("D", "A", dict(color=HOT, width=3))], {"A": "sub", "D": "interface", "E": "interface"}, 23, True, size=16); d.note(182, 128, "leader (3 nodes)", size=13, weight="bold", color="#166534"); d.note(330, 180, "leader (2 nodes)", size=13, color="#9A3412")
    N = {"A": (570, 130), "D": (570, 195), "E": (570, 260), "F": (570, 325)}; graph(d, "b", N, [("D", "A"), ("E", "D"), ("F", "E")], {"A": "sub", "F": "interface"}, 21, True, size=15); arr(d, (625, 225), (700, 225))
    N = {"A": (850, 135), "D": (770, 230), "E": (850, 230), "F": (930, 230)}; graph(d, "c", N, [("D", "A"), ("E", "A"), ("F", "A")], {"A": "sub", "F": "interface"}, 21, True, size=15); mid(d, 850, 300, "Next time, one step is enough.", 14, "#166534", "bold"); mid(d, 850, 322, "(complete compression)", 12); d.write(OUT)

    V = {"A": (90, 125), "B": (270, 105), "C": (110, 265), "D": (300, 250), "E": (440, 170)}; E = [("A", "B", 4, (0, -10)), ("A", "C", 1, (-14, 4)), ("B", "C", 2, (-8, -10)), ("B", "D", 5, (16, 4)), ("C", "D", 8, (0, 22)), ("D", "E", 3, (12, 16)), ("B", "E", 7, (8, -10))]; T = {("A", "C"), ("B", "C"), ("B", "D"), ("D", "E")}
    d = Diagram("mst", "Minimum spanning tree", W, 340, "Seven possible cables between five villages. Four are enough.")
    graph(d, "n", V, [(a, b, dict(label=w, off=o, lcolor="#166534" if (a, b) in T else GREY, color=GOOD if (a, b) in T else "#CBD5E1", width=4 if (a, b) in T else 2)) for a, b, w, o in E], {}, 24, size=17)
    d.box("n", 560, 95, 410, 180, "V − 1 = 4 edges\n1 + 2 + 5 + 3 = 11\n\nA–B (4) would close a cycle with 1 and 2.\nB–E (7) would close a cycle with 5 and 3.\nC–D (8) would close a cycle with 2 and 5.\nIn each cycle, the most expensive edge is left out.", **dict(OKBOX, size=15)); d.write(OUT)

    d = Diagram("kruskal-steps", "Kruskal: the cheapest edge first", W, 400, "Edges sorted by weight. Take an edge if it connects two different groups.")
    for i, (e, w, t, g, k) in enumerate((("A – C", 1, "take", "{A C} {B} {D} {E}", "sub"), ("B – C", 2, "take", "{A B C} {D} {E}", "sub"), ("D – E", 3, "take", "{A B C} {D E}", "sub"), ("A – B", 4, "skip: same group", "{A B C} {D E}", "red"), ("B – D", 5, "take: finished, 4 edges", "{A B C D E}", "sub"), ("B – E", 7, "not needed any more", "", "grey"), ("C – D", 8, "not needed any more", "", "grey"))):
        y = 90 + i * 41; cell(d, f"e{i}", 50, y, 110, 33, e, k, 15); cell(d, f"w{i}", 170, y, 50, 33, w, k, 15); d.note(245, y + 22, t, size=15, weight="bold", color="#166534" if k == "sub" else "#991B1B" if k == "red" else GREY); d.note(560, y + 22, g, size=15)
    d.note(560, 82, "groups in Union-Find", size=13, weight="bold", color="#0F172A"); d.write(OUT)

    d = Diagram("mst-vs-shortest", "An MST is not a map of shortest paths", W, 320, "A – B = 2, B – C = 2, A – C = 3.")
    for k, (x, t, hot, s) in enumerate(((60, "Minimum spanning tree", (("A", "B"), ("B", "C")), "total 4, but A to C costs 2 + 2 = 4"), (550, "Shortest paths from A", (("A", "B"), ("A", "C")), "A to C costs only 3, but the total is 5"))):
        N = {"A": (x + 60, 230), "B": (x + 190, 130), "C": (x + 320, 230)}; mid(d, x + 190, 92, t, 16, "#0F172A", "bold")
        graph(d, f"n{k}", N, [(a, b, dict(label=w, off=o, color=GOOD if (a, b) in hot else "#CBD5E1", width=4 if (a, b) in hot else 2, lcolor="#334155")) for a, b, w, o in (("A", "B", 2, (-10, -8)), ("B", "C", 2, (10, -8)), ("A", "C", 3, (0, 22)))], {}, 24, size=17); mid(d, x + 190, 295, s, 14)
    d.write(OUT)

    V = {"0": (90, 130), "1": (260, 200), "2": (90, 280), "3": (460, 200), "4": (630, 130), "5": (630, 280)}; E = (("0", "1"), ("1", "2"), ("2", "0"), ("1", "3"), ("3", "4"), ("4", "5"), ("5", "3"))
    d = Diagram("bridges", "Where is the network weak?", W, 360, "Two triangles, connected by a single line.")
    graph(d, "n", V, [(a, b, dict(color=BAD if (a, b) == ("1", "3") else SOFT, width=4 if (a, b) == ("1", "3") else 2)) for a, b in E], {"1": "interface", "3": "interface"}, 25, size=17); mid(d, 360, 185, "bridge", 15, "#991B1B", "bold")
    for n in "13": mid(d, V[n][0], 248, "articulation", 13, "#9A3412", "bold"); mid(d, V[n][0], 264, "point", 13, "#9A3412", "bold")
    d.box("n", 730, 100, 245, 200, "Without 1 – 3\nthe graph falls into two parts.\n\nWithout 0 – 1\nthere is still the detour via 2:\nno bridge.\n\nEdges in a cycle are never\nbridges.", **dict(INFO, size=14)); d.write(OUT)

    d = Diagram("low-link", "time and low", W, 400, "DFS from 0. time: when it was discovered. low: the earliest time that the subtree can reach.")
    N = {"0": (110, 110), "2": (110, 190), "1": (110, 270), "3": (330, 270), "4": (330, 350) }; N = {"0": (100, 200), "2": (240, 200), "1": (380, 200), "3": (540, 200), "4": (680, 200), "5": (820, 200)}; vals = {"0": (0, 0), "2": (1, 0), "1": (2, 0), "3": (3, 3), "4": (4, 3), "5": (5, 3)}
    graph(d, "n", N, [("0", "2"), ("2", "1"), ("1", "3", dict(color=BAD, width=4)), ("3", "4"), ("4", "5")], {"3": "interface", "4": "interface", "5": "interface"}, 26, True, size=18)
    for a, b, h, c in (("1", "0", 122, BLUE), ("5", "3", 122, HOT)): d.line([(N[a][0], 172), (N[a][0], h), (N[b][0], h), (N[b][0], 172)], color=c, width=2.2, dashed=True, arrow=True); mid(d, (N[a][0] + N[b][0]) / 2, h - 8, "edge back", 13, c, "bold")
    for n, (t, l) in vals.items(): mid(d, N[n][0], 250, f"time {t}", 14); mid(d, N[n][0], 270, f"low {l}", 14, "#0F172A", "bold")
    bad(d, 460, 312, "1 → 3: low[3] = 3 > time[1] = 2, so nobody gets back: bridge", 15); ok(d, 460, 344, "0 → 2: low[2] = 0, not larger than time[0] = 0: there is a detour", 15); d.write(OUT)

    d = Diagram("scc", "Strongly connected components", W, 380, "Within a group, everyone reaches everyone. Between the groups, there is no way back.")
    d.group("g0", "az", 30, 85, 270, 220, "Group 1"); d.group("g1", "asg", 370, 85, 270, 220, "Group 2"); d.group("g2", "region", 710, 85, 150, 220, "Group 3")
    N = {"0": (90, 150), "1": (240, 150), "2": (165, 255), "3": (430, 150), "4": (580, 150), "5": (505, 255), "6": (785, 200)}
    graph(d, "n", N, [("0", "1"), ("1", "2"), ("2", "0"), ("3", "4"), ("4", "5"), ("5", "3"), ("1", "3", dict(color=HOT, width=3)), ("5", "6", dict(color=HOT, width=3))], {"3": "interface", "4": "interface", "5": "interface", "6": "sub"}, 23, True, size=17)
    mid(d, 440, 345, "Each group shrunk to one node: 1 → 2 → 3, a graph without cycles.", 15, "#0F172A", "bold"); d.write(OUT)


def solving(OUT):
    d = Diagram("graph-decision", "From the question to the algorithm", W, 470, "What exactly is being asked for?")
    rows = (("Is it reachable? How many groups?", "DFS or BFS", "Edges are added in between: Union-Find", "sub"), ("Fewest steps?", "BFS", "Several starts: all in the queue at once", "sub"), ("Cheapest path?", "Dijkstra", "Negative weights: Bellman–Ford", "class"), ("Between all pairs?", "Floyd–Warshall", "Only for V ≤ 400", "class"), ("Which order?", "Topological sort", "Nodes left over: a cycle", "interface"), ("Connect everything cheaply?", "MST: Kruskal or Prim", "Not the same as shortest paths", "interface"), ("Two groups, no conflicts?", "Bipartite: two colours", "Fails with odd cycles", "abstract"), ("What must not fail?", "Bridges", "One DFS with low", "abstract"))
    for i, (q, a, n, k) in enumerate(rows): y = 80 + i * 45; chip(d, f"q{i}", 40, y, 290, 36, q, "grey", 14); arr(d, (332, y + 18), (398, y + 18)); chip(d, f"a{i}", 402, y, 220, 36, a, k, 14); d.note(645, y + 23, n, size=14)
    d.write(OUT)

    d = Diagram("state-graph", "The state is more than the place", W, 350, "Shortest path where one wall may be broken. Every cell exists on two levels.")
    G = ["...", "##.", "...", ".##", "..."]
    for k, (x, t) in enumerate(((60, "still 1 break left"), (420, "no break left"))):
        mid(d, x + 105, 92, t, 15, "#0F172A", "bold")
        for r in range(5):
            for c in range(3): cell(d, f"g{k}{r}{c}", x + c * 70, 105 + r * 42, 66, 38, "", "dark" if G[r][c] == "#" else "white", 14)
    path0 = [(0, 0)]; X0 = lambda c: 60 + c * 70 + 33; X1 = lambda c: 420 + c * 70 + 33; Y = lambda r: 105 + r * 42 + 19
    d.boxes["g000"].update(fill="#DCFCE7", stroke="#22C55E", text="S"); d.boxes["g100"]["text"] = ""
    for (r, c), t in (((1, 0), "1"), ((2, 0), "2"), ((3, 0), "3"), ((4, 0), "4"), ((4, 1), "5"), ((4, 2), "6")): d.boxes[f"g1{r}{c}"].update(fill="#FFEDD5", stroke="#F97316", text=t, color="#7C2D12", header=True)
    d.line([(X0(0) + 34, Y(0)), (X1(0) - 60, Y(0)), (X1(0) - 60, Y(1)), (X1(0) - 35, Y(1))], color=HOT, width=2.6, arrow=True); mid(d, 345, Y(1) + 26, "break a wall", 13, HOT, "bold")
    d.box("n", 690, 105, 285, 180, "Node = (row, column, breaks left)\nWith one break: 6 steps\nWithout a break: 10 steps\n\nOnly (row, column) would lose the\ninformation whether a break is\nstill available.", **dict(BLUEBOX, size=14)); d.write(OUT)


def build(root):
    o = root / "Graphs" / "diagrams"
    intro(o); order(o); shortest(o); structure(o); solving(o)
