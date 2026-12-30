"""Diagrams for OOPs/Polymorphism."""
from gen import Diagram
from kit import *
from kit import uml, _UML

SUBJECT_DIR = "OOPs"
W = 1000


def inherit(d, parent, bus, children, dashed=False):
    """Children joined on one horizontal line (y = bus) that ends in a hollow triangle at the parent (x, y)."""
    px, py = parent
    for x, y in children:
        if x != px:
            d.line([(x, y), (x, bus), (px, bus)], dashed=dashed)
    d.line([(px, max(y for x, y in children) if any(x == px for x, _ in children) else bus), (px, py)], head="inherit", dashed=dashed)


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


def build(root):
    overriding(root / "Polymorphism" / "diagrams")
