"""Diagrams for DBMS: Introduction and RDBMS."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "DBMS"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))
SEC = ["class", "sub", "interface", "abstract", "object", "grey"]


def introduction(OUT):
    d = Diagram("files-vs-dbms", "Files or a DBMS?", W, 390, "Left: three copies of Asha's address. Right: one, used by everybody.")
    d.group("l", "secure", 25, 75, 465, 285, "Every department has its own file"); d.group("r", "region", 510, 75, 465, 285, "One DBMS for all")
    for i, (n, a) in enumerate((("Office", "Pune"), ("Library", "Mumbai"), ("Hostel", "Pune"))):
        x = 45 + i * 150; d.node(f"o{i}", "app", x + 40, 110, n, 46); d.node(f"f{i}", "file", x + 40, 215, "", 46); arr(d, (x + 63, 180), (x + 63, 211), GREY); d.box(f"a{i}", x, 270, 126, 32, f"Asha: {a}", **C(BADBOX if i == 1 else INFO))
        x = 530 + i * 150; d.node(f"p{i}", "app", x + 40, 110, n, 46); d.line([(x + 63, 180), (x + 63, 200)], color=GREY, arrow=True)
    d.note(257, 335, "Asha moved. Only two files know it.", size=13, color="#991B1B", weight="bold", anchor="middle")
    d.box("m", 530, 202, 425, 40, "DBMS: rules, permissions, transactions, queries", **C(BLUEBOX, size=13)); arr(d, (742, 242), (742, 256), GREY); db(d, "d", 662, 258, "Asha: Pune", 160, 60, "sub")
    d.note(742, 343, "One truth", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("database-models", "The same facts in four data models", W, 400, "Asha and Ben attend DBMS, Asha also attends OS.")
    for i, n in enumerate(("Hierarchical: a tree", "Network: a graph", "Relational: tables", "Document (NoSQL)")): d.group(f"g{i}", "plain", 20 + i * 242, 75, 234, 295, n)
    chip(d, "h0", 92, 115, 90, 34, "College", "grey"); 
    for i, (x, n, ks) in enumerate(((35, "DBMS", ("Asha", "Ben")), (150, "OS", ("Asha",)))):
        chip(d, f"h1{i}", x, 185, 88, 34, n, "class"); d.line([(137, 149), (x + 44, 185)])
        for j, k in enumerate(ks): chip(d, f"h2{i}{j}", x, 255 + j * 42, 88, 32, k, "interface" if k == "Asha" else "sub")
        d.line([(x + 44, 219), (x + 44, 255)])
    d.note(137, 355, "Asha is stored twice", size=12, color="#991B1B", weight="bold", anchor="middle")
    for i, n in enumerate(("DBMS", "OS")): chip(d, f"n{i}", 278 + i * 116, 140, 88, 34, n, "class")
    for i, n in enumerate(("Ben", "Asha")): chip(d, f"m{i}", 278 + i * 116, 260, 88, 34, n, "sub" if i == 0 else "interface")
    d.line([(322, 174), (322, 260)], width=2); d.line([(322, 174), (438, 260)], width=2); d.line([(438, 174), (438, 260)], width=2); d.note(379, 355, "follow the pointers", size=12, anchor="middle")
    rel(d, "t", 520, 122, "student", ["id", "name"], [[1, "Asha"], [2, "Ben"]], [40, 80]); rel(d, "e", 520, 228, "attends", ["id", "course"], [[1, "DBMS"], [1, "OS"], [2, "DBMS"]], [40, 80]); d.note(621, 355, "connected by values", size=12, color="#166534", weight="bold", anchor="middle")
    d.box("j", 758, 115, 210, 215, '{\n  "name": "Asha",\n  "courses": [\n    "DBMS",\n    "OS"\n  ]\n}', **dict(CODE, size=13)); d.note(863, 355, "everything in one place", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("dbms-components", "The way of a query through a DBMS", W, 400, "From the SQL text to the pages on the disk.")
    d.node("u", "app", 40, 130, "Application", 56); d.group("g", "panel", 170, 75, 560, 290, "DBMS")
    for i, (n, t, k) in enumerate((("1  Parser", "grammar, names", "class"), ("2  Optimizer", "cheapest plan", "abstract"), ("3  Executor", "carries it out", "sub"))): chip(d, f"s{i}", 190 + i * 180, 125, 160, 64, f"{n}\n{t}", k, 13); 
    for x in (350, 530): arr(d, (x, 157), (x + 20, 157))
    arr(d, (104, 157), (188, 157)); d.note(140, 147, "SQL", size=12, weight="bold", anchor="middle")
    chip(d, "st", 400, 245, 310, 60, "4  Storage manager\nbuffer pool in RAM", "interface", 13); arr(d, (630, 189), (630, 243)); chip(d, "tx", 190, 245, 180, 60, "Transaction manager\nlocks and log", "object", 13); d.line([(370, 275), (400, 275)], dashed=True)
    db(d, "disk", 810, 130, "Data files", 140, 80); db(d, "log", 810, 245, "Log", 140, 70, "object"); arr(d, (712, 262), (808, 185)); d.line([(280, 305), (280, 335), (770, 335), (770, 290), (808, 290)], arrow=True, color="#B45309"); d.note(400, 355, "The answer goes back the same way.", size=12); d.write(OUT)

    d = Diagram("dba-tasks", "What does a database administrator do?", W, 330, "Six tasks around one goal: the data is available, correct and safe.")
    for i, (n, t, k) in enumerate((("Install and update", "versions, settings,\nsecurity patches", "grey"), ("Users and rights", "only what is needed\n(least privilege)", "interface"), ("Backup and restore", "and testing the\nrestore regularly", "sub"), ("Performance", "slow queries,\nindexes", "class"), ("Integrity", "constraints together\nwith developers", "abstract"), ("Capacity", "disk space, growth,\ndocumentation", "object"))): chip(d, f"t{i}", 40 + (i % 3) * 315, 85 + (i // 3) * 110, 290, 92, f"{n}\n{t}", k, 14)
    d.write(OUT)

    d = Diagram("backup-types", "Full, incremental, differential", W, 400, "Full backup on Sunday. The disk fails on Thursday. Orange = needed for the restore.")
    days = ("Sun", "Mon", "Tue", "Wed", "Thu")
    for j, n in enumerate(days): d.note(310 + j * 145, 95, n, size=14, weight="bold", anchor="middle", color="#0F172A")
    for i, (n, t, f, need) in enumerate((("Incremental", "changes since the last backup\n→ all four parts", (lambda j: (j, 1)), (0, 1, 2, 3)), ("Differential", "changes since Sunday\n→ only two parts", (lambda j: (1, j)), (0, 3)))):
        y = 115 + i * 130; d.note(30, y + 40, n, size=15, color="#0F172A", weight="bold"); d.note(30, y + 60, t, size=12)
        for j in range(4):
            on = j in need; st = WARN if on else INFO
            if j == 0: d.box(f"f{i}", 250, y + 10, 120, 80, "Full", **C(st, size=14))
            else:
                h = 28 if i == 0 else 20 + 18 * j; d.box(f"b{i}{j}", 250 + j * 145, y + 90 - h, 120, h, "Mon" if i and j == 1 else ("Mon to " + days[j] if i else days[j]), **C(st))
        d.note(890, y + 62, "✕ failure", size=14, color=BAD, weight="bold", anchor="middle")
    d.note(500, 378, "Incremental: quick to save, slow to restore.   Differential: the other way round.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("two-tier", "Two tiers", W, 330, "Each client contains the logic and is connected directly to the database.")
    for i in range(3): d.node(f"c{i}", "desktop", 80, 85 + i * 68, "", 48); chip(d, f"l{i}", 145, 88 + i * 68, 210, 42, "Interface + logic + password", "interface", 12); arr(d, (358, 109 + i * 68), (698, 165 + (i - 1) * 18), GREY)
    db(d, "d", 705, 115, "Database", 170, 100); d.note(530, 90, "JDBC / ODBC", size=13, weight="bold", anchor="middle"); d.note(480, 305, "New rule? Update all clients.  5,000 clients? 5,000 connections.", size=13, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("three-tier", "Three tiers", W, 330, "The browser never sees the database.")
    for i, (x, w, n, g) in enumerate(((25, 220, "1  Presentation", "internet"), (300, 330, "2  Application (logic)", "region"), (690, 285, "3  Data", "net"))): d.group(f"g{i}", g, x, 75, w, 200, n)
    for i, (k, n) in enumerate((("browser", "Browser"), ("mobile", "App"))): d.node(f"c{i}", k, 60 + i * 95, 130, n, 52)
    d.node("s0", "server", 340, 105, "Server 1", 48); d.node("s1", "server", 340, 190, "Server 2", 48); d.box("t", 425, 118, 190, 120, "Who are you?\nWhat may you do?\nIs the balance sufficient?\nThen: transaction", **P(BLUEBOX)); db(d, "db", 755, 115, "Database", 160, 100)
    arr(d, (235, 170), (328, 170)); d.note(275, 160, "HTTPS", size=11, anchor="middle", weight="bold"); arr(d, (618, 170), (750, 170)); d.note(655, 160, "SQL", size=11, anchor="middle", weight="bold"); d.note(835, 245, "not reachable from the internet", size=12, color="#166534", weight="bold", anchor="middle"); d.note(500, 303, "A new rule is installed once. More users? Add another server in the middle.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("sql-sublanguages", "One language, five parts", W, 300, "Sorted by what a command is for.")
    for i, (n, f, q, c, k) in enumerate((("DDL", "Definition", "Build the shelves", "CREATE\nALTER\nDROP\nTRUNCATE", "class"), ("DML", "Manipulation", "Put books on them", "INSERT\nUPDATE\nDELETE\nMERGE", "sub"), ("DQL", "Query", "Look for a book", "SELECT", "interface"), ("DCL", "Control", "Who gets a key?", "GRANT\nREVOKE", "abstract"), ("TCL", "Transactions", "Keep or undo", "BEGIN\nCOMMIT\nROLLBACK\nSAVEPOINT", "object"))):
        x = 25 + i * 192; chip(d, f"a{i}", x, 80, 180, 62, f"{n}\n{f}", k, 15); d.box(f"b{i}", x, 150, 180, 88, c, **dict(CODE, size=12, align="center")); d.note(x + 90, 262, q, size=12, anchor="middle")
    d.write(OUT)

    d = Diagram("three-levels", "Three views of the same data", W, 440, "Many views, one logical schema, one physical schema.")
    d.group("g1", "internet", 40, 75, 700, 95, "View level: who sees what?"); d.group("g2", "region", 40, 195, 700, 95, "Logical level: what is stored?"); d.group("g3", "asg", 40, 315, 700, 95, "Physical level: how is it stored?")
    for i, (n, k) in enumerate((("Teacher\nroll, name, mark", "class"), ("Accounts office\nroll, name, fee_paid", "class"), ("Student\nown row only", "class"))): chip(d, f"v{i}", 60 + i * 225, 105, 205, 50, n, k)
    d.box("l", 60, 226, 655, 48, "students(roll INT, name TEXT, mark INT, fee_paid BOOLEAN)", **C(CODE, size=13))
    for i, n in enumerate(("Pages of 8 KB", "Index on roll", "Compression, SSD")): chip(d, f"p{i}", 60 + i * 225, 347, 205, 46, n, "interface")
    for y in (170, 290): d.line([(390, y), (390, y + 25)], arrow=True, width=2, color=GREY)
    for y, t, s in ((122, "Users, programs", "views"), (242, "Designers, developers", "tables, keys"), (362, "DBMS, administrator", "files, indexes")): d.note(765, y, t, size=14, color="#0F172A", weight="bold"); d.note(765, y + 20, s, size=12)
    d.write(OUT)

    d = Diagram("data-independence", "Which border stops which change?", W, 370, "A change on one level doesn't reach the level above.")
    for i, (n, k) in enumerate((("Views and programs", "class"), ("Tables", "sub"), ("Storage", "interface"))): chip(d, f"l{i}", 330, 85 + i * 100, 340, 54, n, k, 15)
    for i, (t, c) in enumerate((("Logical data independence", "harder, with views"), ("Physical data independence", "easy, automatic"))): y = 162 + i * 100; d.line([(300, y), (700, y)], color=GOOD, width=3, dashed=True); d.note(720, y - 2, t, size=14, color="#166534", weight="bold"); d.note(720, y + 16, c, size=12)
    for i, (y, t) in enumerate(((212, "Split a table,\nadd a column"), (312, "New index,\nmove to an SSD"))): d.box(f"c{i}", 50, y - 30, 190, 54, t, **C(P(WARN))); d.line([(240, y - 4), (327, y - 4)], color=HOT, arrow=True, width=2)
    d.write(OUT)

    d = Diagram("schema-vs-instance", "Schema and instance", W, 320, "The plan stays, the content changes.")
    d.box("s", 30, 100, 270, 110, "Schema\nstudents(\n  id    INT PRIMARY KEY,\n  name  TEXT NOT NULL )", **dict(BLUEBOX, mono=True, size=13)); d.note(165, 235, "changes rarely", size=13, weight="bold", anchor="middle", color="#1E3A8A")
    for i, (t, rows) in enumerate((("Monday", [[1, "Asha"]]), ("Tuesday", [[1, "Asha"], [2, "Ben"]]), ("Friday", [[2, "Ben"], [3, "Kiran"], [4, "Zoya"]]))):
        rel(d, f"t{i}", 370 + i * 210, 115, f"Instance on {t}", ["id", "name"], rows, [50, 120])
        if i: arr(d, (345 + i * 210, 170), (364 + i * 210, 170))
    arr(d, (303, 155), (362, 155), GREY); d.note(670, 280, "changes with every INSERT, UPDATE and DELETE", size=13, weight="bold", anchor="middle", color="#9A3412"); d.write(OUT)

    d = Diagram("data-modeling", "From the idea to the storage", W, 340, "Three steps, each one closer to the machine.")
    for i, n in enumerate(("1  Conceptual: which things are there?", "2  Logical: which tables?", "3  Physical: how is it stored?")): d.group(f"g{i}", ("internet", "region", "asg")[i], 20 + i * 327, 75, 306, 215, n)
    chip(d, "a", 40, 150, 84, 46, "Student", "class"); rhomb(d, "r", 133, 140, 80, 66, "attends", size=11); chip(d, "b", 222, 150, 84, 46, "Course", "class"); d.line([(124, 173), (133, 173)]); d.line([(213, 173), (222, 173)]); d.note(173, 250, "ER diagram", size=13, weight="bold", anchor="middle")
    d.box("l", 360, 125, 280, 95, "students(id, name)\ncourses(id, title)\nenrollments(student_id, course_id)", **dict(CODE, size=12)); d.note(500, 250, "independent of the product", size=13, weight="bold", anchor="middle")
    d.box("p", 688, 125, 272, 95, "id BIGINT\nINDEX ON enrollments(course_id)\nPARTITION BY RANGE (year)", **dict(CODE, size=12)); d.note(824, 250, "for PostgreSQL, MySQL …", size=13, weight="bold", anchor="middle")
    d.write(OUT)


def rdbms(OUT):
    d = Diagram("tables-and-keys", "Connected by a value", W, 330, "There is no pointer. The 2 in Meera's row is the 2 of Sales.")
    rel(d, "e", 60, 120, "employees", ["id (PK)", "name", "dept_id (FK)"], [[1, "Asha", 1], [2, "Ben", 1], [3, "Kiran", 1], [4, "Meera", 2]], [80, 130, 130], hot=[(3, 2)], h=32, size=13)
    rel(d, "d", 620, 120, "departments", ["id (PK)", "name", "city"], [[1, "Engineering", "Bengaluru"], [2, "Sales", "Mumbai"], [3, "HR", "Pune"], [4, "Research", "Delhi"]], [80, 120, 120], hot=[(1, 0)], h=32, size=13)
    d.line([(402, 264), (510, 264), (510, 200), (617, 200)], color=HOT, width=2.4, arrow=True); d.note(516, 185, "2 = 2", size=15, color="#9A3412", weight="bold"); d.note(230, 306, "foreign key: refers to another table", size=12, anchor="middle"); d.note(780, 306, "primary key: identifies the row", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("storage-layers", "What is behind a table?", W, 400, "Reading and writing happens in pages. The log is written first.")
    rel(d, "t", 40, 130, "what you see", ["id", "name"], [[1, "Asha"], [2, "Ben"], [3, "Kiran"], ["…", "…"]], [50, 110], h=30)
    d.group("r", "region", 290, 85, 400, 120, "Buffer pool (RAM)"); d.group("k", "asg", 290, 245, 400, 125, "Disk")
    for i in range(4): d.box(f"b{i}", 310 + i * 92, 120, 80, 60, ("page 3", "page 7", "page 9", "free")[i], **C(WARN if i == 1 else FREE if i == 3 else INFO))
    for i in range(4): d.box(f"d{i}", 310 + i * 92, 282, 80, 60, f"page {(3, 7, 9, 12)[i]}", **C(INFO))
    arr(d, (203, 175), (287, 145)); d.note(243, 140, "2 change", size=12, weight="bold", anchor="middle"); d.line([(350, 280), (350, 183)], arrow=True, color=GOOD, width=2); d.note(358, 231, "1 read", size=12, color="#166534", weight="bold"); d.line([(442, 183), (442, 280)], arrow=True, dashed=True, color=GREY, width=2); d.note(450, 231, "4 later (checkpoint)", size=12, weight="bold")
    d.box("l", 740, 100, 225, 150, "Write-ahead log\n\npage 7: Ben → Benny\nCOMMIT\n…", **dict(CODE, size=13)); d.line([(690, 150), (737, 150)], color=HOT, arrow=True, width=2.4); d.note(852, 275, "3  first the log,\n    then COMMIT is confirmed", size=13, color="#9A3412", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("er-attributes", "Kinds of attributes", W, 420, "The entity Student in Chen notation.")
    chip(d, "s", 410, 200, 180, 60, "Student", "class", 16)
    for i, (x, y, t, k, kw, lab) in enumerate(((430, 85, "roll", "object", dict(underline=True), "key (underlined)"), (640, 100, "age", "grey", dict(dashed=True), "derived: from the date of birth"), (720, 205, "phone", "grey", dict(double=True), "multivalued"), (640, 310, "born", "grey", {}, "simple"), (180, 205, "name", "grey", {}, "composite"))):
        oval(d, f"a{i}", x, y, 140, 50, t, k, size=14, **kw); bx, by = x + 70, y + 25; d.line([(500, 230), (bx, by)])
        d.note(*{0: (500, 78), 1: (790, 130), 2: (870, 235), 3: (790, 340), 4: (250, 275)}[i], lab, size=12, color="#9A3412", weight="bold", anchor="middle" if i in (0, 4) else "start")
    for i, n in enumerate(("first name", "last name")): oval(d, f"n{i}", 30, 160 + i * 90, 115, 44, n); d.line([(88, 182 + i * 90), (250, 230)])
    d.write(OUT)

    d = Diagram("er-cardinality", "How many of each?", W, 380, "Always ask in both directions.")
    for i, (n, a, b, la, lb, pairs, s) in enumerate((("1 : 1", "Person", "Passport", ("Asha", "Ben", "Zoya"), ("P1", "P2", "P3"), ((0, 0), (1, 1), (2, 2)), "one passport per person"), ("1 : N", "Department", "Employee", ("Sales", "HR"), ("Meera", "Ravi", "Farid"), ((0, 0), (0, 1), (1, 2)), "many employees, one department"), ("M : N", "Student", "Course", ("Asha", "Ben", "Zoya"), ("DBMS", "OS", "Java"), ((0, 0), (0, 1), (1, 0), (1, 2), (2, 1)), "many on both sides"))):
        x = 20 + i * 327; d.group(f"g{i}", "plain", x, 75, 306, 275, n); d.note(x + 65, 125, a, size=13, weight="bold", anchor="middle", color="#1E3A8A"); d.note(x + 241, 125, b, size=13, weight="bold", anchor="middle", color="#14532D")
        for p, q in pairs: d.line([(x + 105, 156 + p * 52), (x + 201, 156 + q * 52)], color=HOT, width=2)
        for j, t in enumerate(la): chip(d, f"l{i}{j}", x + 20, 138 + j * 52, 90, 36, t, "class", 12)
        for j, t in enumerate(lb): chip(d, f"r{i}{j}", x + 196, 138 + j * 52, 90, 36, t, "sub", 12)
        d.note(x + 153, 325, s, size=12, anchor="middle")
    d.write(OUT)

    d = Diagram("er-notation", "Two ways of writing", W, 430, "Chen in lectures and exams, crow's foot in practice.")
    d.group("l", "plain", 25, 75, 520, 325, "Chen: the symbols"); d.group("r", "plain", 565, 75, 410, 325, "Crow's foot: the end of the line")
    for i, (f, t) in enumerate((("e", "Entity"), ("w", "Weak entity"), ("r", "Relationship"), ("i", "Identifying relationship"), ("a", "Attribute"), ("m", "Multivalued attribute"), ("v", "Derived attribute"), ("t", "Total participation"))):
        x = 45 + (i % 2) * 255; y = 112 + (i // 2) * 72
        if f in "ew": d.box(f"s{i}", x, y, 90, 46, "", fill="#DBEAFE", stroke="#3B82F6", double=f == "w")
        elif f in "ri": rhomb(d, f"s{i}", x, y - 2, 90, 52, "", double=f == "i")
        elif f == "t": d.line([(x, y + 20), (x + 90, y + 20)], width=2); d.line([(x, y + 27), (x + 90, y + 27)], width=2)
        else: oval(d, f"s{i}", x, y, 90, 46, "", dashed=f == "v", double=f == "m")
        d.note(x + 102, y + 28, t, size=13)
    for i, (k, t) in enumerate((("1", "exactly one"), ("01", "zero or one"), ("1n", "one or many"), ("0n", "zero or many"))):
        y = 135 + i * 52; d.box(f"q{i}", 700, y - 17, 60, 34, "", fill="#DBEAFE", stroke="#3B82F6"); d.line([(590, y), (700, y)], width=2)
        if k in ("1", "01"): d.line([(690, y - 10), (690, y + 10)], width=2)
        else: d.line([(684, y), (700, y - 13)], width=2); d.line([(684, y), (700, y + 13)], width=2)
        if k[0] == "1": d.line([(677, y - 10), (677, y + 10)], width=2)
        else: d.ring(675, y, 6, stroke="#545B64", dashed=False, fill="#FFFFFF")
        d.note(785, y + 5, t, size=14)
    d.note(770, 360, "Attributes are listed inside the box.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("er-hospital", "ER diagram of the hospital", W, 640, "Two relationships between Doctor and Department, an M:N with an attribute, and a weak entity.")
    E = {"dep": (60, 150, "Department"), "doc": (430, 150, "Doctor"), "app": (430, 370, "Appointment"), "pat": (60, 370, "Patient"), "med": (810, 370, "Medicine"), "con": (60, 550, "Contact")}
    lines = [((190, 165), (290, 115), 0), ((430, 165), (380, 115), 1), ((290, 235), (190, 195), 1), ((430, 195), (380, 235), 0), ((495, 206), (495, 255), 0), ((495, 325), (495, 370), 1), ((190, 398), (275, 398), 0), ((365, 398), (430, 398), 1), ((560, 398), (640, 398), 0), ((730, 398), (810, 398), 0), ((125, 426), (125, 460), 0), ((125, 522), (125, 550), 1)]
    for a, b, two in lines:
        d.line([a, b], width=1.8)
        if two: dx, dy = (5, 0) if a[0] == b[0] else (0, 6); d.line([(a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)], width=1.8)
    for k, (x, y, t) in E.items(): d.box(k, x, y, 130, 56, t, fill="#DBEAFE", stroke="#3B82F6", color="#1E3A8A", header=True, size=14, double=k == "con")
    for i, (x, y, w, h, t, db_) in enumerate(((290, 85, 90, 60, "works in", 0), (290, 205, 90, 60, "heads", 0), (450, 255, 90, 70, "holds", 0), (275, 363, 90, 70, "has", 0), (640, 363, 90, 70, "prescribes", 0), (80, 460, 90, 62, "has", 1))): rhomb(d, f"r{i}", x, y, w, h, t, double=bool(db_), size=12)
    for i, (x, y, t, tx, ty, kw) in enumerate(((20, 85, "id", 100, 150, {}), (110, 85, "name", 140, 150, {}), (430, 85, "id", 470, 150, {}), (520, 85, "name", 505, 150, {}), (610, 135, "speciality", 560, 175, {}), (600, 300, "date, time", 535, 370, {}), (535, 465, "note", 520, 426, {}), (430, 465, "id", 480, 426, {}), (640, 480, "dosage", 685, 433, {}), (800, 300, "id", 850, 370, {}), (890, 300, "name", 905, 370, {}), (225, 300, "born", 160, 370, {}), (120, 300, "name", 135, 370, {}), (15, 300, "id", 90, 370, {}), (225, 465, "phone", 170, 426, dict(double=True)), (225, 535, "name", 190, 570, {}), (225, 585, "relationship", 190, 590, {}))):
        w = 92 if t in ("speciality", "date, time", "relationship") else 78; d.line([(x + w / 2, y + 17), (tx, ty)], width=1.2, color="#94A3B8"); oval(d, f"a{i}", x, y, w, 34, t, "object" if t in ("dosage",) else "grey", **kw)
        d.boxes[f"a{i}"]["underline"] = t == "id"
        if i == 15: d.note(x + w / 2, y + 29, "- - - -", size=11, color="#334155", anchor="middle")
    for x, y, t in ((208, 142, "1"), (414, 135, "N"), (205, 224, "1"), (412, 232, "1"), (505, 240, "1"), (505, 355, "N"), (205, 390, "1"), (405, 390, "N"), (580, 390, "M"), (785, 390, "N"), (135, 445, "1"), (140, 540, "N")): d.note(x, y, t, size=14, color="#9A3412", weight="bold")
    d.box("n", 640, 545, 330, 62, "Double line: must take part\nDosage depends on appointment and medicine\nContact is weak: only unique within a patient", **P(WARN)); d.write(OUT)

    d = Diagram("relation-anatomy", "The parts of a relation", W, 370, "Theory on the left, everyday language in brackets.")
    rel(d, "t", 330, 145, "student", ["roll", "name", "age"], [[1, "Asha", 20], [2, "Ben", 21], [3, "Kiran", 20], [4, "Zoya", 22]], [100, 150, 100], good=[1], h=36, size=14)
    d.note(60, 220, "Tuple", size=15, color="#166534", weight="bold"); d.note(60, 240, "(row)", size=12); d.line([(110, 235), (326, 235)], color=GOOD, arrow=True)
    d.note(560, 95, "Attribute", size=15, color="#1E3A8A", weight="bold"); d.note(640, 95, "(column)", size=12); d.line([(600, 104), (505, 141)], color=BLUE, arrow=True)
    d.line([(330, 340), (680, 340)], color=PURPLE, width=2, arrow=True); d.note(505, 358, "Degree = 3 (number of columns)", size=13, color="#581C87", weight="bold", anchor="middle"); d.line([(705, 181), (705, 325)], color=HOT, width=2, arrow=True); d.note(720, 245, "Cardinality = 4\n(number of rows)", size=13, color="#9A3412", weight="bold")
    d.box("x", 40, 265, 235, 60, "Domain of age\nwhole numbers from 0 to 120", **C(WARN)); d.line([(277, 300), (605, 300)], color="#B45309", dashed=True, arrow=True); d.write(OUT)

    d = Diagram("key-hierarchy", "From super key to primary key", W, 400, "Table student(roll, email, name, phone).")
    d.group("s", "internet", 30, 75, 640, 295, "Super keys: identify a row uniquely"); d.group("c", "region", 60, 180, 420, 165, "Candidate keys: nothing superfluous"); 
    for i, t in enumerate(("{roll, name}", "{roll, email}", "{email, phone}", "{roll, email, name, phone}")): chip(d, f"s{i}", 50 + (i * 142), 112, 134 if i < 3 else 180, 40, t, "grey", 12, header=False)
    chip(d, "p", 85, 220, 170, 90, "{roll}\n\nPrimary key", "sub", 15); chip(d, "a", 285, 220, 170, 90, "{email}\n\nAlternate key", "class", 15); d.note(575, 262, "email: UNIQUE\nand NOT NULL", size=12, anchor="middle")
    d.box("n", 700, 100, 270, 105, "Not keys\n\n{name}: two students called Ravi\n{phone}: shared by a family", **BADBOX); d.box("f", 700, 230, 270, 110, "Foreign key\n\ndept_id refers to another table.\nIt may repeat and may be NULL.", **WARN); d.write(OUT)

    d = Diagram("constraints-gate", "One gate for everybody", W, 330, "Rules in the database apply to every program, also to those with a bug.")
    for i, (k, n) in enumerate((("mobile", "App"), ("browser", "Website"), ("terminal", "Import script"), ("user", "Colleague"))): d.node(f"a{i}", k, 50 + (i % 2) * 110, 90 + (i // 2) * 105, n, 50)
    d.box("g", 420, 85, 230, 200, "Constraints\n\nNOT NULL\nUNIQUE\nCHECK (quantity > 0)\nPRIMARY KEY\nFOREIGN KEY", **C(WARN, size=14)); arr(d, (265, 165), (417, 165)); db(d, "d", 790, 130, "Valid data", 160, 100, "sub"); d.line([(650, 180), (787, 180)], color=GOOD, width=2.4, arrow=True); d.note(718, 170, "obeys all rules", size=12, color="#166534", anchor="middle", weight="bold"); d.line([(417, 230), (310, 260)], color=BAD, width=2.4, arrow=True); d.note(300, 290, "ERROR: violates check constraint", size=12, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("on-delete", "The parent is deleted. What about the children?", W, 360, "Department 2 is to be deleted. Meera and Ravi work there.")
    for i, (n, s, rows, kw, t, k) in enumerate((("RESTRICT", "refuse", [["Meera", 2], ["Ravi", 2]], {}, "ERROR, nothing changes", BADBOX), ("CASCADE", "delete too", [["Meera ✕", 2], ["Ravi ✕", 2]], dict(bad=[0, 1]), "Meera and Ravi are deleted", WARN), ("SET NULL", "cut the connection", [["Meera", "NULL"], ["Ravi", "NULL"]], dict(hot=[(0, 1), (1, 1)]), "both remain, without department", OKBOX))):
        x = 20 + i * 327; d.group(f"g{i}", "plain", x, 75, 306, 255, f"{n}: {s}"); chip(d, f"p{i}", x + 73, 110, 160, 38, "Department 2" + ("" if i == 0 else "  ✕"), "grey" if i else "class", 13, dashed=bool(i)); d.line([(x + 153, 148), (x + 153, 178)], color="#94A3B8"); rel(d, f"t{i}", x + 53, 180, "", ["name", "dept_id"], rows, [110, 90], h=30, **kw); d.box(f"r{i}", x + 18, 285, 270, 32, t, **C(k))
    d.write(OUT)

    d = Diagram("er-to-tables", "What becomes of what?", W, 440, "Seven rules turn every ER diagram into tables.")
    rows = (("Strong entity", "Patient", "own table", "patient(id, …)", "class"), ("Composite attribute", "name (first, last)", "its parts as columns", "first_name, last_name", "grey"), ("Multivalued attribute", "{phone}", "own table", "patient_phone(patient_id, phone)", "object"), ("1 : N", "Department – Doctor", "foreign key on the N side", "doctor.department_id", "sub"), ("1 : 1", "Doctor – heads", "foreign key + UNIQUE", "department.head_id UNIQUE", "sub"), ("M : N", "Appointment – Medicine", "own table with both keys", "prescription(appointment_id, medicine_id)", "interface"), ("Weak entity", "Contact", "key of the owner included", "contact(patient_id, name)", "abstract"))
    for i, (a, b, c, e, k) in enumerate(rows): y = 80 + i * 48; chip(d, f"a{i}", 30, y, 330, 40, a, k, 13); d.note(195, y + 0, "", size=11); d.box(f"c{i}", 400, y, 220, 40, c, **C(P(STEP), size=13)); d.box(f"e{i}", 640, y, 335, 40, e, **dict(CODE, size=12)); arr(d, (362, y + 20), (398, y + 20)); d.boxes[f"a{i}"]["text"] = f"{a}:  {b}"
    d.write(OUT)

    d = Diagram("junction-table", "M : N needs a table in between", W, 350, "Each row of the middle table is one connection. The attribute of the relationship lives there.")
    rel(d, "a", 40, 135, "appointment", ["id", "patient"], [[1, "Asha"], [2, "Ben"], [3, "Asha"]], [50, 120], h=32, size=13); rel(d, "p", 330, 120, "prescription", ["appointment_id", "medicine_id", "dosage"], [[1, 7, "2 × daily"], [1, 8, "1 × daily"], [2, 7, "3 × daily"], [3, 8, "if needed"]], [125, 115, 100], h=32, size=13, hot=[(0, 2), (1, 2), (2, 2), (3, 2)]); rel(d, "m", 790, 135, "medicine", ["id", "name"], [[7, "Paracetamol"], [8, "Ibuprofen"]], [50, 120], h=32, size=13)
    for a, b in ((0, 0), (0, 1), (1, 2), (2, 3)): d.line([(212, 183 + a * 32), (328, 168 + b * 32)], color=BLUE)
    for a, b in ((0, 0), (1, 1), (2, 0), (3, 1)): d.line([(672, 168 + a * 32), (788, 183 + b * 32)], color=GOOD)
    d.note(500, 318, "Primary key: (appointment_id, medicine_id) together", size=13, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("algebra-operations", "Relational algebra in pictures", W, 420, "Orange is what remains in the result.")
    def grid(p, x, y, rows, cols, on): 
        for r in range(rows):
            for c in range(cols): d.box(f"{p}{r}{c}", x + c * 32, y + r * 22, 32, 22, "", **(WARN if on(r, c) else INFO))
    for i, (n, t) in enumerate((("σ  Selection", "rows"), ("π  Projection", "columns"), ("×  Product", "everything with everything"), ("⋈  Join", "only what matches"))): d.group(f"g{i}", "plain", 20 + i * 242, 75, 234, 160, f"{n}: {t}")
    grid("a", 73, 120, 4, 4, lambda r, c: r in (1, 2)); grid("b", 315, 120, 4, 4, lambda r, c: c in (0, 2))
    for i, (x, on) in enumerate(((520, [(a, b) for a in range(3) for b in range(3)]), (762, [(0, 0), (1, 2), (2, 1)]))):
        for a, b in on: d.line([(x + 50, 132 + a * 34), (x + 144, 132 + b * 34)], color=HOT, width=1.8)
        for j in range(3): d.box(f"l{i}{j}", x, 119 + j * 34, 50, 26, ("a", "b", "c")[j], **C(BLUEBOX)); d.box(f"r{i}{j}", x + 144, 119 + j * 34, 50, 26, ("1", "2", "3")[j] if i == 0 else ("a", "c", "b")[j], **C(OKBOX))
    for i, (n, t) in enumerate((("∪  Union", "in R or in S"), ("∩  Intersection", "in both"), ("−  Difference", "only in R"))):
        x = 20 + i * 323; d.group(f"v{i}", "plain", x, 250, 312, 145, f"{n}: {t}"); f = "#FED7AA"
        if i == 0: d.ring(x + 125, 330, 45, "#F97316", False, fill=f); d.ring(x + 185, 330, 45, "#F97316", False, fill=f); d.ring(x + 125, 330, 45, "#F97316", False)
        elif i == 1: d.ring(x + 125, 330, 45, "#94A3B8", False); d.ring(x + 185, 330, 45, "#94A3B8", False); lens(d, x + 125, x + 185, 330, 45, f)
        else: d.ring(x + 125, 330, 45, "#F97316", False, fill=f); d.ring(x + 185, 330, 45, "#94A3B8", False, fill="#FFFFFF"); d.ring(x + 125, 330, 45, "#F97316", False)
        d.note(x + 65, 335, "R", size=14, weight="bold", anchor="middle"); d.note(x + 245, 335, "S", size=14, weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("division", "Division: who attends all required courses?", W, 330, "enrolled ÷ required")
    rel(d, "e", 40, 125, "enrolled", ["roll", "course"], [[1, "DBMS"], [1, "OS"], [2, "DBMS"], [3, "OS"]], [70, 100], h=32, size=13, good=[0, 1]); d.note(245, 205, "÷", size=30, weight="bold", anchor="middle", color="#0F172A"); rel(d, "r", 285, 125, "required", ["course"], [["DBMS"], ["OS"]], [110], h=32, size=13)
    for i, (n, a, b) in enumerate((("1", True, True), ("2", True, False), ("3", False, True))):
        y = 105 + i * 60; ok = a and b; d.box(f"q{i}", 460, y, 330, 48, f"Student {n}:   DBMS {'✓' if a else '✗'}    OS {'✓' if b else '✗'}", **C(OKBOX if ok else BADBOX, size=14))
    rel(d, "o", 860, 145, "result", ["roll"], [[1]], [90], h=34, size=14, good=[0]); arr(d, (792, 170), (856, 180)); d.note(500, 305, "In SQL: there is no required course that the student doesn't attend (double NOT EXISTS).", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("query-tree", "The same query as two trees", W, 440, "Read from the bottom to the top. Both have the same result, but the right one combines far fewer rows.")
    for i, (n, g) in enumerate((("Filter late", "secure"), ("Filter early", "region"))): d.group(f"g{i}", g, 25 + i * 485, 75, 465, 335, n)
    def nd(id, x, y, t, k, w=150): chip(d, id, x - w / 2, y, w, 40, t, k, 14)
    nd("a1", 257, 110, "π name", "class"); nd("a2", 257, 185, "σ dept='CSE' ∧ course='OS'", "interface", 260); nd("a3", 257, 265, "⋈ roll", "abstract"); nd("a4", 150, 350, "student", "grey"); nd("a5", 364, 350, "enrolled", "grey")
    nd("b1", 742, 110, "π name", "class"); nd("b3", 742, 185, "⋈ roll", "abstract"); nd("b4", 635, 265, "σ dept='CSE'", "interface"); nd("b5", 849, 265, "σ course='OS'", "interface"); nd("b6", 635, 350, "student", "grey"); nd("b7", 849, 350, "enrolled", "grey")
    for a, b in (((257, 185), (257, 152)), ((257, 265), (257, 227)), ((150, 350), (235, 307)), ((364, 350), (279, 307)), ((742, 185), (742, 152)), ((635, 265), (720, 227)), ((849, 265), (764, 227)), ((635, 350), (635, 307)), ((849, 350), (849, 307))): arr(d, a, b, GREY)
    d.note(345, 253, "many rows", size=12, color="#991B1B", weight="bold"); d.note(742, 253, "few rows", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)


def lens(d, x1, x2, y, r, fill):
    """The overlap of two circles with radius r and centres (x1, y), (x2, y)."""
    import math
    h = (x2 - x1) / 2; a = math.acos(h / r); pts = []
    for i in range(25): t = -a + 2 * a * i / 24; pts.append((x1 + r * math.cos(t), y + r * math.sin(t)))
    for i in range(25): t = math.pi - a + 2 * a * i / 24; pts.append((x2 + r * math.cos(t), y + r * math.sin(t)))
    d.poly(pts, fill, "#F97316")


def build(root):
    introduction(root / "Introduction" / "diagrams")
    rdbms(root / "RDBMS" / "diagrams")
