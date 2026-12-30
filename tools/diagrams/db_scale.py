"""Diagrams for DBMS: Indexing and Query Optimization, Scaling and NoSQL."""
import math

from gen import Diagram
from kit import *

SUBJECT_DIR = "DBMS"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def files(OUT):
    d = Diagram("page-layout", "Inside a page of 8 KB", W, 370, "Slots grow from the front, rows from the back. The index points to a slot, and the slot to the row (both green).")
    d.group("p", "plain", 300, 80, 400, 260, "Page 7"); d.box("h", 320, 110, 360, 34, "Header: free space, LSN of the last change", **C(BLUEBOX))
    for i in range(4): d.box(f"s{i}", 320 + i * 60, 152, 54, 32, f"slot {i + 1}", **C(OKBOX if i == 0 else INFO))
    d.box("f", 320, 192, 360, 46, "free", **FREE)
    for i, t in enumerate(("Kiran", "Meera", "Ben", "Asha")): d.box(f"r{i}", 320 + (i % 2) * 182, 246 + (i // 2) * 42, 178, 36, f"row: {t}", **C(OKBOX if t == "Asha" else INFO))
    d.box("x", 40, 135, 180, 60, "Index entry\nAsha → (7, 1)", **C(INFO, size=14)); arr(d, (222, 165), (317, 168)); d.box("n", 735, 150, 235, 120, "Why the detour via slots?\n\nA row can move inside the\npage. Only the slot changes,\nnot the index.", **INFO); d.write(OUT)

    d = Diagram("dense-vs-sparse", "Dense and sparse index", W, 440, "The table is sorted by id, with 3 rows per page.")
    ids = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    for i, n in enumerate(("Dense: one entry per row", "Sparse: one entry per page")): d.group(f"g{i}", "plain", 25 + i * 485, 75, 465, 335, n)
    for k, x0 in enumerate((25, 510)):
        for j, v in enumerate(ids): y = 115 + j * 27 + (j // 3) * 12; d.box(f"r{k}{j}", x0 + 270, y, 160, 25, f"{v}  …", **C(BLUEBOX if (j // 3) % 2 == 0 else OKBOX))
        ent = ids if k == 0 else ids[::3]
        for j, v in enumerate(ent):
            jj = j if k == 0 else j * 3; y = 115 + jj * 27 + (jj // 3) * 12; d.box(f"i{k}{j}", x0 + 45, y, 80, 25, str(v), **C(WARN)); arr(d, (x0 + 127, y + 12), (x0 + 267, y + 12), GREY, 1.6)
        d.note(x0 + 232, 398, ("9 entries, works with any table", "3 entries, only if the table is sorted")[k], size=14, weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("multilevel-index", "An index for the index", W, 380, "30,000 rows, 68 entries per index page. One page is read per level.")
    for i, (n, w, k, t) in enumerate((("1 page", 110, "interface", "level 3"), ("7 pages", 260, "class", "level 2"), ("442 pages", 480, "sub", "level 1 (dense)"), ("3,000 pages of data", 680, "grey", "table"))): y = 85 + i * 68; chip(d, f"l{i}", 420 - w / 2, y, w, 44, n, k, 15); d.note(785, y + 27, t, size=14, weight="bold"); (arr(d, (420, y - 23), (420, y - 2)) if i else None)
    d.note(500, 360, "3 + 1 = 4 pages instead of 1,500", size=16, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("heap-vs-clustered", "Where are the rows?", W, 420, "Left: every index points into a heap. Right: the table is the primary key index.")
    d.group("a", "internet", 25, 75, 465, 315, "PostgreSQL: heap"); d.group("b", "asg", 510, 75, 465, 315, "MySQL (InnoDB): clustered")
    chip(d, "a1", 50, 120, 180, 60, "Index on id\n1, 2, 3, 4", "class", 14); chip(d, "a2", 285, 120, 180, 60, "Index on email\nasha@, ben@, …", "abstract", 14)
    for i, t in enumerate(("3 Kiran", "1 Asha", "4 Meera", "2 Ben")): d.box(f"h{i}", 60 + i * 100, 265, 92, 46, t, **C(INFO, size=13))
    arr(d, (140, 182), (200, 262)); arr(d, (375, 182), (215, 262)); d.note(257, 345, "Heap: rows in any order", size=14, weight="bold", anchor="middle")
    chip(d, "b2", 540, 120, 190, 60, "Index on email\nasha@ → id 1", "abstract", 14); d.note(790, 145, "then a second search", size=13); d.line([(635, 182), (635, 215), (742, 215), (742, 240)], color=HOT, width=2, arrow=True); d.box("bt", 540, 243, 405, 32, "Primary key index", **C(BLUEBOX, size=14))
    for i, t in enumerate(("1 Asha", "2 Ben", "3 Kiran", "4 Meera")): d.box(f"c{i}", 540 + i * 102, 280, 99, 46, t, **C(OKBOX, size=13))
    d.note(742, 355, "The leaves contain the complete rows, sorted.", size=14, weight="bold", anchor="middle"); d.write(OUT)


def node(d, id, cx, y, keys, kind="class", w=38, slots=3):
    """A tree node with key cells, centred at cx."""
    n = max(len(keys), 1); x = cx - n * w / 2
    for i, k in enumerate(keys): chip(d, f"{id}{i}", x + i * w, y, w, 32, str(k), kind, 14)
    return x, x + n * w


def trees(OUT):
    d = Diagram("b-plus-tree", "A B+ tree", W, 400, "Search for 45 (orange). The leaves are linked, so 25 to 45 is read from left to right.")
    leaves = [[5, 10], [20, 25], [30, 35], [40, 45], [50, 60]]; cx = [120, 300, 480, 690, 870]
    for a, b, hot in (((500, 125), (300, 180), 0), ((500, 125), (780, 180), 1), ((300, 214), (120, 280), 0), ((300, 214), (300, 280), 0), ((300, 214), (480, 280), 0), ((780, 214), (690, 280), 1), ((780, 214), (870, 280), 0)): d.line([a, b], color=HOT if hot else "#94A3B8", width=2.6 if hot else 1.5, arrow=True)
    node(d, "r", 500, 92, [40], "interface"); node(d, "a", 300, 182, [20, 30]); node(d, "b", 780, 182, [50], "interface")
    for i, l in enumerate(leaves):
        node(d, f"l{i}", cx[i], 282, l, "sub", 44)
        if i: arr(d, (cx[i - 1] + 46, 298), (cx[i] - 47, 298), BLUE, 1.8)
        for j in range(2): d.line([(cx[i] - 22 + j * 44, 314), (cx[i] - 22 + j * 44, 336)], color="#94A3B8", arrow=True)
    d.note(500, 356, "pointers to the rows in the table", size=13, anchor="middle"); d.note(30, 110, "root", size=14, weight="bold"); d.note(30, 200, "inner nodes:\nsignposts only", size=13); d.note(500, 384, "k: smaller keys to the left, k and larger ones to the right", size=13, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("b-plus-insert", "How a B+ tree grows", W, 520, "At most 3 keys per node. Orange = the key that goes up when a node is split.")
    G = [(25, 75, 300, "1  Insert 10, 20, 30"), (345, 75, 630, "2  Insert 40: the leaf is split"), (25, 215, 460, "3  Insert 50, 60: split again"), (505, 215, 470, "4  Insert 25, 5: split again"), (25, 355, 950, "5  Insert 35, 45: a leaf and then the root are split")]
    for i, (x, y, w, n) in enumerate(G): d.group(f"g{i}", "plain", x, y, w, 130 if i < 4 else 145, n)
    node(d, "a", 175, 145, [10, 20, 30], "sub"); d.line([(660, 143), (580, 160)], color="#94A3B8"); d.line([(660, 143), (740, 160)], color="#94A3B8"); node(d, "b", 660, 110, [30], "interface"); node(d, "c", 580, 162, [10, 20], "sub"); node(d, "e", 740, 162, [30, 40], "sub")
    d.note(835, 135, "30 is copied up,\nit stays in the leaf", size=13, color="#9A3412", weight="bold")
    for x in (110, 255, 400): d.line([(255, 283), (x, 300)], color="#94A3B8")
    node(d, "f", 255, 250, [30, 50], "interface"); node(d, "h", 110, 302, [10, 20], "sub"); node(d, "i", 255, 302, [30, 40], "sub"); node(d, "j", 400, 302, [50, 60], "sub")
    for x in (570, 685, 800, 915): d.line([(740, 283), (x, 300)], color="#94A3B8")
    node(d, "k", 740, 250, [20, 30, 50], "interface"); node(d, "l", 570, 302, [5, 10], "sub"); node(d, "m", 685, 302, [20, 25], "sub"); node(d, "n", 800, 302, [30, 40], "sub"); node(d, "o", 915, 302, [50, 60], "sub")
    for a, b in (((420, 398), (300, 410)), ((420, 398), (610, 410))): d.line([a, b], color="#94A3B8")
    for x in (150, 300, 450): d.line([(300, 442), (x, 455)], color="#94A3B8")
    for x in (560, 680): d.line([(610, 442), (x, 455)], color="#94A3B8")
    node(d, "p", 420, 370, [40], "interface"); node(d, "q", 300, 411, [20, 30], "class"); node(d, "s", 610, 411, [50], "class")
    for i, (x, l) in enumerate(((150, [5, 10]), (300, [20, 25]), (450, [30, 35]), (565, [40, 45]), (690, [50, 60]))): node(d, f"t{i}", x, 457, l, "sub")
    d.note(760, 400, "40 is moved up as the new root.\nThe tree grows at the top, and all\nleaves stay at the same depth.", size=13, color="#9A3412", weight="bold"); d.write(OUT)

    d = Diagram("hash-index", "Hash index", W, 340, "The bucket is calculated, not searched. (Here: hash = number mod 4)")
    for i, (k, b) in enumerate(((41, 1), (42, 2), (15, 3))): chip(d, f"k{i}", 40, 105 + i * 65, 110, 44, str(k), "class", 16); arr(d, (152, 127 + i * 65), (300, 187), GREY)
    d.box("h", 303, 150, 150, 74, "hash\nn mod 4", **C(WARN, size=16)); rows = {0: "12, 40", 1: "41, 9", 2: "42, 6", 3: "15, 7"}
    for i in range(4): d.box(f"b{i}", 620, 90 + i * 55, 90, 44, f"bucket {i}", **C(BLUEBOX, size=13)); d.box(f"v{i}", 714, 90 + i * 55, 130, 44, rows[i], **C(OKBOX if i else INFO, size=15)); (arr(d, (455, 187), (617, 112 + i * 55), HOT) if i else None)
    d.note(925, 175, "= ✓\n<  >  ✗\nORDER BY ✗", size=15, weight="bold", anchor="middle"); d.note(500, 325, "41 and 42 are neighbours, but they are in different buckets. So ranges can't be searched.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("extendible-hashing", "Extendible hashing: insert 8", W, 390, "Two values per bucket. The last bits decide. 4 = 100, 6 = 110, 8 = 1000, 5 = 101.")
    d.group("a", "plain", 25, 75, 380, 285, "Before: 1 bit"); d.group("b", "region", 480, 75, 495, 285, "After: 2 bits")
    for i, t in enumerate(("0", "1")): chip(d, f"d{i}", 60, 140 + i * 90, 70, 44, t, "class", 16)
    for i, t in enumerate(("4, 6   full", "5")): d.box(f"p{i}", 230, 140 + i * 90, 140, 44, t, **C(BADBOX if i == 0 else INFO, size=15)); arr(d, (132, 162 + i * 90), (227, 162 + i * 90), GREY)
    arr(d, (415, 215), (470, 215), HOT, 3); d.note(442, 193, "+ 8", size=15, weight="bold", anchor="middle")
    for i, t in enumerate(("00", "01", "10", "11")): chip(d, f"e{i}", 515, 110 + i * 60, 70, 44, t, "class", 16)
    for i, (y, t, st) in enumerate(((110, "4, 8", OKBOX), (200, "5", INFO), (290, "6", OKBOX))): d.box(f"q{i}", 790, y, 140, 44, t, **C(st, size=16))
    for a, b in ((132, 132), (192, 218), (252, 312), (312, 230)): arr(d, (587, a), (787, b), GREY)
    d.note(500, 382, "The directory doubles, but only the full bucket is split. The bucket with 5 stays as it is.", size=13, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("inverted-index", "An inverted index (GIN)", W, 340, "Like the index of a book: from the word to the places.")
    rel(d, "t", 40, 120, "articles", ["id", "title"], [[1, "How indexes make queries fast"], [2, "Normalization explained"], [3, "A fast introduction to Java"]], [40, 260], h=40, size=14); arr(d, (350, 200), (430, 200), HOT, 3)
    rel(d, "i", 460, 105, "GIN index", ["word", "rows"], [["explain", "2"], ["fast", "1, 3"], ["index", "1"], ["java", "3"], ["queri", "1"]], [120, 120], h=34, size=14, hot=[1, 4]); d.box("q", 740, 130, 235, 110, "fast & query\n\n{1, 3} ∩ {1} = {1}", **C(OKBOX, size=16)); arr(d, (703, 187), (737, 187)); d.note(500, 325, "Words are stored without endings: \"queries\" and \"query\" both become \"queri\".", size=13, anchor="middle"); d.write(OUT)


def plans(OUT):
    d = Diagram("query-processing", "From the text to the result", W, 290, "The optimizer is the only part that can choose.")
    for i, (n, t, k) in enumerate((("Parser", "grammar", "grey"), ("Analysis", "tables, columns,\nviews", "class"), ("Rewriting", "simplify", "abstract"), ("Optimizer", "compare plans,\nchoose the cheapest", "interface"), ("Executor", "run the plan,\nrow by row", "sub"))): x = 25 + i * 193; chip(d, f"s{i}", x, 95, 178, 80, f"{n}\n{t}", k, 15); (arr(d, (x - 14, 135), (x - 1, 135)) if i else None)
    d.box("st", 575, 215, 235, 48, "Statistics: number of rows,\ndifferent values, frequent values", **C(P(WARN))); arr(d, (693, 213), (693, 178)); d.write(OUT)

    d = Diagram("access-methods", "Three ways to the rows", W, 350, "Squares are pages of the table, orange ones are read. The numbers show the order.")
    hits = [2, 5, 7, 11]
    for i, (n, on, t, order) in enumerate((("Seq Scan", range(12), "many matches or small table", {}), ("Index Scan", hits, "few matches: jump for each one", {7: 1, 2: 2, 11: 3, 5: 4}), ("Bitmap Heap Scan", hits, "medium: collect first, then in order", {2: 1, 5: 2, 7: 3, 11: 4}))):
        x = 20 + i * 327; d.group(f"g{i}", "plain", x, 75, 306, 245, n)
        for j in range(12): d.box(f"p{i}{j}", x + 45 + (j % 4) * 55, 120 + (j // 4) * 50, 48, 42, str(j + 1) if i == 0 else str(order.get(j, "")), **C(WARN if j in on else INFO, size=15))
        d.note(x + 153, 300, t, size=13, weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("join-algorithms", "Three join algorithms", W, 430, "R is the small table, S the large one.")
    for i, n in enumerate(("Nested loop", "Hash join", "Merge join")): d.group(f"g{i}", "plain", 20 + i * 327, 75, 306, 325, n)
    A = ["2", "5", "7"]; B = ["1", "2", "5", "5", "7", "9"]; S = ["7", "2", "9", "5", "1", "5"]
    x = 20
    for j, v in enumerate(A): d.box(f"a{j}", x + 40, 135 + j * 60, 50, 36, v, **C(BLUEBOX, size=15))
    for j, v in enumerate(S): d.box(f"b{j}", x + 215, 115 + j * 38, 50, 32, v, **C(OKBOX if v == "2" else INFO, size=15)); d.line([(x + 92, 153), (x + 212, 131 + j * 38)], color=HOT if v == "2" else "#CBD5E1", width=1.6, arrow=True)
    d.note(x + 153, 370, "for each r: look through S\n(or use an index)", size=13, weight="bold", anchor="middle")
    x = 347
    for j, v in enumerate(A): d.box(f"c{j}", x + 20, 135 + j * 60, 46, 36, v, **C(BLUEBOX, size=15)); arr(d, (x + 68, 153 + j * 60), (x + 108, 153 + j * 60), GREY, 1.6)
    d.box("ht", x + 110, 125, 84, 176, "hash\ntable\nof R\n\nin RAM", **C(WARN, size=14))
    for j, v in enumerate(S): d.box(f"e{j}", x + 242, 115 + j * 38, 46, 32, v, **C(OKBOX if v in A else INFO, size=15)); d.line([(x + 240, 131 + j * 38), (x + 197, 131 + j * 38)], color="#94A3B8", width=1.4, arrow=True)
    d.note(x + 153, 370, "each table is read once,\nonly for =", size=13, weight="bold", anchor="middle")
    x = 674
    for j, v in enumerate(A): d.box(f"f{j}", x + 50, 125 + j * 56, 50, 36, v, **C(BLUEBOX, size=15))
    for j, v in enumerate(B): d.box(f"h{j}", x + 205, 115 + j * 38, 50, 32, v, **C(OKBOX if v in A else INFO, size=15))
    for a, b in ((0, 1), (1, 2), (1, 3), (2, 4)): d.line([(x + 102, 143 + a * 56), (x + 202, 131 + b * 38)], color=HOT, width=2)
    for xx in (x + 35, x + 270): d.line([(xx, 120), (xx, 325)], color=PURPLE, width=2, arrow=True)
    d.note(x + 153, 370, "both sorted: close them\nlike a zip", size=13, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("tuning-steps", "From the slow query to the solution", W, 420, "Measure first, change afterwards.")
    steps(d, [("1  Find it\npg_stat_statements:\ntotal time, not the\nslowest single run", BLUEBOX), ("2  Look at the plan\nEXPLAIN\n(ANALYZE, BUFFERS)", BLUEBOX), ("3  Find the node\nthat takes the\nmost time", WARN), ("4  Change one thing\nand measure again", OKBOX)], y=85, h=110)
    for i, (a, b) in enumerate((("many rows removed by a filter", "index"), ("estimate and reality differ by 10×", "ANALYZE"), ("nested loop with many loops", "index on the join column"), ("function around the column", "rewrite, or expression index"))): y = 230 + (i // 2) * 75; x = 30 + (i % 2) * 480; d.box(f"q{i}", x, y, 250, 52, a, **C(P(INFO), size=13)); arr(d, (x + 252, y + 26), (x + 282, y + 26)); d.box(f"r{i}", x + 285, y, 170, 52, b, **C(OKBOX, size=13))
    d.write(OUT)


def scaling(OUT):
    d = Diagram("replication-partitioning-sharding", "Three tools for large databases", W, 410, "Copies, parts on one server, parts on several servers.")
    for i, (n, t) in enumerate((("Replication: the same data", "more reading, fail-safety"), ("Partitioning: parts, one server", "easier to maintain, less to read"), ("Sharding: parts, several servers", "more writing, more storage"))): x = 20 + i * 327; d.group(f"g{i}", "plain", x, 75, 306, 305, n); d.note(x + 153, 360, t, size=14, weight="bold", anchor="middle")
    db(d, "a", 113, 110, "Primary\nA B C", 120, 74, "interface"); 
    for i in range(2): db(d, f"r{i}", 45 + i * 136, 245, f"Replica {i + 1}\nA B C", 120, 74, "class"); arr(d, (173, 187), (105 + i * 136, 243))
    d.box("s", 390, 110, 220, 215, "", fill="#F8FAFC", stroke="#CBD5E1")
    for i, t in enumerate(("2024", "2025", "2026")): db(d, f"p{i}", 425, 122 + i * 66, t, 150, 58, ("grey", "class", "sub")[i])
    chip(d, "k", 734, 110, 186, 44, "hash(customer)", "object", 14)
    for i, t in enumerate(("A", "B", "C")): db(d, f"h{i}", 690 + i * 96, 225, f"Shard {i + 1}\n{t}", 86, 80, ("class", "sub", "interface")[i], 12); arr(d, (827, 156), (733 + i * 96, 223))
    d.write(OUT)

    d = Diagram("replication-lag", "Why do I see my old picture?", W, 380, "The replica is 200 ms behind the primary.")
    ac = [(130, "You", layer("app", size=14)), (480, "Primary", layer("dl", size=14)), (830, "Replica", layer("net", size=14))]
    y0 = 145
    for i, (x, t, st) in enumerate(ac): d.line([(x, 125), (x, 330)], color="#CBD5E1", dashed=True); d.box(f"a{i}", x - 70, 82, 140, 42, t, **st)
    arr(d, (133, 155), (477, 155)); d.note(305, 147, "new picture", size=13, anchor="middle"); d.line([(477, 180), (133, 180)], color="#94A3B8", arrow=True); d.note(305, 196, "saved", size=13, anchor="middle"); d.line([(133, 225), (827, 225)], color=BAD, width=2, arrow=True); d.note(305, 217, "show my profile", size=13, anchor="middle"); d.line([(827, 250), (133, 250)], color=BAD, width=2, dashed=True, arrow=True); d.note(655, 268, "old picture!", size=14, weight="bold", color="#991B1B", anchor="middle"); d.line([(483, 160), (827, 300)], color=BLUE, width=2, arrow=True); d.note(700, 185, "the change is on its way", size=13, color="#1E3A8A", anchor="middle")
    d.note(500, 358, "Solution: after a write, read from the primary for a few seconds.", size=14, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("consistent-hashing", "Consistent hashing", W, 430, "Each key belongs to the next server clockwise. Server D is added.")
    for g, (cx, n, srv) in enumerate(((250, "Three servers", {"A": 0, "B": 120, "C": 240}), (740, "D is added", {"A": 0, "B": 120, "C": 240, "D": 180}))):
        cy, R = 240, 125; d.ring(cx, cy, R, "#94A3B8", False, 3); d.note(cx, cy + 5, n, size=15, weight="bold", anchor="middle", color="#0F172A"); pt = lambda a, r: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
        if g: d.line([pt(a, R) for a in range(120, 181, 4)], color=HOT, width=7)
        for a in (30, 75, 140, 165, 210, 290, 330): x, y = pt(a, R); moved = g and 120 < a < 180; d.ring(x, y, 8, HOT if moved else GREY, False, 2, "#FED7AA" if moved else "#FFFFFF")
        for s, a in srv.items(): x, y = pt(a, R); chip(d, f"s{g}{s}", x - 22, y - 18, 44, 36, s, "interface" if s == "D" else "class", 17)
    d.note(912, 345, "Only these keys\nmove from C to D", size=13, weight="bold", color="#9A3412", anchor="middle"); d.note(500, 412, "Circles = keys. All other keys stay where they are. With hash % n, almost all of them would move.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("cap-partition", "The connection breaks. What now?", W, 420, "800 were withdrawn in Mumbai. Delhi doesn't know it and is asked for the balance.")
    db(d, "m", 190, 90, "Mumbai\n200", 160, 90, "sub"); db(d, "e", 650, 90, "Delhi\n1000", 160, 90, "object"); d.line([(352, 135), (460, 135)], color=BAD, width=3, dashed=True); d.line([(540, 135), (648, 135)], color=BAD, width=3, dashed=True); d.note(500, 145, "✕", size=30, weight="bold", color=BAD, anchor="middle")
    d.note(870, 125, "Balance?", size=16, weight="bold"); d.line([(865, 138), (813, 138)], color=GREY, arrow=True, width=2)
    d.box("c", 90, 240, 390, 120, "CP: consistent\n\n\"I can't answer at the moment.\"\n\nmoney, locks, stock", **C(BLUEBOX, size=16)); d.box("a", 520, 240, 390, 120, "AP: available\n\n\"1000\" (perhaps outdated)\n\nlikes, shopping cart, timeline", **C(WARN, size=16)); d.note(500, 393, "There is no third possibility as long as the connection is interrupted.", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("consistency-spectrum", "Between strict and eventually", W, 290, "The further to the left, the more waiting.")
    for i, (n, t, k) in enumerate((("Strong", "everybody sees the\nnew value at once", "class"), ("Causal", "answer never before\nthe question", "abstract"), ("Read your writes", "I see my own\nchanges", "sub"), ("Monotonic reads", "never back to an\nolder state", "object"), ("Eventual", "equal at\nsome point", "interface"))): chip(d, f"b{i}", 25 + i * 193, 95, 178, 92, f"{n}\n{t}", k, 14)
    d.line([(940, 225), (60, 225)], color=GREY, width=2.4, arrow=True); d.note(60, 250, "stricter, slower", size=14, weight="bold"); d.note(940, 250, "looser, faster", size=14, weight="bold", anchor="end"); d.write(OUT)

    d = Diagram("quorum", "Quorum: R + W > N", W, 390, "N = 3 copies, W = 2 confirmations for writing, R = 2 answers for reading.")
    for i, v in enumerate(("x = 5  (new)", "x = 5  (new)", "x = 1  (old)")): db(d, f"s{i}", 400, 85 + i * 92, v, 200, 74, "sub" if i < 2 else "grey", 15)
    chip(d, "w", 60, 145, 170, 60, "Write x = 5\nW = 2", "interface", 15); chip(d, "r", 770, 215, 170, 60, "Read x\nR = 2", "class", 15); arr(d, (232, 165), (397, 125)); arr(d, (232, 185), (397, 215)); arr(d, (603, 220), (767, 238), BLUE); arr(d, (603, 305), (767, 260), BLUE); d.note(720, 180, "server 2 is in both groups", size=14, weight="bold", color="#166534", anchor="middle"); d.note(500, 378, "The two answers are 5 and 1. The newer version wins: x = 5.", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("nosql-families", "Four families, one order", W, 390, "The same facts: Asha orders 2 pens.")
    for i, (n, t) in enumerate((("Key–value", "Redis"), ("Document", "MongoDB"), ("Wide-column", "Cassandra"), ("Graph", "Neo4j"))): d.group(f"g{i}", "plain", 20 + i * 242, 75, 234, 285, f"{n} ({t})")
    d.box("k", 35, 130, 80, 40, "order:1", **C(BLUEBOX, size=13)); arr(d, (117, 150), (137, 150)); d.box("v", 140, 130, 100, 40, "0110100…", **C(INFO, size=13)); d.note(137, 215, "The database doesn't\nknow the content.", size=13, anchor="middle")
    d.box("j", 277, 120, 204, 165, '{ "_id": 1,\n  "customer": "Asha",\n  "items": [\n    { "product": "Pen",\n      "quantity": 2 }\n  ] }', **dict(CODE, size=12))
    d.box("wk", 519, 120, 204, 34, "partition: asha", **C(WARN, size=13))
    for i, t in enumerate(("2026-01-05  Pen 2", "2026-01-09  Book 1", "2026-02-02  Pen 5")): d.box(f"wr{i}", 519, 158 + i * 36, 204, 33, t, **C(P(INFO), size=13))
    d.line([(790, 160), (925, 160)], color=HOT, width=2, arrow=False); oval(d, "n1", 762, 135, 72, 50, "Asha", "sub", size=13); oval(d, "n2", 888, 135, 72, 50, "Pen", "class", size=13); oval(d, "n3", 762, 245, 72, 50, "Ben", "sub", size=13); d.note(861, 128, "bought 2", size=11, anchor="middle"); arr(d, (798, 186), (798, 243)); arr(d, (825, 250), (900, 188)); d.note(808, 220, "knows", size=11); d.note(880, 225, "bought", size=11)
    for i, t in enumerate(("cache, sessions", "catalogues, content", "messages, sensor data", "networks, fraud")): d.note(137 + i * 242, 335, t, size=14, weight="bold", anchor="middle", color="#1E3A8A")
    d.write(OUT)

    d = Diagram("sql-vs-nosql-modeling", "Model the data or the query?", W, 420, "Page to be shown: order 1 with customer and products.")
    d.group("a", "internet", 25, 75, 465, 315, "SQL: describe the world, then ask"); d.group("b", "asg", 510, 75, 465, 315, "Document: store what the page needs")
    for i, (x, y, n, f) in enumerate(((50, 120, "customers", "id, name, city"), (300, 120, "orders", "id, customer_id"), (50, 235, "products", "id, name, price"), (300, 235, "lines", "order_id, product_id, qty"))): chip(d, f"t{i}", x, y, 170, 62, f"{n}\n{f}", "class", 13)
    arr(d, (298, 150), (222, 150)); arr(d, (385, 233), (385, 184)); arr(d, (298, 266), (222, 266)); d.note(257, 335, "4 tables, 3 joins", size=14, weight="bold", anchor="middle"); d.note(257, 365, "new questions: just a new query ✓", size=13, color="#166534", weight="bold", anchor="middle")
    d.box("j", 560, 112, 365, 190, '{ "_id": 1,\n  "customer": { "name": "Asha",\n                "city": "Pune" },\n  "items": [\n    { "product": "Pen", "price": 10, "qty": 2 },\n    { "product": "Book", "price": 200, "qty": 1 }\n  ] }', **dict(CODE, size=12)); d.note(742, 335, "1 access, no join", size=14, weight="bold", anchor="middle"); d.note(742, 365, "new questions: perhaps a new structure", size=13, color="#9A3412", weight="bold", anchor="middle"); d.write(OUT)


def build(root):
    o = root / "Indexing and Query Optimization" / "diagrams"
    files(o); trees(o); plans(o)
    scaling(root / "Scaling and NoSQL" / "diagrams")
