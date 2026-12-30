"""Diagrams for DBMS: SQL."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "DBMS"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def basics(OUT):
    d = Diagram("company-schema", "The sample database", W, 420, "Used in all SQL lessons. PK = primary key, FK = foreign key.")
    def t(id, x, y, w, n, rows, k): return uml(d, id, x, y, w, n, rows, (), k, tag="", size=13)
    t("d", 60, 110, 240, "departments", ["id      INT   PK", "name    TEXT", "city    TEXT"], "class"); t("e", 400, 95, 280, "employees", ["id          INT   PK", "name        TEXT", "dept_id     INT   FK", "manager_id  INT   FK", "salary      NUMERIC", "hired       DATE", "email       TEXT"], "sub")
    t("w", 400, 300, 280, "works_on", ["emp_id      INT   FK", "project_id  INT   FK", "hours       INT"], "object"); t("p", 60, 300, 240, "projects", ["id      INT   PK", "name    TEXT", "budget  NUMERIC"], "abstract")
    arr(d, (400, 182), (303, 150)); arr(d, (400, 363), (303, 345)); arr(d, (540, 300), (540, 268)); d.line([(680, 195), (725, 195), (725, 140), (683, 140)], color=HOT, width=2, arrow=True); d.note(735, 172, "manager is also\nan employee", size=13)
    d.box("n", 735, 235, 240, 130, "Special cases on purpose\n\nTara: no department\nResearch: no employees\nBen = Kiran: same salary", **WARN); d.write(OUT)

    d = Diagram("query-order", "Written and evaluated", W, 420, "SQL is written in one order and evaluated in another.")
    d.box("q", 40, 90, 300, 290, "SELECT   dept_id, count(*) AS n\n\nFROM     employees\n\nWHERE    salary > 50000\n\nGROUP BY dept_id\n\nHAVING   count(*) > 1\n\nORDER BY n DESC\n\nLIMIT    3", **dict(CODE, size=13))
    for i, (n, t, k) in enumerate((("1  FROM, JOIN", "bring the tables together", "class"), ("2  WHERE", "remove rows", "interface"), ("3  GROUP BY", "form groups", "sub"), ("4  HAVING", "remove groups", "interface"), ("5  SELECT", "calculate, give names (AS n)", "abstract"), ("6  ORDER BY", "sort; the name n is known now", "object"), ("7  LIMIT", "cut off", "grey"))):
        y = 85 + i * 44; chip(d, f"s{i}", 420, y, 170, 34, n, k, 14); d.note(610, y + 22, t, size=14)
        if i: arr(d, (505, y - 10), (505, y - 1), GREY)
    d.note(850, 150, "The alias n\ndoesn't exist yet", size=13, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("datatype-overview", "Which type for what?", W, 400, "Six families are enough for almost everything.")
    for i, (n, t, e, k) in enumerate((("Whole numbers", "INT, BIGINT", "42", "class"), ("Exact decimals", "NUMERIC(10,2)", "19.99   → money", "sub"), ("Approximate", "REAL, DOUBLE PRECISION", "3.14159   → measurements", "interface"), ("Text", "TEXT, VARCHAR(n)", "'Asha'   '+91 98100'", "abstract"), ("Date and time", "DATE, TIMESTAMPTZ", "2026-01-05 14:30+05:30", "object"), ("Special", "BOOLEAN, UUID, JSONB", "true    {\"ram\": 16}", "grey"))):
        x = 30 + (i % 3) * 320; y = 80 + (i // 3) * 140; chip(d, f"n{i}", x, y, 300, 58, f"{n}\n{t}", k, 14); d.box(f"e{i}", x, y + 64, 300, 40, e, **dict(CODE, size=13, align="center"))
    d.box("r", 30, 350, 940, 32, "Rule: if you never calculate with it, it isn't a number.   Phone numbers and PIN codes are text.", **C(WARN, size=13)); d.write(OUT)

    d = Diagram("delete-truncate-drop", "What is left?", W, 350, "A table with three rows before and after.")
    rel(d, "o", 30, 150, "before", ["id", "name"], [[1, "Asha"], [2, "Ben"], [3, "Tara"]], [40, 90], h=32, size=13)
    for i, (n, s, rows, t) in enumerate((("DELETE … WHERE id = 2", "selected rows", [[1, "Asha"], [3, "Tara"]], "row by row"), ("TRUNCATE", "all rows at once", [], "structure remains"), ("DROP TABLE", "the table itself", None, "nothing remains"))):
        x = 210 + i * 262; d.group(f"g{i}", "plain", x, 80, 248, 235, n); d.note(x + 124, 285, s, size=14, weight="bold", anchor="middle", color="#0F172A"); d.note(x + 124, 303, t, size=12, anchor="middle")
        if rows is not None: rel(d, f"t{i}", x + 59, 150, "", ["id", "name"], rows, [40, 90], h=32, size=13)
        else: d.box("x", x + 59, 150, 130, 100, "does not exist", **FREE)
    d.write(OUT)

    d = Diagram("three-valued-logic", "True, false, unknown", W, 350, "Think of unknown as: it could be either. Is the result certain anyway?")
    cs = {"T": OKBOX, "F": BADBOX, "?": WARN}
    for k, (n, f) in enumerate((("AND", lambda a, b: "F" if "F" in (a, b) else "?" if "?" in (a, b) else "T"), ("OR", lambda a, b: "T" if "T" in (a, b) else "?" if "?" in (a, b) else "F"))):
        x = 40 + k * 340; d.note(x + 25, 125, n, size=18, weight="bold", color="#0F172A", anchor="middle")
        for i, a in enumerate("TF?"):
            for q, (bx, by) in enumerate(((x + 60 + i * 75, 100), (x - 10, 140 + i * 50))): d.box(f"h{k}{q}{i}", bx, by, 68, 38 if q == 0 else 44, {"T": "true", "F": "false", "?": "unknown"}[a], fill="#1E293B", stroke="#1E293B", color="#F1F5F9", header=True, size=13)
            for j, b in enumerate("TF?"): v = f(a, b); d.box(f"c{k}{i}{j}", x + 60 + j * 75, 140 + i * 50, 68, 44, {"T": "true", "F": "false", "?": "unknown"}[v], **C(cs[v], size=13))
    d.note(740, 120, "NOT", size=18, weight="bold", color="#0F172A")
    for i, (a, b) in enumerate(("TF", "FT", "??")): 
        for j, v in enumerate((a, b)): d.box(f"n{i}{j}", 740 + j * 100, 140 + i * 50, 80, 44, {"T": "true", "F": "false", "?": "unknown"}[v], **C(cs[v], size=13))
        arr(d, (820 + 0, 162 + i * 50), (838, 162 + i * 50), GREY)
    d.note(500, 325, "WHERE keeps only rows with the result true.", size=14, weight="bold", color="#9A3412", anchor="middle"); d.write(OUT)

    d = Diagram("set-operations", "Results on top of each other", W, 380, "A = {1, 2, 2, 3}   B = {2, 4}")
    for i, (n, v, c) in enumerate((("UNION", (1, 2, 3, 4), "both, no duplicates"), ("UNION ALL", (1, 2, 2, 3, 2, 4), "both, everything"), ("INTERSECT", (2,), "in both"), ("EXCEPT", (1, 3), "only in A"))):
        x = 330 + i * 165; d.group(f"g{i}", "plain", x, 80, 155, 265, n)
        for j, t in enumerate(v): d.box(f"v{i}{j}", x + 48, 108 + j * 32, 60, 28, str(t), **C(OKBOX, size=14))
        d.note(x + 78, 330, c, size=12, anchor="middle")
    for i, (n, v) in enumerate((("A", (1, 2, 2, 3)), ("B", (2, 4)))):
        d.note(80 + i * 110, 105, n, size=18, weight="bold", anchor="middle", color="#1E3A8A")
        for j, t in enumerate(v): d.box(f"a{i}{j}", 50 + i * 110, 118 + j * 36, 60, 32, str(t), **C(BLUEBOX, size=14))
    arr(d, (260, 180), (320, 180), HOT, 3); d.write(OUT)


def grouping(OUT):
    d = Diagram("group-by", "GROUP BY: each group becomes one row", W, 400, "SELECT dept_id, count(*), avg(salary) … GROUP BY dept_id")
    rows = [["Asha", 1, 120000], ["Ben", 1, 90000], ["Kiran", 1, 90000], ["Meera", 2, 70000], ["Zoya", 2, 60000], ["Ravi", 2, 50000], ["Farid", 3, 55000]]
    rel(d, "t", 40, 115, "employees", ["name", "dept_id", "salary"], rows, [90, 80, 100], h=32, size=13)
    for i, (a, b, k) in enumerate(((0, 3, "class"), (3, 6, "sub"), (6, 7, "interface"))):
        y = 147 + a * 32; h = (b - a) * 32; chip(d, f"g{i}", 390, y + 3, 200, h - 6, (f"Group {i + 1}\n" if h > 40 else f"Group {i + 1}: ") + ", ".join(r[0] for r in rows[a:b]), k, 13); arr(d, (313, y + h / 2), (387, y + h / 2), GREY); arr(d, (593, y + h / 2), (697, 196 + i * 40), GREY)
    rel(d, "r", 700, 140, "result", ["dept_id", "count", "avg"], [[1, 3, 100000], [2, 3, 60000], [3, 1, 55000]], [80, 70, 100], h=40, size=14, good=[0, 1, 2]); d.write(OUT)

    d = Diagram("where-vs-having", "WHERE and HAVING", W, 300, "WHERE throws out rows, HAVING throws out whole groups.")
    steps(d, [("8 employees\nfrom the table", INFO), ("WHERE salary > 55000\n\n5 rows remain\nRavi, Farid and Tara go", WARN), ("GROUP BY dept\n\nEngineering: 3\nSales: 2", BLUEBOX), ("HAVING count(*) >= 2\n\nboth groups remain", OKBOX)], y=100, h=130); d.note(388, 260, "before grouping", size=13, weight="bold", color="#9A3412", anchor="middle"); d.note(860, 260, "after grouping", size=13, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("join-types", "Four joins", W, 560, "employees (left) and departments (right). Tara has no department, Research has no employees.")
    e = [("Ben", 1), ("Meera", 2), ("Tara", "NULL")]; p = [(1, "Engineering"), (2, "Sales"), (4, "Research")]
    rel(d, "a", 40, 125, "employees", ["name", "dept_id"], [list(x) for x in e], [90, 80], h=32, size=13); rel(d, "b", 300, 125, "departments", ["id", "name"], [list(x) for x in p], [50, 110], h=32, size=13); d.line([(212, 173), (298, 173)], color=HOT, width=2.4); d.line([(212, 205), (298, 205)], color=HOT, width=2.4)
    N = "NULL"; m = [["Ben", "Engineering"], ["Meera", "Sales"]]; T = ["Tara", N]; R = [N, "Research"]
    for i, (n, rows, hot, t) in enumerate((("INNER JOIN", m, [], "only matches"), ("LEFT JOIN", m + [T], [2], "+ all from the left"), ("RIGHT JOIN", m + [R], [2], "+ all from the right"), ("FULL JOIN", m + [T, R], [2, 3], "everything from both"))): x = 25 + i * 242; d.group(f"g{i}", "plain", x, 290, 226, 240, n); rel(d, f"r{i}", x + 13, 325, "", ["name", "department"], rows, [90, 110], h=30, size=13, good=[0, 1], hot=hot); d.note(x + 113, 512, t, size=13, weight="bold", anchor="middle")
    for i, (l, r_, mid) in enumerate(((0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1))):
        cx = 560 + i * 110; f = "#FED7AA"
        d.ring(cx, 180, 28, "#F97316" if l else "#94A3B8", False, fill=f if l else "#FFFFFF"); d.ring(cx + 34, 180, 28, "#F97316" if r_ else "#94A3B8", False, fill=f if r_ else "#FFFFFF"); d.ring(cx, 180, 28, "#F97316" if l else "#94A3B8", False)
        from db_basics import lens; lens(d, cx, cx + 34, 180, 28, f); d.note(cx + 17, 235, ("INNER", "LEFT", "RIGHT", "FULL")[i], size=13, weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("self-join", "One table in two roles", W, 350, "employees e JOIN employees m ON m.id = e.manager_id")
    rel(d, "e", 60, 125, "e: the employees", ["id", "name", "manager_id"], [[2, "Ben", 1], [4, "Meera", 1], [5, "Ravi", 4], [6, "Zoya", 4]], [50, 100, 110], h=36, size=14, hot=[(0, 2), (1, 2), (2, 2), (3, 2)]); rel(d, "m", 600, 125, "m: the managers", ["id", "name"], [[1, "Asha"], [4, "Meera"]], [50, 110], h=36, size=14, hot=[(0, 0), (1, 0)])
    for a, b in ((0, 0), (1, 0), (2, 1), (3, 1)): arr(d, (322, 179 + a * 36), (597, 179 + b * 36), HOT if b else BLUE)
    d.note(680, 270, "It is the same table.\nOnly the names e and m are different.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("view-vs-materialized", "View and materialized view", W, 360, "The first one asks again, the second one remembers.")
    for i, (n, a, k, t, c) in enumerate((("View", "stored query", "class", "always up to date, as slow as the query", "#1E3A8A"), ("Materialized view", "stored query + result", "sub", "fast, but old until the next REFRESH", "#166534"))):
        x = 25 + i * 485; d.group(f"g{i}", "plain", x, 75, 465, 250, n); d.node(f"u{i}", "user", x + 25, 140, "SELECT", 52); chip(d, f"v{i}", x + 135, 135, 150, 66, a, k, 13); db(d, f"d{i}", x + 345, 130, "Tables", 100, 80, "grey"); arr(d, (x + 80, 166), (x + 132, 166)); 
        if i == 0: arr(d, (x + 287, 166), (x + 342, 166)); d.note(x + 314, 155, "each time", size=11, anchor="middle")
        else: d.line([(x + 342, 166), (x + 288, 166)], color=GREY, dashed=True, arrow=True, width=2); d.note(x + 314, 155, "REFRESH", size=11, anchor="middle", weight="bold")
        d.note(x + 232, 285, t, size=14, weight="bold", color=c, anchor="middle")
    d.write(OUT)


def index_sub(OUT):
    d = Diagram("seq-scan-vs-index", "Read everything, or look it up?", W, 380, "Real measurement: 1,000,000 rows, SELECT … WHERE email = 'user777777@x.in'")
    d.group("a", "secure", 25, 75, 465, 275, "Without an index: Seq Scan"); d.group("b", "region", 510, 75, 465, 275, "With an index: Index Scan")
    for r in range(4):
        for c in range(10): d.box(f"p{r}{c}", 50 + c * 42, 112 + r * 32, 36, 26, "", **(OKBOX if (r, c) == (2, 7) else BADBOX))
    d.note(257, 275, "15,848 pages read", size=15, weight="bold", anchor="middle", color="#991B1B"); d.note(257, 315, "63 ms", size=24, weight="bold", anchor="middle", color="#991B1B")
    chip(d, "r", 690, 105, 100, 30, "root", "class", 12); 
    for i in range(3): chip(d, f"m{i}", 580 + i * 125, 155, 80, 28, "", "class" if i == 1 else "grey"); d.line([(740, 135), (620 + i * 125, 155)], color=HOT if i == 1 else "#CBD5E1", width=2.4 if i == 1 else 1.2)
    for i in range(6): chip(d, f"l{i}", 535 + i * 71, 205, 60, 26, "", "class" if i == 3 else "grey"); d.line([(620 + (i // 2) * 125, 183), (565 + i * 71, 205)], color=HOT if i == 3 else "#CBD5E1", width=2.4 if i == 3 else 1.2)
    d.box("row", 700, 253, 90, 26, "row", **C(OKBOX)); d.line([(778, 231), (750, 252)], color=HOT, width=2.4, arrow=True); d.note(620, 315, "4 pages read", size=15, weight="bold", anchor="middle", color="#166534"); d.note(850, 318, "0.03 ms", size=24, weight="bold", anchor="middle", color="#166534"); d.write(OUT)

    d = Diagram("composite-index", "An index on (dept, salary)", W, 390, "Sorted by dept, and by salary only within the same dept. Like a telephone directory.")
    rows = [["Engineering", 90000], ["Engineering", 120000], ["HR", 55000], ["HR", 61000], ["HR", 75000], ["Sales", 50000], ["Sales", 70000]]
    for i, (n, hot, c, s) in enumerate((("dept = 'HR'", [2, 3, 4], "good", "one block ✓"), ("dept = 'HR' AND salary > 60000", [3, 4], "good", "one block ✓"), ("salary > 60000", [0, 1, 3, 4, 6], "bad", "scattered ✗"))):
        x = 45 + i * 320; rel(d, f"t{i}", x, 115, n, ["dept", "salary"], rows, [130, 100], h=28, size=13, **{c: hot}); d.note(x + 115, 365, s, size=16, weight="bold", anchor="middle", color="#166534" if c == "good" else "#991B1B")
    d.write(OUT)

    d = Diagram("subquery-kinds", "What does a subquery return?", W, 330, "The result decides where you may use it.")
    for i, (n, rows, hd, use, k) in enumerate((("One value (scalar)", [["72500"]], ["avg"], "salary > (…)", "class"), ("One column (list)", [["2"], ["3"]], ["id"], "dept_id IN (…)", "sub"), ("A table", [["1", "100000"], ["2", "60000"]], ["dept", "avg"], "FROM (…) AS t", "interface"), ("Yes or no", None, None, "WHERE EXISTS (…)", "abstract"))):
        x = 25 + i * 242; d.group(f"g{i}", "plain", x, 75, 226, 220, n)
        if rows: w = [90] if len(hd) == 1 else [70, 90]; rel(d, f"t{i}", x + 113 - sum(w) / 2, 125, "", hd, rows, w, h=32, size=14)
        else: d.box("y", x + 63, 125, 100, 60, "true", **C(OKBOX, size=18))
        d.box(f"u{i}", x + 13, 240, 200, 36, use, **dict(CODE, size=13, align="center"))
    d.write(OUT)

    d = Diagram("correlated-subquery", "Correlated: a new question for each row", W, 360, "Who earns more than the average of the own department?")
    rel(d, "e", 40, 120, "outer query: employees e", ["name", "dept", "salary"], [["Asha", 1, 120000], ["Ben", 1, 90000], ["Meera", 2, 70000], ["Ravi", 2, 50000]], [90, 60, 100], h=42, size=14, good=[0, 2])
    for i, (dp, a, ok) in enumerate(((1, 100000, "120000 > 100000  ✓"), (1, 100000, "90000 > 100000  ✗"), (2, 60000, "70000 > 60000  ✓"), (2, 60000, "50000 > 60000  ✗"))): y = 166 + i * 42; d.box(f"s{i}", 400, y, 280, 34, f"avg(salary) WHERE dept = {dp}", **dict(CODE, size=13)); arr(d, (293, y + 17), (397, y + 17), GREY); d.note(700, y + 22, f"= {a}", size=14); d.note(800, y + 22, ok, size=14, weight="bold", color="#166534" if "✓" in ok else "#991B1B")
    d.note(345, 150, "e.dept_id", size=13, weight="bold", color="#9A3412", anchor="middle"); d.write(OUT)


def programming(OUT):
    d = Diagram("procedure-roundtrips", "Five trips or one?", W, 440, "A network round trip often takes longer than the command itself. Locks are held the whole time.")
    for k, (x0, rows, t) in enumerate(((25, (("BEGIN", 0), ("SELECT … FOR UPDATE", 0), ("UPDATE A", 0), ("UPDATE B", 0), ("COMMIT", 0)), "Single commands"), (510, (("CALL transfer('A', 'B', 300)", 0),), "Stored procedure"))):
        d.group(f"g{k}", "plain", x0, 75, 465, 335, t); a, b = x0 + 80, x0 + 385
        for x, n, kd in ((a, "Program", "class"), (b, "Database", "sub")): d.line([(x, 145), (x, 395)], color="#CBD5E1", dashed=True); chip(d, f"h{k}{n}", x - 55, 108, 110, 36, n, kd, 13)
        for i, (n, _) in enumerate(rows): y = 172 + i * 45; d.line([(a + 3, y), (b - 3, y)], color=HOT, width=1.8, arrow=True); d.line([(b - 3, y + 17), (a + 3, y + 17)], color="#94A3B8", width=1.4, dashed=True, arrow=True); d.note((a + b) / 2, y - 6, n, size=12, anchor="middle")
    d.box("in", 760, 210, 180, 100, "inside:\nSELECT … FOR UPDATE\nUPDATE A\nUPDATE B", **P(OKBOX)); d.note(742, 370, "1 round trip", size=15, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("window-vs-group", "GROUP BY and window function", W, 390, "avg(salary) per department, calculated in two ways.")
    rel(d, "t", 370, 120, "employees", ["name", "dept", "salary"], [["Asha", 1, 120000], ["Ben", 1, 90000], ["Kiran", 1, 90000], ["Meera", 2, 70000], ["Zoya", 2, 60000], ["Ravi", 2, 50000]], [80, 60, 90], h=32, size=13)
    rel(d, "g", 40, 170, "GROUP BY dept", ["dept", "avg"], [[1, 100000], [2, 60000]], [70, 100], h=36, size=14, good=[0, 1]); arr(d, (365, 230), (220, 230), HOT, 2.6); d.note(125, 310, "rows disappear", size=14, weight="bold", anchor="middle")
    rel(d, "w", 710, 120, "OVER (PARTITION BY dept)", ["name", "salary", "avg"], [["Asha", 120000, 100000], ["Ben", 90000, 100000], ["Kiran", 90000, 100000], ["Meera", 70000, 60000], ["Zoya", 60000, 60000], ["Ravi", 50000, 60000]], [80, 90, 90], h=32, size=13, good=[(i, 2) for i in range(6)]); arr(d, (605, 230), (705, 230), HOT, 2.6); d.note(840, 375, "every row remains", size=14, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("window-frame", "The frame moves along", W, 360, "The green row is the current one. Green and orange are added up.")
    am = [100, 130, 120, 150]
    for k, (t, f) in enumerate((("sum … ROWS UNBOUNDED PRECEDING (running total)", lambda i: range(0, i + 1)), ("sum … ROWS 1 PRECEDING (last two)", lambda i: range(max(0, i - 1), i + 1)))):
        y0 = 115 + k * 125; d.note(40, y0 - 14, t, size=14, weight="bold", color="#0F172A")
        for i in range(4):
            x = 40 + i * 240
            for j in range(4): d.box(f"b{k}{i}{j}", x + j * 47, y0, 44, 40, str(am[j]), **C(OKBOX if j == i else WARN if j in f(i) else INFO, size=13))
            d.note(x + 94, y0 + 65, f"= {sum(am[j] for j in f(i))}", size=16, weight="bold", anchor="middle")
    d.note(500, 340, "From left to right: the calculation for January, February, March, April.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("recursive-cte", "Level by level", W, 390, "Each round looks for people whose manager was found in the round before.")
    pos = {"Asha": (330, 95), "Ben": (60, 200), "Kiran": (195, 200), "Meera": (330, 200), "Farid": (465, 200), "Tara": (600, 200), "Ravi": (262, 305), "Zoya": (398, 305)}
    for a, b in (("Asha", "Ben"), ("Asha", "Kiran"), ("Asha", "Meera"), ("Asha", "Farid"), ("Asha", "Tara"), ("Meera", "Ravi"), ("Meera", "Zoya")): d.line([(pos[a][0] + 55, pos[a][1] + 42), (pos[b][0] + 55, pos[b][1])], color="#94A3B8")
    for n, (x, y) in pos.items(): chip(d, n, x, y, 110, 42, n, "class" if y < 100 else "sub" if y < 250 else "interface", 14)
    for y, t, s in ((115, "Start", "1 row"), (220, "Round 1", "5 new rows"), (325, "Round 2", "2 new rows")): d.note(760, y, t, size=15, weight="bold", color="#0F172A"); d.note(760, y + 18, s, size=13)
    d.note(760, 370, "Round 3: nothing new → end", size=13, color="#166534", weight="bold"); d.write(OUT)

    d = Diagram("trigger-timing", "When does a trigger run?", W, 330, "All of it happens within the same transaction.")
    d.group("g", "region", 215, 75, 760, 180, "Transaction"); d.box("u", 25, 125, 165, 70, "UPDATE employees\nSET salary = …", **dict(CODE, size=12)); steps_x = ((235, "BEFORE trigger\n\ncheck, change NEW\nor reject", WARN), (485, "The change\n\nOLD → NEW\nconstraints are checked", BLUEBOX), (735, "AFTER trigger\n\nlog, change\nother tables", OKBOX))
    for i, (x, t, s) in enumerate(steps_x): d.box(f"s{i}", x, 110, 220, 110, t, **C(s, size=14)); arr(d, (x - (45 if i == 0 else 30), 165), (x - 2, 165))
    d.note(500, 290, "An error anywhere undoes everything, including the original UPDATE.", size=14, weight="bold", color="#991B1B", anchor="middle"); d.write(OUT)

    d = Diagram("roles-and-grants", "Rights belong to groups, people belong to groups", W, 350, "A new colleague needs one command: GRANT hr_team TO meera")
    for i, n in enumerate(("asha", "ben", "meera")): d.node(f"u{i}", "user", 60, 80 + i * 82, n, 46)
    chip(d, "g0", 330, 115, 200, 56, "reporting\ngroup role", "class", 15); chip(d, "g1", 330, 225, 200, 56, "hr_team\ngroup role", "sub", 15)
    for a, b in ((103, 135), (185, 150), (185, 245), (267, 260)): arr(d, (115, a), (327, b), GREY)
    d.note(220, 100, "member of", size=13, anchor="middle"); d.box("t0", 720, 105, 250, 76, "departments, projects: SELECT\nemployees: SELECT without salary", **P(BLUEBOX)); d.box("t1", 720, 215, 250, 76, "employees:\nSELECT, INSERT, UPDATE", **P(OKBOX)); arr(d, (533, 143), (717, 143)); arr(d, (533, 253), (717, 253)); d.note(625, 133, "GRANT", size=13, weight="bold", anchor="middle"); d.note(625, 243, "GRANT", size=13, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("sql-injection", "SQL injection", W, 400, "The attacker types:   ' OR '1'='1")
    d.group("a", "secure", 25, 75, 950, 140, "Text joined together: the input becomes code"); d.group("b", "region", 25, 235, 950, 140, "Prepared statement: the input remains a value")
    d.box("a1", 45, 110, 360, 44, "\"… WHERE name = '\" + input + \"'\"", **dict(CODE, size=13)); arr(d, (408, 132), (447, 132)); d.box("a2", 450, 110, 505, 44, "… WHERE name = '' OR '1'='1'", **dict(CODE, size=14)); d.note(700, 188, "always true: all users are returned", size=15, weight="bold", color="#991B1B", anchor="middle")
    d.box("b1", 45, 270, 270, 44, "WHERE name = ?", **dict(CODE, size=14)); d.box("b2", 330, 270, 200, 44, "' OR '1'='1", **dict(WARN, mono=True, size=14, align="center")); arr(d, (533, 292), (577, 292)); d.box("b3", 580, 270, 375, 44, "looks for a user with exactly this name", **C(OKBOX, size=14)); d.note(180, 345, "command", size=13, anchor="middle"); d.note(430, 345, "value, sent separately", size=13, anchor="middle"); d.note(767, 345, "0 rows", size=15, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("query-strategy", "Five questions before you write", W, 300, "Most mistakes happen because one of them was skipped.")
    for i, (n, t, k) in enumerate((("1  Result", "What does one\nrow stand for?", "class"), ("2  Tables", "Which ones, and how\nare they connected?", "sub"), ("3  Missing ones", "INNER or\nLEFT JOIN?", "interface"), ("4  Rows or groups", "GROUP BY or\nwindow function?", "abstract"), ("5  Special cases", "Ties, NULL,\nempty table?", "object"))): chip(d, f"q{i}", 25 + i * 193, 100, 178, 130, f"{n}\n\n{t}", k, 14); (arr(d, (25 + i * 193 - 14, 165), (25 + i * 193 - 1, 165)) if i else None)
    d.write(OUT)

    d = Diagram("gaps-and-islands", "The trick for consecutive days", W, 330, "Within a series, day and row number grow at the same speed.")
    hd = ["day", "row number", "day − row number"]; rows = [["1", 1, 0], ["2", 2, 0], ["3", 3, 0], ["7", 4, 3], ["8", 5, 3]]
    rel(d, "t", 80, 110, "logins of Asha", hd, rows, [80, 120, 160], h=34, size=14, good=[(0, 2), (1, 2), (2, 2)], hot=[(3, 2), (4, 2)])
    for i, (a, b, t, s) in enumerate(((144, 246, "Series 1: days 1 to 3\n3 days in a row", OKBOX), (246, 314, "Series 2: days 7 and 8\n2 days in a row", WARN))): d.line([(450, a + 5), (465, a + 5), (465, b - 5), (450, b - 5)], color=GREY, width=2); d.box(f"s{i}", 520, (a + b) / 2 - 28, 260, 56, t, **C(s, size=14)); arr(d, (468, (a + b) / 2), (517, (a + b) / 2), GREY)
    d.note(880, 200, "GROUP BY\nthe difference", size=14, weight="bold", anchor="middle", color="#0F172A"); d.write(OUT)

    d = Diagram("sql-cheatsheet", "SQL on one page", W, 480, "The number shows when a clause is evaluated.")
    for i, (no, c, t) in enumerate(((5, "SELECT", "columns, aggregates, CASE, AS"), (1, "FROM", "table, view, subquery"), (1, "JOIN … ON", "INNER, LEFT, FULL, CROSS"), (2, "WHERE", "=  <>  IN  BETWEEN  LIKE  IS NULL  EXISTS"), (3, "GROUP BY", "all non-aggregated columns"), (4, "HAVING", "conditions with count, sum, …"), (6, "ORDER BY", "ASC, DESC, NULLS LAST"), (7, "LIMIT", "only with ORDER BY"))): y = 80 + i * 46; d.box(f"n{i}", 30, y, 38, 38, str(no), **C(WARN, size=16)); d.box(f"c{i}", 74, y, 140, 38, c, **dict(CODE, size=14)); d.note(228, y + 24, t, size=13)
    for i, (n, t, s) in enumerate((("Change data", "INSERT INTO t (…) VALUES (…)\nUPDATE t SET … WHERE …\nDELETE FROM t WHERE …\n… ON CONFLICT DO UPDATE", BLUEBOX), ("Structure", "CREATE TABLE, ALTER TABLE, DROP TABLE\nPRIMARY KEY, FOREIGN KEY\nUNIQUE, NOT NULL, CHECK, DEFAULT", OKBOX), ("Per group, but keep all rows", "rank() OVER (PARTITION BY g ORDER BY x)\nsum(x) OVER (ORDER BY d)", WARN), ("Combine", "WITH t AS (SELECT …) SELECT … FROM t\nUNION, INTERSECT, EXCEPT", INFO))): d.box(f"x{i}", 590, (80, 195, 293, 374)[i], 385, (105, 88, 71, 71)[i], f"{n}\n{t}", **dict(s, size=13))
    d.write(OUT)


def build(root):
    o = root / "SQL" / "diagrams"
    basics(o); grouping(o); index_sub(o); programming(o)
