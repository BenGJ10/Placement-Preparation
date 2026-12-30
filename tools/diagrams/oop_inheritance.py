"""Diagrams for OOPs: Keywords, Inheritance."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "OOPs"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def keywords(OUT):
    d = Diagram("static-vs-instance", "One static field, three instance fields", W, 360, "The counter belongs to the class. The number belongs to each ticket.")
    d.group("c", "panel", 25, 75, 280, 250, "Class area: exists once"); d.group("h", "region", 345, 75, 630, 250, "Heap: one object per new")
    uml(d, "t", 50, 125, 230, "class Ticket", ["static sold = 3"], ["static soldTickets()"], "class")
    for i in range(3): x = 375 + i * 200; obj(d, f"o{i}", x, 125, 170, f"ticket {'abc'[i]}", [f"number = {i + 1}"]); d.line([(x + 85, 190), (x + 85, 235)], color="#94A3B8", dashed=True)
    d.line([(860, 235), (165, 235), (165, 216)], color=HOT, width=2, arrow=True, dashed=True); d.note(560, 254, "every constructor call increases the same counter", size=12, anchor="middle")
    d.note(165, 295, "Ticket.soldTickets() works\neven without any ticket", size=12, anchor="middle"); d.note(660, 300, "a.number(), b.number(), c.number(): each object has its own value", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("static-access", "Who can use what directly?", W, 320, "An instance method has an object (this). A static method doesn't.")
    for i, (n, s, k) in enumerate((("Instance method", "called on an object: lamp.show()", "sub"), ("Static method", "called on the class: Lamp.count()", "interface"))): chip(d, f"m{i}", 40, 100 + i * 105, 290, 60, f"{n}\n{s}", k, 13)
    for i, (n, s, k) in enumerate((("Instance fields and methods", "on, toggle()", "object"), ("Static fields and methods", "count, MAX", "class"))): chip(d, f"f{i}", 670, 100 + i * 105, 290, 60, f"{n}\n{s}", k, 13)
    arr(d, (330, 122), (668, 122), GOOD, 2.4); arr(d, (330, 145), (668, 225), GOOD, 2.4); arr(d, (330, 238), (668, 238), GOOD, 2.4); arr(d, (330, 215), (668, 142), BAD, 2.4, True)
    d.note(430, 112, "✓", size=16, color=GOOD, weight="bold"); d.note(410, 158, "✓", size=16, color=GOOD, weight="bold"); d.note(430, 258, "✓", size=16, color=GOOD, weight="bold"); d.note(398, 196, "✕", size=16, color=BAD, weight="bold")
    d.note(500, 292, "Which lamp? A static method can answer only if it gets a lamp as a parameter.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("this-reference", "One method, two objects", W, 330, "The code of increase() exists once. this shows which object it is working on.")
    chip(d, "m", 380, 110, 240, 66, "void increase() {\n    this.value++;   }", "class", 14); obj(d, "a", 60, 215, 200, "object a", ["value = 2"]); obj(d, "b", 740, 215, 200, "object b", ["value = 1"])
    chip(d, "ca", 60, 105, 200, 40, "a.increase()", "grey", 14); chip(d, "cb", 740, 105, 200, 40, "b.increase()", "grey", 14); arr(d, (260, 125), (378, 135)); arr(d, (740, 125), (622, 135))
    arr(d, (440, 176), (262, 240), GOOD, 2, True); arr(d, (560, 176), (738, 240), GOOD, 2, True); d.note(372, 238, "this = a", size=13, color=GOOD, weight="bold", anchor="middle"); d.note(628, 238, "this = b", size=13, color=GOOD, weight="bold", anchor="middle"); d.note(500, 300, "You can read a.increase() as increase(a), and the parameter is called this.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("method-chaining", "Every call returns the same object", W, 280, "new Sql().select(\"name\").from(\"students\").where(\"marks > 80\").build()")
    steps(d, ((t, k) for t, k in ((".select(…)\n\ntext = SELECT name\nreturn this", C(BLUEBOX)), (".from(…)\n\ntext += FROM students\nreturn this", C(BLUEBOX)), (".where(…)\n\ntext += WHERE …\nreturn this", C(BLUEBOX)), (".build()\n\nreturn text\na String, the chain ends", C(OKBOX)))), y=95, h=105)
    d.note(500, 240, "All steps work on one Sql object. Only because of \"return this\" can the next call follow.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("super-object", "One object with two parts", W, 360, "new SavingsAccount(\"Asha\", 1000, 0.04) creates a single object that contains the parent part.")
    d.group("o", "region", 320, 75, 330, 245, "the SavingsAccount object"); uml(d, "p", 345, 108, 280, "part from Account", ['owner = "Asha"', "balance = 1000.0"], ["info()"], "class"); uml(d, "c", 345, 225, 280, "own part", ["rate = 0.04"], ["info()  overridden"], "sub")
    chip(d, "s", 40, 130, 190, 54, "super\nthe upper part", "class", 14); chip(d, "t", 40, 235, 190, 54, "this\nthe whole object", "sub", 14); arr(d, (230, 157), (343, 157)); arr(d, (230, 262), (318, 262))
    d.box("n", 680, 90, 295, 210, "What super is used for\n\nsuper(owner, balance)\n   fills the upper part, always first\n\nsuper.info()\n   the parent's version of the method\n\nsuper.field\n   a hidden field of the parent", **INFO); d.write(OUT)

    d = Diagram("final-three-uses", "final in three places", W, 310, "The same idea each time: this has been decided and doesn't change any more.")
    for i, (n, c, t, k) in enumerate((("Variable", "final int max = 10;\nmax = 20;        ✕", "No second value\nA final field must be set by the end\nof the constructor.", "class"), ("Method", "final void enter() { … }\n@Override enter() ✕", "No overriding\nThe child inherits it exactly\nas it is.", "abstract"), ("Class", "final class Password { }\nextends Password  ✕", "No children\nFor example String, Integer\nand all records.", "sub"))): x = 30 + i * 322; chip(d, f"h{i}", x, 80, 300, 40, n, k, 15); d.box(f"c{i}", x, 128, 300, 58, c, **dict(CODE, size=13)); d.box(f"t{i}", x, 194, 300, 78, t, **C(STEP))
    d.write(OUT)

    d = Diagram("final-reference", "final fixes the arrow, not the box", W, 300, "final List<String> names = new ArrayList<>();")
    var(d, "v", 60, 140, "names (final)", 150, 50, "class"); obj(d, "l", 400, 125, 220, "list", ["Asha, Ben", "…  may grow"]); obj(d, "x", 400, 215, 220, "another list", [], "grey"); arr(d, (210, 165), (398, 165), GOOD, 3); arr(d, (210, 180), (398, 230), BAD, 2, True); d.note(300, 222, "✕", size=18, color=BAD, weight="bold", anchor="middle")
    d.box("a", 680, 105, 290, 62, "names.add(\"Kiran\")\nallowed: the object changes", **OKBOX); d.box("b", 680, 185, 290, 62, "names = new ArrayList<>()\nnot allowed: the reference would change", **BADBOX); d.write(OUT)

    d = Diagram("abstract-chain", "Completing a class step by step", W, 330, "Each level answers some of the open questions. The first concrete class must answer the rest.")
    uml(d, "v", 40, 110, 260, "Vehicle", (), ["wheels()   open", "fuel()     open"], "abstract"); uml(d, "e", 370, 110, 260, "ElectricVehicle", (), ["wheels()   open", 'fuel()     "electricity"'], "abstract"); uml(d, "s", 700, 124, 260, "Scooter", (), ["wheels()   2", "fuel()     inherited"], "sub")
    d.line([(370, 155), (300, 155)], head="inherit"); d.line([(700, 155), (630, 155)], head="inherit")
    for i, (t, k) in enumerate((("new Vehicle()  ✕", BADBOX), ("new ElectricVehicle()  ✕", BADBOX), ("new Scooter()  ✓", OKBOX))): d.box(f"n{i}", 40 + i * 330, 235, 260, 40, t, **C(k, size=13))
    d.write(OUT)


def inheritance(OUT):
    d = Diagram("inheritance-before-after", "Three copies become one parent class", W, 400, "What all employees have in common is written once.")
    d.group("l", "secure", 25, 75, 440, 290, "Before: the same code three times"); d.group("r", "plain", 485, 75, 490, 290, "After: one parent class")
    for i, (n, x) in enumerate((("Developer", "language"), ("Tester", "tool"), ("Manager", "teamSize"))):
        uml(d, f"b{i}", 38 + i * 142, 125, 132, n, ["name", "salary", x], ["raise()"], "grey"); uml(d, f"a{i}", 500 + i * 156, 285, 148, n, [x], (), "sub")
    uml(d, "e", 625, 105, 210, "Employee", ["- name", "- salary"], ["+ raise()"]); inherit(d, (730, 212), 250, [(574, 285), (730, 285), (886, 285)])
    d.note(245, 290, "A new rule for raises:\nthree places to change", size=13, color="#991B1B", weight="bold", anchor="middle"); d.note(910, 150, "one place\nto change", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("is-a-or-has-a", "Is a, or has a?", W, 340, "Say the sentence aloud before you write extends.")
    d.group("l", "plain", 25, 75, 465, 230, "\"is a\": inheritance"); d.group("r", "plain", 510, 75, 465, 230, "\"has a\": composition")
    uml(d, "a", 160, 110, 190, "Account", (), ()); uml(d, "s", 160, 210, 190, "SavingsAccount", (), (), "sub"); d.line([(255, 210), (255, 142)], head="inherit"); d.note(257, 280, "Every savings account is an account.   ✓", size=13, color="#166534", weight="bold", anchor="middle")
    uml(d, "c", 545, 150, 160, "Car", ["- engine"], ()); uml(d, "e", 795, 150, 160, "Engine", (), ["+ start()"], "sub"); d.line([(795, 178), (705, 178)], head="compose"); d.note(742, 250, "Every car is an engine.   ✕", size=13, color="#991B1B", weight="bold", anchor="middle"); d.note(742, 280, "Every car has an engine.   ✓", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("general-to-special", "From general to special", W, 400, "The higher the class, the more objects belong to it, and the less you know about each of them.")
    uml(d, "v", 395, 80, 210, "Vehicle", (), ["+ move()"], "abstract"); uml(d, "c", 235, 195, 190, "Car", ["# doors"], ()); uml(d, "b", 575, 195, 190, "Bike", ["# hasBasket"], ()); uml(d, "e", 120, 310, 190, "ElectricCar", (), ["+ charge()"], "sub"); uml(d, "s", 350, 310, 190, "SportsCar", (), ["+ launch()"], "sub")
    inherit(d, (500, 155), 178, [(330, 195), (670, 195)]); inherit(d, (330, 256), 283, [(215, 310), (445, 310)])
    arr(d, (870, 360), (870, 100), BLUE, 3); arr(d, (925, 100), (925, 360), GOOD, 3); d.note(858, 235, "generalize", size=13, color=BLUE, weight="bold", anchor="end"); d.note(858, 300, "specialize", size=13, color=GOOD, weight="bold", anchor="end"); d.write(OUT)

    d = Diagram("object-layers", "Inside an ElectricCar object", W, 380, "One new, one object. Every class of the hierarchy has added its layer.")
    d.group("o", "region", 330, 75, 340, 270, "one object on the heap"); y = 105
    for i, (n, f, k) in enumerate((("from Object", "class, hash", "grey"), ("from Vehicle", "speed = 80", "abstract"), ("from Car", "doors = 4", "class"), ("from ElectricCar", "battery = 92", "sub"))): chip(d, f"p{i}", 350, y + i * 58, 300, 50, f"{n}\n{f}", k, 13)
    for i, (n, yy) in enumerate((("Vehicle v", 188), ("ElectricCar e", 305))): var(d, f"v{i}", 60, yy - 20, n, 150)
    arr(d, (210, 188), (348, 188), GREY); arr(d, (210, 305), (348, 305)); d.note(270, 178, "sees down to here", size=11, anchor="middle"); d.note(270, 295, "sees everything", size=11, anchor="middle")
    d.box("n", 700, 120, 275, 170, "status() goes through the layers\n\nElectricCar.status()\n   calls super.status()\nCar.status()\n   calls super.status()\nVehicle.status()", **BLUEBOX); d.write(OUT)

    d = Diagram("inheritance-types", "Five types of inheritance", W, 420, "Green: possible with Java classes. Orange: only with interfaces.")
    for i, (n, x, w) in enumerate((("Single", 25, 130), ("Multilevel", 170, 130), ("Hierarchical", 315, 215), ("Multiple", 545, 195), ("Hybrid", 755, 220))): ok = i < 3; d.group(f"g{i}", "plain", x, 75, w, 260, n); d.box(f"r{i}", x, 345, w, 44, "✓ classes" if ok else "✕ classes\n✓ interfaces", **C(OKBOX if ok else WARN, header=ok, size=12))
    B = lambda id, x, y, k="class", w=62: chip(d, id, x, y, w, 32, id[-1].upper(), k, 13)
    B("sa", 59, 125); B("sb", 59, 235, "sub"); d.line([(90, 235), (90, 157)], head="inherit")
    B("ma", 204, 110); B("mb", 204, 190); B("mc", 204, 270, "sub"); d.line([(235, 190), (235, 142)], head="inherit"); d.line([(235, 270), (235, 222)], head="inherit")
    B("ha", 391, 125); inherit(d, (422, 157), 200, [(357, 235), (422, 235), (487, 235)]); [B(f"h{c}", 326 + j * 66, 235, "sub", 60) for j, c in enumerate("bcd")]
    B("ua", 565, 125, "interface"); B("ub", 658, 125, "interface"); B("uc", 611, 235, "sub"); d.line([(630, 235), (630, 200), (596, 200), (596, 157)], head="inherit", dashed=True); d.line([(654, 235), (654, 200), (689, 200), (689, 157)], head="inherit", dashed=True)
    B("ya", 834, 105, "interface"); B("yb", 775, 190, "interface"); B("yc", 893, 190, "interface"); B("yd", 834, 280, "sub"); d.line([(806, 190), (806, 165), (850, 165), (850, 137)], head="inherit"); d.line([(924, 190), (924, 165), (880, 165), (880, 137)], head="inherit"); d.line([(850, 280), (850, 250), (806, 250), (806, 222)], head="inherit", dashed=True); d.line([(880, 280), (880, 250), (924, 250), (924, 222)], head="inherit", dashed=True); d.write(OUT)

    d = Diagram("access-in-inheritance", "What reaches the child?", W, 370, "Every child object contains all fields. The question is what the code of the child may use.")
    d.group("p", "region", 25, 75, 560, 260, "package bank"); d.group("q", "plain", 610, 75, 365, 260, "package shop"); uml(d, "a", 45, 115, 230, "Account", ["+ owner", "# rate", "~ branch", "- balance"], ())
    for id, x, n, r in (("s", 330, "Savings extends Account", (1, 1, 1, 0)), ("t", 665, "Premium extends Account", (1, 1, 0, 0))):
        chip(d, id, x, 115, 235, 32, n, "sub", 13)
        for i, (m, ok) in enumerate(zip(("owner", "rate", "branch", "balance"), r)): d.box(f"{id}{i}", x, 153 + i * 34, 235, 29, f"{'✓' if ok else '✕'}  {m}", **P(OKBOX if ok else BADBOX))
    d.line([(330, 131), (275, 131)], head="inherit"); d.note(160, 250, "balance is in every child object,\nbut only Account works with it", size=12, anchor="middle"); d.note(782, 315, "~ branch ends at the package border", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("protected-field-or-method", "Protected field or protected method?", W, 330, "The rule of the tank: never more than 50 litres.")
    d.group("l", "secure", 25, 75, 465, 220, "protected int litres"); d.group("r", "plain", 510, 75, 465, 220, "private int litres + protected void add(int l)")
    for s, x, k in (("l", 45, "grey"), ("r", 530, "sub")): chip(d, s + "c", x, 130, 130, 50, "BigTank\nchild", k, 13); 
    obj(d, "t1", 300, 120, 170, "Tank", ["litres = 500"]); arr(d, (175, 155), (298, 155), BAD); d.note(237, 145, "litres += 500", size=11, anchor="middle")
    chip(d, "g", 720, 125, 80, 60, "add()\nmax 50", "sub", 12); obj(d, "t2", 835, 120, 125, "Tank", ["litres = 50"]); arr(d, (660, 155), (718, 155), GOOD); arr(d, (800, 155), (833, 155), GOOD)
    d.box("n1", 45, 215, 425, 62, "The child goes around the rule\nEvery subclass and the whole package can do this.", **BADBOX); d.box("n2", 530, 215, 425, 62, "The child has to use the door\nThe parent keeps control and may rename its field.", **OKBOX); d.write(OUT)

    d = Diagram("constructor-order", "new Villa(): called upwards, executed downwards", W, 360, "Each constructor first calls the one above it.")
    for i, (n, t, k) in enumerate((("Object()", "", "grey"), ("Building()", "prints 1. foundation", "class"), ("House()", "prints 2. walls", "class"), ("Villa()", "prints 3. swimming pool", "sub"))):
        y = 78 + i * 64; chip(d, f"c{i}", 330, y, 340, 48, n + ("\n" + t if t else ""), k, 14)
        if i: arr(d, (300, y + 24), (300, y - 38), BLUE, 2.4); arr(d, (700, y - 38), (700, y + 24), GOOD, 2.4); d.note(288, y - 3, f"{4 - i}. super()", size=12, color=BLUE, weight="bold", anchor="end"); d.note(712, y - 3, f"{i}. body is done", size=12, color=GOOD, weight="bold")
    d.note(155, 100, "Calls go up", size=14, color=BLUE, weight="bold", anchor="middle"); d.note(860, 300, "Bodies run on the way down", size=14, color=GOOD, weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("init-order-inheritance", "The complete order for new Child()", W, 300, "Static parts run once per class. The rest is repeated for every object.")
    d.group("s", "panel", 25, 75, 300, 180, "Once, at the first use"); d.group("o", "plain", 345, 75, 630, 180, "For every object")
    for i, (x, t, k) in enumerate(((40, "① Parent\n\nstatic fields\nstatic blocks", "class"), (185, "② Child\n\nstatic fields\nstatic blocks", "sub"), (360, "③ Parent\n\nfields and\nblocks", "class"), (512, "④ Parent\n\nconstructor\nbody", "class"), (664, "⑤ Child\n\nfields and\nblocks", "sub"), (816, "⑥ Child\n\nconstructor\nbody", "sub"))):
        w = 126 if i < 2 else 134; chip(d, f"b{i}", x, 115, w, 110, t, k, 13)
        if i in (1, 3, 4, 5): arr(d, (x - 17, 170), (x - 1, 170))
    arr(d, (311, 170), (358, 170)); d.note(500, 280, "After ④, the parent is complete. The fields of the child still have their default values at that moment.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("diamond-problem", "The diamond with classes", W, 380, "This is not possible in Java, and here is why.")
    uml(d, "m", 230, 80, 180, "Machine", ["power"], ["start()"]); uml(d, "p", 60, 210, 180, "Printer", (), ["start()  warm up"]); uml(d, "s", 400, 210, 180, "Scanner", (), ["start()  calibrate"]); uml(d, "c", 230, 315, 180, "Copier", (), (), "grey")
    d.line([(150, 210), (150, 185), (290, 185), (290, 170)], head="inherit"); d.line([(490, 210), (490, 185), (350, 185), (350, 170)], head="inherit"); d.line([(290, 315), (290, 290), (150, 290), (150, 271)], head="inherit", color=BAD, dashed=True); d.line([(350, 315), (350, 290), (490, 290), (490, 271)], head="inherit", color=BAD, dashed=True)
    d.box("a", 640, 90, 330, 100, "Question 1: behaviour\nnew Copier().start()\n\nWarm up the printer or calibrate the scanner?", **BADBOX); d.box("b", 640, 205, 330, 100, "Question 2: state\npower is inherited in two ways.\n\nDoes a copier have one power or two?", **BADBOX); d.note(805, 340, "Java's answer: one parent class only", size=13, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("diamond-interfaces", "The collision with interfaces", W, 370, "There are no fields, so only question 1 is left. Java answers it with three rules.")
    uml(d, "p", 40, 100, 210, "Printer", (), ["start()  default"], "interface"); uml(d, "s", 290, 100, 210, "Scanner", (), ["start()  default"], "interface"); uml(d, "c", 165, 250, 210, "Copier", (), ["start()  overridden"], "sub"); d.line([(230, 250), (230, 210), (145, 210), (145, 175)], head="inherit", dashed=True); d.line([(310, 250), (310, 210), (395, 210), (395, 175)], head="inherit", dashed=True); d.note(270, 340, "Printer.super.start()   Scanner.super.start()", size=12, anchor="middle")
    for i, (t, k) in enumerate((("Rule 1: the class wins\nA method from a parent class beats every default method.", OKBOX), ("Rule 2: the more special interface wins\nDog extends Animal, so Dog's version counts.", OKBOX), ("Rule 3: otherwise you must decide\nThe code doesn't compile until the class overrides the method.", WARN))): d.box(f"r{i}", 550, 95 + i * 80, 420, 66, t, **dict(k, size=13))
    d.write(OUT)

    d = Diagram("casting-views", "A cast changes the view, not the object", W, 340, "Animal a = dog;  is upcasting.  Dog d = (Dog) a;  is downcasting.")
    var(d, "a", 50, 120, "Animal a", 150, 46, "class"); var(d, "d", 50, 230, "Dog d", 150, 46, "sub"); d.group("o", "region", 400, 80, 260, 220, "one Dog object"); chip(d, "o1", 420, 115, 220, 60, "eat()\nthe Dog version", "class", 13); chip(d, "o2", 420, 205, 220, 60, "bark()\nonly dogs can do this", "sub", 13)
    arr(d, (200, 143), (418, 143)); arr(d, (200, 253), (418, 235)); arr(d, (200, 240), (418, 160)); d.note(300, 132, "sees only eat()", size=12, anchor="middle"); d.note(300, 272, "sees both", size=12, anchor="middle")
    arr(d, (95, 230), (95, 168), GOOD); arr(d, (155, 168), (155, 230), BAD); d.note(85, 203, "up", size=12, color=GOOD, weight="bold", anchor="end"); d.note(165, 203, "down", size=12, color=BAD, weight="bold")
    d.box("n1", 700, 85, 275, 90, "Upcasting\nautomatic, always safe\nyou see less", **OKBOX); d.box("n2", 700, 195, 275, 100, "Downcasting\nneeds (Dog), may fail at run time\nyou see more\ncheck with instanceof first", **WARN); d.write(OUT)

    d = Diagram("instanceof-smell", "A chain of checks or a method in every class", W, 380, "What happens when a triangle is added?")
    d.group("l", "secure", 25, 75, 465, 270, "The caller asks for the type"); d.group("r", "plain", 510, 75, 465, 270, "The shape knows it itself")
    d.box("c1", 45, 110, 425, 122, "double area(Object s) {\n  if (s instanceof Circle c)      return …;\n  else if (s instanceof Square q) return …;\n  // Triangle? forgotten\n  else throw new IllegalArgumentException();\n}", **dict(CODE, size=12)); d.box("c2", 530, 110, 425, 40, "double a = s.area();", **dict(CODE, size=13))
    uml(d, "s", 650, 165, 185, "Shape", (), ["area()"], "abstract")
    for i, (n, k) in enumerate((("Circle", "sub"), ("Square", "sub"), ("Triangle", "object"))): chip(d, f"k{i}", 540 + i * 142, 278, 126, 48, f"{n}\narea()", k, 13, dashed=i == 2)
    inherit(d, (742, 240), 258, [(603, 278), (745, 278), (887, 278)]); d.box("n", 45, 250, 425, 76, "Compiles, but fails at run time\nSuch chains tend to appear in many places,\nand each of them has to be found.", **BADBOX); d.write(OUT)

    d = Diagram("sealed-classes", "Open, sealed, final", W, 350, "Who may extend the class?")
    for i, (n, t, k) in enumerate((("class", "everybody", "class"), ("sealed class", "only the listed ones", "interface"), ("final class", "nobody", "grey"))):
        x = 30 + i * 322; d.group(f"g{i}", "plain", x, 75, 300, 240, t); chip(d, f"p{i}", x + 75, 110, 150, 44, n, k, 14)
        if i < 2: inherit(d, (x + 150, 154), 185, [(x + 55, 220), (x + 150, 220), (x + 245, 220)])
        for j, c in enumerate((("A", "B", "anyone"), ("Success", "Failure", "Pending"), ())[i]): chip(d, f"c{i}{j}", x + 12 + j * 94, 220, 86, 38, c, "object" if c == "anyone" else "sub", 12, dashed=c == "anyone")
    d.note(180, 292, "variants unknown", size=12, anchor="middle"); d.note(502, 285, "the compiler knows all of them,\nso a switch can be complete", size=12, color="#166534", weight="bold", anchor="middle"); d.note(824, 220, "no variants at all", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("polymorphism-or-sealed", "What is going to grow?", W, 350, "Kinds in the columns, operations in the rows. Each new entry needs a complete column or row.")
    for s, (x, t) in enumerate(((30, "Overriding: code is sorted by kind"), (515, "Sealed + switch: code is sorted by operation"))):
        d.group(f"g{s}", "plain", x, 75, 455, 235, t)
        for j, n in enumerate(("Card", "UPI", "new") if s == 0 else ("Success", "Failure", "Pending")): chip(d, f"h{s}{j}", x + 105 + j * 115, 110, 108, 30, n, "object" if n == "new" else "class", 12)
        for i, n in enumerate(("pay()", "fee()", "refund()") if s == 0 else ("web page", "email", "new")):
            chip(d, f"r{s}{i}", x + 12, 148 + i * 38, 86, 32, n, "object" if n == "new" else "grey", 12)
            for j in range(3): new = j == 2 if s == 0 else i == 2; chip(d, f"x{s}{i}{j}", x + 105 + j * 115, 148 + i * 38, 108, 32, "add" if new else "code", "object" if new else "sub", 12, header=False)
        d.note(x + 227, 292, "A new kind = one new class" if s == 0 else "A new operation = one new method", size=13, color="#166534", weight="bold", anchor="middle")
    d.write(OUT)


def build(root):
    keywords(root / "Keywords" / "diagrams")
    inheritance(root / "Inheritance" / "diagrams")
