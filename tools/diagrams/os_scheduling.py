"""Operating Systems: Process Scheduling, Process Synchronization and Deadlocks."""
import math

from gen import Diagram
from kit import *
from os_sim import average, schedule

SUBJECT_DIR = "Operating Systems"
W = 1000


def scheduling(OUT):
    # 1 / 2 ------------------------------------------------------------ overview, queues
    d = Diagram("three-schedulers", "The three schedulers and what each one controls", W, 430, "They work at very different speeds: from minutes down to milliseconds.")
    d.box("job", 40, 170, 150, 64, "Job queue\non disk", **layer("phy")); d.box("rdy", 370, 170, 170, 64, "Ready queue\nin RAM", **layer("app")); d.box("cpu", 740, 170, 130, 64, "CPU", **layer("net", size=15)); d.box("sw", 370, 320, 170, 56, "Swapped out\non disk", **layer("phy")); d.box("io", 660, 320, 210, 56, "Waiting queues\ndisk, network, keyboard", **layer("dl"))
    d.edge("job", "rdy", width=2.4, color=HOT); d.edge("rdy", "cpu", width=2.4, color=HOT); d.edge("rdy", "sw", both=True, width=2.4, color=HOT); d.edge("cpu", "io", "I/O"); d.edge("io", "rdy", "I/O done", points=[(600, 270)])
    d.line([(805, 168), (805, 145), (455, 145), (455, 167)], color=GREY, arrow=True, dashed=True); d.note(770, 139, "time slice over", size=11, color=GREY, anchor="middle")
    d.box("l", 205, 80, 150, 76, "Long-term\nadmits jobs\nseconds to minutes", **WARN); d.box("s", 548, 78, 170, 46, "Short-term\nevery few ms", **dict(WARN, align="center")); d.box("m", 200, 285, 155, 76, "Medium-term\nswaps in and out\nwhen RAM is short", **WARN)
    d.note(500, 410, "Desktop systems have no long-term scheduler: every program you start is admitted at once.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("scheduling-queues", "A process moves from queue to queue", W, 450, "The queues are linked lists of PCBs. The state of a process is simply the queue it is in.")
    def queue(y, name, ps, k):
        d.box("q" + name, 60, y, 130, 46, name, **layer(k))
        for i, p in enumerate(ps):
            d.box(f"{name}{i}", 230 + i * 84, y + 2, 68, 42, p, **proc(p)); d.edge(("q" + name) if i == 0 else f"{name}{i-1}", f"{name}{i}")
    queue(95, "Ready queue", ["P2", "P4", "P5"], "app"); queue(200, "Disk queue", ["P1"], "dl"); queue(265, "Keyboard", ["P3"], "dl"); queue(330, "Child exits", [], "dl")
    d.box("cpu", 660, 88, 130, 60, "CPU", **layer("net", size=16)); d.box("end", 860, 95, 110, 46, "Terminated", **layer("phy")); d.edge("Ready queue2", "cpu", "dispatch", width=2.2, color=GOOD); d.edge("cpu", "end", "exit")
    for i, (y, t) in enumerate(((223, "asks for disk I/O"), (288, "waits for a key"), (353, "wait() for a child"))):
        d.line([(690 + i * 20, 150), (690 + i * 20, y), (500, y)], color=HOT, width=1.8, arrow=True); d.note(505, y - 6, t, size=11, color="#9A3412")
    d.line([(775, 150), (775, 400), (30, 400), (30, 118), (56, 118)], color=GREY, width=1.8, dashed=True, arrow=True); d.note(400, 393, "time slice over: back to the end of the ready queue", size=12, color=GREY, anchor="middle")
    d.note(500, 432, "When the event happens, the kernel moves the PCB from its waiting queue back to the ready queue.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 3 ---------------------------------------------------------------- preemption
    d = Diagram("preemptive-vs-nonpreemptive", "A short, urgent job arrives while a long one is running", W, 380, "P1 needs 10 ms. P2 is urgent, needs 2 ms and arrives at time 3.")
    for r, (n, seg, cap, st) in enumerate((("Non-preemptive", [("P1", 0, 10), ("P2", 10, 12)], "P2 waits 7 ms: nobody may interrupt P1. Fine for a report that prints at night, bad for a mouse click.", BADBOX), ("Preemptive", [("P1", 0, 3), ("P2", 3, 5), ("P1", 5, 12)], "P2 runs at once. P1 finishes 2 ms later, plus the small cost of two extra context switches.", OKBOX))):
        y = 95 + r * 140
        d.note(30, y + 26, n, size=14, color="#0F172A", weight="bold"); gantt(d, 180, y, seg, 62, prefix=f"g{r}"); d.box(f"c{r}", 180, y + 66, 744, 34, cap, **dict(st, header=False, align="center"))
    d.line([(366, 80), (366, 275)], color=HOT, dashed=True, width=1.8); d.note(372, 88, "P2 arrives", size=12, color="#9A3412", weight="bold")
    d.write(OUT)

    # 4 ---------------------------------------------------------------- scheduler / dispatcher
    d = Diagram("scheduler-vs-dispatcher", "The scheduler decides, the dispatcher acts", W, 360, "Both are part of the kernel and run one after the other.")
    for i, (n, t, st) in enumerate((("Timer interrupt", "P1's time slice\nis over", layer("phy")), ("Scheduler", "looks at the ready\nqueue: P2, P4, P5\nand picks P4", layer("app")), ("Dispatcher", "saves P1's registers\nloads P4's registers\nswitches the memory map\njumps to P4's code", layer("tra")), ("P4 runs", "in user mode", layer("net")))):
        d.box(f"b{i}", 30 + i * 240, 100, 200, 124, f"{n}\n{t}", **st)
        if i: d.edge(f"b{i-1}", f"b{i}", width=2.4, color=HOT)
    d.line([(270, 240), (270, 256), (710, 256), (710, 240)], color=BAD, width=2); d.note(490, 276, "overhead: no user program makes progress here", size=13, color=BAD, weight="bold", anchor="middle")
    d.line([(510, 290), (510, 306), (710, 306), (710, 290)], color="#7C3AED", width=2); d.note(610, 326, "dispatch latency", size=13, color="#5B21B6", weight="bold", anchor="middle")
    d.write(OUT)

    # 5 ---------------------------------------------------------------- criteria
    d = Diagram("scheduling-times", "Response, waiting and turnaround time of one process", W, 340, "P arrives at 2 and needs 5 ms of CPU time. It gets the CPU in two pieces.")
    X, U = 60, 62
    for i, (n, a, b) in enumerate((("other processes", 0, 4), ("P", 4, 7), ("other", 7, 10), ("P", 10, 12))):
        d.box(f"s{i}", X + a * U, 110, (b - a) * U, 46, n, **(proc("P1") if n == "P" else FREE))
    for t in (0, 2, 4, 7, 10, 12): d.note(X + t * U, 174, str(t), size=12, color=GREY, anchor="middle")
    d.line([(X + 2 * U, 90), (X + 2 * U, 160)], color=HOT, width=2, dashed=True); d.note(X + 2 * U, 84, "arrives", size=12, color="#9A3412", weight="bold", anchor="middle"); d.note(X + 12 * U, 100, "completes", size=12, color="#166534", weight="bold", anchor="middle")
    for y, a, b, t, c in ((200, 2, 4, "Response time = 4 − 2 = 2", BLUE), (235, 2, 12, "Turnaround time = 12 − 2 = 10", GOOD)):
        d.line([(X + a * U, y), (X + b * U, y)], color=c, width=4); d.note(X + b * U + 8, y + 4, t, size=13, color=c, weight="bold") if b < 10 else d.note(X + 7 * U, y - 8, t, size=13, color=c, weight="bold", anchor="middle")
    for a, b in ((2, 4), (7, 10)): d.line([(X + a * U, 275), (X + b * U, 275)], color=HOT, width=4)
    d.note(X + 5.5 * U, 279, "Waiting time = 2 + 3 = 5", size=13, color="#9A3412", weight="bold", anchor="middle")
    d.note(500, 318, "Check: waiting time = turnaround time − CPU burst = 10 − 5 = 5", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    # Gantt lessons ------------------------------------------------------
    def chart(name, title, sub, procs, runs, H, cap, scale=None, prio=False):
        """One process table on the left, one Gantt chart per run on the right."""
        d = Diagram(name, title, W, H, sub)
        head = ["Process", "Arrives", "Burst"] + (["Priority"] if prio else [])
        table(d, "t", 30, 85, [72, 64, 58] + ([64] if prio else []), [[p[0], p[1], p[2]] + ([p[3]] if prio else []) for p in procs], head=head)
        x0 = 330 if prio else 270
        for r, (label, pol, q) in enumerate(runs):
            g, s = schedule(procs, pol, q)
            y = 100 + r * 98
            sc = scale or (940 - x0) / max(sum(p[2] for p in procs), 1)
            d.note(x0, y - 8, label, size=13, color="#0F172A", weight="bold"); gantt(d, x0, y, g, sc, prefix=f"g{r}")
            d.note(x0 + g[-1][2] * sc, y - 8, f"average waiting time {average(s, 'wt'):.2f}   ·   turnaround {average(s, 'tat'):.2f}", size=12, color="#166534", weight="bold", anchor="end")
        d.note(500, H - 24, cap, size=12, color=GREY, anchor="middle")
        d.write(OUT)

    chart("fcfs-gantt", "FCFS: first come, first served", "Processes run in the order in which they arrive.", [("P1", 0, 5), ("P2", 1, 3), ("P3", 2, 8)], [("Gantt chart", "fcfs", None)], 270, "P2 needs only 3 units but waits 4, because P1 came first. FCFS never looks at the length of a job.")
    d = Diagram("convoy-effect", "The convoy effect: one long job holds everybody up", W, 380, "The same three jobs, all present at time 0. Only the order changes.")
    for r, (n, ps, c, st) in enumerate((("Long job first", [("P1", 0, 20), ("P2", 0, 2), ("P3", 0, 2)], "P2 and P3 stand behind P1 like cars behind a tractor.", BADBOX), ("Short jobs first", [("P2", 0, 2), ("P3", 0, 2), ("P1", 0, 20)], "P1 finishes 4 units later. The average falls to one seventh.", OKBOX))):
        g, s = schedule(ps, "fcfs"); y = 100 + r * 132
        d.note(30, y + 24, n, size=14, color="#0F172A", weight="bold"); gantt(d, 180, y, g, 32, prefix=f"g{r}")
        d.box(f"c{r}", 180, y + 64, 768, 34, f"average waiting time = ({' + '.join(str(v['wt']) for v in s.values())}) / 3 = {average(s, 'wt'):.0f}.  {c}", **dict(st, header=False, align="center"))
    d.write(OUT)
    A = [("P1", 0, 8), ("P2", 1, 4), ("P3", 2, 2), ("P4", 3, 1)]
    chart("sjf-gantt", "Shortest Job First (non-preemptive)", "Whenever the CPU becomes free, the shortest waiting job is chosen.", A, [("SJF", "sjf", None), ("FCFS, for comparison", "fcfs", None)], 320, "At time 0 only P1 has arrived, so it runs first although it is the longest. SJF can't take the CPU back.")
    chart("srtf-gantt", "Shortest Remaining Time First (preemptive SJF)", "Every arrival is a new chance to choose: whoever has the least work left gets the CPU.", A, [("SRTF", "srtf", None), ("SJF, for comparison", "sjf", None)], 320, "P1 is interrupted at time 1 and has to wait until all shorter jobs are finished. Good for the average, bad for P1.")
    chart("priority-gantt", "Priority scheduling (1 = highest priority)", "The same processes, without and with preemption.", [("P1", 0, 10, 3), ("P2", 1, 1, 1), ("P3", 2, 2, 4), ("P4", 3, 1, 2)], [("Non-preemptive", "prio", None), ("Preemptive", "prio_p", None)], 320, "With preemption, the urgent P2 and P4 run the moment they arrive. P3 has the lowest priority and runs last in both cases.", prio=True)
    chart("round-robin-gantt", "Round Robin: everyone gets a turn", "A process that is not finished after its quantum goes to the end of the queue.", [("P1", 0, 5), ("P2", 1, 4), ("P3", 2, 2)], [("Quantum = 2", "rr", 2), ("Quantum = 1", "rr", 1), ("Quantum = 5: the same as FCFS", "rr", 5)], 410, "A small quantum answers quickly but switches often. A quantum longer than every burst turns Round Robin into FCFS.")

    d = Diagram("round-robin-queue", "Round Robin with quantum 2: the ready queue at every step", W, 330, "P1 needs 5, P2 needs 4, P3 needs 2. New arrivals join before the process that was just stopped.")
    steps = [("0", "P1", "P2 P3 P1"), ("2", "P2", "P3 P1 P2"), ("4", "P3", "P1 P2"), ("6", "P1", "P2 P1"), ("8", "P2", "P1"), ("10", "P1", "")]
    left = {"0": "3 left", "2": "2 left", "4": "done", "6": "1 left", "8": "done", "10": "done"}
    for i, (t, p, q) in enumerate(steps):
        x = 30 + i * 158
        d.group(f"g{i}", "plain", x, 80, 150, 200, f"time {t}")
        d.box(f"r{i}", x + 15, 110, 120, 48, f"{p} runs\n{left[t]}", **proc(p)); d.note(x + 75, 182, "queue afterwards", size=11, color=GREY, anchor="middle")
        for k, n in enumerate(q.split()): d.box(f"q{i}{k}", x + 15 + k * 41, 192, 38, 34, n, **proc(n, size=11))
        if not q: d.note(x + 75, 214, "empty", size=12, color=GREY, anchor="middle")
        d.note(x + 75, 262, "front is left", size=10, color="#94A3B8", anchor="middle")
    d.note(500, 306, "P1 0–2, P2 2–4, P3 4–6, P1 6–8, P2 8–10, P1 10–11", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    # burst prediction ---------------------------------------------------
    d = Diagram("burst-prediction", "Guessing the next CPU burst with exponential averaging", W, 420, "Prediction = ½ × last burst + ½ × last prediction (α = 0.5). The first guess is 10.")
    act, tau = [6, 4, 6, 4, 13, 13, 13], [10]
    for a in act: tau.append(.5 * a + .5 * tau[-1])
    X, Y, U, V = 90, 330, 105, 16
    d.line([(X, 85), (X, Y), (X + 8 * U, Y)], color=GREY)
    for v in (4, 8, 12): d.line([(X, Y - v * V), (X + 7.9 * U, Y - v * V)], color="#F1F5F9", width=1); d.note(X - 10, Y - v * V + 4, str(v), size=11, color=GREY, anchor="end")
    for s, c in ((act, BLUE), (tau, HOT)):
        P = [(X + (i + .5) * U, Y - v * V) for i, v in enumerate(s)]
        d.line(P, color=c, width=2.6)
        for p in P: d.ring(*p, 4, stroke=c, dashed=False, fill="#FFFFFF")
    table(d, "t", 30, 346, [60] + [105] * 8, [["guess"] + [f"{v:g}" for v in tau]], h=26, size=11); d.note(X + 4.9 * U, 108, "real burst", size=13, color=BLUE, weight="bold"); d.note(X + 5.6 * U, 210, "guess", size=13, color="#9A3412", weight="bold")
    d.note(500, 398, "The guess follows the real bursts with a delay. Old bursts count less and less: ½, ¼, ⅛ …", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 10 / 11 ------------------------------------------------------------ MLQ, MLFQ
    d = Diagram("multilevel-queue", "Multilevel queue: every process has a fixed place", W, 400, "A process is assigned to one queue when it starts, and stays there.")
    for i, (n, t, a, k, share) in enumerate((("Queue 1: system", "highest priority", "Priority scheduling", "tra", "50%"), ("Queue 2: interactive", "editors, browsers", "Round Robin", "app", "30%"), ("Queue 3: batch", "backups, reports", "FCFS", "phy", "20%"))):
        y = 85 + i * 84
        d.box(f"n{i}", 30, y, 200, 62, f"{n}\n{t}", **layer(k))
        for j in range(4 - i): d.box(f"p{i}{j}", 260 + j * 52, y + 12, 44, 38, "", **layer(k, fill="#FFFFFF"))
        d.box(f"a{i}", 500, y, 170, 62, a, **layer(k, fill="#FFFFFF", header=False))
        d.line([(674, y + 31), (770, 200)], color=HOT if i == 0 else "#94A3B8", width=2.4 if i == 0 else 1.6, arrow=True); d.note(690, y + (12 if i == 0 else 62 if i == 2 else 24), share, size=12, color=GREY)
    d.box("cpu", 775, 165, 90, 70, "CPU", **layer("net", size=16))
    d.box("f1", 30, 336, 460, 40, "Fixed priority: queue 3 runs only if 1 and 2 are empty", **dict(BADBOX, header=False)); d.box("f2", 510, 336, 460, 40, "Time slices per queue (50 / 30 / 20%): nobody starves", **dict(OKBOX, header=False))
    d.write(OUT)

    d = Diagram("mlfq", "Multilevel feedback queue: the scheduler learns", W, 440, "New processes start at the top. Whoever uses a full time slice moves down.")
    for i, (n, q, k) in enumerate((("Q0", "Round Robin, 4 ms", "app"), ("Q1", "Round Robin, 8 ms", "tra"), ("Q2", "FCFS", "phy"))):
        y = 95 + i * 95
        d.box(f"q{i}", 130, y, 330, 56, f"{n}   ·   {q}", **layer(k, size=14)); d.line([(464, y + 28), (560, y + 28)], color=GREY, arrow=True); d.note(512, y + 20, "CPU", size=11, color=GREY, anchor="middle")
        if i: d.line([(400, y - 37), (400, y - 3)], color=HOT, width=2.4, arrow=True); d.note(412, y - 14, "used the whole slice", size=12, color="#9A3412", weight="bold")
    d.line([(30, 123), (126, 123)], color=GOOD, width=2.4, arrow=True); d.note(34, 114, "new", size=12, color="#166534", weight="bold")
    d.line([(126, 313), (80, 313), (80, 140), (126, 140)], color=PURPLE, width=2, dashed=True, arrow=True); d.note(22, 232, "boost", size=12, color="#5B21B6", weight="bold"); d.note(22, 248, "every 1 s", size=11, color="#5B21B6")
    d.box("e1", 590, 85, 380, 92, "Text editor: 1 ms of work, then waits for a key\nIt always gives the CPU back before its slice ends,\nso it stays in Q0 and reacts at once.", **OKBOX); d.box("e2", 590, 189, 380, 92, "Video encoder: needs 500 ms of CPU\nUses 4 ms in Q0, 8 ms in Q1, then lands in Q2 and\nworks there in the background.", **WARN); d.box("e3", 590, 293, 380, 76, "Priority boost\nFrom time to time everybody returns to Q0, so the\nencoder can't starve.", **dict(layer("tra", align="left")))
    d.note(500, 412, "The scheduler never has to know the burst times. It learns them by watching.", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    # 12 ----------------------------------------------------------------- aging
    d = Diagram("aging", "Aging: waiting makes a process more important", W, 400, "Every 5 seconds of waiting raise the priority of the low-priority process by one step.")
    X, Y, U, V = 90, 330, 32, 21
    d.line([(X, 90), (X, Y), (X + 640, Y)], color=GREY); d.note(X - 10, 84, "priority", size=12, color=GREY); d.note(X + 640, Y + 32, "seconds of waiting", size=12, color=GREY, anchor="end")
    d.line([(X, Y - 10 * V), (X + 630, Y - 10 * V)], color=BLUE, width=2.6); d.note(X + 10, Y - 10 * V - 8, "the stream of high-priority processes", size=12, color="#1E3A8A", weight="bold")
    pts = []
    for i in range(9): pts += [(X + i * 65, Y - (2 + i) * V), (X + (i + 1) * 65 if i < 8 else X + 8 * 65 + 1, Y - (2 + i) * V)]
    d.line(pts, color=HOT, width=2.8); d.line([(X, Y - 2 * V), (X + 630, Y - 2 * V)], color="#94A3B8", dashed=True); d.note(X + 440, Y - 2 * V + 16, "without aging: waits forever", size=12, color=GREY)
    for i in range(0, 10, 2): d.note(X + i * 65, Y + 16, str(i * 5), size=11, color=GREY, anchor="middle")
    d.ring(X + 8 * 65, Y - 10 * V, 7, stroke=GOOD, dashed=False, width=3, fill="#FFFFFF"); d.note(X + 8 * 65 + 12, Y - 10 * V + 22, "gets the CPU", size=13, color="#166534", weight="bold")
    d.note(X + 150, Y - 6.6 * V, "with aging: +1 every 5 s", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.box("n", 760, 110, 215, 170, "Afterwards\nIts priority falls back to\nthe original value.\n\nLinux reaches the same goal\ndifferently: it always runs\nthe task that has received\ntoo little CPU time.", **BLUEBOX)
    d.write(OUT)


def synchronization(OUT):
    d = Diagram("shared-resource", "Why synchronization is needed", W, 360, "Two threads, one bank account. Both are correct on their own. Together they lose money.")
    d.box("a", 40, 130, 200, 90, "Thread A\nwithdraws 100\nbalance = balance − 100", **proc("P1", size=12)); d.box("b", 760, 130, 200, 90, "Thread B\nwithdraws 200\nbalance = balance − 200", **proc("P2", size=12)); d.box("m", 400, 130, 200, 90, "Shared memory\nbalance = 1000", **layer("dl", size=15))
    d.edge("a", "m", "read + write", both=True, width=2.2, color=HOT); d.edge("b", "m", "read + write", both=True, width=2.2, color=HOT)
    d.box("r1", 40, 255, 450, 76, "Without synchronization\nBoth read 1000. The last one to write wins: 900 or 800.\nThe correct result is 700, and it comes out only sometimes.", **BADBOX); d.box("r2", 510, 255, 450, 76, "With synchronization\nB waits until A has finished reading and writing.\nThe result is always 700.", **OKBOX)
    d.write(OUT)

    d = Diagram("race-condition", "A race condition, instruction by instruction", W, 440, "count = count + 1 looks like one step. The CPU needs three, and a switch can happen between them.")
    rows = [("1", "read count → 5", "", "5"), ("2", "", "read count → 5", "5"), ("3", "add 1 → 6", "", "5"), ("4", "", "add 1 → 6", "5"), ("5", "write 6", "", "6"), ("6", "", "write 6", "6 ✕")]
    good = [("1", "read count → 5", "", "5"), ("2", "add 1 → 6", "", "5"), ("3", "write 6", "", "6"), ("4", "", "read count → 6", "6"), ("5", "", "add 1 → 7", "6"), ("6", "", "write 7", "7 ✓")]
    for g, (t, rs, kind) in enumerate((("Unlucky order: one update is lost", rows, "secure"), ("With a lock: one after the other", good, "net"))):
        x = 30 + g * 480
        d.group(f"g{g}", kind, x, 75, 460, 270, t)
        table(d, f"t{g}", x + 14, 105, [44, 156, 156, 76], [r for r in rs], head=["step", "Thread A", "Thread B", "count"], h=33)
    d.box("n", 30, 362, 940, 58, "Why it is so hard to find\nIt works 999,999 times and fails once, depending on when the timer fires. Adding a print statement changes the timing and can hide the bug.", **WARN)
    d.write(OUT)

    d = Diagram("critical-section", "The structure of a critical section", W, 420, "The entry section asks for permission, the exit section gives it back.")
    d.line([(60, 385), (30, 385), (30, 100), (56, 100)], color=GREY, width=1.8, arrow=True); d.note(38, 243, "repeat", size=11, color=GREY)
    for i, (n, t, st) in enumerate((("Entry section", "lock(m): wait until nobody is inside", layer("app")), ("Critical section", "read and change the shared data", dict(BADBOX, align="center")), ("Exit section", "unlock(m): let the next one in", layer("app")), ("Remainder section", "everything else, no shared data", layer("phy")))):
        d.box(f"s{i}", 90, 80 + i * 80, 330, 62, f"{n}\n{t}", **st)
        if i: d.edge(f"s{i-1}", f"s{i}", width=2)
    for i, (n, t, st) in enumerate((("① Mutual exclusion", "At most one process is inside at any time.\nBroken: wrong data.", BLUEBOX), ("② Progress", "If nobody is inside and somebody wants in, the choice\nmust not be delayed by processes that don't even want in.\nBroken: everyone waits although the room is empty.", OKBOX), ("③ Bounded waiting", "After you ask, others may enter only a limited number\nof times before you.\nBroken: starvation.", WARN))):
        d.box(f"r{i}", 480, 80 + i * 107, 490, 94, f"{n}\n{t}", **st)
    d.write(OUT)

    d = Diagram("peterson-trace", "Peterson's solution when both want to enter at once", W, 460, "flag says \"I want in\". turn says \"but you may go first\". Whoever writes turn last has to wait.")
    table(d, "t", 30, 85, [50, 230, 230, 100, 100, 70], [("1", "flag[0] = true", "", "T", "F", "–"), ("2", "", "flag[1] = true", "T", "T", "–"), ("3", "turn = 1", "", "T", "T", "1"), ("4", "", "turn = 0", "T", "T", "0"), ("5", "flag[1] but turn is 0: enters", "", "T", "T", "0"), ("6", "in the critical section", "flag[0] and turn 0: waits", "T", "T", "0"), ("7", "flag[0] = false", "", "F", "T", "0"), ("8", "", "flag[0] is false: enters", "F", "T", "0")],
          head=["step", "P0", "P1", "flag[0]", "flag[1]", "turn"], h=33, hot={(4, 1), (5, 1), (7, 2)})
    d.box("n", 830, 85, 145, 296, "Why it is safe\nBoth can't pass the\nloop together: turn\nhas only one value,\n0 or 1.\n\nWhy nobody waits\nfor ever\nWhen P0 comes back\nit sets turn = 1,\nwhich lets P1 go\nfirst.", **dict(OKBOX, size=12))
    d.note(500, 412, "P1 wrote turn last (step 4), so P1 is the polite one: P0 enters first.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(500, 434, "T = true, F = false. The loop is: while (flag[other] && turn == other) wait;", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("counting-semaphore", "A counting semaphore: a car park with 3 spaces", W, 400, "The value is the number of free spaces. A negative value shows how many cars are waiting.")
    rows = [("start", 3, 0, 0), ("A enters: wait()", 2, 1, 0), ("B enters: wait()", 1, 2, 0), ("C enters: wait()", 0, 3, 0), ("D arrives: wait()", -1, 3, 1), ("A leaves: signal()", 0, 3, 0)]
    for i, (t, v, n, w) in enumerate(rows):
        x = 30 + i * 158
        d.group(f"g{i}", "plain", x, 80, 150, 210, t)
        d.box(f"v{i}", x + 45, 108, 60, 44, str(v).replace("-", "−"), **dict(BADBOX if v < 0 else OKBOX if v > 0 else WARN, align="center", size=18))
        for k in range(3): d.box(f"s{i}{k}", x + 14 + k * 42, 170, 38, 44, ("ABC"[k] if i < 5 else "DBC"[k]) if k < n else "", **(proc("P1") if k < n else FREE))
        if w: d.box(f"w{i}", x + 56, 234, 38, 40, "D", **proc("P3")); d.note(x + 75, 228, "asleep", size=11, color="#9A3412", anchor="middle")
    d.box("n1", 30, 308, 460, 70, "wait() or P()\nvalue − 1. If the result is negative, the caller sleeps\nin the semaphore's queue.", **BLUEBOX); d.box("n2", 510, 308, 460, 70, "signal() or V()\nvalue + 1. If somebody is waiting (result ≤ 0), wake one\nof them up. Here: D.", **OKBOX)
    d.write(OUT)

    d = Diagram("spin-vs-block", "Spinning or sleeping while a lock is taken", W, 420, "T1 holds the lock, T2 wants it. Two CPU cores.")
    for r, (n, t, segs, cap, st) in enumerate((("Spinlock", "T2 keeps asking", [("runs", 0, 3, "P2"), ("spins: burns CPU", 3, 8, "P5"), ("critical section", 8, 12, "P2")], "T2 enters the moment the lock is free. Best if the wait is shorter than two context switches (a few µs).", WARN), ("Blocking lock", "T2 goes to sleep", [("runs", 0, 3, "P2"), ("switch", 3, 4, "idle"), ("asleep: another thread uses the core", 4, 8, "P4"), ("switch", 8, 9, "idle"), ("critical section", 9, 13, "P2")], "T2 starts a little later, but its core does useful work in the meantime. Best for long or unknown waits.", OKBOX))):
        y = 85 + r * 165
        d.note(30, y + 58, n, size=14, color="#0F172A", weight="bold"); d.note(30, y + 76, t, size=12, color=GREY); d.note(168, y + 17, "T1", size=12, color=GREY, anchor="end"); d.note(168, y + 63, "T2", size=12, color=GREY, anchor="end")
        d.box(f"h{r}", 180, y, 8 * 60, 30, "T1 holds the lock", **proc("P1"))
        for i, (s, a, b, p) in enumerate(segs): d.box(f"s{r}{i}", 180 + a * 60, y + 42, (b - a) * 60, 36, s, **proc(p, size=11, header=p != "idle"))
        d.box(f"c{r}", 180, y + 92, 780, 36, cap, **dict(st, header=False, align="center")); d.line([(660, y - 4), (660, y + 84)], color=GOOD, width=2, dashed=True)
    d.write(OUT)

    d = Diagram("monitor", "A monitor: a class that locks itself", W, 440, "Only one thread can be inside. Condition variables are waiting rooms inside the building.")
    d.group("m", "net", 330, 80, 400, 330, "Monitor: BoundedBuffer")
    d.box("e", 30, 180, 180, 76, "Entry queue\nthreads that want in\nT4, T5", **layer("app")); d.box("d", 355, 115, 350, 56, "Private data\nitems, count, capacity", **layer("dl")); d.box("a", 355, 185, 350, 66, "Active thread: T1\nruns put() or take()", **dict(OKBOX, align="center"))
    d.box("c1", 355, 300, 165, 88, "notFull\nproducers wait here\nT2", **layer("tra")); d.box("c2", 540, 300, 165, 88, "notEmpty\nconsumers wait here\nT3", **layer("tra"))
    d.edge("e", "a", "one at a time", width=2.2, color=HOT); d.edge("a", "c1", "wait()", both=True, width=1.8); d.edge("a", "c2", "signal()", both=True, width=1.8)
    d.box("n", 755, 80, 220, 330, "wait()\nThe thread releases the\nmonitor and sleeps. Now\nsomebody else can enter.\n\nsignal() / notify()\nwakes one sleeper. It has to\nget the monitor again before\nit continues.\n\nAlways wait in a loop:\nwhile (count == 0) wait();\nWhen the thread runs again,\nthe condition may already\nbe false.", **dict(INFO, size=12))
    d.write(OUT)

    d = Diagram("producer-consumer", "Producer–consumer: a buffer with 5 places", W, 420, "Three semaphores: two count places, one protects the buffer.")
    d.box("p", 40, 110, 170, 80, "Producer\nmakes an item", **proc("P1", size=14)); d.box("c", 790, 110, 170, 80, "Consumer\nuses an item", **proc("P2", size=14))
    for i in range(5): d.box(f"b{i}", 300 + i * 80, 115, 76, 70, ("item" if i < 3 else "empty"), **(layer("dl") if i < 3 else FREE))
    d.line([(214, 150), (296, 150)], color=HOT, width=2.4, arrow=True); d.line([(702, 150), (786, 150)], color=HOT, width=2.4, arrow=True)
    for i, (n, v, t) in enumerate((("empty", "2", "free places, starts at 5"), ("full", "3", "filled places, starts at 0"), ("mutex", "1", "one thread at the buffer"))): d.box(f"s{i}", 300 + i * 135, 200, 128, 58, f"{n} = {v}\n{t}", **dict(layer("tra"), size=10.5))
    d.box("pc", 40, 280, 300, 118, "wait(empty);   // a free place?\nwait(mutex);\nput the item into the buffer\nsignal(mutex);\nsignal(full);  // one more item", **CODE); d.box("cc", 660, 280, 300, 118, "wait(full);    // an item there?\nwait(mutex);\ntake an item from the buffer\nsignal(mutex);\nsignal(empty); // one more place", **CODE)
    d.box("n", 355, 280, 290, 118, "The order matters\nTaking mutex before empty is a deadlock:\nwith a full buffer the producer would sleep\nwhile holding the mutex, and the consumer\ncould never get in to make room.", **dict(BADBOX, size=12))
    d.write(OUT)

    d = Diagram("readers-writers", "Readers–writers: many may read, only one may write", W, 382, "Reading together is harmless. Writing needs the data for itself.")
    for g, (t, who, st, cap, cs) in enumerate((("Several readers", ["Reader", "Reader", "Reader"], "P2", "Allowed: nobody changes anything", OKBOX), ("One writer", ["Writer"], "P1", "Allowed: the writer is alone", OKBOX), ("Reader and writer", ["Reader", "Writer"], "P3", "Not allowed: the reader could see a\nhalf-finished change", BADBOX))):
        x = 30 + g * 318
        d.group(f"g{g}", "plain", x, 75, 304, 210, t); d.box(f"d{g}", x + 92, 180, 120, 40, "Data", **layer("dl"))
        for i, w in enumerate(who):
            bx = x + 152 + (i - (len(who) - 1) / 2) * 94 - 42; d.box(f"w{g}{i}", bx, 108, 84, 38, w, **proc("P1" if w == "Writer" else "P2")); d.line([(bx + 42, 148), (x + 152 + (i - (len(who) - 1) / 2) * 30, 177)], color=BAD if g == 2 else GOOD, width=2, arrow=True)
        d.box(f"c{g}", x + 12, 234, 280, 40, cap, **dict(cs, header=False, align="center", size=11))
    d.box("n1", 30, 300, 460, 52, "Readers first: new readers keep coming in,\nso a writer may starve.", **dict(WARN, header=False)); d.box("n2", 510, 300, 460, 52, "Writers first: once a writer waits, no new reader starts.\nNow readers may starve. A fair queue avoids both.", **dict(BLUEBOX, header=False))
    d.write(OUT)

    d = Diagram("dining-philosophers", "The dining philosophers", W, 460, "Five philosophers, five forks. Each needs the fork on the left and the one on the right.")
    cx, cy = 235, 265
    d.ring(cx, cy, 88, stroke="#CBD5E1", dashed=False, fill="#F8FAFC")
    pos = [(cx + 145 * math.cos(math.radians(72 * i - 90)), cy + 145 * math.sin(math.radians(72 * i - 90))) for i in range(5)]
    fork = [(cx + 100 * math.cos(math.radians(72 * i - 54)), cy + 100 * math.sin(math.radians(72 * i - 54))) for i in range(5)]
    for i in range(5):
        d.line([pos[i], fork[i - 1]], color=GOOD, width=3); d.line([pos[i], fork[i]], color=BAD, width=1.8, dashed=True)
    for i, (x, y) in enumerate(pos): d.node(f"p{i}", "philosopher", x - 21, y - 21, "", size=42); d.note(x, y - 27 if i != 2 and i != 3 else y + 37, f"P{i}", size=12, color="#0F172A", weight="bold", anchor="middle")
    for i, (x, y) in enumerate(fork): d.box(f"f{i}", x - 17, y - 11, 34, 22, f"F{(i + 1) % 5}", **dict(layer("dl"), size=11))
    d.note(cx, cy - 3, "━ holds", size=12, color=GOOD, weight="bold", anchor="middle"); d.note(cx, cy + 15, "╌ waits for", size=12, color=BAD, weight="bold", anchor="middle")
    d.box("a", 470, 80, 500, 84, "The deadlock\nEveryone picks up one fork at the same moment. Now each waits for\nthe neighbour's fork, in a circle. Nobody eats, nobody lets go.", **BADBOX)
    d.box("b", 470, 178, 500, 245, "Four ways out\n\n① Order the forks: always take the lower number first. P0 and P4\n     then both want F0 first, so one waits with empty hands.\n\n② Let at most four sit down at the same time. One of them\n     always gets two forks.\n\n③ Take both forks or none, inside one critical section.\n\n④ Odd philosophers start with the left fork, even ones\n     with the right fork.", **OKBOX)
    d.write(OUT)


def deadlocks(OUT):
    def P(d, id, cx, cy, t=None): d.ring(cx, cy, 26, stroke=PROC[id[:2]][1], dashed=False, fill=PROC[id[:2]][0]); d.note(cx, cy + 5, t or id, size=14, color="#0F172A", weight="bold", anchor="middle")
    def arrow(d, a, b, color, ra=28, rb=28, dashed=False):
        L = math.dist(a, b); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        d.line([(a[0] + ux * ra, a[1] + uy * ra), (b[0] - ux * rb, b[1] - uy * rb)], color=color, width=2.2, arrow=True, dashed=dashed)
    # 1 ---------------------------------------------------------------- basics
    d = Diagram("deadlock-cycle", "A deadlock: each holds what the other one needs", W, 390, "Circle = process, square = resource. This picture is called a resource allocation graph.")
    p1, p2, r1, r2 = (130, 230), (430, 230), (280, 130), (280, 330)
    d.box("R1", 253, 103, 54, 54, "R1", **layer("dl", size=14)); d.box("R2", 253, 303, 54, 54, "R2", **layer("dl", size=14)); P(d, "P1", *p1); P(d, "P2", *p2)
    arrow(d, r1, p1, GOOD, 36); arrow(d, p1, r2, BAD, 28, 36, True); arrow(d, r2, p2, GOOD, 36); arrow(d, p2, r1, BAD, 28, 36, True)
    d.note(170, 158, "held by", size=12, color="#166534", anchor="middle"); d.note(392, 158, "wants", size=12, color=BAD, anchor="middle"); d.note(168, 306, "wants", size=12, color=BAD, anchor="middle"); d.note(392, 306, "held by", size=12, color="#166534", anchor="middle")
    d.box("c", 540, 85, 430, 142, "// Thread 1              // Thread 2\nlock(printer);           lock(scanner);\n// --- the CPU switches here ---\nlock(scanner); // waits  lock(printer); // waits\ncopy();                  copy();\nunlock(scanner);         unlock(printer);\nunlock(printer);         unlock(scanner);", **CODE)
    d.box("n", 540, 242, 430, 118, "Follow the arrows\nR1 → P1 → R2 → P2 → R1: the circle is closed.\n\nBoth threads run correctly on their own. The deadlock appears\nonly when the switch happens between the two lock() calls.", **WARN)
    d.write(OUT)

    d = Diagram("four-conditions", "The four conditions for a deadlock", W, 400, "All four must hold at the same time. Remove one, and a deadlock is impossible.")
    for i, (n, t, e, f, k) in enumerate((("Mutual exclusion", "Only one process can use\nthe resource at a time.", "a printer, a mutex", "Share it: read-only files", "app"), ("Hold and wait", "A process keeps what it has\nwhile it waits for more.", "holds the printer,\nwaits for the scanner", "Request everything at once", "tra"), ("No preemption", "Nobody can take a resource\naway. It must be given back.", "a half-printed page", "Take it back and retry later", "net"), ("Circular wait", "P1 waits for P2, P2 waits\nfor P3, P3 waits for P1.", "a roundabout full of cars", "Always lock in the same order", "dl"))):
        x = 30 + i * 238
        d.box(f"b{i}", x, 80, 226, 250, "", **layer(k)); d.note(x + 113, 112, f"{i + 1}. {n}", size=15, color="#0F172A", weight="bold", anchor="middle"); d.note(x + 113, 144, t, size=12, color="#334155", anchor="middle"); d.note(x + 113, 200, "e.g. " + e, size=12, color=GREY, anchor="middle")
        d.box(f"f{i}", x + 12, 250, 202, 64, f"How to break it\n{f}", **dict(OKBOX, align="center"))
    d.note(500, 368, "In practice, almost every program breaks number 4: agree on one order for all locks.", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    d = Diagram("rag-cycle-cases", "Does a cycle always mean deadlock?", W, 400, "It depends on how many copies (instances) of each resource exist. Dots are instances.")
    for g, (t, x) in enumerate((("One instance each: a cycle is a deadlock", 30), ("Several instances: a cycle may be harmless", 510))): d.group(f"g{g}", "plain", x, 75, 460, 235, t)
    P(d, "P1", 120, 200); P(d, "P2", 400, 200)
    for n, x, y in (("R1", 233, 105), ("R2", 233, 235)): d.box(n, x, y, 54, 54, n, **layer("dl"))
    arrow(d, (260, 132), (120, 200), GOOD, 36); arrow(d, (120, 200), (260, 262), BAD, 28, 36, True); arrow(d, (260, 262), (400, 200), GOOD, 36); arrow(d, (400, 200), (260, 132), BAD, 28, 36, True)
    P(d, "P1", 580, 200); P(d, "P2", 840, 200); P(d, "P3", 930, 132)
    for n, x, y in (("R3", 683, 105), ("R4", 683, 235)): d.box(n, x, y, 70, 54, f"{n}\n" + ("●  ●" if n == "R3" else "●"), **layer("dl"))
    arrow(d, (718, 132), (580, 200), GOOD, 42); arrow(d, (580, 200), (718, 262), BAD, 28, 42, True); arrow(d, (718, 262), (840, 200), GOOD, 42); arrow(d, (840, 200), (718, 132), BAD, 28, 42, True); arrow(d, (718, 118), (930, 132), GOOD, 42)
    d.box("a", 30, 324, 460, 54, "P1 and P2 wait for each other. No other process\ncan help.", **dict(BADBOX, header=False)); d.box("b", 510, 324, 460, 54, "P3 holds one R3 and waits for nothing. When it finishes,\nP2 gets that R3, finishes, and then P1 can continue.", **dict(OKBOX, header=False))
    d.write(OUT)

    # 2 ---------------------------------------------------------------- prevention
    d = Diagram("lock-ordering", "Lock ordering: the most practical way to prevent deadlock", W, 380, "Rule: number all locks, and always take the lower number first.")
    for g, (t, kind, c1, c2, cap, st) in enumerate((("No rule", "secure", "transfer(A → B)\nlock(A)\nlock(B)", "transfer(B → A)\nlock(B)\nlock(A)", "T1 holds A and wants B. T2 holds B and wants A: deadlock.", BADBOX), ("Always the lower account number first", "net", "transfer(A → B)\nlock(A)\nlock(B)", "transfer(B → A)\nlock(A)   ← changed\nlock(B)", "T2 waits for A before it holds anything. No circle is possible.", OKBOX))):
        x = 30 + g * 480
        d.group(f"g{g}", kind, x, 75, 460, 220, t); d.box(f"a{g}", x + 15, 110, 205, 100, c1, **dict(CODE, size=13)); d.box(f"b{g}", x + 240, 110, 205, 100, c2, **dict(CODE, size=13)); d.box(f"c{g}", x + 15, 228, 430, 50, cap, **dict(st, header=False, align="center"))
    d.note(500, 326, "Why it works: in a circle, somebody must hold a high number and wait for a low one. The rule forbids exactly that.", size=13, color="#0F172A", weight="bold", anchor="middle"); d.note(500, 350, "Example: account A has number 101 and account B has number 205, so A is always locked first.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # 3 ---------------------------------------------------------------- avoidance
    d = Diagram("safe-unsafe-states", "Safe, unsafe and deadlocked", W, 400, "An unsafe state is not yet a deadlock. It means that the system can no longer rule one out.")
    d.box("s", 30, 85, 420, 280, "", fill="#F0FDF4", stroke="#86EFAC", color="#166534"); d.box("u", 230, 120, 200, 210, "", fill="#FFFBEB", stroke="#FCD34D", color="#78350F"); d.box("x", 270, 200, 120, 100, "Deadlock", **dict(BADBOX, align="center", size=14)); d.note(120, 230, "Safe", size=18, color="#166534", weight="bold", anchor="middle"); d.note(330, 160, "Unsafe", size=16, color="#92400E", weight="bold", anchor="middle")
    d.note(500, 98, "12 tape drives, 3 processes", size=14, color="#0F172A", weight="bold")
    table(d, "t", 500, 108, [90, 90, 90, 110], [("P0", 10, 5, 5), ("P1", 4, 2, 2), ("P2", 9, 2, 7)], head=["Process", "Maximum", "Has now", "Still needs"], h=28)
    d.box("a", 500, 236, 470, 60, "Free: 3 → safe\nP1 (needs 2) finishes → 5 free, P0 (needs 5) finishes → 10 free, then P2", **dict(OKBOX, size=12)); d.box("b", 500, 306, 470, 60, "Now give 1 more to P2 → free: 2 → unsafe\nP1 finishes → 4 free. But P0 needs 5 and P2 needs 6: nobody can go on", **dict(BADBOX, size=12))
    d.write(OUT)

    # 4 ---------------------------------------------------------------- banker
    d = Diagram("bankers-safety-check", "Banker's algorithm: looking for a safe sequence", W, 420, "Find a process whose need fits into what is free. It finishes and returns everything. Repeat.")
    steps = [("start", "", "", (3, 3, 2)), ("P1", "1 2 2", "2 0 0", (5, 3, 2)), ("P3", "0 1 1", "2 1 1", (7, 4, 3)), ("P4", "4 3 1", "0 0 2", (7, 4, 5)), ("P0", "7 4 3", "0 1 0", (7, 5, 5)), ("P2", "6 0 0", "3 0 2", (10, 5, 7))]
    for i, (p, need, al, w) in enumerate(steps):
        x = 30 + i * 160
        d.box(f"p{i}", x, 90, 140, 40, "Free at the start" if i == 0 else f"{p} finishes", **dict(INFO if i == 0 else BLUEBOX, align="center", size=12 if i == 0 else 14))
        if i: d.note(x + 70, 156, f"needs  ({need.replace(' ', ', ')})", size=12, color="#334155", anchor="middle"); d.note(x + 70, 176, f"returns  ({al.replace(' ', ', ')})", size=12, color="#166534", anchor="middle"); d.line([(x - 18, 222), (x - 3, 222)], color=HOT, width=2.4, arrow=True)
        for k, (n, c) in enumerate(zip("ABC", ("#3B82F6", "#22C55E", "#F97316"))): d.box(f"w{i}{k}", x + k * 47, 200, 45, 44, f"{n}\n{w[k]}", fill="#FFFFFF", stroke=c, color="#0F172A", header=True)
    d.box("r", 30, 268, 940, 44, "Safe sequence:  P1 → P3 → P4 → P0 → P2.   Everyone can finish, so the state is safe.", **dict(OKBOX, align="center", size=15))
    d.box("n", 30, 326, 460, 72, "Check of the first step\nP1 needs (1, 2, 2) and (3, 3, 2) is free: 1 ≤ 3, 2 ≤ 3, 2 ≤ 2.\nP0 needs (7, 4, 3): 7 > 3, so it can't be first.", **INFO); d.box("n2", 510, 326, 460, 72, "Several answers are possible\nP3 could also start. If one safe sequence exists, the state is\nsafe; you don't have to find all of them.", **INFO)
    d.write(OUT)

    # 5 / 6 ------------------------------------------------------------ detection, strategies
    d = Diagram("wait-for-graph", "From the resource graph to the wait-for graph", W, 400, "Leave out the resources: an arrow now means \"waits for\". A circle means deadlock (one instance each).")
    d.group("a", "plain", 30, 75, 460, 300, "Resource allocation graph"); d.group("b", "plain", 510, 75, 460, 300, "Wait-for graph")
    A = {"P1": (110, 140), "P2": (260, 140), "P3": (410, 140), "P4": (110, 320)}
    for k, v in A.items(): P(d, k, *v)
    B = {"R1": (185, 230), "R2": (335, 230), "R3": (410, 320), "R4": (60 + 200, 320)}
    for k, (x, y) in B.items(): d.box(k, x - 22, y - 20, 44, 40, k, **layer("dl"))
    for a, b, c in (("P1", "R1", 0), ("R1", "P2", 1), ("P2", "R2", 0), ("R2", "P3", 1), ("P3", "R3", 0), ("P4", "R4", 0)): arrow(d, {**A, **B}[a], {**A, **B}[b], GOOD if c else BAD, 32, 32, not c)
    d.line([(388, 334), (300, 358), (74, 358), (60, 230), (84, 158)], color=GOOD, width=2.2, arrow=True); d.line([(282, 306), (300, 280), (272, 170)], color=GOOD, width=2.2, arrow=True)
    C = {"P1": (590, 150), "P2": (740, 150), "P3": (890, 150), "P4": (740, 300)}
    for k, v in C.items(): P(d, k, *v)
    arrow(d, C["P1"], C["P2"], BAD); arrow(d, C["P2"], C["P3"], BAD); d.line([(888, 122), (888, 104), (592, 104), (592, 120)], color=BAD, width=2.2, arrow=True); arrow(d, C["P4"], C["P2"], GREY)
    d.note(740, 356, "P1 → P2 → P3 → P1: deadlock", size=13, color=BAD, weight="bold", anchor="middle"); d.note(785, 305, "P4 is stuck too, but", size=12, color=GREY); d.note(785, 321, "is not part of the circle", size=12, color=GREY)
    d.write(OUT)

    d = Diagram("deadlock-strategies", "Four ways to deal with deadlocks", W, 370, "From strict to relaxed. The stricter the method, the more resources stay unused.")
    for i, (n, q, h, w, k) in enumerate((("Prevention", "Make it impossible", "Break one of the four\nconditions by a fixed rule", "Lock ordering in\nkernels and programs", "net"), ("Avoidance", "Check every request", "Grant it only if the state\nstays safe (Banker's)", "Rare: needs the maximum\ndemand in advance", "app"), ("Detection", "Allow it, then repair", "Search for a circle, then\nend or roll back a victim", "Databases:\nMySQL, PostgreSQL", "tra"), ("Ignorance", "Do nothing", "Assume it is rare. The user\nrestarts the program", "Linux and Windows,\nfor user programs", "phy"))):
        x = 30 + i * 238
        d.box(f"b{i}", x, 80, 226, 215, "", **layer(k)); d.note(x + 113, 112, n, size=17, color="#0F172A", weight="bold", anchor="middle"); d.note(x + 113, 134, f"\"{q}\"", size=12, color=GREY, anchor="middle"); d.note(x + 113, 168, h, size=12, color="#334155", anchor="middle"); d.box(f"w{i}", x + 12, 222, 202, 58, w, **dict(INFO, align="center", header=False))
    d.line([(40, 322), (960, 322)], color=HOT, width=2, arrow=True); d.note(40, 344, "strict, safe, more overhead", size=12, color="#9A3412"); d.note(960, 344, "relaxed, fast, more risk", size=12, color="#9A3412", anchor="end")
    d.write(OUT)

    # 7 ---------------------------------------------------------------- starvation
    d = Diagram("deadlock-starvation-livelock", "Deadlock, starvation, livelock", W, 390, "In all three somebody makes no progress. The reason is different.")
    for i, (n, pic, t, sol, st) in enumerate((("Deadlock", [("P1", "waits for P2"), ("P2", "waits for P1")], "All are asleep and wait for each other.\nIt never ends by itself.", "Fix: lock order, or end one of them", BADBOX), ("Starvation", [("P1", "runs"), ("P2", "runs"), ("P3", "always passed over")], "The system works, but one process\nis never chosen.", "Fix: aging, fair queues", WARN), ("Livelock", [("P1", "steps aside"), ("P2", "steps aside")], "Both are busy reacting to each other,\nlike two people in a corridor.", "Fix: wait a random time, then retry", BLUEBOX))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 75, 304, 290, n)
        for j, (p, s) in enumerate(pic): d.box(f"p{i}{j}", x + 20, 108 + j * 42, 60, 34, p, **proc(p)); d.note(x + 92, 130 + j * 42, s, size=13, color="#334155")
        d.box(f"t{i}", x + 12, 246, 280, 50, t, **dict(st, header=False)); d.box(f"s{i}", x + 12, 306, 280, 42, sol, **dict(OKBOX, header=False, align="center"))
    d.write(OUT)


def build(root):
    scheduling(root / "Process Scheduling" / "diagrams")
    synchronization(root / "Process Synchronization" / "diagrams")
    deadlocks(root / "Deadlocks" / "diagrams")
