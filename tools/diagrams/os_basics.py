"""Operating Systems: Introduction and Process Management."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "Operating Systems"
W = 1000


def intro(OUT):
    # 1 ---------------------------------------------------------------- what is an OS
    d = Diagram("os-layers", "Where the operating system sits", W, 460, "Programs never touch the hardware directly. They ask the operating system, and it decides who gets what.")
    for i, (ic, n) in enumerate((("user", "Asha"), ("user", "Ben"), ("user", "Kiran"))):
        d.node(f"u{i}", ic, 90 + i * 130, 80, n, size=44)
    d.box("apps", 30, 165, 470, 62, "Applications\nbrowser, editor, game, compiler, database", **layer("app"))
    d.box("os", 30, 245, 470, 110, "Operating system\nshell and system utilities\n\nkernel: processes, memory, files, devices, security", **layer("tra"))
    d.box("hw", 30, 373, 470, 62, "Hardware\nCPU, RAM, disk, network card, keyboard, screen", **layer("phy"))
    for y in (147, 228, 356):
        d.line([(265, y), (265, y + 16)], color=GREY, arrow=True)
    for i, (t, st) in enumerate((("As a resource manager\nTwo programs want the CPU, the disk or the last\nfree megabyte at the same moment. The OS decides\nwho goes first and for how long.", BLUEBOX),
                                 ("As an abstraction\nA program says \"open notes.txt\". The OS hides the\ndisk blocks, controllers and timing behind that\none simple request.", OKBOX),
                                 ("As a protector\nA bug in the game must not corrupt the editor's\nmemory or read another user's files. The OS\nkeeps programs apart.", WARN))):
        d.box(f"r{i}", 540, 80 + i * 121, 430, 108, t, **st)
    d.write(OUT)

    d = Diagram("user-mode-kernel-mode", "User mode and kernel mode", W, 430, "The CPU itself enforces the border. Dangerous instructions work only in kernel mode.")
    d.group("um", "internet", 30, 75, 940, 140, "User mode: restricted")
    d.group("km", "secure", 30, 265, 940, 140, "Kernel mode: full access to the hardware")
    for i, (n, t) in enumerate((("Browser", "own memory only"), ("Editor", "own memory only"), ("Game", "own memory only"))):
        d.box(f"a{i}", 60 + i * 170, 115, 155, 70, f"{n}\n{t}", **layer("app"))
    d.box("k", 60, 305, 495, 70, "Kernel\nscheduler, memory manager, file systems, device drivers", **KERNEL)
    d.line([(300, 188), (300, 300)], color=HOT, width=2.4, arrow=True); d.line([(500, 302), (500, 190)], color=GOOD, width=2.4, arrow=True)
    d.note(310, 244, "system call, interrupt or error", size=12, color="#9A3412", weight="bold"); d.note(510, 244, "return", size=12, color="#166534", weight="bold")
    d.box("n1", 600, 105, 345, 92, "Not allowed here\ntalk to devices directly, turn off interrupts,\nchange page tables. Trying it raises an error,\nand the kernel usually ends the program.", **dict(BADBOX, size=12))
    d.box("n2", 600, 295, 345, 92, "Why two modes?\nA crash in user mode ends one program.\nA crash in kernel mode stops the whole\nmachine (blue screen, kernel panic).", **dict(WARN, size=12))
    d.write(OUT)

    # 2 ---------------------------------------------------------------- types
    d = Diagram("cpu-use-by-os-type", "How operating systems learned to keep the CPU busy", W, 450, "Two jobs, A and B. Each computes, waits for the disk, then computes again.")
    A, B, I = proc("P1"), proc("P2"), dict(FREE, size=11)
    x0 = 250
    for r, (n, t, segs, cap) in enumerate((("Batch", "one job at a time", [("A", 0, 3), ("disk", 3, 7), ("A", 7, 10), ("B", 10, 13), ("disk", 13, 17), ("B", 17, 20)], "The CPU waits whenever the job waits. Done at 20."),
                                           ("Multiprogramming", "switch when a job waits", [("A", 0, 3), ("B", 3, 6), ("idle", 6, 7), ("A", 7, 10), ("B", 10, 13)], "B uses the CPU while A waits for the disk. Done at 13."),
                                           ("Time-sharing", "also switch on a timer", [("A", 0, 1), ("B", 1, 2), ("A", 2, 3), ("B", 3, 4), ("A", 4, 5), ("B", 5, 6), ("idle", 6, 9), ("A", 9, 10), ("B", 10, 11), ("A", 11, 12), ("B", 12, 13), ("A", 13, 14), ("B", 14, 15)], "Both users see progress almost at once. Response time matters more than speed."))):
        y = 90 + r * 112
        d.note(30, y + 20, n, size=14, color="#0F172A", weight="bold"); d.note(30, y + 38, t, size=12, color=GREY)
        for i, (p, a, b) in enumerate(segs):
            d.box(f"s{r}{i}", x0 + a * 35, y, (b - a) * 35, 42, p, **(A if p == "A" else B if p == "B" else I))
        d.note(x0, y + 64, cap, size=12, color="#334155")
    d.line([(x0, 416), (960, 416)], color=GREY, arrow=True); d.note(955, 434, "time", size=12, color=GREY, anchor="end")
    d.note(x0, 434, "dashed = the CPU has nothing to do", size=12, color=GREY)
    d.write(OUT)

    d = Diagram("os-types", "The main types of operating systems", W, 470, "What a system must do well decides which type fits.")
    cards = [("Batch", "collects similar jobs and\nruns them without a user", "payroll on a mainframe", "app"), ("Multiprogramming", "keeps several jobs in memory\nso the CPU never waits", "early UNIX", "app"),
             ("Time-sharing", "switches quickly, so every\nuser gets a fast reply", "Linux, Windows, macOS", "app"), ("Real-time", "must answer before a\nfixed deadline", "airbag, pacemaker: QNX", "dl"),
             ("Distributed", "many machines that look\nlike one computer", "Amoeba, Plan 9", "tra"), ("Network", "serves files, users and\nprinters to other machines", "Windows Server", "tra"),
             ("Mobile", "touch, battery and\napps in a sandbox", "Android, iOS", "net"), ("Embedded", "small and fixed purpose,\nlittle memory", "router, washing machine", "net")]
    for i, (n, t, e, k) in enumerate(cards):
        x, y = 30 + (i % 4) * 238, 80 + (i // 4) * 185
        d.box(f"c{i}", x, y, 226, 170, "", **layer(k))
        d.note(x + 113, y + 34, n, size=16, color="#0F172A", weight="bold", anchor="middle")
        d.note(x + 113, y + 66, t, size=12, color="#334155", anchor="middle")
        d.box(f"e{i}", x + 14, y + 118, 198, 36, e, **dict(INFO, align="center", header=False))
    d.write(OUT)

    # 3 ---------------------------------------------------------------- memory
    d = Diagram("memory-types", "Kinds of computer memory", W, 440, "RAM is the workbench, ROM holds the start-up instructions, and the disk is the cupboard.")
    N = {"m": (400, 80, 200, "Memory", "phy"), "p": (180, 160, 200, "Primary\nthe CPU reads it directly", "tra"), "s": (690, 160, 230, "Secondary\nHDD, SSD, optical disc", "net"),
         "ram": (60, 250, 170, "RAM\nvolatile", "app"), "rom": (330, 250, 170, "ROM\nkeeps its content", "dl"),
         "sr": (30, 340, 110, "SRAM\nCPU cache", "app"), "dr": (155, 340, 110, "DRAM\nmain memory", "app"), "pr": (290, 340, 80, "PROM\nonce", "dl"), "ep": (380, 340, 80, "EPROM\nUV light", "dl"), "ee": (470, 340, 90, "EEPROM\nelectrical", "dl"), "fl": (570, 340, 90, "Flash\nin blocks", "dl")}
    for a, b in (("m", "p"), ("m", "s"), ("p", "ram"), ("p", "rom"), ("ram", "sr"), ("ram", "dr"), ("rom", "pr"), ("rom", "ep"), ("rom", "ee"), ("rom", "fl")):
        x1, y1, w1, *_ = N[a]; x2, y2, w2, *_ = N[b]
        d.line([(x1 + w1 / 2, y1 + 54), (x2 + w2 / 2, y2)], color="#94A3B8")
    for k, (x, y, w, t, l) in N.items():
        d.box(k, x, y, w, 54, t, **layer(l))
    d.box("n", 700, 250, 270, 144, "How each one stores a bit\nSRAM: a flip-flop of about 6 transistors.\nFast, needs no refresh, takes more space.\n\nDRAM: one transistor and a tiny capacitor.\nThe charge leaks, so it is refreshed\nmany times a second.", **dict(WARN, size=12))
    d.note(500, 424, "Flash is a kind of EEPROM. It also stores the data in SSDs, USB sticks and phones.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("memory-hierarchy", "The memory hierarchy: fast and small, or slow and big", W, 440, "Typical values. Each level keeps copies of the data that the level above needs most.")
    for i, (n, t, s, ex, k) in enumerate((("Registers", "under 1 ns", "about 1 KB", "inside the CPU core", "app"), ("Cache (L1, L2, L3)", "1 – 20 ns", "32 KB – 64 MB", "SRAM on the CPU chip", "tra"), ("Main memory", "about 100 ns", "8 – 64 GB", "DRAM", "net"),
                                          ("SSD", "about 100 µs", "256 GB – 8 TB", "flash", "dl"), ("Hard disk", "about 10 ms", "1 – 20 TB", "spinning platters", "phy"))):
        w, y = 200 + i * 80, 80 + i * 62
        d.box(f"l{i}", 290 - w / 2, y, w, 54, f"{n}\n{ex}", **layer(k))
        d.note(610, y + 32, t, size=13, color="#0F172A", weight="bold"); d.note(760, y + 32, s, size=13, color="#334155")
    d.note(610, 68, "Access time", size=12, color=GREY, weight="bold"); d.note(760, 68, "Size", size=12, color=GREY, weight="bold")
    d.line([(930, 380), (930, 85)], color=HOT, width=2, arrow=True); d.note(945, 235, "faster", size=12, color="#9A3412"); d.note(945, 251, "dearer", size=12, color="#9A3412")
    d.note(500, 420, "If one register access took 1 second, main memory would take minutes and a hard disk would take months.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 4 ---------------------------------------------------------------- system calls
    d = Diagram("system-call-flow", "What happens when a program calls printf()", W, 450, "The API runs in user mode. Only the system call underneath crosses into the kernel.")
    d.group("u", "internet", 30, 75, 940, 160, "User mode"); d.group("k", "secure", 30, 260, 940, 160, "Kernel mode")
    d.box("a", 55, 120, 230, 80, "① Your program\nprintf(\"Hello\");\na normal function call", **layer("app"))
    d.box("b", 365, 120, 260, 80, "② C library (the API)\nformats the text, then\nprepares write(1, \"Hello\", 5)", **layer("tra"))
    d.box("c", 365, 305, 260, 80, "④ System call handler\nchecks the number and arguments,\nlooks up the function in a table", **KERNEL)
    d.box("e", 700, 305, 240, 80, "⑤ Kernel function\nwrites 5 bytes to the\nterminal's driver", **KERNEL)
    d.box("f", 700, 120, 240, 80, "⑥ Back in user mode\nreturn value: 5 bytes written\n(or −1 and errno)", **OKBOX)
    d.edge("a", "b", width=2); d.edge("b", "c", "③ trap: switch to kernel mode", color=HOT, width=2.4); d.edge("c", "e", width=2); d.edge("e", "f", "return", color=GOOD, width=2.4)
    d.box("n", 55, 305, 230, 80, "Cost\nfunction call: about 1 ns\nsystem call: 100 ns and more", **WARN)
    d.write(OUT)

    # 5 ---------------------------------------------------------------- virtualization
    d = Diagram("vm-vs-container", "Virtual machines vs containers", W, 470, "A virtual machine brings its own operating system. A container shares the one that is already running.")
    for g, (t, x) in enumerate((("Virtual machines", 30), ("Containers", 510))):
        d.group(f"g{g}", "plain", x, 75, 460, 330, t)
        d.box(f"hw{g}", x + 15, 355, 430, 38, "Server hardware", **layer("phy"))
    for i, (a, o) in enumerate((("App A", "Linux"), ("App B", "Windows"), ("App C", "Linux"))):
        x = 45 + i * 146
        d.box(f"a{i}", x, 110, 138, 44, a, **layer("app")); d.box(f"l{i}", x, 158, 138, 38, "libraries", **layer("tra", header=False)); d.box(f"o{i}", x, 200, 138, 96, f"Guest OS\n{o}\nown kernel\nseveral GB", **layer("dl"))
    d.box("hy", 45, 304, 430, 44, "Hypervisor", **layer("net"))
    for i in range(3):
        x = 525 + i * 146
        d.box(f"ca{i}", x, 158, 138, 44, f"App {'ABC'[i]}", **layer("app")); d.box(f"cl{i}", x, 206, 138, 38, "libraries", **layer("tra", header=False))
    d.box("ce", 525, 252, 430, 44, "Container runtime (Docker, containerd)", **layer("net")); d.box("co", 525, 304, 430, 44, "Host OS: one shared Linux kernel", **layer("dl"))
    d.note(740, 132, "no guest OS: starts in under a second, a few MB of overhead", size=12, color="#166534", weight="bold", anchor="middle")
    d.note(260, 432, "Strong isolation, any operating system, heavier", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(740, 432, "Light and fast, but all share one kernel", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("hypervisor-types", "Type 1 and Type 2 hypervisors", W, 380, "The difference is what lies under the hypervisor.")
    for g, (t, x, rows, ex) in enumerate((("Type 1: bare metal", 30, [("VM 1    ·    VM 2    ·    VM 3", "app"), ("Hypervisor", "net"), ("Hardware", "phy")], "VMware ESXi, Hyper-V, Xen, KVM. Used in data centres and clouds."),
                                          ("Type 2: hosted", 510, [("VM 1    ·    VM 2", "app"), ("Hypervisor (a normal program)", "net"), ("Host operating system", "dl"), ("Hardware", "phy")], "VirtualBox, VMware Workstation. Used on your laptop."))):
        d.group(f"g{g}", "plain", x, 75, 460, 270, t)
        y = 300 - 48 * len(rows)
        for i, (n, k) in enumerate(rows):
            d.box(f"r{g}{i}", x + 20, y + i * 48, 420, 42, n, **layer(k))
        d.note(x + 230, 326, ex, size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 6 ---------------------------------------------------------------- BIOS / UEFI
    d = Diagram("bios-vs-uefi-boot", "From power button to kernel: BIOS and UEFI", W, 410, "Both test the hardware first. They differ in how they find the operating system.")
    for g, (n, k, steps, note) in enumerate((("BIOS", "dl", ["Power on\n16-bit mode", "POST\ntest RAM, devices", "Read the MBR\nfirst 512 bytes", "Stage 1 loader\n446 bytes of code", "Stage 2 loader\ne.g. GRUB", "Kernel"], "The first loader is so small that it can only load a bigger one."),
                                             ("UEFI", "net", ["Power on\n32/64-bit mode", "POST\ntest RAM, devices", "Read the ESP\na real file system", "Check signature\nSecure Boot", "Run .efi file\ngrubx64.efi", "Kernel"], "UEFI understands files, so it can start the boot loader directly and check that nobody changed it."))):
        y = 80 + g * 158
        d.group(f"g{g}", "asg" if g == 0 else "edge", 30, y, 940, 145, n)
        for i, s in enumerate(steps):
            d.box(f"s{g}{i}", 48 + i * 153, y + 34, 137, 60, s, **layer(k if i not in (5,) else "app", size=12))
            if i: d.edge(f"s{g}{i-1}", f"s{g}{i}")
        d.note(500, y + 122, note, size=12, color="#334155", anchor="middle")
    d.write(OUT)

    d = Diagram("mbr-vs-gpt", "MBR and GPT: two ways to divide a disk", W, 400, "The partition table tells the computer where each part of the disk begins and ends.")
    d.note(30, 98, "MBR", size=15, color="#0F172A", weight="bold")
    row(d, "m", 30, 108, 64, [(150, "MBR sector\nboot code + table", layer("tra")), (197, "Partition 1", layer("app")), (197, "Partition 2", layer("app")), (197, "Partition 3", layer("app")), (199, "Partition 4\nthe last one", layer("app"))])
    d.note(30, 216, "GPT", size=15, color="#0F172A", weight="bold")
    row(d, "g", 30, 226, 64, [(95, "Protective\nMBR", layer("phy")), (130, "GPT header +\ntable", layer("tra")), (95, "ESP\nboot files", layer("net")), (160, "Partition 1", layer("app")), (160, "Partition 2", layer("app")), (170, "… up to 128", layer("app")), (130, "Backup of the\nheader + table", layer("tra"))])
    d.note(30, 190, "32-bit sector numbers: 2³² × 512 bytes = 2 TB at most. If the first sector is damaged, the whole table is lost.", size=12, color=GREY)
    d.note(30, 308, "64-bit sector numbers: disks far beyond 2 TB. CRC checksums find damage, and the copy at the end repairs it.", size=12, color=GREY)
    d.box("k", 30, 328, 940, 46, "MBR also allows one extended partition that holds logical ones, a workaround for the limit of four.", **dict(WARN, header=False, align="center"))
    d.write(OUT)

    # 7 ---------------------------------------------------------------- build pipeline
    d = Diagram("source-to-process", "From source code to a running process", W, 420, "Four tools work before the program runs. The loader does the last step each time you start it.")
    items = [("main.c", "source code", "file", None), ("Compiler", "C → assembly", "gear", "app"), ("Assembler", "assembly → machine code", "gear", "tra"), ("Linker", "joins object files\nand libraries", "gear", "net"), ("Loader", "copies it into RAM,\nstarts it", "gear", "dl"), ("Process", "running program", "cpu", None)]
    for i, (n, t, ic, k) in enumerate(items):
        x = 55 + i * 165
        d.node(f"n{i}", ic, x, 100, n, size=56); d.note(x + 28, 194, t, size=11, color=GREY, anchor="middle")
        if i: d.edge(f"n{i-1}", f"n{i}", ("main.i", "main.s", "main.o", "a.out", "")[i - 1] if i > 1 else "", width=2)
    d.group("s", "plain", 30, 240, 940, 150, "Two ways to add library code such as printf()")
    d.box("st", 50, 272, 440, 100, "Static linking\nThe linker copies the library into your program.\nBigger file, but it runs anywhere without extra files.\nA security fix in the library needs a new build.", **BLUEBOX)
    d.box("dy", 510, 272, 440, 100, "Dynamic linking\nThe program only notes \"I need libc\". The loader finds it\nat start (.so on Linux, .dll on Windows). Small files, one\ncopy in RAM for all programs, but the library must exist.", **OKBOX)
    d.write(OUT)

    # 8 ---------------------------------------------------------------- kernels
    d = Diagram("kernel-architectures", "Monolithic, microkernel and hybrid", W, 480, "The question is always the same: how much runs in kernel mode?")
    def col(g, x, t, user, kern, cap, st):
        d.group(f"g{g}", "plain", x, 75, 304, 375, t)
        for part, items_, y0, kind in ((0, user, 105, "app"), (1, kern, 245, None)):
            for i, s in enumerate(items_):
                w = 136
                d.box(f"b{g}{part}{i}", x + 12 + (i % 2) * 142, y0 + (i // 2) * 36, w if (len(items_) > 1 and not (len(items_) % 2 and i == len(items_) - 1)) else 278, 31, s, **(dict(layer("app") if s == "Applications" else layer("net"), header=False) if part == 0 else dict(KERNEL, header=False)))
        d.line([(x + 8, 236), (x + 296, 236)], color=BAD, width=1.6, dashed=True)
        d.box(f"c{g}", x + 12, 370, 280, 68, cap, **dict(st, size=11))
    col(0, 30, "Monolithic: Linux, BSD", ["Applications"], ["Scheduler", "Memory", "File systems", "Network", "Device drivers", "IPC"], "Fast: parts call each other directly\nA faulty driver can stop the whole\nsystem.", WARN)
    col(1, 348, "Microkernel: QNX, Minix, seL4", ["Applications", "File server", "Network server", "Driver", "Driver"], ["Scheduler", "Memory", "IPC"], "Robust: a crashed driver is restarted\nEvery request becomes messages\nbetween processes, which costs time.", OKBOX)
    col(2, 666, "Hybrid: Windows NT, macOS", ["Applications", "Some drivers", "Some services"], ["Scheduler", "Memory", "File systems", "Network", "Most drivers", "IPC"], "A compromise: structured like a micro-\nkernel, but most parts stay in the\nkernel for speed.", BLUEBOX)
    d.note(168, 228, "user mode", size=11, color=BAD, anchor="middle"); d.note(500, 228, "user mode", size=11, color=BAD, anchor="middle"); d.note(818, 228, "user mode", size=11, color=BAD, anchor="middle")
    d.write(OUT)

    d = Diagram("read-file-two-kernels", "Reading a file: function calls or messages?", W, 390, "The same request in a monolithic kernel and in a microkernel.")
    d.group("m", "asg", 30, 75, 940, 125, "Monolithic: 1 trip into the kernel"); d.group("u", "edge", 30, 220, 940, 145, "Microkernel: several messages and process switches")
    for i, (t, st) in enumerate((("App\nread()", layer("app")), ("File system", KERNEL), ("Disk driver", KERNEL), ("Disk", layer("phy")))):
        d.box(f"a{i}", 55 + i * 253, 115, 135, 56, t, **st)
        if i: d.edge(f"a{i-1}", f"a{i}", "system call" if i == 1 else "function call" if i == 2 else "", both=True, width=2)
    for i, (t, st, x) in enumerate((("App\nread()", layer("app"), 60), ("File server\n(a process)", layer("net"), 370), ("Disk driver\n(a process)", layer("net"), 680))):
        d.box(f"b{i}", x, 252, 165, 50, t, **st)
    d.box("bk", 60, 318, 785, 32, "Microkernel: passes every message on", **KERNEL)
    d.edge("b0", "b1", "message", both=True, width=2, color=HOT); d.edge("b1", "b2", "message", both=True, width=2, color=HOT)
    d.write(OUT)

    # 9 ---------------------------------------------------------------- boot
    d = Diagram("boot-sequence", "From the power button to the login screen", W, 470, "Each stage does just enough to start the next, bigger one.")
    st = [("Power", "The power supply\nstabilizes and the CPU\nis reset", "power", "phy"), ("Firmware", "BIOS or UEFI starts\nfrom flash memory", "chip", "dl"), ("POST", "Tests CPU, RAM and\nkeyboard. Errors beep", "gear", "dl"), ("Boot device", "Goes through the boot\norder: SSD, USB, network", "disk", "dl"),
          ("Boot loader", "GRUB or Windows Boot\nManager loads the kernel\nand the initramfs", "code", "tra"), ("Kernel", "Sets up memory, drivers\nand mounts the root\nfile system", "cpu", "net"), ("First process", "systemd (PID 1) starts\nservices in parallel", "gear", "app"), ("Login", "Display manager shows\nthe login screen", "user", "app")]
    for i, (n, t, ic, k) in enumerate(st):
        r, c = divmod(i, 4)
        c = c if r == 0 else 3 - c
        x, y = 30 + c * 238, 80 + r * 185
        d.box(f"b{i}", x, y, 215, 155, "", **layer(k))
        d.node(f"i{i}", ic, x + 14, y + 14, "", size=40); d.note(x + 66, y + 32, f"STEP {i + 1}", size=10.5, color=GREY, weight="bold"); d.note(x + 66, y + 51, n, size=15, color="#0F172A", weight="bold"); d.note(x + 14, y + 86, t, size=12, color="#334155")
        if i: d.edge(f"b{i-1}", f"b{i}", width=2.2, color=HOT)
    d.note(500, 446, "Steps 1–4: firmware   ·   step 5: boot loader   ·   step 6: kernel mode   ·   steps 7–8: user mode", size=12, color=GREY, anchor="middle")
    d.write(OUT)


def process(OUT):
    # 1 ---------------------------------------------------------------- states
    d = Diagram("process-states", "The five states of a process", W, 420, "Only one arrow leads into Running: a process must always pass through Ready first.")
    for id, x, y, t, k in (("new", 40, 110, "New\nbeing created", "phy"), ("rdy", 260, 190, "Ready\nwaits for the CPU", "app"), ("run", 560, 190, "Running\nuses the CPU", "net"), ("end", 820, 110, "Terminated\nfinished", "phy"), ("wait", 410, 320, "Waiting (blocked)\nfor I/O or an event", "dl")):
        d.box(id, x, y, 150, 60, t, **layer(k, size=13))
    d.edge("new", "rdy", width=2); d.note(168, 196, "admitted", size=11, color=GREY); d.edge("run", "end", "exit", width=2)
    d.line([(412, 205), (556, 205)], color=GOOD, width=2, arrow=True); d.note(484, 197, "scheduler picks it", size=11, color="#166534", anchor="middle")
    d.line([(558, 236), (414, 236)], color=HOT, width=2, arrow=True); d.note(484, 253, "time slice over", size=11, color="#9A3412", anchor="middle")
    d.edge("run", "wait", "asks for I/O", width=2, color=HOT); d.edge("wait", "rdy", "I/O done", width=2, color=GOOD)
    d.box("n", 745, 250, 225, 130, "Two arrows that don't exist\nWaiting → Running: after the I/O\nit must queue for the CPU again.\n\nReady → Waiting: only a running\nprocess can ask for I/O.", **dict(WARN, size=12))
    d.write(OUT)

    d = Diagram("seven-state-model", "The seven-state model: with swapping", W, 440, "When RAM is short, the medium-term scheduler moves whole processes to disk.")
    d.group("ram", "internet", 30, 75, 940, 190, "In main memory"); d.group("dsk", "panel", 30, 290, 940, 125, "Swapped out to disk")
    for id, x, y, t, k in (("new", 50, 120, "New", "phy"), ("rdy", 250, 120, "Ready", "app"), ("run", 500, 120, "Running", "net"), ("end", 790, 120, "Terminated", "phy"), ("blk", 640, 200, "Blocked", "dl"), ("sr", 250, 335, "Suspended Ready", "app"), ("sb", 640, 335, "Suspended Blocked", "dl")):
        d.box(id, x, y, 150, 46, t, **layer(k, size=13))
    d.edge("new", "rdy"); d.edge("rdy", "run", both=True); d.edge("run", "end"); d.edge("run", "blk", "I/O"); d.edge("blk", "rdy", "I/O done", points=[(460, 223)], color=GOOD)
    d.edge("rdy", "sr", "swap in / out", both=True, color=PURPLE, dashed=True, width=2); d.edge("blk", "sb", "swap out", color=PURPLE, dashed=True, width=2); d.edge("sb", "sr", "I/O done while on disk", color=GOOD, width=2)
    d.write(OUT)

    d = Diagram("process-memory-layout", "What a process looks like in memory", W, 500, "Heap and stack grow towards each other, so both can use the free space between them.")
    column(d, "m", 60, 85, 260, [(38, "Arguments, environment", layer("phy")), (66, "Stack\ngrows down", layer("app")), (92, "free space", FREE), (66, "Heap\ngrows up", layer("net")), (42, "BSS: globals set to 0", layer("dl")), (42, "Data: globals with a value", layer("dl")), (42, "Text: the code, read-only", layer("tra"))])
    d.line([(190, 192), (190, 216)], color=HOT, width=2.4, arrow=True); d.line([(190, 278), (190, 254)], color=HOT, width=2.4, arrow=True)
    d.note(330, 100, "high addresses", size=11, color=GREY); d.note(330, 470, "low addresses", size=11, color=GREY)
    d.box("c", 470, 85, 500, 236, "int counter = 5;              // data\nint table[1000];              // BSS\n\nint square(int n) {           // the code itself: text\n    int result = n * n;       // stack\n    return result;\n}\n\nint main() {\n    int x = 3;                // stack\n    int *p = malloc(400);     // p: stack, the 400 bytes: heap\n    x = square(x);            // a new stack frame, then removed\n    free(p);\n}", **CODE)
    d.box("n1", 470, 336, 245, 130, "Stack\nManaged automatically: a frame\nper function call. Too many nested\ncalls: stack overflow.", **dict(BLUEBOX, size=12)); d.box("n2", 725, 336, 245, 130, "Heap\nManaged by you (or by a garbage\ncollector). Memory that is never\nfreed: memory leak.", **dict(OKBOX, size=12))
    d.write(OUT)

    # 2 ---------------------------------------------------------------- program, process, thread
    d = Diagram("program-process-thread", "Program, process, thread", W, 432, "A program is a recipe. A process is the cooking. Threads are the cooks who share one kitchen.")
    d.node("f", "file", 60, 190, "browser.exe\nprogram on disk", size=60)
    for p, y in ((0, 80), (1, 245)):
        d.group(f"p{p}", "internet" if p == 0 else "net", 270, y, 700, 145, f"Process {p + 1}   ·   PID {4210 + p}   ·   its own memory")
        d.box(f"sh{p}", 290, y + 38, 230, 88, "Shared by its threads\ncode, globals, heap\nopen files", **layer("tra"))
        for t in range(3 if p == 0 else 1):
            d.box(f"t{p}{t}", 540 + t * 140, y + 38, 128, 88, f"Thread {t + 1}\nown stack\nown registers\nown PC", **layer("app"))
    d.edge("f", "p0", "start", width=2); d.edge("f", "p1", "start again", width=2)
    d.note(500, 412, "One program can run as many processes. They cannot see each other's memory; threads of one process can.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("threading-models", "User threads and kernel threads", W, 420, "The kernel schedules only kernel threads. The model decides how user threads are mapped onto them.")
    for i, (n, u, k, links, cap, st) in enumerate((("Many-to-one", 3, 1, [(0, 0), (1, 0), (2, 0)], "Switching is very cheap, but one\nblocking call stops all threads, and\nonly one CPU core is used.", BADBOX), ("One-to-one", 3, 3, [(0, 0), (1, 1), (2, 2)], "Real parallelism on several cores.\nEach thread costs kernel memory.\nLinux, Windows, macOS.", OKBOX),
                                                   ("Many-to-many", 4, 2, [(0, 0), (1, 0), (2, 1), (3, 1)], "Many light threads on a few kernel\nthreads. Go's goroutines and Java's\nvirtual threads follow this idea.", BLUEBOX))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 75, 304, 320, n)
        for a in range(u): d.ring(x + 152 + (a - (u - 1) / 2) * 68, 140, 20, stroke="#3B82F6", dashed=False, fill="#DBEAFE")
        for a in range(k): d.ring(x + 152 + (a - (k - 1) / 2) * 68, 250, 20, stroke="#1E293B", dashed=False, fill="#475569")
        for a, b in links: d.line([(x + 152 + (a - (u - 1) / 2) * 68, 162), (x + 152 + (b - (k - 1) / 2) * 68, 228)], color=GREY, width=1.8)
        d.line([(x + 10, 195), (x + 294, 195)], color=BAD, dashed=True); d.note(x + 14, 114, "user threads", size=11, color=GREY); d.note(x + 14, 288, "kernel threads", size=11, color=GREY)
        d.box(f"c{i}", x + 12, 304, 280, 78, cap, **dict(st, header=False))
    d.write(OUT)

    # 3 ---------------------------------------------------------------- PCB
    d = Diagram("pcb-structure", "Inside a Process Control Block", W, 470, "Everything the kernel must remember about a process while it is not running.")
    rows = [("Identification", "PID 4210, parent PID 1822, user ben", "app"), ("State", "Ready", "app"), ("Program counter", "0x4011B6: the next instruction", "net"), ("CPU registers", "stack pointer, general registers, flags", "net"), ("Scheduling", "priority 20, CPU time used, queue pointers", "tra"), ("Memory", "address of the page table, limits", "tra"), ("Open files, I/O", "0 keyboard, 1 screen, 3 notes.txt", "dl"), ("Accounting", "start time, limits", "phy")]
    for i, (a, b, k) in enumerate(rows):
        d.box(f"a{i}", 30, 85 + i * 44, 160, 44, a, **layer(k)); d.box(f"b{i}", 190, 85 + i * 44, 330, 44, b, **dict(INFO, header=False))
    d.note(275, 460, "Linux calls this structure task_struct.", size=12, color=GREY, anchor="middle")
    d.box("n1", 570, 85, 400, 84, "Saved at every context switch\nProgram counter and registers: with these, the process\ncontinues at exactly the same instruction, as if nothing\nhad happened.", **OKBOX)
    d.group("q", "panel", 570, 190, 400, 247, "The process table and the queues hold PCBs")
    for r, (n, c) in enumerate((("Ready queue", ["P2", "P4", "P5"]), ("Disk queue", ["P1"]), ("Running", ["P3"]))):
        y = 225 + r * 68
        d.note(585, y + 26, n, size=12, color="#0F172A", weight="bold")
        for i, p in enumerate(c):
            d.box(f"q{r}{i}", 690 + i * 90, y, 70, 42, f"{p}\nPCB", **proc(p))
            if i: d.edge(f"q{r}{i-1}", f"q{r}{i}")
    d.write(OUT)

    # 4 ---------------------------------------------------------------- context switch
    d = Diagram("context-switch", "A context switch, step by step", W, 510, "The CPU works for P1, then for the kernel, then for P2. The kernel part is pure overhead.")
    for x, n, st in ((170, "Process P1", proc("P1")), (430, "Kernel", KERNEL), (690, "Process P2", proc("P2"))):
        d.box(n, x - 75, 78, 150, 36, n, **st); d.line([(x, 114), (x, 480)], color="#CBD5E1", dashed=True)
    for i, (x, y, h, p) in enumerate(((170, 124, 60, "P1"), (690, 266, 70, "P2"), (170, 420, 56, "P1"))):
        d.box(f"r{i}", x - 16, y, 32, h, "", **proc(p)); d.note(x + (28 if x > 400 else -28), y + h / 2 + 4, "running", size=12, color="#0F172A", weight="bold", anchor="start" if x > 400 else "end")
    d.box("k1", 335, 192, 190, 66, "save state in PCB 1\nchoose the next process\nload state from PCB 2", **dict(INFO, header=False, align="center")); d.box("k2", 335, 346, 190, 66, "save state in PCB 2\nchoose the next process\nload state from PCB 1", **dict(INFO, header=False, align="center"))
    d.line([(188, 184), (333, 205)], color=HOT, width=2, arrow=True); d.note(262, 183, "timer interrupt", size=11, color="#9A3412", anchor="middle"); d.line([(527, 245), (672, 266)], color=GOOD, width=2, arrow=True)
    d.line([(672, 336), (527, 358)], color=HOT, width=2, arrow=True); d.note(604, 335, "system call", size=11, color="#9A3412", anchor="middle"); d.line([(333, 400), (188, 420)], color=GOOD, width=2, arrow=True)
    d.note(170, 300, "idle", size=12, color=GREY, anchor="middle")
    d.box("n", 790, 180, 185, 215, "What does it cost?\nDirect: about 1–5 µs to\nsave and load.\n\nHidden: the caches and\nthe TLB hold P1's data,\nso P2 starts slowly.\n\nBetween threads of one\nprocess, the memory map\nstays: cheaper.", **dict(WARN, size=12))
    d.write(OUT)

    # 5 ---------------------------------------------------------------- bursts
    d = Diagram("cpu-vs-io-bound", "CPU-bound and I/O-bound processes", W, 440, "Every process alternates between computing and waiting. The mix is what differs.")
    C_, I_ = proc("P1"), dict(FREE, size=12)
    for r, (n, t, seg) in enumerate((("CPU-bound", "video encoding", [("CPU", 9), ("I/O", 1), ("CPU", 8), ("I/O", 1), ("CPU", 5)]), ("I/O-bound", "text editor", [("", 1), ("I/O: wait for a key", 6), ("", 1), ("I/O: wait", 5), ("", 1), ("I/O: save the file", 7), ("", 1), ("wait", 2)]))):
        y, x = 88 + r * 78, 200
        d.note(30, y + 20, n, size=14, color="#0F172A", weight="bold"); d.note(30, y + 38, t, size=12, color=GREY)
        for i, (s, w) in enumerate(seg):
            d.box(f"s{r}{i}", x, y, w * 32, 46, s, **(C_ if s in ("CPU", "") else I_)); x += w * 32
    d.group("mix", "plain", 30, 252, 940, 160, "Why schedulers like a mix")
    d.note(50, 298, "CPU", size=13, color="#0F172A", weight="bold"); d.note(50, 340, "Disk", size=13, color="#0F172A", weight="bold")
    x = 110
    for i, (s, w) in enumerate((("P2", 1), ("P1", 6), ("P2", 1), ("P1", 5), ("P2", 1), ("P1", 7), ("P2", 1), ("P1", 4))):
        d.box(f"m{i}", x, 276, w * 32, 34, s, **proc(s)); x += w * 32
    x = 142
    for i, w in enumerate((6, 5, 7, 4)):
        d.box(f"k{i}", x, 318, (w) * 32 - 4, 34, "P2's request", **proc("P2", header=False)); x += (w + 1) * 32
    d.note(500, 384, "P2 (I/O-bound) needs the CPU only for a moment. If it gets it quickly, the CPU and the disk are both busy all the time.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 6 ---------------------------------------------------------------- IPC
    d = Diagram("ipc-models", "Two ways for processes to communicate", W, 420, "Shared memory is fast but needs care. Message passing is safer but copies the data.")
    for g, (t, kind) in enumerate((("Shared memory", "net"), ("Message passing", "asg"))):
        d.group(f"g{g}", kind, 30 + g * 480, 75, 460, 315, t)
    d.box("a", 50, 120, 120, 70, "Process A", **proc("P1")); d.box("b", 350, 120, 120, 70, "Process B", **proc("P2")); d.box("m", 200, 120, 120, 70, "Shared\nregion", **layer("tra"))
    d.edge("a", "m", both=True, width=2, color=HOT); d.edge("m", "b", both=True, width=2, color=HOT); d.box("k", 50, 215, 420, 34, "Kernel: only sets it up once", **KERNEL)
    d.box("t1", 50, 265, 420, 108, "No system call per access: the fastest IPC\nBoth can write at the same moment, so you must\nadd a mutex or semaphore yourself.\nshmget, shm_open, mmap", **OKBOX)
    d.box("c", 530, 120, 120, 70, "Process A", **proc("P1")); d.box("e", 830, 120, 120, 70, "Process B", **proc("P2")); d.box("k2", 530, 215, 420, 34, "Kernel buffer: message 3 | message 2 | message 1", **KERNEL)
    d.line([(590, 192), (590, 212)], color=HOT, width=2.4, arrow=True); d.line([(890, 213), (890, 194)], color=HOT, width=2.4, arrow=True); d.note(604, 207, "send()", size=11, color="#9A3412"); d.note(880, 207, "receive()", size=11, color="#9A3412", anchor="end")
    d.box("t2", 530, 265, 420, 108, "Two copies: A → kernel → B\nThe kernel handles ordering and waiting, so there is\nno race on the data. Also works between machines.\npipes, message queues, sockets", **BLUEBOX)
    d.write(OUT)

    d = Diagram("pipe-ls-grep", "How the shell runs  ls | grep \".txt\"", W, 390, "The output of the first program becomes the input of the second.")
    d.box("sh", 400, 80, 200, 50, "Shell\ncreates the pipe, then two children", **dict(layer("phy"), size=11)); d.box("ls", 60, 190, 200, 70, "ls\nstdout (1) → pipefd[1]", **proc("P1")); d.box("gr", 740, 190, 200, 70, "grep \".txt\"\nstdin (0) ← pipefd[0]", **proc("P2"))
    d.group("p", "panel", 350, 175, 300, 100, "Pipe: a buffer in the kernel")
    row(d, "pp", 365, 210, 44, [(90, "c.pdf", INFO), (90, "b.txt", INFO), (90, "a.txt", INFO)])
    d.edge("ls", "p", "write", color=HOT, width=2.4); d.edge("p", "gr", "read", color=HOT, width=2.4); d.edge("sh", "ls", "fork + exec", dashed=True); d.edge("sh", "gr", "fork + exec", dashed=True)
    for i, (t, st) in enumerate((("Buffer full?  ls sleeps until grep reads.", WARN), ("Buffer empty?  grep sleeps until ls writes.", BLUEBOX), ("ls exits?  grep reads \"end of file\" and finishes.", OKBOX))):
        d.box(f"n{i}", 30 + i * 318, 305, 304, 50, t, **dict(st, header=False))
    d.write(OUT)

    # 7 ---------------------------------------------------------------- zombie / orphan
    d = Diagram("zombie-vs-orphan", "Zombie and orphan processes", W, 440, "The difference is who ends first, and whether anybody collects the result.")
    for g, (t, kind) in enumerate((("Zombie: the child ends, the parent doesn't call wait()", "secure"), ("Orphan: the parent ends, the child is still running", "edge"))):
        d.group(f"g{g}", kind, 30, 75 + g * 172, 940, 160, t)
    def bar(id, x, y, w, t, st): d.box(id, x, y, w, 34, t, **st)
    d.note(50, 132, "Parent", size=12, color="#0F172A", weight="bold"); d.note(50, 184, "Child", size=12, color="#0F172A", weight="bold")
    bar("a", 130, 112, 640, "keeps running, never asks for the exit status", proc("P1")); bar("b", 220, 164, 210, "runs, then exit(0)", proc("P2")); bar("c", 430, 164, 340, "zombie: only its entry in the process table is left", BADBOX | dict(align="center"))
    d.line([(220, 146), (220, 162)], color=GREY, arrow=True); d.note(212, 158, "fork()", size=11, color=GREY, anchor="end"); d.box("s1", 790, 108, 165, 92, "Fix\nparent calls wait()\nor is ended; then PID 1\ncleans up", **dict(WARN, size=12))
    d.note(50, 304, "Parent", size=12, color="#0F172A", weight="bold"); d.note(50, 356, "Child", size=12, color="#0F172A", weight="bold")
    bar("e", 130, 284, 240, "ends first", proc("P1")); bar("f", 220, 336, 150, "running", proc("P2")); bar("h", 370, 336, 400, "orphan: keeps running, adopted by PID 1 (systemd)", OKBOX | dict(align="center"))
    d.line([(220, 318), (220, 334)], color=GREY, arrow=True); d.note(212, 330, "fork()", size=11, color=GREY, anchor="end"); d.line([(370, 300), (370, 334)], color=HOT, dashed=True); d.box("s2", 790, 280, 165, 92, "Harmless\nPID 1 calls wait() for\nit when it ends, so no\nzombie stays behind", **dict(OKBOX, size=12))
    d.write(OUT)

    d = Diagram("fork-exec-wait", "The life of a child process: fork, exec, wait, exit", W, 330, "This is what your shell does every time you type a command.")
    d.box("p1", 40, 100, 170, 60, "Shell (parent)\nPID 500", **proc("P1")); d.box("p2", 640, 100, 190, 60, "wait()\nthe parent sleeps", **proc("P1", dashed=True)); d.box("p3", 870, 100, 100, 60, "shows the\nprompt again", **proc("P1", header=False))
    d.box("c1", 250, 220, 170, 60, "Copy of the shell\nPID 501", **proc("P2")); d.box("c2", 455, 220, 170, 60, "ls\nstill PID 501", **proc("P2")); d.box("c3", 660, 220, 150, 60, "exit(0)\nstatus is kept", **proc("P2"))
    d.edge("p1", "p2", width=2); d.edge("p2", "p3", width=2); d.edge("p1", "c1", "fork()", color=HOT, width=2.2); d.edge("c1", "c2", "", color=HOT, width=2.2); d.note(438, 212, "exec()", size=12, color="#9A3412", weight="bold", anchor="middle"); d.edge("c2", "c3", width=2); d.edge("c3", "p2", "exit status", color=GOOD, width=2.2)
    d.note(500, 312, "fork() copies the process. exec() replaces the program inside it. The PID stays the same.", size=12, color=GREY, anchor="middle")
    d.write(OUT)


def build(root):
    intro(root / "Introduction" / "diagrams")
    process(root / "Process Management" / "diagrams")
