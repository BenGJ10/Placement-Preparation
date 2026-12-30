"""Diagrams for OOPs: Introduction, Encapsulation and Abstraction."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "OOPs"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, header=False, **k)


def introduction(OUT):
    d = Diagram("procedural-vs-oop", "Where is the data, and who may change it?", W, 430, "Left: every function reaches into the shared data. Right: only the account itself can change its balance.")
    d.group("l", "secure", 25, 75, 465, 325, "Procedural: functions around shared data"); d.group("r", "plain", 510, 75, 465, 325, "Object-oriented: data inside the objects")
    chip(d, "data", 178, 200, 160, 54, "balance[ ]\nshared by everybody", "interface")
    for i, (x, y, t) in enumerate(((50, 115, "withdraw()"), (330, 115, "deposit()"), (50, 300, "printReport()"), (330, 300, "anyone else"))):
        chip(d, f"f{i}", x, y, 135, 42, t, "grey", 13); bad = i == 3
        d.line([(x + 67, y + 42 if y < 200 else y), (225 if x < 200 else 292, 200 if y < 200 else 254)], color=BAD if bad else GREY, width=2.4 if bad else 1.8, arrow=True, dashed=bad)
    d.note(258, 380, "One wrong line anywhere damages the data", size=12, color="#991B1B", weight="bold", anchor="middle")
    uml(d, "a", 535, 110, 200, "Asha's account", ["- balance = 700"], ["+ withdraw()", "+ getBalance()"], "object"); uml(d, "b", 755, 110, 200, "Ben's account", ["- balance = 500"], ["+ withdraw()", "+ getBalance()"], "object")
    chip(d, "o", 672, 300, 145, 42, "rest of the program", "grey", 13)
    arr(d, (715, 300), (650, 220), GOOD); arr(d, (775, 300), (840, 220), GOOD)
    d.note(742, 380, "The only way in is through methods, which check the rules", size=12, color="#166534", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("objects-working-together", "Objects work together by calling methods", W, 360, "Ordering food: each object does its own job and asks another one for the rest.")
    for i, (n, s, k) in enumerate((("Customer", "wants to eat", "class"), ("Order", "knows the items\nand the total", "object"), ("Restaurant", "cooks", "sub"), ("Payment", "takes the money", "abstract"), ("Rider", "brings the food", "interface"))):
        x, y = ((30, 170), (290, 170), (590, 85), (590, 175), (590, 265))[i]; chip(d, n, x, y, 170, 60, f"{n}\n{s}" if "\n" not in s else f"{n}\n{s}", k, 12)
    d.boxes["Order"]["h"] = 66; d.boxes["Order"]["y"] = 167
    arr(d, (200, 200), (288, 200)); arr(d, (460, 185), (588, 118)); arr(d, (460, 200), (588, 205)); arr(d, (460, 218), (588, 292))
    d.note(244, 190, "① place()", size=12, anchor="middle"); d.note(508, 130, "② cook()", size=12, anchor="middle"); d.note(530, 192, "③ pay()", size=12, anchor="middle"); d.note(500, 272, "④ deliver()", size=12, anchor="middle")
    d.box("n", 790, 110, 185, 190, "Order doesn't know\n\n• how food is cooked\n• whether you pay by\n   card or by UPI\n• which way the rider\n   takes\n\nIt only says what it wants.", **WARN)
    d.write(OUT)

    d = Diagram("class-and-objects", "One class, many objects", W, 420, "The class describes which fields there are. Every object has its own values.")
    h = uml(d, "c", 370, 75, 260, "Car", ["model : String", "speed : int"], ["accelerate(by)", "show()"])
    d.note(645, 100, "the plan, written once", size=12)
    for i, (n, m, s) in enumerate((("a", "Swift", 60), ("b", "Nexon", 90), ("c", "Thar", 0))):
        x = 60 + i * 315; obj(d, f"o{i}", x, 295, 250, f"{n} : Car", [f'model = "{m}"', f"speed = {s}"]); d.line([(500 + (i - 1) * 60, 75 + h), (x + 125, 293)], color=HOT, width=1.8, dashed=True, arrow=True)
    d.note(262, 248, "new", size=13, color=HOT, weight="bold", anchor="middle"); d.note(512, 262, "new", size=13, color=HOT, weight="bold"); d.note(748, 248, "new", size=13, color=HOT, weight="bold", anchor="middle")
    d.note(500, 398, "The code of the methods exists only once and is used by all objects.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("object-in-memory", "Car a = new Car();   Where is what?", W, 380, "The variable is on the stack and holds only a reference. The object is on the heap.")
    d.group("s", "plain", 30, 75, 230, 260, "Stack: main()"); d.group("h", "region", 330, 75, 380, 260, "Heap")
    var(d, "a", 75, 125, "a"); var(d, "b", 75, 235, "b"); obj(d, "o1", 420, 110, 220, "Car object", ['model = "Swift"', "speed = 60"]); obj(d, "o2", 420, 222, 220, "Car object", ['model = "Nexon"', "speed = 90"])
    arr(d, (185, 145), (418, 145)); arr(d, (185, 255), (418, 257))
    d.box("n", 735, 75, 240, 260, "What new does\n\n① reserve memory on the heap\n② default values: 0, false, null\n③ run the constructor\n④ return the reference\n\nWhen main() ends, a and b\ndisappear. The objects stay until\nthe garbage collector removes\nthem.", **INFO); d.write(OUT)

    d = Diagram("two-references", "Car c = a; copies the reference, not the car", W, 320, "Two variables, one object. A change through c is visible through a.")
    d.group("s", "plain", 30, 75, 230, 205, "Stack"); d.group("h", "region", 330, 75, 330, 205, "Heap")
    var(d, "a", 75, 115, "a"); var(d, "c", 75, 205, "c", kind="interface"); obj(d, "o", 385, 135, 220, "Car object", ['model = "Swift"', "speed = 60 → 160"]); arr(d, (185, 135), (383, 160)); arr(d, (185, 225), (383, 190))
    d.box("n", 690, 85, 285, 185, "How to tell\n\na == c        true: the same object\n\nCount the word new:\none new = one object.\n\nWith int x and int y it is different:\neach variable has its own number.", **WARN); d.write(OUT)

    d = Diagram("constructor-job", "The constructor guards the entrance", W, 330, "Without one, half-finished objects walk through the program. With one, they are never created.")
    d.group("l", "secure", 25, 75, 465, 220, "Without a constructor"); d.group("r", "plain", 510, 75, 465, 220, "With a constructor")
    chip(d, "n1", 45, 130, 130, 46, "new Student()", "grey"); obj(d, "o1", 235, 115, 220, "Student", ["name = null", "roll = 0"]); arr(d, (175, 153), (233, 153))
    d.box("w1", 45, 215, 425, 60, "The error appears later, far away\nNullPointerException in the certificate printer", **BADBOX)
    chip(d, "n2", 530, 110, 165, 38, 'new Student("Asha", 7)', "grey", 11); chip(d, "n3", 530, 162, 165, 38, 'new Student("", 7)', "grey", 11)
    obj(d, "o2", 770, 100, 185, "Student", ['name = "Asha"', "roll = 7"]); arr(d, (695, 129), (768, 129), GOOD); arr(d, (695, 181), (768, 199), BAD); d.note(772, 204, "✕ exception at once", size=12, color="#991B1B", weight="bold")
    d.box("w2", 530, 225, 425, 50, "Every existing student is valid\nNobody has to check it again later", **OKBOX); d.write(OUT)

    d = Diagram("constructor-chaining", "new Pizza(): three constructors, one does the work", W, 300, "this(...) passes the call on. The bodies finish in the opposite order.")
    it = (("Pizza()\n\nthis(\"medium\")\nprint \"no parameters\"", "class"), ("Pizza(size)\n\nthis(size, true, 8)\nprint \"one parameter\"", "class"), ("Pizza(size, cheese, slices)\n\nsets all fields\nprint \"full constructor\"", "sub"))
    for i, (t, k) in enumerate(it):
        chip(d, f"p{i}", 40 + i * 325, 100, 260, 105, t, k, 13)
        if i: arr(d, (40 + i * 325 - 65, 130), (38 + i * 325, 130)); arr(d, (38 + i * 325, 175), (40 + i * 325 - 63, 175), GREY, dashed=True)
    d.note(332, 122, "① call", size=11, anchor="middle"); d.note(657, 122, "② call", size=11, anchor="middle"); d.note(657, 195, "③ back", size=11, anchor="middle"); d.note(332, 195, "④ back", size=11, anchor="middle")
    d.note(500, 245, "Output: full constructor, one parameter, no parameters", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(500, 268, "The rules for a valid pizza are written once, in the longest constructor.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("shallow-vs-deep-copy", "Shallow copy and deep copy", W, 370, "Kiran is added to the copy. Does the original change too?")
    d.group("l", "secure", 25, 75, 465, 265, "Shallow: the reference is copied"); d.group("r", "plain", 510, 75, 465, 265, "Deep: the list is copied")
    for s, x in (("l", 45), ("r", 530)):
        obj(d, s + "o", x, 110, 165, "original", ['name = "Tigers"', "players ●"], "class"); obj(d, s + "c", x, 230, 165, "copy", ['name = "Tigers"', "players ●"], "sub")
    obj(d, "l1", 290, 165, 180, "list", ["Asha, Ben,", "Kiran  ← added"]); arr(d, (210, 175), (288, 195)); arr(d, (210, 295), (288, 235))
    obj(d, "r1", 775, 105, 180, "list", ["Asha, Ben"]); obj(d, "r2", 775, 230, 180, "another list", ["Asha, Ben,", "Kiran  ← added"]); arr(d, (695, 175), (773, 140)); arr(d, (695, 295), (773, 275))
    d.note(380, 320, "Kiran is in both teams", size=12, color="#991B1B", weight="bold", anchor="middle"); d.note(865, 200, "original unchanged", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("four-pillars", "The four pillars of OOP", W, 370, "Four questions that every class design has to answer.")
    for i, (n, q, a, t, e, k) in enumerate((("Encapsulation", "Who may change this?", "Only the object itself.", "private, methods", "A cash machine:\nnobody reaches into\nthe cash box", "class"), ("Abstraction", "What must the user know?", "Only what it does,\nnot how.", "interface, abstract", "Four buttons instead\nof a network protocol", "abstract"), ("Inheritance", "What is already there?", "Take it and add\nwhat is new.", "extends, super", "Every savings account\nis an account", "sub"), ("Polymorphism", "Which version fits?", "The object decides.", "@Override, overloading", "pay() with a card\nor with cash", "interface"))):
        x = 30 + i * 238; chip(d, f"h{i}", x, 80, 226, 44, n, k, 15); d.box(f"b{i}", x, 132, 226, 88, f"{q}\n\n{a}", **C(STEP)); d.box(f"t{i}", x, 228, 226, 36, t, fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, size=12); d.box(f"e{i}", x, 272, 226, 66, e, **C(P(WARN)))
    d.write(OUT)

    d = Diagram("pillars-in-one-example", "All four pillars in one small design", W, 440, "The app sends a message with every sender it has, and doesn't know what kinds there are.")
    h = uml(d, "s", 330, 85, 270, "Sender", (), ["+ send(m, to)", "~ deliver(m, to)  {abstract}"], "abstract"); uml(d, "e", 200, 285, 230, "EmailSender", (), ["~ deliver(m, to)"], "sub"); uml(d, "m", 500, 285, 230, "SmsSender", (), ["~ deliver(m, to)"], "sub"); inherit(d, (465, 85 + h), 235, [(315, 285), (615, 285)])
    uml(d, "g", 715, 85, 255, "Message", ["- text", "- attempts"], ["~ mayTryAgain()", "~ countAttempt()"], "class"); d.line([(600, 125), (715, 125)], head="uses", dashed=True); chip(d, "app", 40, 105, 150, 46, "App\nList<Sender>", "grey"); d.line([(190, 128), (330, 128)], head="uses", dashed=True)
    for i, (x, y, t) in enumerate(((842, 262, "① Encapsulation: attempts\nis private and only grows"), (245, 80, "② Abstraction:\ndeliver() without a body"), (465, 262, "③ Inheritance: send() is written once"), (115, 178, "④ Polymorphism:\ns.send() for all"))): d.note(x, y, t, size=12, color=HOT, weight="bold", anchor="middle")
    d.note(500, 405, "A new channel needs one new class. Message, Sender and App stay as they are.", size=12, anchor="middle"); d.write(OUT)


def encapsulation(OUT):
    d = Diagram("open-vs-encapsulated", "An open object and an encapsulated one", W, 370, "The rule \"balance must not be negative\" needs a place where nobody can get past it.")
    d.group("l", "secure", 25, 75, 465, 265, "Public field"); d.group("r", "plain", 510, 75, 465, 265, "Private field with methods")
    obj(d, "o1", 270, 150, 190, "Account", ["balance = -5000"]); obj(d, "o2", 760, 195, 190, "Account", ["- balance = 1000"], "sub")
    for i, t in enumerate(("Shop", "Salary", "Report")): chip(d, f"a{i}", 45, 112 + i * 62, 120, 40, t, "grey"); arr(d, (165, 132 + i * 62), (268, 165 + i * 18), BAD); chip(d, f"b{i}", 530, 112 + i * 62, 95, 40, t, "grey"); arr(d, (625, 132 + i * 62), (658, 185 + (i - 1) * 10), GOOD)
    d.box("gate", 660, 125, 82, 125, "Methods\n\ndeposit()\nwithdraw()", fill="#DCFCE7", stroke="#22C55E", color="#14532D", header=True, size=12); arr(d, (742, 212), (758, 222), GOOD)
    d.note(258, 318, "Each caller has to know the rule. One forgets it.", size=12, color="#991B1B", weight="bold", anchor="middle"); d.note(742, 318, "The rule is checked once, in the only entrance.", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("tell-dont-ask", "Tell, don't ask", W, 330, "Who decides whether there is enough money?")
    d.group("l", "secure", 25, 75, 465, 220, "Asking: the caller decides"); d.group("r", "plain", 510, 75, 465, 220, "Telling: the account decides")
    for s, x in (("l", 45), ("r", 530)): chip(d, s + "c", x, 120, 120, 90, "Shop", "grey", 14); chip(d, s + "a", x + 305, 120, 120, 90, "Account", "class" if s == "l" else "sub", 14)
    arr(d, (165, 140), (348, 140), BAD); arr(d, (348, 165), (167, 165), GREY, dashed=True); arr(d, (165, 192), (348, 192), BAD); d.note(257, 133, "getBalance()", size=11, anchor="middle"); d.note(257, 158, "800", size=11, anchor="middle"); d.note(257, 185, "setBalance(300)", size=11, anchor="middle")
    arr(d, (650, 150), (833, 150), GOOD); arr(d, (833, 185), (652, 185), GREY, dashed=True); d.note(742, 142, "withdraw(500)", size=11, anchor="middle"); d.note(742, 177, "true", size=11, anchor="middle")
    d.box("n1", 45, 228, 425, 50, "The rule is repeated in every caller\nand forgotten in one of them", **BADBOX); d.box("n2", 530, 228, 425, 50, "The rule is in the account, once\nAll callers become shorter", **OKBOX); d.write(OUT)

    d = Diagram("leaking-reference", "A getter that gives the inside away", W, 330, "The field songs is private, but the list behind it isn't.")
    d.group("l", "secure", 25, 75, 465, 220, "return songs;"); d.group("r", "plain", 510, 75, 465, 220, "return List.copyOf(songs);")
    for s, x, k in (("l", 45, "class"), ("r", 530, "sub")): obj(d, s + "p", x, 110, 150, "Playlist", ["- songs ●"], k); chip(d, s + "c", x, 215, 150, 46, "Caller", "grey", 13)
    obj(d, "l1", 300, 120, 170, "list", ["one, two, three", "four  ← added"]); arr(d, (195, 155), (298, 150)); arr(d, (195, 235), (298, 185), BAD)
    obj(d, "r1", 785, 100, 170, "list", ["one, two, three"]); obj(d, "r2", 785, 205, 170, "copy, read-only", ["one, two, three"], "grey"); arr(d, (680, 155), (783, 135)); arr(d, (680, 238), (783, 238), GOOD)
    d.note(385, 250, "past the limit of 3", size=12, color="#991B1B", weight="bold", anchor="middle"); d.note(732, 282, "add() on the copy throws an exception", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("access-levels", "Four levels of access", W, 400, "Each level contains the one before and adds one group.")
    for i, (r, f, s) in enumerate(((150, "#DCFCE7", "#22C55E"), (115, "#DBEAFE", "#3B82F6"), (80, "#FFEDD5", "#F97316"), (44, "#F1F5F9", "#64748B"))): d.ring(210, 225 + (150 - r) * 0.55, r, stroke=s, dashed=False, fill=f)
    for y, t, s in ((100, "public", 13), (152, "protected", 13), (207, "no keyword", 12), (288, "private", 13)): d.note(210, y, t, size=s, color="#0F172A", weight="bold", anchor="middle")
    for i, (n, a, u, k) in enumerate((("private", "only the class itself", "fields, helper methods", "grey"), ("no keyword (package)", "+ all classes in the same package", "details of a module", "interface"), ("protected", "+ subclasses in other packages", "methods that children may adapt", "class"), ("public", "+ everybody", "what you promise to the world", "sub"))):
        y = 88 + i * 70; chip(d, f"n{i}", 400, y, 185, 56, n, k, 13); d.box(f"a{i}", 593, y, 377, 56, f"{a}\n{u}", **INFO)
    d.note(684, 378, "Start with private. Open up only when there is a real need.", size=12, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("access-packages", "Who can reach which field of Account?", W, 420, "Two packages and three classes that want to use an Account object.")
    d.group("p1", "region", 25, 75, 560, 310, "package bank"); d.group("p2", "plain", 610, 75, 365, 310, "package shop")
    uml(d, "a", 45, 110, 240, "Account", ["- balance", "~ branch", "# rate", "+ owner"], ())
    T = lambda id, x, y, w, n, r, k: (chip(d, id, x, y, w, 32, n, k, 13), [d.box(f"{id}{i}", x + i * w / 4, y + 34, w / 4 - 3, 46, f"{m}\n{'✓' if ok else '✕'}", **dict(C(OKBOX if ok else BADBOX, size=11), header=False)) for i, (m, ok) in enumerate(zip(("balance", "branch", "rate", "owner"), r))])
    T("x", 310, 120, 260, "Auditor", (0, 1, 1, 1), "grey"); T("y", 630, 120, 328, "PremiumAccount extends Account", (0, 0, 1, 1), "sub"); T("z", 630, 270, 328, "Customer (not a subclass)", (0, 0, 0, 1), "grey")
    d.box("n", 45, 268, 525, 98, "-  private: nobody but Account itself\n~  no keyword: ends at the border of the package\n#  protected: crosses the border, but only for subclasses\n+  public: no borders", **P(INFO)); d.write(OUT)

    d = Diagram("shared-mutable-object", "Ben moves out. Does Asha move with him?", W, 340, "One Address object is shared by two customers.")
    d.group("l", "secure", 25, 75, 465, 230, "Changeable: ben.address.city = \"Delhi\""); d.group("r", "plain", 510, 75, 465, 230, "Immutable: ben gets a new Address")
    for s, x in (("l", 45), ("r", 530)): obj(d, s + "a", x, 110, 145, "Asha", ["address ●"], "class"); obj(d, s + "b", x, 200, 145, "Ben", ["address ●"], "interface")
    obj(d, "l1", 290, 150, 180, "Address", ['city = "Delhi"']); arr(d, (190, 155), (288, 172)); arr(d, (190, 245), (288, 192)); obj(d, "r1", 775, 110, 180, "Address", ['city = "Pune"']); obj(d, "r2", 775, 200, 180, "Address", ['city = "Delhi"']); arr(d, (675, 145), (773, 140)); arr(d, (675, 235), (773, 230))
    d.note(258, 288, "Both live in Delhi now", size=12, color="#991B1B", weight="bold", anchor="middle"); d.note(742, 288, "Asha stays in Pune", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("defensive-copy", "Two holes in an \"immutable\" order", W, 340, "The field is private and final. The list behind it can still be changed from outside.")
    d.group("l", "secure", 25, 75, 465, 230, "Without copies"); d.group("r", "plain", 510, 75, 465, 230, "this.items = List.copyOf(items)")
    chip(d, "c1", 45, 120, 120, 50, "Caller\ncart", "grey"); obj(d, "o1", 45, 215, 130, "Order", ["- items ●"], "class"); obj(d, "l1", 285, 140, 185, "list", ["book", "laptop, phone  ←"]); arr(d, (165, 145), (283, 165), BAD); arr(d, (175, 255), (283, 200)); d.note(225, 143, "① way in", size=11, color=BAD, weight="bold", anchor="middle"); d.note(268, 262, "② way out: items()", size=11, color=BAD, weight="bold", anchor="middle")
    chip(d, "c2", 530, 120, 120, 50, "Caller\nbasket", "grey"); obj(d, "o2", 530, 215, 130, "Order", ["- items ●"], "sub"); obj(d, "l2", 770, 105, 185, "list of the caller", ["book, laptop"], "grey"); obj(d, "l3", 770, 208, 185, "unmodifiable copy", ["book"], "sub"); arr(d, (650, 145), (768, 138), GREY); arr(d, (660, 250), (768, 245), GOOD); d.note(742, 290, "Nobody outside has a key to the inner list", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)


def abstraction(OUT):
    d = Diagram("abstraction-coffee", "What you see and what happens", W, 350, "One button hides a whole procedure.")
    d.group("o", "plain", 25, 75, 280, 240, "Outside: what?"); d.group("i", "panel", 345, 75, 630, 240, "Inside: how?")
    chip(d, "b", 65, 135, 200, 60, "makeCappuccino()", "sub", 15); d.note(165, 230, "simple, stable,\nno knowledge needed", size=12, anchor="middle"); arr(d, (265, 165), (363, 165), width=2.6)
    for i, (t, s) in enumerate((("heatWater", "93 °C"), ("grindBeans", "18 g"), ("brew", "9 bar"), ("frothMilk", "steam"))):
        x = 365 + i * 150; chip(d, f"s{i}", x, 135, 130, 60, f"- {t}()\n{s}", "grey", 12)
        if i: arr(d, (x - 20, 165), (x - 2, 165), GREY)
    d.box("n", 365, 225, 580, 70, "May change at any time\nA new pump, another temperature, a different order: the user doesn't notice anything.", **WARN); d.write(OUT)

    d = Diagram("abstraction-levels", "Every level hides the one below it", W, 400, "What happens when a program remembers a name.")
    for i, (a, b, c, k) in enumerate((("Your program", "contacts.save(\"Ben\")", "thinks about people and phone numbers", "sub"), ("Interface List", "list.add(\"Ben\")", "thinks about order and positions", "class"), ("Class ArrayList", "elements[size++] = \"Ben\"", "thinks about arrays that must grow", "abstract"), ("JVM", "write a reference to the heap", "thinks about memory and garbage collection", "interface"), ("Hardware", "charge some transistors", "thinks about nothing at all", "grey"))):
        y = 78 + i * 58; chip(d, f"a{i}", 60 + i * 12, y, 200, 46, a, k, 14); d.box(f"b{i}", 280 + i * 12, y, 270, 46, b, **dict(STEP, mono=True, header=False)); d.note(570 + i * 12, y + 28, c, size=13, color="#334155")
        if i: arr(d, (45, y - 40), (45, y + 18), GREY)
    d.note(500, 385, "You work on one level and trust the one below.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("abstract-class-uml", "Shape is unfinished, Circle and Rectangle complete it", W, 390, "Every shape has an area, but only the children know how to calculate it.")
    h = uml(d, "s", 330, 78, 340, "Shape", ["- color : String"], ["+ describe()               finished", "~ area() : double          {abstract}"], "abstract"); uml(d, "c", 150, 270, 270, "Circle", ["- r : double"], ["~ area()   π · r²"], "sub"); uml(d, "r", 580, 270, 270, "Rectangle", ["- w, h : double"], ["~ area()   w · h"], "sub"); inherit(d, (500, 78 + h), 235, [(285, 270), (715, 270)])
    d.box("n1", 30, 90, 260, 78, "describe() calls area()\nThe parent uses a method that it\ndoesn't have itself. The object has it.", **BLUEBOX); d.box("n2", 710, 90, 260, 78, "new Shape(...)\nis not possible: what would area()\nreturn?", **BADBOX); d.write(OUT)

    d = Diagram("abstract-rules", "What goes with abstract and what doesn't", W, 340, "Everything follows from one sentence: a child must be able to finish the class.")
    d.group("y", "plain", 25, 75, 465, 230, "Allowed"); d.group("n", "secure", 510, 75, 465, 230, "Not allowed")
    for i, t in enumerate(("Constructors (called by the children)", "Fields and finished methods", "static methods and constants", "No abstract method at all", "Shape s = new Circle(...)")): d.box(f"y{i}", 45, 105 + i * 38, 425, 32, "✓  " + t, **P(OKBOX, ) | dict(size=13))
    for i, (t, w) in enumerate((("new Shape(...)", "the class is unfinished"), ("abstract + final", "must be overridden and must not be"), ("abstract + private", "the child doesn't see it"), ("abstract + static", "belongs to no object"), ("child without area()", "unless it is abstract too"))): d.box(f"n{i}", 530, 105 + i * 38, 425, 32, f"✕  {t}:  {w}", **P(BADBOX) | dict(size=13))
    d.write(OUT)

    d = Diagram("template-method", "Template Method: the parent fixes the order", W, 410, "export() is final. The children decide only what happens inside the steps.")
    d.group("p", "panel", 25, 75, 300, 300, "ReportExport.export()  final")
    for i, (t, s, k) in enumerate((("open()", "hook, empty", "grey"), ("writeRow(r)", "abstract, for each row", "abstract"), ("close()", "hook, empty", "grey"))):
        y = 112 + i * 88; chip(d, f"s{i}", 60, y, 230, 58, f"{t}\n{s}", k, 13)
        if i: arr(d, (175, y - 30), (175, y - 2))
    for j, (n, r, k) in enumerate((("CsvExport", ("–  uses the empty hook", "Asha,91", "–  uses the empty hook"), "sub"), ("HtmlExport", ("<ul>", "<li>Asha 91</li>", "</ul>"), "class"))):
        x = 400 + j * 290; chip(d, f"c{j}", x, 75, 270, 30, n, k, 14)
        for i, t in enumerate(r): empty = t[0] == "–"; d.box(f"c{j}{i}", x, 112 + i * 88, 270, 58, t, **dict(STEP, header=False, mono=not empty, size=12 if empty else 13, dashed=empty)); d.line([(290, 141 + i * 88), (398, 141 + i * 88)], color="#CBD5E1", dashed=True)
    d.note(680, 362, "Hollywood Principle: \"Don't call us, we'll call you.\"  The parent calls the child.", size=12, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("interface-contract", "An interface is like a wall socket", W, 380, "Both sides know only the standard. New devices fit without changing the socket.")
    uml(d, "p", 30, 160, 200, "Player", (), ["+ start(Playable p)"]); uml(d, "i", 385, 145, 230, "Playable", (), ["+ play()", "+ seconds() : int"], "interface"); d.line([(230, 190), (385, 190)], head="uses", dashed=True); d.note(307, 180, "uses", size=12, anchor="middle")
    for i, (n, k) in enumerate((("Song", "sub"), ("Podcast", "sub"), ("RadioStation", "object"))): y = 80 + i * 90; uml(d, f"c{i}", 760, y, 210, n, (), ["+ play()", "+ seconds()"], k); d.line([(760, y + 33), (690, y + 33), (690, 190)], dashed=True)
    d.line([(690, 190), (615, 190)], head="inherit", dashed=True); d.note(655, 180, "implements", size=12, anchor="middle"); d.note(865, 366, "added next year", size=11, color="#854D0E", anchor="middle")
    d.note(130, 255, "doesn't know a single\nclass on the right", size=12, color="#166534", weight="bold", anchor="middle"); d.note(500, 280, "The contract:\nwho signs it must keep it", size=12, color="#9A3412", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("multiple-interfaces", "One parent, many abilities", W, 380, "Solid line: extends (is a). Dashed line: implements (can do).")
    uml(d, "f", 60, 90, 220, "Flyer", (), ["+ move()"], "interface"); uml(d, "a", 390, 90, 220, "Animal", (), ["~ name()  {abstract}"], "abstract"); uml(d, "s", 720, 90, 220, "Swimmer", (), ["+ dive()"], "interface"); uml(d, "d", 290, 275, 200, "Duck", (), ["~ name()"], "sub"); uml(d, "p", 640, 275, 200, "Penguin", (), ["~ name()"], "sub")
    d.line([(420, 275), (420, 220), (470, 220), (470, 165)], head="inherit"); d.line([(690, 275), (690, 220), (530, 220), (530, 165)], head="inherit"); d.line([(320, 275), (320, 235), (170, 235), (170, 165)], head="inherit", dashed=True); d.line([(455, 275), (455, 248), (800, 248), (800, 165)], head="inherit", dashed=True); d.line([(790, 275), (790, 258), (865, 258), (865, 165)], head="inherit", dashed=True)
    d.note(500, 360, "The penguin has no line to Flyer, so nobody can ask it to fly.", size=12, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("interface-methods", "Four kinds of methods in an interface", W, 330, "Only the first kind is part of the contract that a class has to fulfil.")
    for i, (n, v, w, c, k) in enumerate((("abstract", "since the beginning", "no body\n\nEvery class must\nimplement it.", "void send(String t);", "interface"), ("default", "since Java 8", "has a body\n\nIs inherited and may\nbe overridden.", "default void\nsendUrgent(...) {…}", "sub"), ("static", "since Java 8", "has a body\n\nIs called on the interface\nand not inherited.", "Notifier.console()", "class"), ("private", "since Java 9", "has a body\n\nA helper for default\nmethods, invisible outside.", "private String\nmark(...) {…}", "grey"))):
        x = 30 + i * 238; chip(d, f"h{i}", x, 80, 226, 52, f"{n}\n{v}", k, 13); d.box(f"b{i}", x, 140, 226, 104, w, **C(STEP)); d.box(f"c{i}", x, 252, 226, 48, c, **CODE)
    d.write(OUT)

    d = Diagram("program-to-interface", "SignUp knows only the contract", W, 350, "The arrows from both sides point to the interface. That is why the parts can be exchanged.")
    uml(d, "s", 40, 130, 230, "SignUp", ["- mail : MailServer"], ["+ register(user)"]); uml(d, "i", 390, 130, 230, "MailServer", (), ["+ send(to, text)"], "interface"); d.line([(270, 170), (390, 170)], head="uses")
    for i, (n, t, k) in enumerate((("GmailServer", "used by customers", "sub"), ("FakeMail", "used in tests", "object"))): y = 95 + i * 110; uml(d, f"c{i}", 740, y, 220, n, (), ["+ send(to, text)"], k); d.note(850, y + 82, t, size=12, anchor="middle"); d.line([(740, y + 30), (690, y + 30), (690, 168)], dashed=True)
    d.line([(690, 168), (620, 168)], head="inherit", dashed=True); d.box("n", 40, 255, 580, 62, "Who chooses the implementation?\nNot SignUp. It gets the object in its constructor (dependency injection).", **WARN); d.write(OUT)

    d = Diagram("abstract-or-interface", "Interface, abstract class or both?", W, 420, "Answer the questions from left to right and stop at the first yes.")
    q = (("Do unrelated classes\nshare this ability?", "Interface\nChargeable, Comparable", "interface"), ("Does the class already\nhave a parent?", "Interface\nthe only place is taken", "interface"), ("Do they share fields, or a\nprocedure with fixed steps?", "Abstract class\nShape, ReportExport", "abstract"), ("Not sure?", "Interface\neasier to extend later", "interface"))
    for i, (a, b, k) in enumerate(q):
        x = 30 + i * 240; d.box(f"q{i}", x, 95, 210, 66, a, **C(P(STEP)) | dict(size=13)); chip(d, f"a{i}", x, 225, 210, 60, b, k, 13); arr(d, (x + 105, 161), (x + 105, 223), GOOD); d.note(x + 113, 196, "yes", size=12, color=GOOD, weight="bold")
        if i: arr(d, (x - 30, 128), (x - 2, 128), GREY); d.note(x - 16, 118, "no", size=12, anchor="middle")
    d.box("n", 30, 320, 930, 62, "Often the best answer: both\nThe interface is the type that everybody uses. An abstract class offers a comfortable start to those who implement it.", **C(OKBOX)); d.write(OUT)

    d = Diagram("skeleton-implementation", "Interface plus skeleton in the Java library", W, 390, "Everybody uses List. AbstractList saves work for those who write a list.")
    chip(d, "u", 40, 105, 190, 60, "Your code\nList<String> names", "grey"); uml(d, "l", 385, 85, 230, "List", (), ["+ add, get, size, …"], "interface"); d.line([(230, 125), (385, 125)], head="uses", dashed=True); uml(d, "a", 385, 210, 230, "AbstractList", (), ["contains, iterator, …"], "abstract"); d.line([(500, 210), (500, 160)], head="inherit", dashed=True)
    uml(d, "x", 250, 325, 210, "ArrayList", (), (), "sub"); uml(d, "m", 540, 325, 210, "your own list", (), (), "object"); inherit(d, (500, 285), 305, [(355, 325), (645, 325)]); uml(d, "o", 780, 210, 190, "ListWithParent", (), (), "sub"); d.line([(875, 210), (875, 125), (615, 125)], head="inherit", dashed=True)
    d.note(875, 262, "has another parent, so it\nimplements List directly", size=12, anchor="middle"); d.note(205, 245, "needs only get() and size()\nand gets the rest for free", size=12, anchor="middle"); d.write(OUT)


def build(root):
    introduction(root / "Introduction" / "diagrams")
    encapsulation(root / "Encapsulation and Abstraction" / "diagrams")
    abstraction(root / "Encapsulation and Abstraction" / "diagrams")
