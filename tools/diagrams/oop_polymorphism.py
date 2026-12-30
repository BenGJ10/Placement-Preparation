"""Diagrams for OOPs/Polymorphism."""
from gen import Diagram
from kit import *
from kit import _UML

SUBJECT_DIR = "OOPs"
W = 1000


def overriding(OUT):
    d = Diagram("overriding-class-diagram", "One parent, three versions of pay()", W, 470, "Hollow triangle = \"is a\". A child redefines only what is different for it and inherits the rest.")
    h = uml(d, "p", 350, 80, 300, "Payment", ["# amount : double"], ["+ fee() : double        → 0", "+ pay()", "+ printBill()"])
    y = 300
    uml(d, "u", 30, y, 280, "UpiPayment", (), ["+ pay()      overridden"], "sub")
    uml(d, "c", 360, y, 280, "CardPayment", (), ["+ fee()      overridden: 2%", "+ pay()      overridden", "+ saveCard() new"], "sub")
    uml(d, "o", 690, y, 280, "CashOnDelivery", (), ["+ fee()      overridden: 40", "+ pay()      overridden"], "sub")
    inherit(d, (500, 80 + h), 262, [(170, y), (500, y), (830, y)])
    d.note(500, 432, "UpiPayment doesn't mention fee(), so it uses the inherited one and returns 0. printBill() is written once and works for all three.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("if-else-vs-overriding", "A new payment method arrives: what do you have to change?", W, 440, "Without overriding, every place that asks \"which type is it?\" must be edited. With overriding, you add one class.")
    d.group("l", "secure", 25, 75, 465, 335, "Without overriding"); d.group("r", "plain", 510, 75, 465, 335, "With overriding")
    d.box("c1", 45, 108, 425, 128, 'void pay(String type, double amount) {\n    if (type.equals("UPI"))       { ... }\n    else if (type.equals("CARD")) { ... }\n    else if (type.equals("COD"))  { ... }\n    else if (type.equals("WALLET")) { ... }  // edit!\n}', **CODE)
    for i, t in enumerate(("fee()\nedit", "refund()\nedit", "receipt()\nedit", "report()\nedit")):
        d.box(f"e{i}", 45 + i * 108, 252, 101, 48, t, **dict(BADBOX, align="center"))
    d.box("n1", 45, 316, 425, 78, "The same chain is repeated in every method\nForget one of them and the bug appears at run time.\nCode that already worked has to be opened and tested again.", **WARN)
    d.box("c2", 530, 108, 425, 62, "for (Payment p : cart)\n    p.pay();                      // never changes", **CODE)
    for i, (t, k) in enumerate((("Upi", "sub"), ("Card", "sub"), ("COD", "sub"), ("Wallet\nnew", "object"))):
        f, s, c = _UML[k]
        d.box(f"k{i}", 530 + i * 108, 254, 101, 48, t, fill=f, stroke=s, color=c, header=True, size=13, dashed=k == "object")
        d.line([(580 + i * 108, 254), (580 + i * 108, 238), (742, 238)])
    d.box("pp", 672, 182, 140, 34, "Payment", **dict(BLUEBOX, align="center", size=13)); d.line([(742, 238), (742, 216)], head="inherit")
    d.box("n2", 530, 316, 425, 78, "Add one class, touch nothing else\nEverything about wallets is in one file.\nThis is the Open–Closed Principle: open to extension, closed to change.", **OKBOX)
    d.write(OUT)

    d = Diagram("two-decisions", "p.fee(): two decisions at two different times", W, 400, "Payment p = new CardPayment(1000);   The reference has type Payment, the object has type CardPayment.")
    d.box("a", 30, 85, 455, 175, "① Compile time: the compiler looks at the REFERENCE type\n\nIs there a method fee() that fits in Payment?\n\n   p.fee()         yes: fee() without parameters is noted\n   p.saveCard()    no: \"cannot find symbol\"\n\nDecides: is the call allowed, and which signature is it?", **BLUEBOX)
    d.box("b", 515, 85, 455, 175, "② Run time: the JVM looks at the OBJECT\n\nWhich class was used with new? CardPayment.\nDoes it have its own fee()? Yes, so run that one.\nIf not, look in the parent, then in its parent, and so on.\n\nDecides: which body is executed?", **OKBOX)
    d.line([(485, 172), (513, 172)], width=2.4, color=HOT, arrow=True)
    d.box("r", 30, 280, 940, 46, "Result: 1000 × 2% = 20.0, although the variable is declared as Payment", fill="#FFF7ED", stroke="#FB923C", color="#9A3412", header=True, size=14)
    d.note(500, 358, "Remember: the reference decides WHAT you may call. The object decides HOW it is done.", size=14, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("dispatch-in-memory", "What happens in memory when you call p.pay()", W, 490, "Two variables of the same type, two different objects. Each object knows its class.")
    d.group("s", "plain", 25, 80, 195, 345, "Stack: main()"); d.group("h", "region", 245, 80, 285, 345, "Heap: objects"); d.group("m", "panel", 555, 80, 420, 345, "Method tables, one per class")
    d.box("p1", 45, 130, 155, 50, "p1\ntype: Payment", **STEP); d.box("p2", 45, 300, 155, 50, "p2\ntype: Payment", **STEP)
    uml(d, "o1", 280, 115, 215, "a CardPayment object", ["class  = CardPayment", "amount = 1000.0"], (), "object"); uml(d, "o2", 280, 285, 215, "a UpiPayment object", ["class  = UpiPayment", "amount = 500.0"], (), "object")
    uml(d, "t1", 600, 110, 345, "CardPayment", ["fee()       → CardPayment.fee", "pay()       → CardPayment.pay", "printBill() → Payment.printBill"], (), "sub")
    uml(d, "t2", 600, 280, 345, "UpiPayment", ["fee()       → Payment.fee", "pay()       → UpiPayment.pay", "printBill() → Payment.printBill"], (), "sub")
    for a, b in (((200, 155), (278, 155)), ((200, 325), (278, 325)), ((495, 160), (598, 160)), ((495, 330), (598, 330))): d.line([a, b], color=HOT, width=2, arrow=True)
    d.note(239, 146, "①", size=15, color=HOT, weight="bold", anchor="middle"); d.note(546, 151, "②", size=15, color=HOT, weight="bold", anchor="middle"); d.note(962, 176, "③", size=15, color=HOT, weight="bold", anchor="middle")
    d.note(500, 455, "① follow the reference   ② ask the object for its class   ③ take the entry for pay() and run it. Inherited methods point to the parent's code.", size=12, color="#334155", anchor="middle")
    d.write(OUT)

    d = Diagram("overriding-rules", "The child may promise more, never less", W, 480, "Everyone who works with a Payment must be able to work with any child of it. All three rules follow from this.")
    P = lambda i: 25 + i * 322
    for i, n in enumerate(("Access: same or wider", "Return type: same or a subtype", "Checked exceptions: same, fewer or none")): d.group(f"g{i}", "plain", P(i), 75, 306, 330, n)
    for k, n in enumerate(("public", "protected", "package (no keyword)", "private: can't be overridden")):
        f, s, c = (_UML["sub"], _UML["class"], _UML["interface"], _UML["grey"])[k]
        d.box(f"a{k}", P(0) + 45, 112 + k * 46, 215, 34, n, fill=f, stroke=s, color=c, header=True, size=12)
    d.line([(P(0) + 24, 245), (P(0) + 24, 116)], color=GOOD, width=2.6, arrow=True); d.line([(P(0) + 282, 116), (P(0) + 282, 245)], color=BAD, width=2.6, arrow=True)
    d.note(P(0) + 24, 262, "ok", size=12, color=GOOD, weight="bold", anchor="middle"); d.note(P(0) + 282, 262, "no", size=12, color=BAD, weight="bold", anchor="middle")
    d.box("b0", P(1) + 20, 112, 266, 40, "Parent:  Shape copy()", **dict(BLUEBOX, align="center")); d.box("b1", P(1) + 20, 164, 266, 40, "✓  Circle copy()    a Circle is a Shape", **dict(OKBOX, align="center", header=False)); d.box("b2", P(1) + 20, 212, 266, 40, "✕  Object copy()    not always a Shape", **dict(BADBOX, align="center", header=False)); d.box("b3", P(1) + 20, 260, 266, 40, "✕  int → long    primitives must match", **dict(BADBOX, align="center", header=False))
    d.box("c0", P(2) + 20, 112, 266, 40, "Parent:  read() throws IOException", **dict(BLUEBOX, align="center")); d.box("c1", P(2) + 20, 164, 266, 40, "✓  throws FileNotFoundException, or nothing", **dict(OKBOX, align="center", header=False, size=11)); d.box("c2", P(2) + 20, 212, 266, 40, "✕  throws Exception    wider", **dict(BADBOX, align="center", header=False)); d.box("c3", P(2) + 20, 260, 266, 40, "✓  unchecked ones are always allowed", **dict(OKBOX, align="center", header=False))
    for i, t in enumerate(("Why? Code that may call pay() on a\nPayment must not find it locked when\nthe object is a child.", "Why? The caller stores the result in\na Shape variable. Called covariant\nreturn type.", "Why? The caller has a catch block for\nIOException only. A bigger surprise\nwould go uncaught.")): d.box(f"w{i}", P(i) + 14, 322, 278, 70, t, **dict(WARN, header=False))
    d.note(500, 438, "Name and parameters must be exactly the same. Otherwise it is a new method (overloading), and @Override reports it.", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("who-decides", "Which one do you get? Parent p = new Child();", W, 400, "Only instance methods that can be overridden are chosen by the object. Everything else follows the declared type.")
    x = [30, 235, 420, 640]; w = [200, 180, 215, 330]
    head = dict(fill="#0F172A", stroke="#0F172A", color="#FFFFFF", header=True, size=13)
    for i, t in enumerate(("Member", "Call", "Who decides?", "Output")): d.box(f"h{i}", x[i], 80, w[i], 36, t, **head)
    rows = (("Instance method", "p.show()", "the object", "Child show", 1), ("Field", "p.name", "the reference", "Parent field     (field hiding)", 0), ("Static method", "p.info()", "the reference", "Parent static    (method hiding)", 0), ("Private method", "secret()", "the class that calls it", "Parent private   (two separate methods)", 0))
    for r, (a, b, c, o, ok) in enumerate(rows):
        y = 124 + r * 50; st = OKBOX if ok else WARN
        for i, t in enumerate((a, b, c, o)): d.box(f"r{r}{i}", x[i], y, w[i], 42, t, **dict(st, align="center" if i != 3 else "left", header=i in (0, 2), mono=i in (1, 3), size=12))
    d.box("f", 30, 332, 940, 40, "final methods can't be overridden at all, and constructors aren't inherited, so they can't be overridden either.", **dict(INFO, header=False, align="center", size=13))
    d.write(OUT)

    d = Diagram("constructor-trap", "Why does it print \"Title: null\"?", W, 340, "new SalesReport() with a parent constructor that calls the overridden method print().")
    st = (("①", "new SalesReport()", "Memory is reserved.\ntitle = null (default)", INFO), ("②", "Report() runs first", "The parent constructor\ncalls print()", BLUEBOX), ("③", "SalesReport.print()", "The object is a SalesReport,\nso the child's version runs.\ntitle is still null!", BADBOX), ("④", "title = \"Sales 2026\"", "Only now are the child's\nfields set. Too late.", OKBOX))
    for i, (n, a, b, k) in enumerate(st):
        d.box(f"s{i}", 30 + i * 240, 105, 215, 125, f"{n}  {a}\n\n{b}", **k)
        if i: d.line([(30 + i * 240 - 25, 167), (28 + i * 240, 167)], color=HOT, width=2.4, arrow=True)
    d.box("r", 30, 255, 935, 46, "Rule: in a constructor, call only private, static or final methods.", **dict(WARN, align="center", size=14))
    d.write(OUT)



def polymorphism(OUT):
    C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
    d = Diagram("polymorphism-kinds", "Two kinds of polymorphism", W, 390, "The same name each time. The difference is who chooses, and when.")
    chip(d, "p", 380, 78, 240, 44, "Polymorphism", "grey", 16); d.line([(440, 122), (440, 142), (257, 142), (257, 160)], arrow=True); d.line([(560, 122), (560, 142), (742, 142), (742, 160)], arrow=True)
    chip(d, "a", 57, 162, 400, 48, "Overloading\ncompile time, early binding", "class", 14); chip(d, "b", 542, 162, 400, 48, "Overriding\nrun time, late binding", "sub", 14)
    d.box("a1", 57, 220, 400, 70, "print(int n)\nprint(String s)\nprint(String s, int copies)", **CODE); d.box("b1", 542, 220, 400, 70, "Payment.pay()\n  UpiPayment.pay()\n  CardPayment.pay()", **CODE)
    d.box("a2", 57, 300, 400, 58, "The compiler chooses\nby the arguments: print(\"hello\") → print(String)", **BLUEBOX); d.box("b2", 542, 300, 400, 58, "The JVM chooses\nby the object: p.pay() → CardPayment.pay()", **OKBOX); d.write(OUT)

    d = Diagram("polymorphic-call", "The caller knows only the common type", W, 370, "total += e.salary();   The same line works for every kind of employee.")
    chip(d, "c", 40, 165, 210, 66, "Payroll\nList<Employee>", "grey", 14); h = uml(d, "e", 390, 85, 220, "Employee", (), ["+ salary() {abstract}"], "abstract"); d.line([(250, 185), (320, 185), (320, 120), (390, 120)], head="uses", dashed=True)
    for i, (n, m, k) in enumerate((("FullTime", "return base", "sub"), ("Hourly", "return hours × rate", "sub"), ("Intern", "return 10000", "sub"), ("Freelancer", "added later", "object"))): uml(d, f"k{i}", 285 + i * 178, 255, 166, n, (), [m], k, tag="", size=11)
    inherit(d, (500, 85 + h), 222, [(368 + i * 178, 255) for i in range(4)])
    d.box("n", 690, 90, 280, 78, "A new kind of employee\nPayroll doesn't change. If salary() is\nmissing, the compiler says so.", **OKBOX); d.note(145, 262, "knows none of the\nclasses on the right", size=12, color="#166534", weight="bold", anchor="middle"); d.write(OUT)

    d = Diagram("overload-resolution", "f(5): which version is called?", W, 330, "The compiler goes through the phases and stops at the first one that has a match.")
    for i, (n, a, e, k) in enumerate((("0  Exact match", "f(int)", "nothing to convert", "sub"), ("1  Widening", "f(long), f(double)", "int → long → float → double", "class"), ("2  Boxing", "f(Integer), f(Object)", "int → Integer → Object", "abstract"), ("3  Varargs", "f(int...)", "the last resort", "interface"))):
        x = 30 + i * 240; chip(d, f"h{i}", x, 85, 215, 42, n, k, 15); d.box(f"c{i}", x, 135, 215, 44, a, **C(CODE, size=13)); d.box(f"e{i}", x, 187, 215, 40, e, **C(STEP, header=False))
        if i: d.line([(x - 24, 106), (x - 2, 106)], color=HOT, width=2.4, arrow=True)
    d.box("n", 30, 248, 935, 50, "Several matches in the same phase? The most specific one wins: String before Object. If none is more specific, the call is ambiguous and doesn't compile.", **C(WARN, header=False, size=12)); d.write(OUT)

    d = Diagram("invoke-instructions", "What the compiler writes into the bytecode", W, 350, "Two instructions leave the decision to the JVM, two have already decided.")
    d.group("l", "plain", 25, 75, 465, 245, "Late binding: the object decides"); d.group("r", "plain", 510, 75, 465, 245, "Early binding: already decided")
    for i, (n, a, k) in enumerate((("invokevirtual", "payment.pay()        type is a class", "sub"), ("invokeinterface", "list.add(\"Ben\")      type is an interface", "sub"), ("invokespecial", "new Upi(), super.pay()", "grey"), ("invokestatic", "Math.max(3, 7)", "grey"))):
        x = 45 + (i // 2) * 485; y = 110 + (i % 2) * 105; chip(d, f"i{i}", x, y, 425, 38, n, k, 15); d.box(f"e{i}", x, y + 44, 425, 38, a, **CODE)
    d.write(OUT)

    d = Diagram("method-table", "How the table of Dog is built", W, 360, "An overridden method replaces the entry in the same position. New methods are added at the end.")
    d.group("a", "plain", 60, 75, 330, 250, "Table of Animal"); d.group("b", "plain", 610, 75, 330, 250, "Table of Dog")
    for i, (m, c, e, k) in enumerate((("0  eat", "Animal.eat", "Dog.eat", "interface"), ("1  sleep", "Animal.sleep", "Animal.sleep", "class"), ("2  bark", None, "Dog.bark", "sub"))):
        y = 112 + i * 66
        if c: chip(d, f"a{i}", 80, y, 290, 50, f"{m}\n→ {c}", "class", 14)
        chip(d, f"b{i}", 630, y, 290, 50, f"{m}\n→ {e}", k, 14); d.line([(372, y + 25), (628, y + 25)], color=("#EA580C", "#2563EB", "#16A34A")[i], width=2, arrow=True, dashed=i != 0) if c else None
        d.note(500, y + 16, ("replaced", "copied", "new")[i], size=13, color=("#9A3412", "#1E3A8A", "#166534")[i], weight="bold", anchor="middle")
    d.note(225, 292, "a.eat() means: run entry 0\nof the object's table", size=12, anchor="middle"); d.write(OUT)

    d = Diagram("double-dispatch", "Double dispatch: two calls, two decisions", W, 330, "Shape first = new Circle(), second = new Square();   first.meet(second)")
    for i, (x, t, k) in enumerate(((40, "Caller\nfirst.meet(second)", "grey"), (375, "Circle.meet(other)\nreturn other.meetCircle()", "class"), (710, "Square.meetCircle()\n\"circle meets square\"", "sub"))): chip(d, f"b{i}", x, 115, 250, 66, t, k, 14)
    arr(d, (290, 148), (373, 148), HOT, 2.6); arr(d, (625, 148), (708, 148), HOT, 2.6); d.note(332, 105, "① decided by first", size=12, color=HOT, weight="bold", anchor="middle"); d.note(667, 105, "② decided by second", size=12, color=HOT, weight="bold", anchor="middle")
    d.box("n1", 375, 205, 250, 70, "Now it is clear:\nthe first one is a circle, and this\nis passed on in the method name", **C(BLUEBOX)); d.box("n2", 710, 205, 250, 70, "Now both are known:\na circle meets a square", **C(OKBOX)); d.box("n0", 40, 205, 250, 70, "A single call\nwould look only at the object\nbefore the dot", **C(WARN)); d.write(OUT)


def build(root):
    overriding(root / "Polymorphism" / "diagrams")
    polymorphism(root / "Polymorphism" / "diagrams")
