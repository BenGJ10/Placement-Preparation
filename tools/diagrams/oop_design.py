"""Diagrams for OOPs: Object Relationships, Design."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "OOPs"
W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))


def relationships(OUT):
    d = Diagram("relationships-overview", "How closely are two objects connected?", W, 340, "From a short contact to an inseparable part.")
    for i, (n, a, b, h, dash, t, k) in enumerate((("Dependency", "Invoice", "Printer", "uses", True, "used in one method,\nthen forgotten", "grey"), ("Association", "Doctor", "Patient", None, False, "know each other,\nboth independent", "class"), ("Aggregation", "Team", "Player", "aggregate", False, "has a, but the parts\ncan live alone", "object"), ("Composition", "House", "Room", "compose", False, "consists of; the parts\ndie with the whole", "sub"))):
        x = 25 + i * 240; d.group(f"g{i}", "plain", x, 75, 230, 195, n); chip(d, f"a{i}", x + 10, 115, 74, 44, a, k, 13); chip(d, f"b{i}", x + 146, 115, 74, 44, b, k, 13)
        d.line([(x + 84, 137), (x + 146, 137)] if h in (None, "uses") else [(x + 146, 137), (x + 84, 137)], head=h, dashed=dash, width=1.8); d.box(f"t{i}", x + 10, 185, 210, 66, t, **C(P(STEP)))
    d.line([(60, 300), (940, 300)], color=HOT, width=2.4, arrow=True); d.note(60, 322, "loose", size=13, color="#9A3412", weight="bold"); d.note(880, 322, "close", size=13, color="#9A3412", weight="bold", anchor="end"); d.write(OUT)

    d = Diagram("aggregation-vs-composition", "The whole disappears. What about the parts?", W, 360, "Left: the players find a new team. Right: a room without a house makes no sense.")
    d.group("l", "plain", 25, 75, 465, 250, "Aggregation: Team and Player"); d.group("r", "plain", 510, 75, 465, 250, "Composition: House and Room")
    chip(d, "t1", 50, 120, 120, 48, "Tigers\ndissolved", "grey", 13, dashed=True); chip(d, "t2", 345, 120, 120, 48, "Lions", "object", 14)
    for i, n in enumerate(("Ben", "Kiran")): chip(d, f"p{i}", 130 + i * 140, 225, 110, 42, n, "sub", 14)
    d.line([(165, 225), (118, 168)], head="aggregate", dashed=True, color="#94A3B8"); d.line([(305, 225), (135, 168)], head="aggregate", dashed=True, color="#94A3B8"); d.line([(200, 225), (370, 168)], head="aggregate", width=2); d.note(257, 302, "The parts were created outside and live on.", size=12, color="#166534", weight="bold", anchor="middle")
    chip(d, "h", 675, 120, 135, 48, "House\ngone", "grey", 13, dashed=True)
    for i, n in enumerate(("kitchen", "bedroom", "bath")): chip(d, f"r{i}", 545 + i * 140, 225, 115, 42, f"{n}  ✕", "grey", 13, dashed=True); d.line([(602 + i * 140, 225), (715 + i * 28, 168)], head="compose", color="#94A3B8", dashed=True)
    d.note(742, 302, "The parts were created inside and disappear too.", size=12, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("uml-class-box", "One class in UML", W, 330, "Three parts: name, fields, methods.")
    h = uml(d, "a", 340, 85, 330, "Account", ["- balance : double", "# owner : String", "~ count : int  {static}"], ["+ deposit(amount : double)", "+ getBalance() : double"], size=14)
    for y, t, c in ((102, "Name", "for an interface or abstract class\nwith «interface» or «abstract»"), (160, "Fields", "name : type"), (225, "Methods", "name(parameters) : return type")): d.note(60, y, t, size=15, color="#1E3A8A", weight="bold"); d.note(60, y + 18, c, size=12); d.line([(265, y), (336, y)], color="#94A3B8", arrow=True)
    d.box("s", 715, 85, 250, 160, "The signs\n\n+   public\n#   protected\n~   package (no keyword)\n−   private\n\nStatic members are underlined\nor marked with {static}.", **INFO); d.note(500, 295, "Leave out what isn't important for your question, for example simple getters.", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("uml-relationships", "Six lines are enough", W, 420, "The end of the line tells you what it means.")
    for i, (n, a, b, h, dash, j, t) in enumerate((("Inheritance", "Dog", "Animal", "inherit", False, "class Dog extends Animal", "a dog is an animal"), ("Implementation", "Song", "Playable", "inherit", True, "class Song implements Playable", "a song can be played"), ("Composition", "Room", "House", "compose", False, "rooms.add(new Room())", "a house consists of rooms"), ("Aggregation", "Player", "Team", "aggregate", False, "Team(List<Player> players)", "a team has players"), ("Association", "Doctor", "Patient", "uses", False, "private Patient patient;", "a doctor knows a patient"), ("Dependency", "Invoice", "Printer", "uses", True, "void printWith(Printer p)", "an invoice uses a printer"))):
        y = 82 + i * 52; d.note(40, y + 23, n, size=14, color="#0F172A", weight="bold"); chip(d, f"a{i}", 190, y, 100, 36, a, "sub", 13); chip(d, f"b{i}", 410, y, 100, 36, b, "interface" if i == 1 else "class", 13); d.line([(290, y + 18), (410, y + 18)], head=h, dashed=dash, width=1.8); d.box(f"c{i}", 540, y, 240, 36, j, **CODE); d.note(795, y + 23, t, size=12)
    d.write(OUT)

    d = Diagram("uml-order-example", "An online shop as a class diagram", W, 450, "Read it as a story: a customer places orders, an order consists of lines, each line knows a product.")
    uml(d, "c", 40, 95, 190, "Customer", ["- name"], ()); uml(d, "o", 385, 85, 230, "Order", ["- date"], ["+ add(product, n)", "+ checkout()"]); uml(d, "p", 770, 88, 200, "Payment", (), ["+ pay(amount)"], "interface")
    uml(d, "l", 385, 275, 230, "OrderLine", ["- quantity"], ["+ total()"]); uml(d, "r", 40, 278, 190, "Product", ["- name", "- price"], ()); uml(d, "u", 690, 275, 135, "UpiPayment", (), (), "sub"); uml(d, "k", 845, 275, 135, "CardPayment", (), (), "sub")
    d.line([(230, 125), (385, 125)], head="uses"); d.line([(500, 275), (500, 192)], head="compose"); d.line([(385, 310), (230, 310)], head="uses"); d.line([(615, 125), (770, 125)], head="uses"); inherit(d, (870, 163), 230, [(757, 275), (912, 275)], dashed=True)
    for x, y, t in ((240, 116, "1"), (365, 116, "*"), (512, 215, "1"), (512, 266, "1..*"), (365, 301, "*"), (240, 301, "1"), (627, 116, "*"), (752, 116, "1")): d.note(x, y, t, size=13, color=HOT, weight="bold")
    d.note(307, 142, "places", size=11, anchor="middle"); d.note(307, 327, "refers to", size=11, anchor="middle"); d.note(692, 142, "is paid with", size=11, anchor="middle")
    d.note(500, 400, "Filled diamond: without the order there are no lines. Interface: a new kind of payment can be added at any time.", size=12, color="#0F172A", anchor="middle"); d.write(OUT)

    d = Diagram("coupling-cohesion", "Low cohesion and high coupling, and the opposite", W, 400, "Colours show the subjects. Boxes are classes, lines are dependencies.")
    d.group("l", "secure", 25, 75, 465, 290, "Bad: everything mixed and tied together"); d.group("r", "plain", 510, 75, 465, 290, "Good: one subject per class, few connections")
    col = {"o": "class", "t": "sub", "m": "interface", "s": "abstract"}
    pos = [(60, 110), (290, 110), (60, 230), (290, 230)]
    for i, ((x, y), mix) in enumerate(zip(pos, ("otms", "msto", "smot", "tosm"))):
        d.group(f"L{i}", "plain", x, y, 160, 82, f"Class {i + 1}")
        for j, c in enumerate(mix): chip(d, f"l{i}{j}", x + 10 + j * 36, y + 35, 32, 32, "", col[c])
    for a, b in (((220, 140), (290, 140)), ((220, 280), (290, 280)), ((130, 192), (130, 230)), ((370, 192), (370, 230)), ((220, 185), (290, 240)), ((290, 185), (220, 240))): d.line([a, b], color=BAD, width=2)
    pos = [(545, 110), (775, 110), (545, 230), (775, 230)]
    for i, ((x, y), (n, c)) in enumerate(zip(pos, (("Order", "o"), ("Tax", "t"), ("Mailer", "m"), ("Storage", "s")))):
        d.group(f"R{i}", "plain", x, y, 160, 82, n)
        for j in range(4): chip(d, f"r{i}{j}", x + 10 + j * 36, y + 35, 32, 32, "", col[c])
    arr(d, (705, 150), (773, 150), GOOD); arr(d, (625, 192), (625, 228), GOOD); arr(d, (705, 185), (773, 240), GOOD)
    d.note(257, 345, "One change touches four classes", size=12, color="#991B1B", weight="bold", anchor="middle"); d.note(742, 345, "One change touches one class", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("coupling-levels", "How much does A know about B?", W, 310, "From left to right, the connection becomes looser.")
    steps(d, ((t, C(k)) for t, k in (("Reaches inside\n\nb.balance = 0\n\nno protection at all", BADBOX), ("Creates it itself\n\nnew MySqlStore()\n\ncan't be exchanged", BADBOX), ("Gets the class\n\nService(MySqlStore s)\n\ntied to one kind", WARN), ("Gets an interface\n\nService(Store s)\n\nany kind fits", OKBOX))), y=95, h=125)
    d.line([(40, 250), (960, 250)], color=GOOD, width=2.4, arrow=True); d.note(40, 273, "strong coupling", size=13, color="#991B1B", weight="bold"); d.note(945, 273, "loose coupling", size=13, color="#166534", weight="bold", anchor="end"); d.write(OUT)


def design(OUT):
    d = Diagram("solid-overview", "SOLID in one picture", W, 370, "Five questions about your classes.")
    for i, (l, n, q, a, k) in enumerate((("S", "Single\nResponsibility", "How many reasons\nare there to\nchange this class?", "one", "class"), ("O", "Open–Closed", "Must I edit old\ncode to add\nsomething new?", "no, add a class", "sub"), ("L", "Liskov\nSubstitution", "Can every child\nstand in for its\nparent?", "yes, always", "abstract"), ("I", "Interface\nSegregation", "Must a class write\nmethods that it\ndoesn't need?", "no, split it", "interface"), ("D", "Dependency\nInversion", "Does important\ncode depend on\ndetails?", "no, on interfaces", "object"))):
        x = 25 + i * 191; chip(d, f"l{i}", x, 78, 186, 58, l, k, 28); d.box(f"n{i}", x, 144, 186, 50, n, **C(P(STEP), size=14)); d.box(f"q{i}", x, 202, 186, 82, q, **C(P(INFO), size=13)); d.box(f"a{i}", x, 292, 186, 38, a, **C(OKBOX, size=13))
    d.write(OUT)

    d = Diagram("ocp-example", "A new discount without touching the checkout", W, 340, "Open for extension, closed for modification.")
    uml(d, "c", 50, 120, 230, "Checkout", (), ["+ pay(price, discount)"]); uml(d, "i", 400, 110, 220, "Discount", (), ["+ apply(price)"], "interface"); d.line([(280, 150), (400, 150)], head="uses", dashed=True)
    for i, (n, m, k) in enumerate((("StudentDiscount", "price × 0.8", "sub"), ("FestivalDiscount", "price × 0.7", "sub"), ("WelcomeDiscount", "new: price − 50", "object"))): uml(d, f"k{i}", 270 + i * 215, 245, 195, n, (), [m], k, tag="")
    inherit(d, (510, 185), 215, [(367, 245), (582, 245), (797, 245)], dashed=True); d.box("n1", 690, 105, 280, 78, "Closed\nCheckout and the old discounts have been\ntested and aren't opened again.", **OKBOX); d.note(165, 215, "never changes", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("lsp-square", "The square breaks a promise", W, 330, "test(): r.setWidth(5);  r.setHeight(4);  expects 5 × 4 = 20")
    d.group("l", "plain", 25, 75, 465, 220, "new Rectangle()"); d.group("r", "secure", 510, 75, 465, 220, "new Square()")
    f = dict(fill="#DCFCE7", stroke="#22C55E", color="#14532D", header=True, size=13); b = dict(fill="#FEE2E2", stroke="#EF4444", color="#991B1B", header=True, size=13)
    d.box("a1", 60, 130, 125, 50, "5 × 2", **f); d.box("a2", 280, 118, 125, 100, "5 × 4 = 20", **f); arr(d, (187, 155), (278, 160)); d.note(232, 145, "setHeight(4)", size=11, anchor="middle")
    d.box("b1", 545, 112, 125, 125, "5 × 5", **b); d.box("b2", 780, 125, 100, 100, "4 × 4 = 16", **b); arr(d, (672, 175), (778, 175)); d.note(725, 163, "setHeight(4)", size=11, anchor="middle")
    d.note(257, 265, "The width stays 5, as promised.  ✓", size=13, color="#166534", weight="bold", anchor="middle"); d.note(742, 270, "The width has changed too. Nobody expected that.  ✕", size=13, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("dip-arrows", "The arrow turns around", W, 380, "Important code on top, technical details at the bottom.")
    d.group("l", "secure", 25, 75, 465, 270, "Before: the service depends on a detail"); d.group("r", "plain", 510, 75, 465, 270, "After: the detail depends on the service's interface")
    chip(d, "s1", 150, 115, 215, 54, "OrderService\nbusiness logic", "class", 14); chip(d, "g1", 150, 260, 215, 54, "GmailClient\ntechnical detail", "grey", 14); d.line([(257, 169), (257, 260)], head="uses", color=BAD, width=2.4); d.note(272, 218, "depends on", size=12)
    chip(d, "s2", 530, 115, 190, 54, "OrderService\nbusiness logic", "class", 14); chip(d, "i2", 770, 115, 185, 54, "Notifier\n«interface»", "interface", 14); d.line([(720, 142), (770, 142)], head="uses"); chip(d, "g2", 640, 260, 150, 54, "GmailNotifier", "sub", 14); chip(d, "g3", 805, 260, 150, 54, "SmsNotifier", "sub", 14)
    inherit(d, (862, 169), 215, [(715, 260), (880, 260)], dashed=True); d.note(600, 235, "The arrow now\npoints upwards", size=13, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("hash-lookup", "contains() in a HashSet", W, 390, "Two steps: hashCode() finds the bucket, equals() finds the object in it.")
    chip(d, "q", 30, 165, 170, 60, "Wanted\nnew Seat(5, 12)", "class", 14); chip(d, "h", 250, 165, 150, 60, "hashCode()\n→ bucket 2", "interface", 14); arr(d, (200, 195), (248, 195))
    for i in range(5): chip(d, f"b{i}", 470, 82 + i * 54, 90, 44, f"bucket {i}", "object" if i == 2 else "grey", 12)
    chip(d, "o1", 600, 190, 130, 44, "Seat(1, 3)", "grey", 13); chip(d, "o2", 760, 190, 130, 44, "Seat(5, 12)", "sub", 13); chip(d, "o3", 600, 298, 130, 44, "Seat(8, 1)", "grey", 13); arr(d, (400, 195), (468, 210)); arr(d, (560, 212), (598, 212), GREY); arr(d, (730, 212), (758, 212), GREY); arr(d, (560, 320), (598, 320), GREY)
    d.note(665, 180, "equals? no", size=12, anchor="middle"); d.note(825, 180, "equals? yes ✓", size=12, color=GOOD, weight="bold", anchor="middle"); d.note(845, 100, "The other buckets are\nnot looked at at all.\nThat makes it fast.", size=12, anchor="middle")
    d.box("n", 30, 265, 400, 72, "Without your own hashCode()\nthe new Seat gets another number and lands in bucket 4.\nequals() is never asked: \"not found\".", **BADBOX); d.write(OUT)

    d = Diagram("mutable-key", "The key that changed", W, 300, "tag.text = \"kotlin\" after the tag was added as \"java\".")
    for i, t in enumerate(("bucket of \"java\"", "bucket of \"kotlin\"")): chip(d, f"b{i}", 380, 105 + i * 90, 190, 50, t, "object" if i else "grey", 14)
    chip(d, "o", 660, 105, 240, 50, "Tag\ntext = \"kotlin\"", "sub", 13); arr(d, (570, 130), (658, 130), GREY); d.box("e", 660, 195, 240, 50, "empty", **C(P(STEP, dashed=True), size=14)); arr(d, (570, 220), (658, 220), GREY)
    chip(d, "q", 60, 160, 210, 60, "contains(tag)\nhash of \"kotlin\"", "class", 14); arr(d, (270, 195), (378, 220), HOT, 2.6); d.note(500, 280, "The object is in the set, but the search goes to the wrong bucket. So use immutable keys.", size=12, color="#991B1B", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("fragile-base-class", "Why is every element counted twice?", W, 370, "set.addAll(List.of(\"a\", \"b\", \"c\")) on a CountingSet")
    d.group("t", "plain", 25, 75, 950, 100, "CountingSet (child)"); d.group("b", "plain", 25, 215, 950, 100, "HashSet (parent)")
    chip(d, "a", 60, 107, 250, 52, "① addAll()\nadded += 3", "interface", 14); chip(d, "c", 690, 107, 250, 52, "③ add()  × 3\nadded += 1", "interface", 14); chip(d, "p", 60, 245, 250, 52, "② super.addAll()\ncalls add() for each element", "class", 13); chip(d, "q", 690, 245, 250, 52, "④ super.add()\nstores the element", "class", 13)
    arr(d, (185, 159), (185, 243)); d.line([(310, 271), (500, 271), (500, 133), (688, 133)], color=BAD, width=2.6, arrow=True); arr(d, (815, 159), (815, 243)); d.note(512, 200, "dynamic dispatch leads back to the child!", size=13, color="#991B1B", weight="bold")
    d.note(500, 345, "3 + 3 = 6. Whether addAll() uses add() is an inner detail of HashSet, and the child depends on it.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("class-explosion", "Coffee with extras", W, 400, "Three extras: 8 classes with inheritance, 4 with composition. With five extras it would be 32 and 6.")
    d.group("l", "secure", 25, 75, 465, 290, "Inheritance: one class per combination"); d.group("r", "plain", 510, 75, 465, 290, "Composition: every extra wraps a drink")
    chip(d, "c", 195, 108, 125, 36, "Coffee", "class", 13)
    for i, n in enumerate(("Milk", "Sugar", "Cream", "MilkSugar", "MilkCream", "SugarCream", "MilkSugarCream")): x, y = (45 + i * 145, 185) if i < 3 else (45 + (i - 3) * 145, 245) if i < 6 else (135, 305); w = 135 if i < 6 else 245; chip(d, f"l{i}", x, y, w, 40, n + "Coffee", "grey", 11)
    inherit(d, (257, 144), 168, [(112, 185), (257, 185), (402, 185)])
    for i, (n, k, p) in enumerate((("Sugar", "object", "+5"), ("Milk", "interface", "+20"), ("Coffee", "sub", "100"))): d.box(f"w{i}", 540 + i * 45, 115 + i * 32, 300 - i * 60, 190 - i * 58, "", **P({"fill": ("#FEF9C3", "#FFEDD5", "#DCFCE7")[i], "stroke": ("#EAB308", "#F97316", "#22C55E")[i], "color": "#0F172A"})); d.note(550 + i * 45, 134 + i * 32, f"{n}  {p}", size=13, color="#0F172A", weight="bold")
    d.note(690, 330, "price() = 5 + 20 + 100 = 125", size=13, color="#166534", weight="bold", anchor="middle"); d.note(905, 170, "new Sugar(\n new Milk(\n  new Coffee()))", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("pattern-map", "The most important design patterns", W, 350, "Large: the ones you should be able to explain. Small: worth knowing by name.")
    for i, (n, q, a, b, k) in enumerate((("Creational", "How are objects created?", "Singleton\nFactory\nBuilder", "Abstract Factory, Prototype", "class"), ("Structural", "How are objects combined?", "Decorator", "Adapter, Facade, Proxy, Composite", "sub"), ("Behavioural", "How do objects work together?", "Strategy\nObserver\nTemplate Method", "State, Command, Iterator, Visitor", "interface"))):
        x = 30 + i * 320; chip(d, f"h{i}", x, 80, 300, 50, f"{n}\n{q}", k, 14); d.box(f"a{i}", x, 138, 300, 100, a, **C(P(STEP), size=16)); d.box(f"b{i}", x, 246, 300, 54, b, **C(P(INFO), size=12))
    d.write(OUT)

    d = Diagram("strategy-pattern", "Strategy: the behaviour is a part that can be exchanged", W, 330, "nav.use(scenic) changes the behaviour while the program is running.")
    uml(d, "n", 60, 120, 240, "Navigator", ["- route : Route"], ["+ use(route)", "+ go(a, b)"]); uml(d, "r", 430, 115, 220, "Route", (), ["+ plan(a, b)"], "interface"); d.line([(430, 155), (300, 155)], head="aggregate")
    for i, (n, k) in enumerate((("FastestRoute", "sub"), ("ScenicRoute", "sub"), ("CheapestRoute", "object"))): uml(d, f"k{i}", 330 + i * 215, 255, 195, n, (), (), k, tag="")
    inherit(d, (540, 190), 225, [(427, 255), (642, 255), (857, 255)], dashed=True); d.box("b", 710, 110, 260, 82, "Without the pattern\nif (mode.equals(\"FAST\")) …\nelse if (mode.equals(\"SCENIC\")) …", **BADBOX); d.write(OUT)

    d = Diagram("observer-pattern", "Observer: one event, many listeners", W, 340, "The channel knows only the interface Subscriber, not the people behind it.")
    chip(d, "c", 60, 145, 220, 80, "Channel\nlist of subscribers", "class", 15); d.note(170, 125, "upload(\"OOP in Java\")", size=13, color=HOT, weight="bold", anchor="middle")
    for i, (n, t, k) in enumerate((("Asha", "watches it", "sub"), ("Ben", "saves it for later", "sub"), ("Search index", "adds the title", "abstract"))): chip(d, f"s{i}", 560, 85 + i * 78, 210, 56, f"{n}\n{t}", k, 13); arr(d, (280, 185), (558, 113 + i * 78)); 
    d.note(410, 118, "onVideo(title)", size=12, anchor="middle"); d.box("n", 800, 100, 175, 170, "New listeners\n\nsubscribe() is\nenough. The code\nof Channel stays\nas it is.", **OKBOX); d.write(OUT)

    d = Diagram("lld-steps", "Six steps for a design interview", W, 290, "A plan for 45 minutes. The first step is the one that most people skip.")
    for i, (n, t, m, k) in enumerate((("Clarify", "ask questions,\nset limits", "5 min", HOT), ("Classes", "nouns, and who\nknows what", "5 min", BLUE), ("Diagram", "relationships,\nnumbers", "10 min", BLUE), ("Variation", "interfaces where\nit may change", "5 min", BLUE), ("Code", "the most important\nclasses", "15 min", BLUE), ("Story", "play through\none case", "5 min", GOOD))):
        x = 25 + i * 160; d.box(f"b{i}", x, 90, 145, 110, f"{i + 1}  {n}\n\n{t}", fill="#FFFFFF", stroke=k, color="#0F172A", header=True, size=13); d.note(x + 72, 222, m, size=13, color=k, weight="bold", anchor="middle")
        if i: arr(d, (x - 14, 145), (x - 1, 145), GREY)
    d.note(500, 262, "Think aloud. The interviewer judges the way, not only the result.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("parking-class-diagram", "Parking lot: the classes", W, 520, "Two interfaces show where changes are expected.")
    uml(d, "l", 370, 85, 260, "ParkingLot", ["- floors, open tickets"], ["+ enter(vehicle, time)", "+ leave(number, payment, time)"], size=11); uml(d, "f", 60, 95, 200, "Floor", ["- spots"], ["+ findSpot(vehicle)"], size=11); uml(d, "s", 60, 280, 200, "Spot", ["- id, size", "- parked : Vehicle"], ["+ fits(vehicle)", "+ park(), release()"], size=11); uml(d, "t", 370, 280, 260, "Ticket", ["number, entry", "vehicle, spot"], (), "object", tag="«record»", size=11); uml(d, "v", 370, 430, 260, "Vehicle", ["plate, type"], (), "object", tag="«record»", size=11)
    uml(d, "p", 740, 85, 220, "Pricing", (), ["+ fee(ticket, exit)"], "interface", size=11); uml(d, "h", 720, 215, 125, "Hourly", (), (), "sub", size=11); uml(d, "w", 855, 215, 125, "Weekend", (), (), "sub", size=11); uml(d, "y", 740, 300, 220, "Payment", (), ["+ pay(amount)"], "interface", size=11); uml(d, "u", 720, 430, 125, "Upi", (), (), "sub", size=11); uml(d, "k", 855, 430, 125, "Cash", (), (), "sub", size=11)
    d.line([(260, 130), (370, 130)], head="compose"); d.line([(160, 280), (160, 184)], head="compose"); d.line([(500, 194), (500, 280)], head="uses"); d.line([(500, 370), (500, 430)], head="uses"); d.line([(370, 325), (260, 325)], head="uses"); d.line([(215, 389), (215, 455), (370, 455)], head="uses"); d.line([(630, 120), (740, 120)], head="uses"); d.line([(630, 170), (685, 170), (685, 335), (740, 335)], head="uses", dashed=True)
    inherit(d, (850, 159), 188, [(782, 215), (917, 215)], dashed=True); inherit(d, (850, 374), 402, [(782, 430), (917, 430)], dashed=True)
    for x, y, t in ((345, 120, "1"), (268, 120, "1..*"), (168, 205, "1"), (168, 272, "1..*"), (222, 440, "0..1")): d.note(x, y, t, size=12, color=HOT, weight="bold")
    d.write(OUT)

    d = Diagram("parking-sequence", "Asha parks and leaves again", W, 540, "Each object does its own part. ParkingLot only coordinates.")
    a = [(100, "Asha", layer("phy")), (300, "ParkingLot", layer("app")), (500, "Floor", layer("app")), (690, "Spot G2", layer("net")), (880, "Pricing", layer("dl"))]
    end = sequence(d, a, [(0, 1, "enter(car, 9:00)", BLUE), (1, 2, "findSpot(car)", BLUE), (2, 1, "G2", GREY, True), (1, 3, "park(car)", BLUE), (1, 0, "ticket 1", GREY, True), (0, 1, "leave(1, UPI, 11:10)", HOT), (1, 4, "fee(ticket, 11:10)", HOT), (4, 1, "3 hours × 50 = 150", GREY, True), (1, 3, "release()", HOT), (1, 0, "true: the barrier opens", GREY, True)], top=80, step=36, width=140)
    d.write(OUT)


def build(root):
    relationships(root / "Object Relationships" / "diagrams")
    design(root / "Design" / "diagrams")
