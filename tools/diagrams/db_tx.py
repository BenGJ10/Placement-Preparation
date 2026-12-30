"""Diagrams for DBMS: ACID Properties and Transaction Processing."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "DBMS"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def timeline(d, x, y, w, name, kind, events, x0, dx, p):
    """One transaction as a horizontal line; events = [(time, text, style)]."""
    chip(d, f"{p}n", x, y, w, 44, name, kind, 14); last = max(t for t, _, _ in events); d.line([(x + w, y + 22), (x0 + last * dx, y + 22)], color="#94A3B8", width=1.6)
    for i, (t, s, st) in enumerate(events): ww = max(len(l) for l in s.split("\n")) * 7.4 + 22; d.box(f"{p}{i}", x0 + t * dx - ww / 2, y, ww, 44, s, **C(st))


def acid(OUT):
    d = Diagram("transaction-idea", "A crash between the two updates", W, 380, "Asha (1000) sends 300 to Ben (500).")
    for i, (n, g, rows, res, c) in enumerate((("Without a transaction", "secure", ("Asha: 1000 → 700", "✕  crash", "Ben: 500 → 800   never happens"), "Asha 700, Ben 500: 300 are gone", BADBOX), ("With a transaction", "region", ("BEGIN,  Asha: 1000 → 700", "✕  crash, no COMMIT", "restart: undo"), "Asha 1000, Ben 500: nothing happened", OKBOX))):
        x = 25 + i * 485; d.group(f"g{i}", g, x, 75, 465, 275, n)
        for j, r_ in enumerate(rows): d.box(f"b{i}{j}", x + 70, 110 + j * 58, 325, 40, r_, **C(BADBOX if "✕" in r_ else FREE if "never" in r_ else INFO, size=14)); (arr(d, (x + 232, 92 + j * 58), (x + 232, 108 + j * 58), GREY) if j else None)
        d.box(f"r{i}", x + 40, 292, 385, 42, res, **C(c, size=15))
    d.write(OUT)

    d = Diagram("transaction-states", "The life of a transaction", W, 380, "Only one way leads to committed.")
    P_ = {"active": (60, 150, "Active", "class"), "part": (330, 90, "Partially\ncommitted", "object"), "com": (650, 90, "Committed", "sub"), "fail": (330, 240, "Failed", "interface"), "ab": (650, 240, "Aborted", "grey")}
    for a, b in (((190, 165), (327, 125)), ((470, 119), (647, 119)), ((190, 190), (327, 258)), ((470, 269), (647, 269))): arr(d, a, b)
    d.line([(400, 148), (400, 237)], color=BAD, width=2, arrow=True, dashed=True)
    for k, (x, y, t, kd) in P_.items(): chip(d, k, x, y, 140, 58, t, kd, 15)
    for x, y, t in ((255, 130, "last command"), (558, 108, "log is on the disk"), (235, 242, "error"), (558, 258, "all changes undone")): d.note(x, y, t, size=12, anchor="middle")
    d.note(412, 200, "crash before\nthe log is saved", size=12); d.note(805, 115, "permanent,\nno way back", size=13, color="#166534", weight="bold"); d.note(805, 262, "try again\nor give up", size=13, weight="bold"); d.line([(720, 298), (720, 340), (130, 340), (130, 211)], color="#94A3B8", dashed=True, arrow=True); d.note(430, 332, "restart as a new transaction", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("undo-vs-versions", "Two ways to go back", W, 400, "Asha's balance is changed from 1000 to 700, then ROLLBACK.")
    for i, n in enumerate(("Undo log (MySQL, Oracle)", "Row versions (PostgreSQL)")): d.group(f"g{i}", "plain", 25 + i * 485, 75, 465, 295, n)
    d.box("a", 50, 120, 190, 60, "Table\nAsha: 700", **C(WARN, size=14)); d.box("b", 280, 120, 190, 60, "Undo log\nold value: 1000", **C(BLUEBOX, size=14)); d.line([(375, 180), (375, 215), (145, 215), (145, 183)], color=HOT, width=2.4, arrow=True); d.note(260, 235, "ROLLBACK: write back the old value", size=13, weight="bold", anchor="middle"); d.box("c", 50, 270, 420, 70, "The table contains only the newest value.\nA large rollback takes time.", **C(P(INFO), size=13))
    d.box("e", 535, 120, 190, 60, "Asha: 1000\ncreated by T1 ✓", **C(OKBOX, size=14)); d.box("f", 765, 120, 190, 60, "Asha: 700\ncreated by T2", **C(WARN, size=14)); d.box("s", 640, 200, 215, 36, "status of T2: aborted", **C(BADBOX, size=14)); arr(d, (855, 200), (860, 183)); d.note(742, 255, "Nobody sees versions of an aborted transaction.", size=13, weight="bold", anchor="middle"); d.box("h", 535, 270, 420, 70, "ROLLBACK only changes a note. It is immediate.\nVACUUM clears the garbage away later.", **C(P(INFO), size=13)); d.write(OUT)

    d = Diagram("consistency-states", "From one valid state to the next", W, 310, "Rule: the sum of both accounts is 1500.")
    d.group("g", "asg", 335, 80, 330, 170, "During the transaction: may be invalid")
    d.box("a", 40, 115, 210, 100, "Valid ✓\n\nAsha 1000 + Ben 500\n= 1500", **C(OKBOX, size=14)); d.box("b", 395, 115, 210, 100, "In between\n\nAsha 700 + Ben 500\n= 1200", **C(WARN, size=14)); d.box("c", 750, 115, 210, 100, "Valid ✓\n\nAsha 700 + Ben 800\n= 1500", **C(OKBOX, size=14)); arr(d, (250, 165), (392, 165)); arr(d, (605, 165), (747, 165)); d.note(292, 155, "BEGIN", size=12, weight="bold", anchor="middle"); d.note(708, 155, "COMMIT", size=12, weight="bold", anchor="middle"); d.note(500, 278, "Isolation makes sure that nobody else sees the state in the middle.", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("acid-serves-c", "A, I and D protect C", W, 330, "Consistency is the goal, the other three are the means.")
    chip(d, "c", 330, 85, 340, 60, "Consistency\nthe data obeys all rules", "sub", 16)
    for i, (n, t, k) in enumerate((("Atomicity", "nothing half finished", "class"), ("Isolation", "nobody interferes", "abstract"), ("Durability", "nothing is lost", "object"), ("Your program", "the transaction itself is correct", "interface"))): x = 30 + i * 240; chip(d, f"b{i}", x, 220, 220, 64, f"{n}\n{t}", k, 14); arr(d, (x + 110, 220), (380 + i * 80, 148), GREY)
    d.write(OUT)

    d = Diagram("isolation-anomalies", "Three classical anomalies", W, 440, "T1 is orange, T2 is blue. Time runs downwards.")
    for i, (n, ev, res) in enumerate((("Dirty read", ((2, "writes 0"), (1, "reads 0"), (2, "ROLLBACK")), "T1 has read a value\nthat never existed"), ("Non-repeatable read", ((1, "reads 1000"), (2, "writes 800, COMMIT"), (1, "reads 800")), "The same row,\ntwo values"), ("Phantom read", ((1, "count: 2 rows"), (2, "INSERT, COMMIT"), (1, "count: 3 rows")), "The same question,\na new row"))):
        x = 20 + i * 327; d.group(f"g{i}", "plain", x, 75, 306, 335, n)
        for t, dx in ((1, 80), (2, 226)): d.note(x + dx, 122, f"T{t}", size=16, weight="bold", anchor="middle", color="#7C2D12" if t == 1 else "#1E3A8A"); d.line([(x + dx, 130), (x + dx, 320)], color="#CBD5E1", dashed=True)
        for j, (t, s) in enumerate(ev): w = 145; chip(d, f"e{i}{j}", x + (80 if t == 1 else 226) - w / 2 + (0), 142 + j * 60, w, 42, s, "interface" if t == 1 else "class", 12)
        d.box(f"r{i}", x + 40, 338, 226, 54, res, **C(P(BADBOX), size=13))
    d.write(OUT)

    d = Diagram("isolation-choice", "Which level for which task?", W, 350, "From left to right: more protection, but more waiting or repeating.")
    d.line([(50, 310), (950, 310)], color=HOT, width=2.4, arrow=True); d.note(500, 335, "more protection", size=13, weight="bold", anchor="middle", color="#9A3412")
    for i, (n, t, u, k) in enumerate((("Read Committed", "new snapshot for\neach command", "Normal web application,\nplus FOR UPDATE\nfor single rows", "class"), ("Repeatable Read", "one snapshot for the\nwhole transaction", "Report with several\nqueries that must\nfit together", "sub"), ("Serializable", "as if one after\nanother", "Rules over several rows:\n\"at least one doctor\non call\"", "interface"))): x = 50 + i * 310; chip(d, f"a{i}", x, 85, 280, 76, f"{n}\n{t}", k, 15); d.box(f"b{i}", x, 175, 280, 105, u, **C(P(INFO), size=14))
    d.write(OUT)

    d = Diagram("durability-path", "Where is my data really?", W, 370, "Everything left of the red line is lost in a power failure.")
    for i, (n, t, st) in enumerate((("Program", "UPDATE …", INFO), ("Buffer pool", "RAM of the\ndatabase", WARN), ("Cache of the\noperating system", "also RAM!", WARN), ("Disk / SSD", "survives", OKBOX))): x = 40 + i * 248 + (0 if i < 3 else 0); d.box(f"b{i}", x, 110, 180, 90, f"{n}\n{t}" if i != 2 else "Cache of the OS\nalso RAM!", **C(st, size=15)); (arr(d, (x - 66, 155), (x - 3, 155), GREY) if i else None)
    d.line([(752, 85), (752, 250)], color=BAD, width=3); d.note(752, 270, "power failure", size=14, weight="bold", color="#991B1B", anchor="middle"); d.line([(378, 202), (378, 300), (870, 300), (870, 203)], color=GOOD, width=2.6, arrow=True); d.note(560, 292, "fsync of the log at COMMIT", size=15, weight="bold", color="#166534", anchor="middle"); d.note(500, 340, "Only then does the database say \"OK\". The data pages follow later.", size=14, anchor="middle"); d.write(OUT)

    d = Diagram("acid-overview", "ACID in one transfer", W, 400, "Each property protects against a different danger.")
    d.box("t", 330, 105, 340, 200, "BEGIN;\n\nUPDATE accounts … -300  -- Asha\n\nUPDATE accounts … +300  -- Ben\n\nCOMMIT;", **dict(CODE, size=14))
    for i, (x, y, n, t, k, tx, ty) in enumerate(((30, 95, "Atomicity", "both updates or none", "class", 327, 180), (30, 235, "Consistency", "no balance below 0,\nthe sum stays the same", "sub", 327, 230), (705, 95, "Isolation", "the report sees the state\nbefore or after", "abstract", 673, 180), (705, 235, "Durability", "after COMMIT it survives\na power failure", "object", 673, 282))): chip(d, f"b{i}", x, y, 260, 84, f"{n}\n{t}", k, 15); d.line([(x + 260 if x < 300 else x, y + 42), (tx, ty)], color="#94A3B8", width=2, arrow=True)
    d.note(500, 355, "Danger:  A = failure halfway     C = broken rules     I = others at the same time     D = crash afterwards", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("acid-vs-base", "ACID and BASE", W, 340, "Two answers to the question: what is more important?")
    for i, (n, ls, u, k, g) in enumerate((("ACID: correct immediately", ("Atomic, consistent, isolated, durable", "Everybody sees the new value", "In doubt: refuse"), "Money, bookings, stock", "class", "internet"), ("BASE: always available", ("Basically available, soft state, eventual consistency", "Some still see the old value for a moment", "In doubt: answer"), "Likes, timelines, recommendations", "interface", "asg"))):
        x = 25 + i * 485; d.group(f"g{i}", g, x, 75, 465, 235, n)
        for j, t in enumerate(ls): d.box(f"b{i}{j}", x + 30, 110 + j * 44, 405, 36, t, **C(P(STEP), size=13))
        chip(d, f"u{i}", x + 30, 250, 405, 42, "Good for: " + u, k, 14)
    d.write(OUT)


def schedules(OUT):
    d = Diagram("serial-vs-concurrent", "One after another or overlapping?", W, 380, "Each transaction: compute (dark), then wait for the disk (light).")
    def tr(p, x, y, k, s=1): 
        f, st = PROC[k]; d.box(p + "c", x, y, 26, 36, "", fill=st, stroke=st); d.box(p + "w", x + 26, y, 214, 36, f"T{k[1]} waits for the disk", fill=f, stroke=st, color="#334155", size=12)
    d.note(40, 105, "Serial", size=16, weight="bold", color="#0F172A")
    for i, k in enumerate(("P1", "P2", "P3")): tr(f"s{i}", 40 + i * 245, 118, k)
    d.note(790, 142, "finished: 30 ms", size=14, weight="bold", color="#991B1B"); d.note(40, 200, "Overlapping", size=16, weight="bold", color="#0F172A")
    for i, k in enumerate(("P1", "P2", "P3")): tr(f"c{i}", 40 + i * 27, 213 + i * 42, k)
    d.note(350, 275, "finished: 12 ms", size=14, weight="bold", color="#166534"); d.box("n", 580, 220, 380, 100, "While T1 waits, the processor works for T2 and T3.\n\nHigher throughput, shorter response time.\nBut now they can get in each other's way.", **P(INFO)); d.write(OUT)

    d = Diagram("transaction-components", "Who takes part?", W, 360, "Each part has one clear task.")
    chip(d, "t", 380, 85, 240, 56, "Transaction manager\nbegin, commit, abort", "class", 14)
    for i, (n, s, k) in enumerate((("Lock manager", "who may go on,\nwho has to wait", "interface"), ("Log manager", "writes the log", "object"), ("Buffer manager", "pages in memory", "sub"), ("Recovery manager", "cleans up after\na crash", "abstract"))): x = 30 + i * 240; chip(d, f"c{i}", x, 190, 220, 66, f"{n}\n{s}", k, 14); arr(d, (420 + i * 53, 143), (x + 110, 188), GREY)
    db(d, "l", 320, 290, "Log", 120, 52, "object"); db(d, "f", 560, 290, "Data files", 120, 52, "grey"); arr(d, (380, 257), (380, 288)); arr(d, (620, 257), (620, 288)); d.write(OUT)

    d = Diagram("schedule-good-bad", "Harmless and harmful overlap", W, 460, "T1 transfers 100 from A to B, T2 credits 10%. Correct total: 1650.")
    for i, (n, g, ops, t, c) in enumerate((("Serializable", "region", (("r(A) w(A)", 1, "A = 900"), ("r(A) w(A)", 2, "A = 990"), ("r(B) w(B)", 1, "B = 600"), ("r(B) w(B)", 2, "B = 660")), "990 + 660 = 1650 ✓", OKBOX), ("Not serializable", "secure", (("r(A) = 1000", 1, ""), ("r(A) = 1000", 2, "old value!"), ("w(A) = 900", 1, "A = 900"), ("w(A) = 1100", 2, "A = 1100"), ("r(B) w(B)", 1, "B = 600"), ("r(B) w(B)", 2, "B = 660")), "1100 + 660 = 1760 ✗", BADBOX))):
        x = 25 + i * 485; d.group(f"g{i}", g, x, 75, 465, 355, n)
        for q, a in ((1, 75), (2, 220)): d.note(x + a, 120, f"T{q}", size=16, weight="bold", anchor="middle", color="#7C2D12" if q == 1 else "#1E3A8A"); d.line([(x + a, 128), (x + a, 370)], color="#CBD5E1", dashed=True)
        for j, (o, q, v) in enumerate(ops): y = 135 + j * (40 if i else 58); chip(d, f"o{i}{j}", x + (15 if q == 1 else 160), y, 120, 32, o, "interface" if q == 1 else "class", 13); d.note(x + 310, y + 21, v, size=14, color="#991B1B" if "old" in v else "#334155", weight="bold" if "old" in v else "normal")
        d.box(f"r{i}", x + 90, 383, 285, 36, t, **C(c, size=16))
    d.write(OUT)

    d = Diagram("schedule-types", "All schedules", W, 440, "How well is a schedule protected against aborts?")
    for i, (n, g, x, y, w, h) in enumerate((("All schedules", "plain", 30, 75, 620, 335), ("Recoverable: commit only after those I read from", "asg", 60, 115, 560, 275), ("Cascadeless: read only committed values", "internet", 95, 160, 490, 210), ("Strict: also overwrite only committed values", "region", 130, 205, 420, 145))): d.group(f"g{i}", g, x, y, w, h, n)
    chip(d, "s", 190, 255, 300, 66, "Serial\none after the other", "sub", 15)
    for i, (t, s, k) in enumerate((("w₁(A) r₂(A) c₂ a₁", "non-recoverable", BADBOX), ("w₁(A) r₂(A) c₁ c₂", "recoverable", WARN), ("w₁(A) w₂(A) c₁ c₂", "cascadeless", BLUEBOX), ("w₁(A) c₁ r₂(A) w₂(A) c₂", "strict", OKBOX))): d.box(f"e{i}", 690, 90 + i * 78, 280, 64, f"{s}\n{t}", **C(k, size=15))
    d.write(OUT)

    d = Diagram("precedence-graphs", "Is there a cycle?", W, 340, "Arrow Ti → Tj: a conflict in which Ti comes first.")
    d.group("a", "region", 25, 75, 465, 235, "Example 1: no cycle"); d.group("b", "secure", 510, 75, 465, 235, "Example 2: a cycle")
    for p, x, y, t in (("a1", 100, 120, "T1"), ("a2", 100, 215, "T2"), ("a3", 340, 167, "T3"), ("b1", 580, 165, "T1"), ("b2", 820, 165, "T2")): oval(d, p, x, y, 74, 54, t, "class" if p[0] == "a" else "interface", size=17, header=True)
    arr(d, (175, 152), (338, 187), GOOD, 2.4); arr(d, (175, 237), (338, 202), GOOD, 2.4); d.note(255, 155, "A", size=15, weight="bold", anchor="middle"); d.note(255, 245, "B", size=15, weight="bold", anchor="middle"); d.note(257, 290, "serial order: T1, T2, T3 or T2, T1, T3", size=14, weight="bold", color="#166534", anchor="middle")
    arr(d, (652, 180), (822, 180), BAD, 2.4); arr(d, (822, 205), (652, 205), BAD, 2.4); d.note(737, 168, "r₁(A) … w₂(A)", size=14, anchor="middle"); d.note(737, 230, "r₂(A) … w₁(A)", size=14, anchor="middle"); d.note(742, 290, "T1 before T2 and T2 before T1: impossible", size=14, weight="bold", color="#991B1B", anchor="middle"); d.write(OUT)

    d = Diagram("serializability-sets", "Which schedules are correct?", W, 380, "Each set contains the next smaller one.")
    for i, (n, g, x, y, w, h) in enumerate((("All schedules", "plain", 30, 75, 610, 280), ("View-serializable", "asg", 65, 115, 540, 220), ("Conflict-serializable", "internet", 105, 160, 460, 155))): d.group(f"g{i}", g, x, y, w, h, n)
    chip(d, "s", 190, 215, 290, 64, "Serial", "sub", 16); d.box("a", 680, 95, 290, 70, "View but not conflict\nr₁(A) w₂(A) w₁(A) w₃(A)\nneeds blind writes", **C(WARN, size=13)); d.box("b", 680, 185, 290, 70, "Conflict-serializable\ntest: no cycle in the graph\nused in practice", **C(BLUEBOX, size=13)); d.box("c", 680, 275, 290, 70, "Outside\nr₁(A) r₂(A) w₁(A) w₂(A)\nlost update", **C(BADBOX, size=13)); d.write(OUT)

    d = Diagram("concurrency-approaches", "Four ideas for the same problem", W, 330, "What happens when two want the same thing?")
    for i, (n, q, t, k) in enumerate((("Locks", "\"I'll lock the door\"", "the second one waits\n\n+ many conflicts\n− deadlocks", "interface"), ("Optimistic", "\"It'll be fine\"", "check at the end,\nrepeat if necessary\n+ few conflicts\n− repeated work", "sub"), ("Timestamps", "\"Older ones first\"", "whoever comes too\nlate starts again\n+ no deadlocks\n− many aborts", "object"), ("Versions (MVCC)", "\"Take the old edition\"", "readers never wait\n\n+ reading and writing\n− clearing away", "class"))): x = 25 + i * 242; chip(d, f"a{i}", x, 85, 226, 62, f"{n}\n{q}", k, 15); d.box(f"b{i}", x, 157, 226, 130, t, **C(P(INFO), size=13))
    d.write(OUT)

    d = Diagram("timestamp-ordering", "T1 comes too late", W, 330, "TS(T1) = 10, TS(T2) = 20. For A, the database remembers who has read and written it.")
    rel(d, "t", 60, 110, "", ["step", "check", "RTS(A)", "WTS(A)", "result"], [["start", "", 0, 0, ""], ["r₁(A)", "10 ≥ WTS = 0", 10, 0, "✓"], ["r₂(A)", "20 ≥ WTS = 0", 20, 0, "✓"], ["w₁(A)", "10 ≥ RTS = 20 ?", 20, 0, "✗  T1 aborts"]], [110, 200, 110, 110, 200], h=38, size=15, bad=[3], hot=[(2, 2)]); d.note(500, 318, "T2, which is younger, has already read the old value. T1 may not change it afterwards.", size=13, anchor="middle"); d.write(OUT)


def conflicts(OUT):
    d = Diagram("lost-update", "Lost update", W, 380, "Withdraw 100 and deposit 50. Correct would be 950.")
    timeline(d, 30, 110, 130, "Withdrawal", "interface", [(0, "reads 1000", INFO), (2, "writes 900", WARN)], 260, 200, "a"); timeline(d, 30, 255, 130, "Deposit", "class", [(1, "reads 1000", INFO), (3, "writes 1050", BADBOX)], 260, 200, "b")
    d.note(30, 206, "In the database", size=14, weight="bold", color="#0F172A")
    for i, v in enumerate((1000, 1000, 900, 1050)): d.note(260 + i * 200, 207, str(v), size=20, weight="bold", anchor="middle", color="#991B1B" if v == 1050 else "#166534")
    d.note(500, 345, "The deposit calculated with the old 1000. The withdrawal is gone, without any error.", size=14, weight="bold", color="#991B1B", anchor="middle"); d.write(OUT)

    d = Diagram("write-skew", "Write skew", W, 370, "Rule: at least one doctor must be on call. Both sign off at the same time.")
    timeline(d, 30, 110, 100, "Meera", "interface", [(0, "2 on call? ✓", INFO), (2, "Meera: off", WARN), (4, "COMMIT ✓", OKBOX)], 220, 142, "a"); timeline(d, 30, 200, 100, "Ravi", "class", [(1, "2 on call? ✓", INFO), (3, "Ravi: off", WARN), (5, "COMMIT ✓", OKBOX)], 220, 142, "b")
    d.box("r", 330, 280, 340, 50, "0 doctors on call", **C(BADBOX, size=18)); d.note(500, 353, "Different rows, so there is no direct conflict. Only Serializable (or a lock) notices it.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("two-phase-locking", "Two-phase locking", W, 370, "Number of locks held over time. First only acquire, then only release.")
    for i, (n, up, down, t) in enumerate((("Basic 2PL", 4, 1, "releases gradually"), ("Strict 2PL", 4, 2, "write locks (orange) until the end"), ("Rigorous 2PL", 4, 0, "all locks until the end"))):
        x = 25 + i * 325; d.group(f"g{i}", "plain", x, 75, 305, 265, n); bx, by = x + 25, 280; d.line([(bx, by), (bx + 262, by)], arrow=True, color=GREY); d.line([(bx, by), (bx, 115)], arrow=True, color=GREY)
        hs = {1: [1, 2, 3, 4, 3, 2, 1], 2: [1, 2, 3, 4, 3, 2, 2], 0: [1, 2, 3, 4, 4, 4, 4]}[down]
        for j, h in enumerate(hs):
            for q in range(h): d.box(f"b{i}{j}{q}", bx + 6 + j * 35, by - 2 - (q + 1) * 30, 33, 28, "", **(WARN if (i == 1 and q < 2) or i == 2 else BLUEBOX))
        d.note(x + 152, 322, t, size=13, weight="bold", anchor="middle"); d.note(bx + 250, 296, "time", size=11, anchor="end"); d.note(bx + 8, 124, "locks", size=11)
    d.write(OUT)

    d = Diagram("lock-granularity", "Lock at several levels", W, 390, "T1 changes one row. T2 wants to lock the whole table and sees at the top that it has to wait.")
    for i, (n, l, k, w) in enumerate((("Database", "IX", "grey", 200), ("Table accounts", "IX", "class", 200), ("Page 7", "IX", "sub", 200), ("Row Asha", "X", "interface", 200))): y = 85 + i * 72; chip(d, f"n{i}", 260, y, w, 46, n, k, 15); d.box(f"l{i}", 480, y + 6, 54, 34, l, **C(WARN if l == "X" else BLUEBOX, size=15)); (arr(d, (360, y - 26), (360, y - 2), GREY) if i else None)
    d.note(550, 114, "intention: \"I'm working further down\"", size=13); d.note(550, 330, "exclusive: only T1 may use this row", size=13)
    d.box("t", 40, 148, 150, 60, "T2 wants\nLOCK TABLE (X)", **C(BADBOX, size=13)); arr(d, (190, 178), (257, 178), BAD); d.box("r", 700, 175, 270, 90, "IX and X aren't compatible: wait.\n\nT2 doesn't have to look\nat a million rows.", **P(INFO)); d.write(OUT)

    d = Diagram("db-deadlock", "A deadlock", W, 360, "Asha sends money to Ben, Ben sends money to Asha.")
    chip(d, "t1", 90, 160, 150, 60, "T1\nA → B", "interface", 16); chip(d, "t2", 760, 160, 150, 60, "T2\nB → A", "class", 16); d.box("a", 425, 90, 150, 56, "Row A", **C(INFO, size=15)); d.box("b", 425, 240, 150, 56, "Row B", **C(INFO, size=15))
    d.line([(422, 125), (243, 178)], color=GOOD, width=2.4, arrow=True); d.line([(578, 262), (757, 208)], color=GOOD, width=2.4, arrow=True); d.line([(243, 208), (422, 260)], color=BAD, width=2.4, dashed=True, arrow=True); d.line([(757, 178), (578, 125)], color=BAD, width=2.4, dashed=True, arrow=True)
    d.note(300, 135, "held by", size=13, color="#166534", weight="bold", anchor="middle"); d.note(695, 255, "held by", size=13, color="#166534", weight="bold", anchor="middle"); d.note(300, 255, "waits for", size=13, color="#991B1B", weight="bold", anchor="middle"); d.note(695, 135, "waits for", size=13, color="#991B1B", weight="bold", anchor="middle"); d.note(500, 335, "The database finds the circle and aborts one of the two.", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("lock-ordering", "The same transfers with a fixed order", W, 320, "Both lock the account with the smaller number first.")
    timeline(d, 30, 110, 80, "T1", "interface", [(0, "lock 1 ✓", OKBOX), (2, "lock 2 ✓", OKBOX), (3, "COMMIT", BLUEBOX)], 200, 140, "a"); timeline(d, 30, 200, 80, "T2", "class", [(1, "lock 1: waits", WARN), (4, "lock 1 ✓", OKBOX), (5, "lock 2 ✓", OKBOX)], 200, 140, "b"); d.note(500, 285, "T2 waits at the first lock and holds nothing that T1 needs. No circle is possible.", size=14, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("wait-die-wound-wait", "Who waits, who aborts?", W, 390, "T1 (timestamp 5), T2 (10) and T3 (15). T2 holds X.")
    for i, (n, a, b) in enumerate((("Wait–die", ("T1 waits", OKBOX), ("T3 aborts (dies)", BADBOX)), ("Wound–wait", ("T2 is aborted (wounded)", BADBOX), ("T3 waits", OKBOX)))):
        x = 25 + i * 485; d.group(f"g{i}", "plain", x, 75, 465, 245, n)
        for j, (t, s, (r_, st)) in enumerate((("T1 wants X", "older than T2", a), ("T3 wants X", "younger than T2", b))): y = 120 + j * 95; chip(d, f"c{i}{j}", x + 25, y, 150, 60, f"{t}\n{s}", "class" if j == 0 else "object", 14); arr(d, (x + 178, y + 30), (x + 222, y + 30)); d.box(f"r{i}{j}", x + 225, y + 5, 215, 50, r_, **C(st, size=15))
    d.note(500, 350, "The name says first what the older one does, then what the younger one does.", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("recoverability-levels", "When may T2 do what?", W, 440, "T1 writes A. What must T2 wait for?")
    for i, (n, ev1, ev2, t, st) in enumerate((("Non-recoverable", [(0, "w(A)", INFO), (4, "abort", BADBOX)], [(1, "r(A)", WARN), (2.5, "commit", BADBOX)], "T2 can't be undone any more", "#991B1B"), ("Recoverable", [(0, "w(A)", INFO), (2.5, "commit", OKBOX)], [(1, "r(A)", WARN), (4, "commit", OKBOX)], "commits after T1", "#9A3412"), ("Cascadeless, strict", [(0, "w(A)", INFO), (1.5, "commit", OKBOX)], [(2.8, "r(A) w(A)", OKBOX), (4, "commit", OKBOX)], "touches A only after the end of T1", "#166534"))):
        y = 85 + i * 115; d.note(30, y + 40, n, size=15, weight="bold", color=st); d.note(30, y + 60, t, size=11.5); timeline(d, 250, y, 46, "T1", "interface", ev1, 370, 135, f"a{i}"); timeline(d, 250, y + 50, 46, "T2", "class", ev2, 370, 135, f"b{i}")
    d.write(OUT)

    d = Diagram("cascading-rollback", "One falls, all fall", W, 300, "Each has read an uncommitted value from the one before.")
    for i, t in enumerate(("T1\nw(A), abort", "T2\nr(A) w(A)", "T3\nr(A) w(A)", "T4\nr(A)")): x = 40 + i * 245; d.box(f"t{i}", x, 110, 180, 76, t, **C(BADBOX, size=16)); (d.line([(x - 65, 148), (x - 3, 148)], color=BAD, width=2.6, arrow=True), d.note(x - 33, 137, "abort", size=12, color="#991B1B", weight="bold", anchor="middle")) if i else None
    d.note(500, 245, "Solution: read only values of committed transactions (cascadeless).", size=14, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("mvcc-versions", "Two versions of the same row", W, 400, "Transaction 754 changes Asha's balance from 1000 to 900.")
    rel(d, "t", 330, 120, "table accounts", ["ctid", "xmin", "xmax", "name", "balance"], [["(0,1)", 753, 754, "Asha", 1000], ["(0,3)", 754, 0, "Asha", 900]], [70, 70, 70, 90, 90], h=46, size=15, hot=[0], good=[1])
    chip(d, "a", 30, 150, 210, 70, "T750\nsnapshot before 754", "object", 14); chip(d, "b", 780, 195, 200, 70, "T760\nsnapshot after 754", "sub", 14); arr(d, (243, 186), (327, 186)); arr(d, (778, 236), (723, 236), GOOD); d.note(135, 245, "sees 1000", size=16, weight="bold", anchor="middle", color="#713F12"); d.note(880, 290, "sees 900", size=16, weight="bold", anchor="middle", color="#166534")
    d.box("r", 215, 305, 570, 62, "Visible = the creator (xmin) had committed when my snapshot was taken,\nand the replacer (xmax) hadn't yet.", **C(P(BLUEBOX), size=14)); d.write(OUT)

    d = Diagram("vacuum", "Dead rows and VACUUM", W, 360, "Measured with 100,000 rows. Green = live, red = dead, white = free for new rows.")
    for i, (n, s, cells) in enumerate((("New", "3.5 MB", "g"), ("After 3 × UPDATE", "14 MB", "rrrg"), ("VACUUM", "14 MB", "...g"), ("VACUUM FULL", "3.5 MB", "g"))):
        x = 40 + i * 240; d.note(x, 100, n, size=15, weight="bold", color="#0F172A")
        for j, c in enumerate(cells): d.box(f"b{i}{j}", x, 115 + j * 45, 180, 41, {"g": "100,000 live rows", "r": "100,000 dead rows", ".": "reusable"}[c], **C(OKBOX if c == "g" else BADBOX if c == "r" else FREE, size=13))
        d.note(x + 90, 322, s, size=18, weight="bold", anchor="middle"); (arr(d, (x - 52, 135), (x - 8, 135)) if i else None)
    d.write(OUT)

    d = Diagram("crash-state", "The moment of the crash", W, 380, "T1 has committed, T2 hasn't. The disk contains a mixture.")
    d.group("m", "secure", 30, 80, 420, 125, "Memory: lost"); d.box("a", 50, 115, 180, 66, "Page A = 900\nchanged by T1", **C(WARN, size=14)); d.box("b", 250, 115, 180, 66, "Page B = 600\nchanged by T2", **C(WARN, size=14)); d.group("k", "asg", 30, 230, 420, 125, "Data files: remain"); d.box("c", 50, 265, 180, 66, "Page A = 1000\nT1 is missing!", **C(BADBOX, size=14)); d.box("e", 250, 265, 180, 66, "Page B = 600\nT2 is already there!", **C(BADBOX, size=14)); d.line([(340, 183), (340, 262)], color=GREY, dashed=True, arrow=True); d.note(350, 222, "written early", size=12)
    d.box("l", 510, 95, 210, 250, "Log: remains\n\nT1: A 1000 → 900\nT2: B 500 → 600\nT1: COMMIT", **dict(CODE, size=14)); d.box("r", 770, 110, 200, 90, "Redo T1\n\nA = 900", **C(OKBOX, size=16)); d.box("u", 770, 235, 200, 90, "Undo T2\n\nB = 500", **C(BLUEBOX, size=16)); arr(d, (723, 155), (767, 155)); arr(d, (723, 280), (767, 280)); d.write(OUT)

    d = Diagram("recovery-timeline", "Who is repeated, who is undone?", W, 360, "Checkpoint at LSN 3, crash after LSN 9.")
    X = lambda l: 90 + l * 82
    d.line([(X(3), 85), (X(3), 300)], color=BLUE, width=2.4, dashed=True); d.note(X(3), 320, "checkpoint", size=14, weight="bold", color="#1E3A8A", anchor="middle"); d.line([(X(9.6), 85), (X(9.6), 300)], color=BAD, width=3); d.note(X(9.6), 320, "crash", size=14, weight="bold", color="#991B1B", anchor="middle")
    for i, (n, a, b, ev, res, k, st) in enumerate((("T1", 1, 6, ((2, "A"),), "repeat what is missing", "sub", OKBOX), ("T2", 4, 9, ((5, "B"),), "repeat", "sub", OKBOX), ("T3", 7, 9.6, ((8, "C"),), "undo", "interface", BADBOX))):
        y = 105 + i * 68; f, s, _ = ("#DCFCE7", "#22C55E", 0) if k == "sub" else ("#FFEDD5", "#F97316", 0); d.box(f"b{i}", X(a), y, X(b) - X(a), 40, "", fill=f, stroke=s); d.note(X(a) - 30, y + 26, n, size=16, weight="bold", color="#0F172A")
        for l, t in ev: d.box(f"e{i}", X(l) - 16, y + 6, 32, 28, t, **C(INFO, size=13))
        if k == "sub": d.note(X(b) - 10, y + 26, "commit", size=13, weight="bold", color="#166534", anchor="end")
    for i, (t, c) in enumerate((("redo", "#166534"), ("redo", "#166534"), ("undo", "#991B1B"))): d.note(X(9.6) + 14, 131 + i * 68, t, size=15, weight="bold", color=c)
    d.note(500, 345, "Analysis → redo from the checkpoint → undo the losers", size=14, weight="bold", anchor="middle"); d.write(OUT)


def build(root):
    acid(root / "ACID Properties" / "diagrams")
    o = root / "Transaction Processing" / "diagrams"
    schedules(o); conflicts(o)
