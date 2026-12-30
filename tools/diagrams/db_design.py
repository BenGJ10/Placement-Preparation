"""Diagrams for DBMS: RDBMS Design (dependencies and normal forms)."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "DBMS"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def bend(d, pts, color=GREY, width=2, dashed=False):
    d.line(pts, color=color, width=width, dashed=dashed, arrow=True)


def cols(d, p, x, y, names, w, h=40, keys=(), kinds=None):
    """The columns of a table side by side; keys are underlined."""
    for i, n in enumerate(names):
        k = (kinds or {}).get(i, "class" if i in keys else "grey"); ww = w[i] if isinstance(w, (list, tuple)) else w
        chip(d, f"{p}{i}", x, y, ww, h, n, k, 13)
        if i in keys: d.note(x + ww / 2, y + h - 6, "", size=10)
        x += ww + 8


def good(OUT):
    d = Diagram("three-anomalies", "Three anomalies in one table", W, 420, "The table mixes facts about teachers, courses and enrollments.")
    rel(d, "t", 40, 130, "everything", ["student", "course", "teacher", "phone"], [["Asha", "DBMS", "Dr. Rao", "98111"], ["Ben", "DBMS", "Dr. Rao", "98111"], ["Kiran", "DBMS", "Dr. Rao", "98100"], ["Asha", "OS", "Dr. Iyer", "98200"], ["?", "Networks", "Dr. Das", "98300"]], [90, 100, 100, 90], h=40, size=13, bad=[(2, 3), (4, 0)], hot=[(0, 3), (1, 3), 3])
    for i, (n, t, y, ty, st) in enumerate((("Update anomaly", "One row was forgotten.\nNow there are two numbers.", 95, 270, BADBOX), ("Deletion anomaly", "If Asha leaves OS, the course and\nDr. Iyer's number are gone as well.", 205, 310, WARN), ("Insertion anomaly", "A course without a student\ncan't be stored.", 315, 350, BADBOX))): d.box(f"b{i}", 600, y, 370, 82, f"{n}\n{t}", **dict(st, size=14)); m = 470 + i * 35; d.line([(424, ty), (m, ty), (m, y + 41), (597, y + 41)], color="#94A3B8", arrow=True)
    d.write(OUT)

    d = Diagram("good-design", "Each table has one kind of fact", W, 330, "A new phone number changes exactly one row.")
    rel(d, "t", 40, 125, "teachers", ["name (PK)", "phone"], [["Dr. Rao", "98111"], ["Dr. Iyer", "98200"], ["Dr. Das", "98300"]], [110, 90], h=36, size=13, good=[0]); rel(d, "c", 380, 125, "courses", ["title (PK)", "teacher (FK)"], [["DBMS", "Dr. Rao"], ["OS", "Dr. Iyer"], ["Networks", "Dr. Das"]], [110, 120], h=36, size=13); rel(d, "e", 740, 125, "enrollments", ["student", "course (FK)"], [["Asha", "DBMS"], ["Ben", "DBMS"], ["Kiran", "DBMS"]], [100, 120], h=36, size=13)
    bend(d, [(377, 215), (243, 215)], HOT); bend(d, [(737, 215), (613, 215)], HOT); d.note(310, 205, "taught by", size=12, anchor="middle"); d.note(675, 205, "attends", size=12, anchor="middle")
    d.note(140, 300, "one place per number", size=13, color="#166534", weight="bold", anchor="middle"); d.note(495, 300, "a course needs no student", size=13, color="#166534", weight="bold", anchor="middle"); d.note(850, 300, "can be deleted safely", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)


def fds(OUT):
    d = Diagram("fd-idea", "What does X → Y mean?", W, 350, "Follow the arrows from left to right: is there exactly one target?")
    for i, (n, l, r_, e, bad) in enumerate((("roll → name  ✓", ("1", "2", "3"), ("Asha", "Ravi"), ((0, 0), (1, 1), (2, 1)), ()), ("name → roll  ✗", ("Asha", "Ravi"), ("1", "2", "3"), ((0, 0), (1, 1), (1, 2)), (1,)))):
        x = 25 + i * 485; d.group(f"g{i}", ("region", "secure")[i], x, 75, 465, 245, n)
        for a, b in e: arr(d, (x + 150, 140 + a * 55), (x + 312, 140 + b * 55), BAD if a in bad else GOOD)
        for j, t in enumerate(l): chip(d, f"l{i}{j}", x + 50, 120 + j * 55, 98, 40, t, "class", 14)
        for j, t in enumerate(r_): chip(d, f"r{i}{j}", x + 315, 120 + j * 55, 98, 40, t, "sub", 14)
        d.note(x + 232, 305, ("Two rolls may have the same name.", "One name leads to two rolls.")[i], size=13, weight="bold", anchor="middle", color=("#166534", "#991B1B")[i])
    d.write(OUT)

    d = Diagram("fd-types", "Full, partial, transitive", W, 400, "Table with the key {roll, course}.")
    names = ("roll", "course", "grade", "name", "dept", "hod")
    for i, n in enumerate(names): chip(d, f"c{i}", 60 + i * 150, 200, 130, 46, n, "class" if i < 2 else "grey", 15)
    d.line([(125, 200), (125, 175), (275, 175), (275, 200)], color=GOOD, width=2.4); bend(d, [(200, 175), (200, 145), (425, 145), (425, 197)], GOOD, 2.4); d.note(312, 135, "full: both are needed", size=13, color="#166534", weight="bold", anchor="middle")
    d.line([(125, 246), (125, 290), (725, 290)], color=HOT, width=2.4); bend(d, [(575, 290), (575, 249)], HOT, 2.4); bend(d, [(725, 290), (725, 249)], HOT, 2.4); d.note(350, 310, "partial: roll alone is enough", size=13, color="#9A3412", weight="bold", anchor="middle")
    bend(d, [(745, 200), (745, 165), (875, 165), (875, 197)], PURPLE, 2.4); d.note(810, 155, "transitive: via dept", size=13, color="#581C87", weight="bold", anchor="middle")
    d.note(200, 268, "key", size=12, anchor="middle"); d.note(500, 360, "2NF removes the orange ones, 3NF the violet one.", size=14, weight="bold", anchor="middle", color="#0F172A"); d.write(OUT)

    d = Diagram("closure-steps", "The closure of {A, D}", W, 330, "A → B,   B → C,   CD → E")
    for i, (r_, on, new) in enumerate((("start", "AD", ""), ("A → B", "ABD", "B"), ("B → C", "ABCD", "C"), ("CD → E", "ABCDE", "E"))):
        x = 25 + i * 242; d.group(f"g{i}", "region" if i == 3 else "plain", x, 80, 226, 170, r_)
        for j, a in enumerate("ABCDE"): chip(d, f"c{i}{j}", x + 13 + j * 41, 145, 37, 50, a, "interface" if a in new and new else "sub" if a in on else "grey", 17, dashed=a not in on, header=a in on)
        if i: arr(d, (x - 15, 170), (x - 1, 170))
    d.note(500, 290, "All five attributes: AD is a super key. Neither A nor D alone is enough, so it is a candidate key.", size=14, weight="bold", anchor="middle", color="#166534"); d.write(OUT)

    d = Diagram("canonical-cover", "From four dependencies to two", W, 330, "The result says exactly the same as the beginning.")
    for i, (n, ls, k) in enumerate((("Given", ("A → BC", "B → C", "A → B", "AB → C"), INFO), ("1  Split right sides", ("A → B", "A → C", "B → C", "AB → C"), INFO), ("2  Shorten left sides", ("A → B", "A → C", "B → C"), WARN), ("3  Remove superfluous", ("A → B", "B → C"), OKBOX))):
        x = 25 + i * 242; d.group(f"g{i}", "plain", x, 80, 220, 220, n)
        for j, t in enumerate(ls): d.box(f"b{i}{j}", x + 30, 115 + j * 44, 160, 34, t, **C(k, size=15))
        if i: arr(d, (x - 20, 190), (x - 2, 190))
    d.write(OUT)

    d = Diagram("lossless-vs-lossy", "The same table, split in two ways", W, 480, "Test: is the common column a key of one of the parts?")
    d.group("g0", "region", 25, 75, 465, 380, "Split by dept: lossless"); d.group("g1", "secure", 510, 75, 465, 380, "Split by city: lossy")
    rel(d, "a", 45, 125, "", ["id", "name", "dept"], [[1, "Asha", "CSE"], [2, "Ben", "CSE"], [3, "Kiran", "ECE"]], [40, 75, 70], hot=[(0, 2), (1, 2), (2, 2)]); rel(d, "b", 325, 125, "", ["dept", "city"], [["CSE", "Pune"], ["ECE", "Pune"]], [70, 75], hot=[(0, 0), (1, 0)]); d.note(277, 180, "⋈", size=26, weight="bold", anchor="middle")
    rel(d, "c", 125, 290, "", ["id", "name", "dept", "city"], [[1, "Asha", "CSE", "Pune"], [2, "Ben", "CSE", "Pune"], [3, "Kiran", "ECE", "Pune"]], [40, 75, 70, 75], good=[0, 1, 2]); d.note(257, 435, "3 rows, as before", size=14, weight="bold", color="#166534", anchor="middle"); arr(d, (257, 240), (257, 285), GOOD)
    rel(d, "e", 530, 125, "", ["id", "name", "city"], [[1, "Asha", "Pune"], [2, "Ben", "Pune"], [3, "Kiran", "Pune"]], [40, 75, 70], hot=[(0, 2), (1, 2), (2, 2)]); rel(d, "f", 810, 125, "", ["dept", "city"], [["CSE", "Pune"], ["ECE", "Pune"]], [70, 75], hot=[(0, 1), (1, 1)]); d.note(762, 180, "⋈", size=26, weight="bold", anchor="middle")
    rel(d, "g", 610, 262, "", ["id", "name", "dept", "city"], [[1, "Asha", "CSE", "Pune"], [1, "Asha", "ECE", "Pune"], [2, "Ben", "CSE", "Pune"], [2, "Ben", "ECE", "Pune"], [3, "Kiran", "CSE", "Pune"], [3, "Kiran", "ECE", "Pune"]], [40, 75, 70, 75], h=23, good=[0, 2, 5], bad=[1, 3, 4]); d.note(742, 443, "6 rows, three are invented", size=14, weight="bold", color="#991B1B", anchor="middle"); arr(d, (742, 238), (742, 259), BAD); d.write(OUT)

    d = Diagram("dependency-preservation", "Can each rule be checked in one table?", W, 340, "address(street, city, pin) with {street, city} → pin and pin → city")
    d.group("a", "region", 25, 75, 440, 235, "One table"); d.group("b", "secure", 485, 75, 490, 235, "Split into two")
    for i, n in enumerate(("street", "city", "pin")): chip(d, f"a{i}", 55 + i * 135, 170, 115, 44, n, "class" if i < 2 else "sub", 15)
    d.line([(112, 170), (112, 145), (247, 145), (247, 170)], color=GOOD, width=2.4); bend(d, [(180, 145), (180, 125), (382, 125), (382, 167)], GOOD, 2.4); d.note(245, 270, "UNIQUE (street, city) checks it", size=13, color="#166534", weight="bold", anchor="middle")
    for i, (x, n, k) in enumerate(((510, "street", "class"), (610, "pin", "sub"), (765, "pin", "sub"), (865, "city", "class"))): chip(d, f"b{i}", x, 170, 92, 44, n, k, 15)
    d.line([(556, 170), (556, 130), (911, 130), (911, 170)], color=BAD, width=2.4, dashed=True); d.note(733, 122, "street and city: in different tables", size=13, color="#991B1B", weight="bold", anchor="middle"); d.note(733, 270, "No key can check {street, city} → pin any more.", size=13, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)


def forms(OUT):
    d = Diagram("normal-forms-ladder", "The ladder of normal forms", W, 400, "Each step includes all the previous ones and removes one more problem.")
    for i, (n, t, k) in enumerate((("1NF", "one value per cell", "grey"), ("2NF", "no dependency on a part of the key", "class"), ("3NF", "no detours via non-key columns", "sub"), ("BCNF", "every determinant is a super key", "interface"), ("4NF", "no two independent lists", "abstract"), ("5NF", "no further lossless split", "object"))):
        x = 30 + i * 118; y = 320 - i * 46; chip(d, f"n{i}", x, y, 90, 40, n, k, 16); d.note(x + 104, y + 25, t, size=13)
        if i: d.line([(x - 73, y + 46), (x - 73, y + 20), (x - 3, y + 20)], color="#94A3B8", arrow=True)
    d.box("g", 30, 90, 300, 62, "Usual goal: 3NF\nor BCNF, if no dependency gets lost", **C(OKBOX, size=14)); d.write(OUT)

    d = Diagram("normalization-steps", "One table becomes four", W, 440, "Orange columns are in the wrong table and move out in the next step.")
    def tab(p, x, y, name, keys, others, hot=()):
        d.note(x, y - 7, name, size=13, color="#1E3A8A", weight="bold"); cx = x
        for i, n in enumerate(keys + others): w = len(n) * 8 + 24; chip(d, f"{p}{i}", cx, y, w, 32, n, "class" if n in keys else "interface" if n in hot else "grey", 13); cx += w + 4
    for y, n in ((95, "1NF"), (205, "2NF"), (325, "3NF")): d.note(30, y + 28, n, size=20, weight="bold", color="#0F172A")
    tab("a", 110, 105, "one value per cell", ["order", "product"], ["customer", "city", "price", "quantity"], ("customer", "city", "price"))
    d.line([(20, 165), (980, 165)], color="#CBD5E1", dashed=True); tab("b", 110, 215, "orders", ["order"], ["customer", "city"], ("city",)); tab("c", 430, 215, "products", ["product"], ["price"]); tab("e", 670, 215, "lines", ["order", "product"], ["quantity"])
    d.line([(20, 280), (980, 280)], color="#CBD5E1", dashed=True); tab("f", 110, 335, "customers", ["customer"], ["city"]); tab("g", 290, 335, "orders", ["order"], ["customer"]); tab("h", 480, 335, "products", ["product"], ["price"]); tab("i", 670, 335, "lines", ["order", "product"], ["quantity"])
    d.note(640, 125, "order → customer, city     product → price", size=13, color="#9A3412"); d.note(110, 268, "customer → city: a detour", size=13, color="#9A3412"); d.note(500, 410, "Blue = key.  Now every fact is stored exactly once.", size=14, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("first-normal-form", "Lists become rows", W, 380, "Both tables on the left violate 1NF.")
    rel(d, "a", 40, 125, "a list in the cell", ["id", "name", "phones"], [[1, "Asha", "98100, 98200"], [2, "Ben", "98300"]], [45, 90, 150], h=32, size=13, bad=[(0, 2)]); rel(d, "b", 40, 270, "numbered columns", ["id", "name", "phone1", "phone2", "phone3"], [[1, "Asha", "98100", "98200", ""], [2, "Ben", "98300", "", ""]], [45, 80, 75, 75, 75], h=30, size=12, bad=[(0, 4), (1, 3), (1, 4)])
    arr(d, (410, 210), (500, 210), HOT, 3); rel(d, "p", 530, 150, "person", ["id (PK)", "name"], [[1, "Asha"], [2, "Ben"]], [80, 100], h=36, size=14, good=[0, 1]); rel(d, "n", 780, 150, "phone", ["person_id", "number"], [[1, "98100"], [1, "98200"], [2, "98300"]], [90, 100], h=36, size=14, good=[0, 1, 2]); bend(d, [(778, 204), (714, 204)], HOT)
    d.note(750, 335, "One value per cell, one row per number. A fourth number is just another row.", size=13, weight="bold", color="#166534", anchor="middle"); d.write(OUT)

    d = Diagram("partial-dependency", "Who needs the whole key?", W, 340, "marks(student_id, subject_id, student_name, subject_name, mark)")
    chip(d, "a", 60, 100, 180, 50, "student_id", "class", 15); chip(d, "b", 60, 220, 180, 50, "subject_id", "class", 15); d.line([(40, 125), (28, 125), (28, 245), (40, 245)], color="#1E3A8A", width=2); d.note(150, 190, "key", size=14, weight="bold", anchor="middle", color="#1E3A8A")
    chip(d, "c", 680, 85, 200, 46, "student_name", "interface", 15); chip(d, "m", 680, 162, 200, 46, "mark", "sub", 15); chip(d, "e", 680, 240, 200, 46, "subject_name", "interface", 15)
    arr(d, (240, 115), (677, 107), HOT); arr(d, (240, 258), (677, 264), HOT); d.line([(240, 138), (400, 185)], color=GOOD, width=2.4); d.line([(240, 235), (400, 185)], color=GOOD, width=2.4); arr(d, (400, 185), (677, 185), GOOD, 2.4)
    d.note(470, 102, "partial", size=14, color="#9A3412", weight="bold", anchor="middle"); d.note(540, 176, "full: needs both", size=14, color="#166534", weight="bold", anchor="middle"); d.note(470, 283, "partial", size=14, color="#9A3412", weight="bold", anchor="middle"); d.note(500, 318, "Whatever hangs on an orange arrow gets its own table.", size=13, anchor="middle"); d.write(OUT)

    d = Diagram("second-normal-form", "From one table to three", W, 400, "Each part of the key takes along what belongs to it.")
    rel(d, "a", 30, 110, "marks (1NF)", ["student_id", "subject_id", "student_name", "subject_name", "mark"], [[1, 10, "Asha", "DBMS", 91], [1, 11, "Asha", "OS", 84], [2, 10, "Ben", "DBMS", 78]], [90, 90, 110, 110, 60], hot=[(0, 2), (1, 2), (0, 3), (2, 3)]); arr(d, (260, 222), (260, 256), HOT, 3)
    d.note(520, 160, "Asha and DBMS are\nstored twice.", size=13, color="#9A3412", weight="bold")
    rel(d, "s", 100, 280, "students", ["id", "name"], [[1, "Asha"], [2, "Ben"]], [50, 90], good=[0, 1]); rel(d, "m", 390, 280, "marks (2NF)", ["student_id", "subject_id", "mark"], [[1, 10, 91], [1, 11, 84], [2, 10, 78]], [90, 90, 60], good=[0, 1, 2]); rel(d, "b", 760, 280, "subjects", ["id", "name"], [[10, "DBMS"], [11, "OS"]], [50, 90], good=[0, 1]); bend(d, [(387, 320), (243, 320)]); bend(d, [(632, 320), (757, 320)]); d.write(OUT)

    d = Diagram("transitive-dependency", "The chain that 3NF cuts", W, 330, "The city is a fact about the department, not about the employee.")
    for i, (n, k) in enumerate((("id", "class"), ("dept_id", "object"), ("dept_name, dept_city", "interface"))): chip(d, f"a{i}", (70, 330, 620)[i], 110, (130, 150, 230)[i], 50, n, k, 15)
    arr(d, (200, 135), (327, 135), GOOD, 2.4); arr(d, (480, 135), (617, 135), HOT, 2.4); d.line([(135, 108), (135, 85), (735, 85), (735, 108)], color="#94A3B8", dashed=True, arrow=True); d.note(435, 79, "only via the detour", size=12, anchor="middle"); d.note(263, 125, "direct", size=12, anchor="middle"); d.note(545, 120, "non-key → non-key", size=11, color="#9A3412", weight="bold", anchor="middle")
    d.line([(548, 150), (548, 185)], color=BAD, width=2.4, arrow=True); d.note(560, 178, "cut here", size=13, color="#991B1B", weight="bold")
    d.box("e", 90, 220, 330, 60, "employees(id, name, dept_id)", **dict(CODE, size=14, align="center")); d.box("f", 560, 220, 350, 60, "departments(id, name, city)", **dict(CODE, size=14, align="center")); arr(d, (420, 250), (557, 250)); d.note(489, 240, "foreign key", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("synthesis-3nf", "Synthesis: a recipe for 3NF", W, 370, "R(A, B, C, D, E)")
    d.box("a", 40, 110, 210, 150, "Canonical cover\n\nA → B\nB → C\nD → E", **C(BLUEBOX, size=16)); d.box("k", 40, 280, 210, 52, "Candidate key:  AD", **C(WARN, size=16))
    for i, (t, r_, k) in enumerate((("(A, B)", "from A → B", "sub"), ("(B, C)", "from B → C", "sub"), ("(D, E)", "from D → E", "sub"), ("(A, D)", "contains the key", "interface"))): y = 95 + i * 62; chip(d, f"t{i}", 480, y, 160, 46, t, k, 17); d.note(665, y + 29, r_, size=14); arr(d, (253, 306 if i == 3 else 150 + i * 30), (477, y + 23), HOT if i == 3 else GOOD)
    d.note(500, 355, "Without (A, D), nobody would know which A belongs to which D.", size=13, weight="bold", color="#9A3412", anchor="middle"); d.write(OUT)

    d = Diagram("bcnf-gap", "In 3NF, and still redundant", W, 380, "teacher → subject, but teacher isn't a key.")
    rel(d, "t", 60, 125, "3NF", ["student", "subject", "teacher"], [["Asha", "DBMS", "Dr. Rao"], ["Ben", "DBMS", "Dr. Rao"], ["Kiran", "DBMS", "Dr. Sen"], ["Asha", "OS", "Dr. Iyer"]], [110, 110, 110], h=36, size=14, hot=[(0, 1), (0, 2), (1, 1), (1, 2)]); d.note(225, 335, "stored twice: Dr. Rao teaches DBMS", size=13, color="#9A3412", weight="bold", anchor="middle"); arr(d, (410, 220), (490, 220), HOT, 3); d.note(450, 208, "BCNF", size=13, weight="bold", anchor="middle")
    rel(d, "a", 520, 125, "teachers", ["teacher (PK)", "subject"], [["Dr. Rao", "DBMS"], ["Dr. Sen", "DBMS"], ["Dr. Iyer", "OS"]], [110, 90], h=36, size=13, good=[0, 1, 2]); rel(d, "b", 760, 125, "choices", ["student", "teacher"], [["Asha", "Dr. Rao"], ["Ben", "Dr. Rao"], ["Kiran", "Dr. Sen"], ["Asha", "Dr. Iyer"]], [100, 110], h=36, size=13, good=[0, 1, 2, 3]); d.note(745, 335, "stored once, but one rule can't be checked any more", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("3nf-vs-bcnf", "Two goals that can contradict each other", W, 330, "Usually you get both. With overlapping candidate keys, you have to choose.")
    for i, (n, a, b, st) in enumerate((("3NF", ("✓", "all rules can be checked in one table"), ("~", "a little redundancy may remain"), "class"), ("BCNF", ("✓", "no redundancy through dependencies"), ("~", "a rule may need a trigger"), "interface"))):
        x = 25 + i * 485; d.group(f"g{i}", ("internet", "asg")[i], x, 75, 465, 220, n); chip(d, f"c{i}", x + 60, 110, 345, 46, ("X is a super key  or  A is prime", "X is a super key")[i], st, 15); d.box(f"a{i}", x + 60, 175, 345, 40, "✓  " + a[1], **C(OKBOX, size=13)); d.box(f"b{i}", x + 60, 228, 345, 40, b[1], **C(WARN, size=13))
    d.note(500, 317, "Lossless: always possible with both.", size=13, anchor="middle", weight="bold"); d.write(OUT)

    d = Diagram("multivalued-dependency", "Two independent lists", W, 380, "Rao teaches 2 subjects and speaks 2 languages. The two have nothing to do with each other.")
    rel(d, "a", 50, 125, "one table: 2 × 2 rows", ["teacher", "subject", "language"], [["Rao", "DBMS", "English"], ["Rao", "DBMS", "Hindi"], ["Rao", "OS", "English"], ["Rao", "OS", "Hindi"]], [90, 100, 100], h=34, size=14, bad=[(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2)]); d.note(195, 325, "Tamil is added: two new rows", size=13, color="#991B1B", weight="bold", anchor="middle"); arr(d, (375, 210), (470, 210), HOT, 3); d.note(422, 198, "4NF", size=14, weight="bold", anchor="middle")
    rel(d, "b", 500, 125, "teaches", ["teacher", "subject"], [["Rao", "DBMS"], ["Rao", "OS"]], [90, 100], h=34, size=14, good=[0, 1]); rel(d, "c", 750, 125, "speaks", ["teacher", "language"], [["Rao", "English"], ["Rao", "Hindi"], ["Rao", "Tamil"]], [90, 100], h=34, size=14, good=[0, 1], hot=[2]); d.note(720, 325, "Tamil is added: one new row", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("fifth-normal-form", "Can a table with three columns be split into pairs?", W, 420, "Only if a special rule connects the three pairs. Here it doesn't.")
    rel(d, "a", 40, 125, "sells", ["agent", "company", "product"], [["Asha", "Bata", "Shoes"], ["Asha", "Titan", "Bags"], ["Ben", "Bata", "Bags"]], [80, 90, 90], h=32, size=13); arr(d, (305, 190), (365, 190), HOT, 2.6)
    for i, (h, rs) in enumerate(((("agent", "company"), (("Asha", "Bata"), ("Asha", "Titan"), ("Ben", "Bata"))), (("company", "product"), (("Bata", "Shoes"), ("Titan", "Bags"), ("Bata", "Bags"))), (("agent", "product"), (("Asha", "Shoes"), ("Asha", "Bags"), ("Ben", "Bags"))))): rel(d, f"p{i}", 380 + i * 205, 125, "", list(h), [list(r_) for r_ in rs], [90, 90], h=32, size=13, hot=[(0, 0, )][:0] + [((0, 2, 1)[i])])
    arr(d, (670, 258), (670, 288), HOT, 2.6); d.note(684, 279, "join", size=13, weight="bold"); d.box("x", 470, 295, 400, 40, "Asha – Bata – Bags", **C(BADBOX, size=15)); d.note(670, 360, "All three orange pairs exist, so the join invents this row.", size=13, anchor="middle"); d.note(500, 397, "Result: the table must stay whole. Such cases are very rare.", size=14, weight="bold", color="#0F172A", anchor="middle"); d.write(OUT)

    d = Diagram("normalized-vs-denormalized", "Count every time, or store the number?", W, 350, "A post with 3 million likes that is read 10,000 times per second.")
    d.group("a", "plain", 25, 75, 465, 245, "Normalized: count(*) at every view"); d.group("b", "plain", 510, 75, 465, 245, "Denormalized: a stored counter")
    rel(d, "l", 50, 130, "likes", ["post_id", "user"], [[42, "asha"], [42, "ben"], [42, "…"], [42, "…"]], [80, 80], h=28); d.note(260, 165, "reads 3 million\nentries", size=14, weight="bold", color="#991B1B"); d.note(260, 225, "always exact,\nnothing to maintain", size=13, color="#166534")
    rel(d, "p", 535, 130, "posts", ["id", "title", "like_count"], [[42, "Hello", "3,000,000"]], [50, 80, 100], h=32, size=13, hot=[(0, 2)]); d.note(790, 165, "reads 1 row", size=14, weight="bold", color="#166534"); d.box("t", 535, 225, 415, 66, "The price: every like must also change the counter,\nand all of them want the same row.", **C(P(WARN), size=13)); d.write(OUT)

    d = Diagram("denormalization-decision", "Too slow? Try the simple things first", W, 260, "Denormalization is the last step, not the first.")
    steps(d, [("1  Measure\nEXPLAIN ANALYZE:\nwhere is the time lost?", BLUEBOX), ("2  Index\nsolves most cases", OKBOX), ("3  Cache or\nmaterialized view\nif slightly old is fine", OKBOX), ("4  Denormalize\none precise place,\nwith a plan for updates", WARN)], y=95, h=110); d.write(OUT)


def build(root):
    o = root / "RDBMS Design" / "diagrams"
    good(o); fds(o); forms(o)
