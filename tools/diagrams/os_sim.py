"""Small simulators, so that every worked example in the Operating Systems notes is computed, not typed by hand."""


def schedule(procs, policy, quantum=None):
    """procs = [(name, arrival, burst, priority)]. Returns (gantt, stats); gantt = [(name, start, end)].
    policy: fcfs, sjf, srtf, prio, prio_p (lower number = higher priority), rr."""
    arrival = {p[0]: p[1] for p in procs}
    burst = {p[0]: p[2] for p in procs}
    prio = {p[0]: (p[3] if len(p) > 3 else 0) for p in procs}
    order = {p[0]: i for i, p in enumerate(procs)}
    left, t, gantt, done, first = dict(burst), 0, [], {}, {}

    def add(n, a, b):
        first.setdefault(n, a)
        if gantt and gantt[-1][0] == n and gantt[-1][2] == a:
            gantt[-1] = (n, gantt[-1][1], b)
        else:
            gantt.append((n, a, b))

    if policy == "rr":
        queue, waiting = [], sorted(procs, key=lambda p: (p[1], order[p[0]]))
        def admit(now):
            while waiting and waiting[0][1] <= now:
                queue.append(waiting.pop(0)[0])
        admit(0)
        while queue or waiting:
            if not queue:
                t = waiting[0][1]; admit(t)
            n = queue.pop(0)
            run = min(quantum, left[n])
            add(n, t, t + run); t += run; left[n] -= run
            admit(t)
            if left[n]: queue.append(n)
            else: done[n] = t
    else:
        key = {"fcfs": lambda n: (arrival[n], order[n]), "sjf": lambda n: (left[n], arrival[n]),
               "srtf": lambda n: (left[n], -arrival[n]), "prio": lambda n: (prio[n], arrival[n]), "prio_p": lambda n: (prio[n], arrival[n])}[policy]
        step = policy in ("srtf", "prio_p")
        while any(left.values()):
            ready = [n for n in left if left[n] and arrival[n] <= t]
            if not ready:
                t = min(arrival[n] for n in left if left[n]); continue
            n = min(ready, key=key)
            run = 1 if step else left[n]
            add(n, t, t + run); t += run; left[n] -= run
            if not left[n]: done[n] = t
    stats = {n: dict(ct=done[n], tat=done[n] - arrival[n], wt=done[n] - arrival[n] - burst[n], rt=first[n] - arrival[n]) for n in arrival}
    return gantt, stats


def average(stats, k):
    return sum(s[k] for s in stats.values()) / len(stats)


def replace(refs, frames, policy):
    """Returns [(page, frames-after, fault?)]. policy: fifo, lru, opt, lfu, clock."""
    slot, out, loaded, used, count, ref, hand = [None] * frames, [], {}, {}, {}, [0] * frames, 0
    for i, p in enumerate(refs):
        fault = p not in slot
        if fault:
            if None in slot: k = slot.index(None)
            elif policy == "fifo": k = min(range(frames), key=lambda j: loaded[slot[j]])
            elif policy == "lru": k = min(range(frames), key=lambda j: used[slot[j]])
            elif policy == "lfu": k = min(range(frames), key=lambda j: (count[slot[j]], loaded[slot[j]]))
            elif policy == "opt":
                nxt = lambda q: refs.index(q, i + 1) if q in refs[i + 1:] else 10 ** 9
                k = max(range(frames), key=lambda j: (nxt(slot[j]), -loaded[slot[j]]))
            else:
                while ref[hand]:
                    ref[hand] = 0; hand = (hand + 1) % frames
                k = hand
            slot[k] = p; loaded[p] = i; count[p] = 0
            if policy == "clock": hand = (k + 1) % frames
        ref[slot.index(p)] = 1; used[p] = i; count[p] = count.get(p, 0) + 1
        out.append((p, list(slot), fault))
    return out


def faults(refs, frames, policy):
    return sum(f for *_, f in replace(refs, frames, policy))


def disk(requests, head, policy, top=199):
    """Order in which the cylinders are visited (first move is upwards), and the total head movement."""
    up, down = sorted(r for r in requests if r >= head), sorted((r for r in requests if r < head), reverse=True)
    if policy == "fcfs": path = list(requests)
    elif policy == "sstf":
        left, path, h = list(requests), [], head
        while left:
            h = min(left, key=lambda r: abs(r - h)); left.remove(h); path.append(h)
    elif policy == "scan": path = up + ([top] if down else []) + down
    elif policy == "cscan": path = up + ([top, 0] if down else []) + down[::-1]
    elif policy == "look": path = up + down
    elif policy == "clook": path = up + down[::-1]
    path = [head] + path
    return path, sum(abs(a - b) for a, b in zip(path, path[1:]))


def safe(avail, alloc, need):
    """Banker's safety algorithm. Returns (sequence, [work after each step]) or None."""
    work, left, seq, trace = list(avail), list(range(len(alloc))), [], []
    while left:
        for i in left:
            if all(n <= w for n, w in zip(need[i], work)):
                work = [w + a for w, a in zip(work, alloc[i])]; seq.append(i); trace.append(tuple(work)); left.remove(i); break
        else:
            return None
    return seq, trace
