"""Operating Systems: Memory Management and Storage."""
import math

from gen import Diagram
from kit import *
from os_sim import disk, faults, replace

SUBJECT_DIR = "Operating Systems"
W = 1000
REFS = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]


def memory(OUT):
    # 1 ---------------------------------------------------------------- addresses
    d = Diagram("mmu-relocation", "From logical to physical address with a relocation register", W, 380, "The simplest MMU: check the limit, then add the base.")
    d.node("cpu", "cpu", 40, 160, "CPU"); d.box("lim", 220, 150, 170, 76, "Limit register: 3000\nis 346 < 3000 ?", **layer("dl")); d.box("add", 500, 150, 170, 76, "Base register: 14000\n346 + 14000", **layer("net"))
    column(d, "m", 800, 85, 160, [(50, "Operating system", KERNEL), (45, "Process A", proc("P1")), (30, "free", FREE), (75, "Process B\n14000 – 16999", proc("P2")), (45, "free", FREE)])
    d.edge("cpu", "lim", "logical 346", color=HOT, width=2.4); d.edge("lim", "add", "yes", color=GOOD, width=2.4); d.line([(673, 188), (742, 188), (742, 232), (796, 232)], color=HOT, width=2.4, arrow=True); d.note(735, 176, "physical 14346", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.line([(305, 230), (305, 280)], color=BAD, width=2.4, arrow=True); d.note(315, 258, "no", size=12, color=BAD, weight="bold"); d.box("err", 205, 284, 200, 48, "Trap: addressing error\nthe OS ends the process", **dict(BADBOX, align="center"))
    d.box("n", 470, 284, 310, 60, "Process B thinks it starts at address 0.\nIf the OS moves it, only the base changes.", **dict(INFO, header=False))
    d.write(OUT)

    d = Diagram("address-binding", "When does a variable get its real address?", W, 340, "Three possible moments. Modern systems use the last one.")
    for i, (n, w, t, c, st) in enumerate((("Compile time", "the compiler writes 14346", "The program must always be loaded at the\nsame place. If it moves, compile again.", "MS-DOS .COM files, small\nmicrocontrollers", BADBOX), ("Load time", "the loader adds the start address", "It can be loaded anywhere, but can't move\nafter it has started.", "early multiprogramming\nsystems", WARN), ("Execution time", "the MMU translates every access", "It can move or be swapped while running.\nNeeds hardware support.", "Linux, Windows, macOS,\nAndroid", OKBOX))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 80, 304, 225, f"{i + 1}. {n}"); d.box(f"a{i}", x + 12, 112, 280, 40, w, **dict(layer("tra"), size=13)); d.box(f"b{i}", x + 12, 164, 280, 56, t, **dict(st, header=False)); d.note(x + 152, 252, c, size=12, color=GREY, anchor="middle")
        if i: d.line([(x - 12, 132), (x - 2, 132)], color=HOT, width=2, arrow=True)
    d.write(OUT)

    # 2 ---------------------------------------------------------------- swapping, partitions
    d = Diagram("swapping", "Swapping: a whole process moves to disk and back", W, 380, "P2 waits for a key press. P4 needs memory now.")
    for g, (t, x) in enumerate((("RAM before", 60), ("RAM after", 700))):
        d.note(x + 100, 92, t, size=14, color="#0F172A", weight="bold", anchor="middle"); column(d, f"c{g}", x, 102, 200, [(44, "Operating system", KERNEL), (56, "P1", proc("P1")), (70, "P2 (waiting)" if g == 0 else "P4", proc("P2" if g == 0 else "P4")), (56, "P3", proc("P3"))])
    d.box("sw", 390, 180, 200, 110, "Swap space on disk\n\nP2's complete memory\nis saved here", **layer("phy"))
    d.edge("c02", "sw", "① swap out", color=HOT, width=2.4); d.edge("sw", "c12", "③ swap in later", color=PURPLE, width=2, dashed=True); d.box("n4", 390, 100, 200, 44, "② P4 is loaded", **proc("P4")); d.line([(593, 122), (640, 122), (640, 210), (696, 225)], color=GOOD, width=2.4, arrow=True)
    d.box("n", 60, 340, 840, 28, "Cost: 500 MB at 500 MB/s take 1 second in each direction. That is why modern systems move single pages, not whole processes.", **dict(WARN, header=False, align="center"))
    d.write(OUT)

    d = Diagram("fixed-vs-variable-partitions", "Fixed and variable partitions", W, 450, "The same three processes: A needs 60 KB, B needs 90 KB, C needs 40 KB.")
    F = lambda t: dict(FREE, size=11)
    d.note(150, 92, "Fixed: 4 × 100 KB", size=14, color="#0F172A", weight="bold", anchor="middle"); d.note(530, 92, "Variable", size=14, color="#0F172A", weight="bold", anchor="middle")
    column(d, "f", 50, 102, 200, [(42, "A   60 KB", proc("P1")), (28, "40 KB wasted", F(0)), (63, "B   90 KB", proc("P2")), (10, "", F(0)), (28, "C   40 KB", proc("P3")), (42, "60 KB wasted", F(0)), (70, "free partition", F(0))])
    column(d, "v", 430, 102, 200, [(42, "A   60 KB", proc("P1")), (63, "B   90 KB", proc("P2")), (28, "C   40 KB", proc("P3")), (150, "free: 210 KB in one piece", F(0))])
    for y in (102, 172, 242, 312, 382): d.line([(42, y), (258, y)], color=BAD, width=1.8)
    d.box("n1", 262, 150, 150, 170, "The borders never\nmove. The unused\nrest of each part\nis lost: internal\nfragmentation.\n\nD with 120 KB can\nnever run.", **dict(BADBOX, header=False)); d.box("n2", 650, 102, 320, 130, "Each process gets exactly what it needs.\nNothing is wasted inside.\n\nBut when processes come and go, holes appear\nbetween them: external fragmentation.", **dict(OKBOX, header=False))
    column(d, "w", 700, 250, 110, [(30, "A", proc("P1")), (45, "hole 90", F(0)), (24, "C", proc("P3")), (34, "E", proc("P4")), (34, "hole 80", F(0))]); d.note(825, 300, "after B has left and\nE has arrived: a process\nwith 150 KB doesn't fit,\nalthough 170 are free", size=12, color=GREY)
    d.write(OUT)

    d = Diagram("placement-strategies", "First fit, best fit, worst fit", W, 420, "Holes of 100, 500, 200, 300 and 600 KB. Four processes arrive: 212, 417, 112 and 426 KB.")
    holes = [100, 500, 200, 300, 600]
    for r, (n, rule, place, cap, st) in enumerate((("First fit", "the first hole that is big enough", {1: [212, 112], 4: [417]}, "426 KB must wait", WARN), ("Best fit", "the smallest hole that is big enough", {1: [417], 2: [112], 3: [212], 4: [426]}, "all four fit", OKBOX), ("Worst fit", "the largest hole", {1: [417], 4: [212, 112]}, "426 KB must wait", WARN))):
        y = 95 + r * 98; x = 200
        d.note(30, y + 24, n, size=14, color="#0F172A", weight="bold"); d.note(30, y + 42, rule.replace("big enough", "\nbig enough") if len(rule) > 24 else rule, size=11, color=GREY)
        for h, s in enumerate(holes):
            w = s * .34; d.box(f"h{r}{h}", x, y, w, 50, "" if h in place else f"{s}", **dict(FREE, size=11)); cx = x
            for k, p in enumerate(place.get(h, [])):
                q = {212: "P1", 417: "P2", 112: "P3", 426: "P4"}[p]; d.box(f"p{r}{h}{k}", cx, y, p * .34, 50, f"{p}", **proc(q, size=12)); cx += p * .34
            if h in place: d.note(x + w, y + 65, f"{s - sum(place[h])} left", size=11, color=GREY, anchor="end")
            x += w + 14
        d.box(f"c{r}", 850, y + 6, 125, 38, cap, **dict(st, align="center"))
    d.note(500, 398, "Best fit wins here, but not always: it leaves many tiny holes. First fit is the fastest and works about as well in practice.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 3 ---------------------------------------------------------------- fragmentation
    d = Diagram("internal-vs-external", "Internal and external fragmentation", W, 370, "Internal: the waste is inside a block. External: the waste lies between the blocks.")
    d.group("i", "asg", 30, 75, 460, 275, "Internal"); d.group("e", "secure", 510, 75, 460, 275, "External")
    for k, (u, n) in enumerate(((100, "page 1: full"), (100, "page 2: full"), (100, "page 3: full"), (38, "page 4"))):
        x = 50 + k * 106
        d.box(f"b{k}", x, 120, 98, 70, "", **FREE); d.box(f"u{k}", x, 120, 98 * u / 100, 70, "4 KB" if u == 100 else "1.5", **proc("P1")); d.note(x + 49, 206, n, size=11, color=GREY, anchor="middle")
    d.box("in", 50, 232, 420, 100, "A process of 13.5 KB needs 4 pages of 4 KB = 16 KB\n2.5 KB of the last page belong to the process, but it doesn't\nuse them, and nobody else may. On average half a page is\nlost per process: small and predictable.", **WARN)
    row(d, "x", 528, 120, 70, [(76, "A", proc("P1")), (60, "free\n100", FREE), (70, "B", proc("P2")), (50, "free\n80", FREE), (84, "C", proc("P3")), (84, "free\n120", FREE)])
    d.box("en", 530, 232, 420, 100, "300 KB are free, but a process of 200 KB can't start\nThe free memory is split into three pieces, and a process\nneeds one piece. It gets worse the longer the system runs.\nCure: compaction, or paging.", **BADBOX)
    d.write(OUT)

    d = Diagram("compaction", "Compaction: pushing the holes together", W, 340, "All processes move to one end. The three small holes become one large hole.")
    row(d, "a", 30, 105, 60, [(110, "OS", KERNEL), (150, "A", proc("P1")), (110, "free 100", FREE), (170, "B", proc("P2")), (90, "free 80", FREE), (180, "C", proc("P3")), (130, "free 120", FREE)]); d.note(30, 96, "Before", size=13, color="#0F172A", weight="bold")
    row(d, "b", 30, 225, 60, [(110, "OS", KERNEL), (150, "A", proc("P1")), (170, "B", proc("P2")), (180, "C", proc("P3")), (330, "free 300: the process with 200 KB fits now", FREE)]); d.note(30, 216, "After", size=13, color="#0F172A", weight="bold")
    d.line([(485, 168), (375, 222)], color=HOT, width=2, arrow=True); d.line([(750, 168), (550, 222)], color=HOT, width=2, arrow=True)
    d.note(500, 318, "Expensive: every byte of B and C is copied and the processes stand still. It works only with execution-time binding.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 4 ---------------------------------------------------------------- paging
    d = Diagram("paging-map", "Paging: pages go into any free frame", W, 440, "The pages of a process are in order for the process, but scattered in RAM.")
    d.note(120, 92, "Logical memory of P", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(460, 92, "Page table of P", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(840, 92, "Physical memory", size=13, color="#0F172A", weight="bold", anchor="middle")
    column(d, "l", 40, 104, 160, [(52, f"page {i}", proc(f"P{i+1}")) for i in range(4)])
    table(d, "t", 380, 104, [80, 80], [(0, 2), (1, 5), (2, 7), (3, 1)], head=["page", "frame"], h=42)
    fr = {2: 0, 5: 1, 7: 2, 1: 3}
    column(d, "f", 760, 104, 160, [(36, f"frame {i}:  page {fr[i]}" if i in fr else f"frame {i}" + ("  (OS)" if i == 0 else "  (process Q)" if i in (3, 6) else "  free"), proc(f"P{fr[i]+1}") if i in fr else KERNEL if i == 0 else dict(layer("phy"), header=False) if i in (3, 6) else FREE) for i in range(8)])
    for i, f in enumerate((2, 5, 7, 1)):
        c = PROC[f"P{i+1}"][1]; d.line([(204, 130 + i * 52), (376, 167 + i * 42)], color=c, width=2, arrow=True); d.line([(543, 167 + i * 42), (756, 122 + f * 36)], color=c, width=2, arrow=True)
    d.note(500, 418, "Every free frame is as good as any other, so there is no external fragmentation and no need to move anything.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("paging-translation", "Translating logical address 4000 (page size 1024 bytes)", W, 400, "Divide by the page size: the quotient is the page number, the remainder is the offset.")
    d.box("a", 30, 95, 250, 60, "logical address 4000\n4000 = 3 × 1024 + 928", **BLUEBOX); row(d, "b", 330, 95, 60, [(110, "page 3\n11", layer("tra")), (230, "offset 928\n1110100000", layer("dl"))])
    table(d, "t", 330, 200, [90, 90, 70], [(0, 2, 1), (1, 5, 1), (2, "–", 0), (3, 7, 1)], head=["page", "frame", "valid"], h=28, hot={(3, 1)})
    row(d, "c", 640, 275, 60, [(110, "frame 7\n111", layer("net")), (220, "offset 928\n1110100000", layer("dl"))])
    d.edge("a", "b0", width=2); d.line([(350, 158), (310, 180), (310, 326), (326, 326)], color=PURPLE, width=2.4, arrow=True); d.line([(583, 326), (612, 326), (612, 305), (636, 305)], color=GOOD, width=2.4, arrow=True); d.line([(580, 158), (860, 271)], color=HOT, width=2.4, arrow=True); d.note(745, 205, "the offset is copied unchanged", size=12, color="#9A3412", weight="bold")
    d.note(805, 364, "7 × 1024 + 928 = 8096", size=15, color="#0F172A", weight="bold", anchor="middle"); d.box("n", 30, 200, 255, 150, "Why the page size is a power of 2\n1024 = 2¹⁰, so the last 10 bits are\nthe offset and the rest is the page\nnumber. The hardware only splits\nthe bits; it never really divides.", **WARN)
    d.write(OUT)

    # 5 ---------------------------------------------------------------- segmentation
    d = Diagram("segmentation-translation", "Segmentation: base, limit and a check", W, 440, "The programmer's view: code, data, heap and stack are separate parts of different sizes.")
    d.box("a", 30, 95, 220, 56, "logical address\nsegment 1, offset 500", **BLUEBOX)
    table(d, "t", 30, 185, [80, 70, 70, 90], [("0 code", 1000, 2000, "r-x"), ("1 data", 4000, 1500, "rw-"), ("2 heap", 6000, 3000, "rw-"), ("3 stack", 9500, 2500, "rw-")], head=["segment", "base", "limit", "rights"], h=32, hot={(1, 1), (1, 2)})
    d.box("c", 420, 170, 190, 60, "500 < limit 1500 ?", **layer("dl", size=14)); d.box("s", 420, 280, 190, 60, "4000 + 500 = 4500", **layer("net", size=14)); d.edge("a", "c", width=2.2); d.edge("c", "s", "yes", color=GOOD, width=2.4)
    d.line([(515, 168), (515, 130)], color=BAD, width=2.4, arrow=True); d.box("e", 420, 82, 190, 46, "no: segmentation fault", **dict(BADBOX, align="center", size=13))
    column(d, "m", 760, 82, 180, [(30, "OS   0 – 999", KERNEL), (60, "code\n1000 – 2999", proc("P1")), (24, "hole", FREE), (48, "data\n4000 – 5499", proc("P2")), (18, "hole", FREE), (72, "heap\n6000 – 8999", proc("P3")), (18, "hole", FREE), (62, "stack\n9500 – 11999", proc("P4"))]); d.edge("s", "m3", width=2.4, color=HOT)
    d.note(500, 420, "The holes between the segments are external fragmentation, the price for parts of different sizes.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("paging-vs-segmentation", "One program, two ways to cut it", W, 390, "Paging cuts at fixed distances. Segmentation cuts where the meaning changes.")
    parts = [("code 6 KB", 6, "P1"), ("data 3 KB", 3, "P2"), ("stack 5 KB", 5, "P3")]; U = 58
    for y, n in ((108, "The program"), (190, "Paging: 4 KB pages"), (285, "Segmentation")): d.note(30, y + 30, n, size=13, color="#0F172A", weight="bold")
    x = 180
    for i, (n, s, p) in enumerate(parts): d.box(f"a{i}", x, 108, s * U * .85, 50, n, **proc(p)); x += s * U * .85
    x = 180
    for i, (t, mix) in enumerate((("page 0\ncode", "P1"), ("page 1\ncode + data", "P5"), ("page 2\ndata + stack", "P5"), ("page 3\nstack + 2 KB empty", "P3"))): d.box(f"b{i}", x, 190, 4 * U * .85 - 6, 56, t, **proc(mix)); x += 4 * U * .85
    x = 180
    for i, (n, s, p) in enumerate(parts): d.box(f"c{i}", x, 285, s * U * .85, 56, f"segment {i}\n{n}", **proc(p)); x += s * U * .85 + 20
    d.note(500, 370, "Pages 1 and 2 mix two kinds of content. A segment has one meaning, so it can have one set of rights: code read-only, data not executable.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 6 ---------------------------------------------------------------- virtual memory
    d = Diagram("virtual-memory", "Virtual memory: RAM holds only the pages in use", W, 440, "Two processes with 6 pages each, but only 5 frames for them.")
    for g, (n, x, ins) in enumerate((("Process A", 40, {0: 1, 1: 3, 4: 4}), ("Process B", 800, {0: 0, 2: 2}))):
        d.note(x + 80, 92, n, size=13, color="#0F172A", weight="bold", anchor="middle"); p = "P1" if g == 0 else "P2"
        column(d, f"v{g}", x, 102, 160, [(40, f"page {i}" + ("" if i in ins else "  (on disk)"), proc(p) if i in ins else dict(FREE, size=12)) for i in range(6)])
        for pg, f in ins.items(): d.line([(x + 163 if g == 0 else x - 3, 122 + pg * 40), (396 if g == 0 else 604, 124 + f * 44)], color=PROC[p][1], width=2, arrow=True)
    d.note(500, 92, "RAM: 5 frames", size=13, color="#0F172A", weight="bold", anchor="middle"); column(d, "r", 400, 102, 200, [(44, "B, page 0", proc("P2")), (44, "A, page 0", proc("P1")), (44, "B, page 2", proc("P2")), (44, "A, page 1", proc("P1")), (44, "A, page 4", proc("P1"))])
    d.box("dk", 400, 350, 200, 56, "Disk\nall other pages", **layer("phy")); d.line([(500, 325), (500, 346)], color=GREY, arrow=True); d.note(512, 342, "page out / page in", size=11, color=GREY)
    d.note(500, 428, "Each process sees 6 pages of its own memory. Together they use 12 pages on a machine with 5 frames.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("copy-on-write", "Copy-on-write: fork() without copying", W, 370, "Parent and child share all pages until one of them writes.")
    for g, (t, ch) in enumerate((("Right after fork(): nothing is copied", 0), ("The child writes to page 2: only this page is copied", 1))):
        x = 30 + g * 480
        d.group(f"g{g}", "plain", x, 75, 460, 235, t)
        for s, (n, px, p) in enumerate((("Parent", x + 20, "P1"), ("Child", x + 350, "P2"))):
            d.note(px + 45, 118, n, size=12, color="#0F172A", weight="bold", anchor="middle"); column(d, f"c{g}{s}", px, 126, 90, [(40, f"page {i}", proc(p, header=False)) for i in range(3)])
        for i in range(3): d.box(f"f{g}{i}", x + 185, 122 + i * 42, 90, 36, "frame " + str(i + 4), **layer("dl"))
        for i in range(3):
            d.line([(x + 112, 146 + i * 40), (x + 182, 140 + i * 42)], color=GREY, arrow=True)
            if not (ch and i == 2): d.line([(x + 348, 146 + i * 40), (x + 278, 140 + i * 42)], color=GREY, arrow=True)
        if ch: d.box("nf", x + 185, 256, 90, 40, "frame 9\nnew copy", **OKBOX | dict(align="center", size=11)); d.line([(x + 348, 232), (x + 278, 274)], color=GOOD, width=2.4, arrow=True)
    d.note(500, 338, "The shared pages are marked read-only. A write causes a page fault, and the kernel copies just that one page.", size=12, color=GREY, anchor="middle"); d.note(500, 356, "This is why fork() followed by exec() is fast even for a process of several GB.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 7 ---------------------------------------------------------------- page fault
    d = Diagram("page-fault-steps", "Handling a page fault", W, 460, "The program touches page 5, but the page is on disk. The program never notices the detour.")
    st = {"cpu": (40, 110, 180, 70, "Program\nload from page 5", layer("app")), "pt": (330, 110, 190, 70, "Page table\npage 5: valid = 0", dict(BADBOX, align="center")), "os": (640, 110, 210, 70, "Page fault handler\nin the kernel", KERNEL), "ram": (330, 310, 190, 80, "RAM\nfree frame 12", layer("net")), "dk": (680, 310, 170, 80, "Disk\npage 5", layer("phy"))}
    for k, (x, y, w, h, t, s) in st.items(): d.box(k, x, y, w, h, t, **s)
    for a, b, t, c in (("cpu", "pt", "① look up", GREY), ("pt", "os", "② trap", BAD), ("os", "dk", "③ find it on disk", GREY), ("dk", "ram", "④ read into frame 12", HOT)): d.edge(a, b, t, color=c, width=2.4)
    d.line([(660, 184), (660, 240), (440, 240), (440, 184)], color=GOOD, width=2.4, arrow=True); d.note(550, 232, "⑤ frame = 12, valid = 1", size=12, color="#166534", weight="bold", anchor="middle"); d.line([(740, 106), (740, 88), (130, 88), (130, 106)], color=GOOD, width=2.4, arrow=True); d.note(435, 82, "⑥ run the same instruction again", size=12, color="#166534", weight="bold", anchor="middle")
    d.box("n1", 40, 215, 250, 90, "During step ④ the process sleeps\nReading takes about 0.1 ms (SSD) or\n10 ms (hard disk). The CPU works for\nother processes meanwhile.", **WARN); d.box("n2", 40, 320, 250, 90, "No free frame?\nThen a page replacement algorithm\npicks a victim. If it was changed\n(dirty), it is written to disk first.", **BLUEBOX); d.note(600, 436, "If the address doesn't belong to the process at all, step ② ends in a segmentation fault instead.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 8 ---------------------------------------------------------------- replacement
    d = Diagram("page-replacement-traces", "FIFO, LRU and Optimal on the same reference string", W, 600, "3 frames. Orange = page fault. Read each column from top to bottom: the frames after that access.")
    X, U = 170, 62
    for i, p in enumerate(REFS): d.box(f"r{i}", X + i * U, 80, U - 6, 32, str(p), **dict(KERNEL, size=14))
    d.note(150, 101, "page used", size=12, color=GREY, anchor="end")
    for a, (pol, n, rule) in enumerate((("fifo", "FIFO", "remove the page that\ncame in first"), ("lru", "LRU", "remove the page not\nused for longest"), ("opt", "Optimal", "remove the page needed\nfurthest in the future"))):
        y = 128 + a * 142
        d.note(30, y + 30, n, size=16, color="#0F172A", weight="bold"); d.note(30, y + 52, rule, size=11, color=GREY)
        for i, (p, sl, f) in enumerate(replace(REFS, 3, pol)):
            for k, v in enumerate(sl):
                d.box(f"c{a}{i}{k}", X + i * U, y + k * 34, U - 6, 32, "" if v is None else str(v), **(dict(fill="#FFEDD5", stroke="#F97316", color="#9A3412", header=True, size=14) if f and v == p else dict(OKBOX, align="center", size=13) if v == p else dict(INFO, align="center", header=False, size=13)))
            d.note(X + i * U + 28, y + 118, "fault" if f else "hit", size=11, color="#9A3412" if f else "#166534", weight="bold", anchor="middle")
        d.box(f"s{a}", 915, y + 22, 68, 52, f"{faults(REFS, 3, pol)}\nfaults", **dict(WARN, align="center", size=13))
    d.note(500, 578, "This string is a bad case for LRU. On typical programs, which reuse recent pages, LRU comes close to Optimal and beats FIFO.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("belady-anomaly", "Belady's anomaly: more memory, more page faults", W, 400, "Reference string 1 2 3 4 1 2 5 1 2 3 4 5, for 1 to 6 frames.")
    X, Y, U, V = 90, 330, 90, 18
    d.line([(X, 85), (X, Y), (X + 6 * U, Y)], color=GREY)
    for v in (4, 8, 12): d.line([(X, Y - v * V), (X + 5.9 * U, Y - v * V)], color="#F1F5F9", width=1); d.note(X - 10, Y - v * V + 4, str(v), size=11, color=GREY, anchor="end")
    for pol, c in (("fifo", HOT), ("lru", BLUE)):
        P = [(X + (f - .5) * U, Y - faults(REFS, f, pol) * V) for f in range(1, 7)]; d.line(P, color=c, width=2.8)
        for q in P: d.ring(*q, 4.5, stroke=c, dashed=False, fill="#FFFFFF")
    for f in range(1, 7): d.note(X + (f - .5) * U, Y + 17, str(f), size=12, color=GREY, anchor="middle")
    d.note(X + 6 * U, Y + 36, "number of frames", size=12, color=GREY, anchor="end"); d.note(X - 20, 78, "page faults", size=12, color=GREY); d.note(X + 2.3 * U, Y - 9 * V + 22, "9", size=14, color="#9A3412", weight="bold"); d.note(X + 3.6 * U, Y - 10 * V - 8, "10 !", size=14, color="#9A3412", weight="bold"); d.note(X + 4.1 * U, Y - 8.2 * V, "FIFO", size=14, color="#9A3412", weight="bold") ; d.note(X + 3.15 * U, Y - 6.2 * V, "LRU", size=14, color=BLUE, weight="bold")
    d.box("n", 670, 95, 305, 110, "FIFO\n3 frames: 9 faults. 4 frames: 10 faults.\nThe extra frame changes the order in which\npages leave, and for this string the new\norder is worse.", **WARN); d.box("n2", 670, 220, 305, 125, "LRU and Optimal can't do this\nThey are stack algorithms: the pages kept\nwith 3 frames are always among the pages kept\nwith 4 frames. So an extra frame can only\nhelp.", **OKBOX)
    d.write(OUT)

    d = Diagram("clock-algorithm", "The clock algorithm (second chance)", W, 400, "A practical version of LRU. The hardware sets the reference bit to 1 whenever a page is used.")
    for g, (t, bits, hand, vic) in enumerate((("Page fault: the hand starts at A", [1, 1, 0, 1, 0, 1], 0, None), ("C is replaced, the hand moves on", [0, 0, 1, 1, 0, 1], 3, 2))):
        cx, cy = 180 + g * 350, 230
        d.note(cx, 92, t, size=13, color="#0F172A", weight="bold", anchor="middle"); d.ring(cx, cy, 100, stroke="#E2E8F0", dashed=False)
        for i, n in enumerate("ABCDEF"):
            a = math.radians(60 * i - 90); x, y = cx + 100 * math.cos(a), cy + 100 * math.sin(a); new = vic == i
            d.box(f"p{g}{i}", x - 30, y - 21, 60, 42, f"{'NEW' if new else n}\nR = {bits[i]}", **(dict(OKBOX, align="center", size=12) if new else proc("P1" if bits[i] else "P3")))
        a = math.radians(60 * hand - 90); d.line([(cx, cy), (cx + 66 * math.cos(a), cy + 66 * math.sin(a))], color=BAD, width=3.4, arrow=True)
    d.box("n", 690, 90, 285, 225, "What the hand does\n\nR = 1: the page was used recently.\nGive it a second chance: set R = 0\nand move on.\n\nR = 0: not used since the last visit.\nReplace it.\n\nHere: A (1 → 0), B (1 → 0),\nC (0) is replaced.", **BLUEBOX); d.note(500, 376, "Real LRU would need a time stamp on every memory access. One bit per page is almost as good and nearly free.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 9 ---------------------------------------------------------------- thrashing
    d = Diagram("thrashing-curve", "Thrashing: when more processes do less work", W, 420, "CPU utilization rises with the number of processes, until their pages no longer fit in RAM.")
    X, Y = 80, 350
    d.line([(X, 90), (X, Y), (X + 560, Y)], color=GREY); d.note(X - 10, 82, "CPU utilization", size=12, color=GREY); d.note(X + 560, Y + 22, "number of processes in memory →", size=12, color=GREY, anchor="end")
    d.group("z", "secure", X + 372, 100, 185, 248, "")
    pts = [(X + i * 5.6, Y - (225 * (1 - math.exp(-i / 22)) if i <= 66 else 225 * (1 - math.exp(-3)) * math.exp(-((i - 66) / 14) ** 1.3))) for i in range(0, 100)]
    d.line(pts, color=HOT, width=3.4); d.note(X + 150, Y - 120, "more processes:\nthe CPU has fewer gaps", size=12, color="#334155"); d.note(X + 464, 122, "thrashing", size=15, color=BAD, weight="bold", anchor="middle")
    d.box("n", 670, 90, 305, 118, "The vicious circle\n① Each process has too few frames, faults often\n② Everybody waits for the disk, the CPU is idle\n③ The OS sees an idle CPU and adds a process\n④ Now there are even fewer frames each", **BADBOX); d.box("n2", 670, 224, 305, 126, "The way out\nGive a process at least its working set: the pages\nit is using at the moment.\nIf the working sets don't fit together, suspend a\nprocess. For your PC: close programs or add RAM.", **OKBOX)
    d.note(500, 402, "Rule: sum of all working sets > number of frames  →  thrashing", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("overlays", "Overlays: a 190 KB program in 150 KB of memory", W, 400, "Before virtual memory, the programmer decided which parts may replace each other.")
    column(d, "p", 60, 95, 220, [(34, "Main program   20 KB", proc("P1")), (44, "Common routines   30 KB", proc("P1")), (24, "Overlay driver   10 KB", proc("P4")), (74, "Pass 1   70 KB", proc("P2")), (62, "Pass 2   60 KB", proc("P3"))]); d.note(170, 354, "together 190 KB", size=13, color="#0F172A", weight="bold", anchor="middle")
    for g, (t, p, k, h) in enumerate((("while pass 1 runs", "Pass 1   70 KB", "P2", 74), ("while pass 2 runs", "Pass 2   60 KB", "P3", 62))):
        x = 390 + g * 300
        d.note(x + 110, 88, t, size=13, color="#0F172A", weight="bold", anchor="middle"); y = column(d, f"m{g}", x, 95, 220, [(34, "Main program", proc("P1")), (44, "Common routines", proc("P1")), (24, "Overlay driver", proc("P4")), (h, p, proc(k))]); d.box(f"f{g}", x, y, 220, 253 - y + 40, "", **FREE); d.note(x + 110, 318, f"uses {20 + 30 + 10 + (70 if g == 0 else 60)} KB of 150 KB", size=12, color="#166534", weight="bold", anchor="middle")
    d.line([(614, 230), (686, 230)], color=HOT, width=2.4, arrow=True); d.note(650, 220, "replace", size=12, color="#9A3412", weight="bold", anchor="middle"); d.note(500, 382, "Pass 1 and pass 2 never run at the same time, so they can share one place. Virtual memory does this automatically today.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 10 --------------------------------------------------------------- TLB
    d = Diagram("tlb", "The TLB: a small, fast memory for translations", W, 440, "Without it, every access would need two: one for the page table and one for the data.")
    d.box("a", 30, 160, 160, 64, "CPU\npage 5, offset 40", **layer("app")); d.box("t", 290, 95, 190, 120, "TLB\n2 → 9\n5 → 12\n8 → 3", **layer("tra", size=13)); d.box("p", 290, 280, 190, 90, "Page table in RAM\nall pages of the process", **layer("dl")); d.box("m", 740, 160, 210, 64, "RAM\nframe 12, offset 40", **layer("net"))
    d.edge("a", "t", "① ask", width=2.2); d.edge("t", "m", "② hit: 12", color=GOOD, width=2.8); d.line([(385, 218), (385, 276)], color=BAD, width=2.2, arrow=True); d.note(395, 252, "miss", size=12, color=BAD, weight="bold"); d.line([(484, 325), (845, 325), (845, 228)], color=BAD, width=2, dashed=True, arrow=True); d.note(655, 317, "one extra memory access, then remember it in the TLB", size=12, color=BAD, anchor="middle")
    d.box("n", 510, 345, 460, 66, "Effective access time (TLB 1 ns, RAM 100 ns, 98% hits)\n0.98 × (1 + 100) + 0.02 × (1 + 100 + 100) = 103 ns", **OKBOX); d.note(250, 400, "Without a TLB: 100 + 100 = 200 ns", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("multilevel-paging", "Two-level paging: a page table for the page table", W, 450, "A 32-bit address with 4 KB pages: 10 bits + 10 bits + 12 bits.")
    row(d, "a", 30, 85, 54, [(180, "outer index p1\n10 bits", layer("tra")), (180, "inner index p2\n10 bits", layer("net")), (220, "offset\n12 bits", layer("dl"))])
    column(d, "o", 70, 200, 130, [(34, "0", layer("tra")), (34, "1", layer("tra")), (34, "2: empty", FREE), (34, "3: empty", FREE), (34, "…", FREE), (34, "1023", layer("tra"))]); d.note(135, 190, "Outer table, 1 page", size=12, color="#0F172A", weight="bold", anchor="middle")
    for i, (x, y, t) in enumerate(((330, 200, "Inner table 0"), (330, 300, "Inner table 1"))): d.note(x + 75, y - 8, t, size=12, color="#0F172A", weight="bold", anchor="middle"); column(d, f"i{i}", x, y, 150, [(30, "1,024 entries", layer("net")), (30, "of 4 bytes", dict(layer("net"), header=False))])
    d.box("f", 570, 255, 130, 60, "Frame\nwith the data", **layer("dl")); d.line([(204, 217), (326, 228)], color=PURPLE, width=2.2, arrow=True); d.line([(204, 251), (326, 325)], color=PURPLE, width=2.2, arrow=True); d.line([(484, 228), (566, 275)], color=GOOD, width=2.2, arrow=True)
    d.box("n", 730, 85, 245, 150, "Why?\nOne flat table: 2²⁰ entries × 4 bytes\n= 4 MB for every process, even for a\ntiny one.\n\nWith two levels, unused regions have\nno inner table at all.", **OKBOX); d.box("n2", 730, 250, 245, 120, "A small process\n1 outer + 3 inner tables (code, heap,\nstack) = 4 pages = 16 KB instead of\n4 MB.", **BLUEBOX); d.box("n3", 330, 385, 645, 44, "The price: on a TLB miss, one extra memory access per level. 64-bit x86 uses 4 levels.", **dict(WARN, header=False, align="center"))
    d.write(OUT)


def storage(OUT):
    d = Diagram("file-allocation", "Three ways to store a file on disk", W, 470, "The file notes.txt needs 5 blocks. Green = its blocks, grey = other files.")
    F = dict(OKBOX, align="center", size=12); G = dict(layer("phy", header=False), size=12)
    for g, (n, use, info, cap, st) in enumerate((("Contiguous", {4: "0", 5: "1", 6: "2", 7: "3", 8: "4"}, "directory: start 4, length 5", "Very fast to read. But a file can't\ngrow if the next block is taken, and\nholes appear (external fragmentation).", WARN), ("Linked", {2: "0→9", 9: "1→5", 5: "2→13", 13: "3→7", 7: "4 end"}, "directory: start 2, end 7", "Grows easily, no holes. But block 4\ncan only be found by following the\nchain. FAT keeps the chain in a table.", BLUEBOX), ("Indexed", {11: "index", 3: "0", 8: "1", 1: "2", 14: "3", 6: "4"}, "directory: index block 11", "Any block can be found at once, and\nthere are no holes. Costs one index\nblock per file. Used by Linux (inodes).", OKBOX))):
        x = 30 + g * 318
        d.group(f"g{g}", "plain", x, 75, 304, 375, n); d.box(f"i{g}", x + 12, 105, 280, 34, info, **dict(layer("tra"), size=12))
        for b in range(16):
            bx, by = x + 14 + (b % 4) * 70, 152 + (b // 4) * 48
            hit = b in use; d.box(f"b{g}{b}", bx, by, 64, 40, f"{b}\n{use[b]}" if hit else str(b), **(dict(BLUEBOX, align="center", size=11) if hit and use[b] == "index" else dict(F, size=11) if hit else G if b in (0, 10, 12) else dict(FREE, size=11)))
        d.box(f"c{g}", x + 12, 356, 280, 80, cap, **dict(st, header=False))
    d.write(OUT)

    d = Diagram("inode", "An inode: how Linux finds the blocks of a file", W, 450, "Small files are reached directly. Bigger ones need one, two or three extra steps.")
    column(d, "i", 40, 90, 210, [(76, "Metadata\nowner, rights, size, times", layer("app")), (90, "12 direct pointers", layer("net")), (44, "single indirect", layer("tra")), (44, "double indirect", layer("dl")), (44, "triple indirect", layer("phy"))]); d.note(145, 408, "The file name is not here:\nit is in the directory.", size=12, color=GREY, anchor="middle")
    for k in range(3): d.box(f"d{k}", 330, 166 + k * 30, 90, 26, "data", **dict(layer("net"), size=11)); d.line([(253, 211), (326, 179 + k * 30)], color="#94A3B8", arrow=True)
    d.box("s", 330, 270, 110, 36, "1,024 pointers", **dict(layer("tra"), size=11)); d.box("sd", 490, 270, 90, 36, "data", **dict(layer("net"), size=11)); d.line([(253, 278), (326, 288)], color="#94A3B8", arrow=True); d.edge("s", "sd")
    d.box("e", 330, 330, 110, 36, "1,024 pointers", **dict(layer("dl"), size=11)); d.box("e2", 490, 330, 110, 36, "1,024 pointers", **dict(layer("dl"), size=11)); d.box("ed", 650, 330, 90, 36, "data", **dict(layer("net"), size=11)); d.line([(253, 322), (326, 346)], color="#94A3B8", arrow=True); d.edge("e", "e2"); d.edge("e2", "ed")
    table(d, "t", 640, 95, [150, 180], [("12 direct", "48 KB"), ("single indirect", "+ 4 MB"), ("double indirect", "+ 4 GB"), ("triple indirect", "+ 4 TB")], head=["4 KB blocks", "file size"], h=34); d.note(805, 290, "1,024 pointers per block (4 bytes each)", size=12, color=GREY, anchor="middle")
    d.box("n", 330, 385, 640, 44, "ext4 now stores extents (\"blocks 1000 to 1499\") instead of single pointers, but the classic picture is what exams ask for.", **dict(WARN, header=False, align="center", size=11))
    d.write(OUT)

    d = Diagram("disk-structure", "Inside a hard disk", W, 400, "Access time = seek time + rotational delay + transfer time")
    cx, cy = 230, 235
    for r, f in ((140, "#E2E8F0"), (112, "#F1F5F9"), (84, "#E2E8F0"), (56, "#F1F5F9"), (22, "#94A3B8")): d.ring(cx, cy, r, stroke="#94A3B8", dashed=False, width=1.2, fill=f)
    d.ring(cx, cy, 98, stroke=HOT, dashed=False, width=4)
    for a in range(0, 360, 45): d.line([(cx + 24 * math.cos(math.radians(a)), cy + 24 * math.sin(math.radians(a))), (cx + 140 * math.cos(math.radians(a)), cy + 140 * math.sin(math.radians(a)))], color="#94A3B8", width=1)
    d.line([(440, 110), (cx + 70, cy - 69)], color="#0F172A", width=5); d.note(446, 104, "arm with the head", size=12, color="#0F172A", weight="bold"); d.note(392, 250, "track", size=12, color="#9A3412", weight="bold"); d.line([(388, 246), (330, 240)], color=HOT, arrow=True); d.note(392, 330, "sector: a piece of a track", size=12, color="#334155"); d.line([(388, 326), (300, 300)], color=GREY, arrow=True)
    for i, (n, t, st) in enumerate((("Seek time: 3 – 10 ms", "The arm moves to the right track. The largest part,\nand the one that disk scheduling can reduce.", BADBOX), ("Rotational delay: about 4 ms", "Wait until the sector turns under the head. At 7,200 rpm one\nturn takes 60,000 / 7,200 = 8.3 ms, on average half of that.", WARN), ("Transfer time: well under 1 ms", "Read the data while the sector passes.", OKBOX))): d.box(f"n{i}", 580, 85 + i * 84, 395, 74, f"{n}\n{t}", **st)
    d.note(580, 360, "An SSD has no moving parts: about 0.1 ms, no matter where the data is.", size=12, color=GREY)
    d.write(OUT)

    req, head = [95, 180, 34, 119, 11, 123, 62, 64], 50
    d = Diagram("disk-scheduling", "Disk scheduling: the path of the head", W, 640, "Head at cylinder 50. Requests in this order: 95, 180, 34, 119, 11, 123, 62, 64. Cylinders 0 to 199.")
    def label(P, k):  # put the number on the side where no line passes
        a = P[k][0] - P[k - 1][0] if k else 0; b = P[k + 1][0] - P[k][0] if k + 1 < len(P) else 0
        if a > 0 and b < 0 or (a > 0 and not b): return 1, 4
        if a < 0 and b > 0 or (a < 0 and not b): return -1, 4
        if not k: return (-1, 4) if b > 0 else (1, 4)
        return (1, -2) if a > 0 else (-1, -2)
    for i, (pol, n) in enumerate((("fcfs", "FCFS"), ("sstf", "SSTF"), ("scan", "SCAN (elevator)"), ("cscan", "C-SCAN"), ("look", "LOOK"), ("clook", "C-LOOK"))):
        x, y = 30 + (i % 3) * 318, 75 + (i // 3) * 272
        path, total = disk(req, head, pol)
        d.group(f"g{i}", "plain", x, y, 304, 260, n); d.note(x + 292, y + 18, f"{total} cylinders", size=12, color="#166534" if total < 300 else "#9A3412", weight="bold", anchor="end")
        sx = lambda c: x + 16 + c * 254 / 199
        for c in (0, 50, 100, 150, 199): d.line([(sx(c), y + 44), (sx(c), y + 250)], color="#F1F5F9", width=1); d.note(sx(c), y + 40, str(c), size=10, color=GREY, anchor="middle")
        st = 196 / (len(path) - 1); P = [(sx(c), y + 50 + k * st) for k, c in enumerate(path)]
        jump = path.index(0) if pol == "cscan" else path.index(11) if pol == "clook" else None
        if jump: d.line(P[:jump], color=BLUE, width=2.4); d.line(P[jump - 1:jump + 1], color="#94A3B8", width=1.8, dashed=True); d.line(P[jump:], color=BLUE, width=2.4)
        else: d.line(P, color=BLUE, width=2.4)
        for k, (q, c) in enumerate(zip(P, path)): d.ring(*q, 3.6, stroke=HOT if c in req or k == 0 else "#94A3B8", dashed=False, fill="#FFFFFF"); L = label(P, k); d.note(q[0] + 8 * L[0], q[1] + L[1], str(c), size=10, color="#334155", anchor="start" if L[0] > 0 else "end")
    d.note(500, 628, "SCAN and C-SCAN go to the edge of the disk (199); LOOK and C-LOOK turn around at the last request. Dashed: the jump back without reading.", size=11, color=GREY, anchor="middle")
    d.write(OUT)


def build(root):
    memory(root / "Memory Management" / "diagrams")
    storage(root / "Storage Management" / "diagrams")
