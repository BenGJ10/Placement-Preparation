"""Shared colours and small layout helpers for the diagram modules."""

HOT, GOOD, BAD, BLUE, PURPLE, GREY = "#EA580C", "#16A34A", "#DC2626", "#2563EB", "#7C3AED", "#545B64"

INFO = dict(fill="#F8FAFC", stroke="#CBD5E1", color="#1E293B", header=True, align="left", size=12)
WARN = dict(fill="#FFFBEB", stroke="#FCD34D", color="#78350F", header=True, align="left", size=12)
OKBOX = dict(fill="#F0FDF4", stroke="#86EFAC", color="#166534", header=True, align="left", size=12)
BADBOX = dict(fill="#FEF2F2", stroke="#FCA5A5", color="#991B1B", header=True, align="left", size=12)
BLUEBOX = dict(fill="#EFF6FF", stroke="#93C5FD", color="#1E3A8A", header=True, align="left", size=12)
STEP = dict(fill="#FFFFFF", stroke="#94A3B8", color="#0F172A", header=True, size=12)
CHIP = dict(fill="#EEF2FF", stroke="#818CF8", color="#3730A3", header=True, size=11)
CODE = dict(fill="#0F172A", stroke="#0F172A", color="#E2E8F0", mono=True, align="left", size=11)

# one colour per layer, used the same way in every networking diagram
_LAYERS = {"app": ("#EFF6FF", "#93C5FD", "#1E3A8A"), "tra": ("#F5F3FF", "#C4B5FD", "#5B21B6"),
           "net": ("#ECFDF5", "#6EE7B7", "#065F46"), "dl": ("#FFF7ED", "#FDBA74", "#9A3412"),
           "phy": ("#F1F5F9", "#94A3B8", "#334155")}


def layer(k, **kw):
    fill, stroke, color = _LAYERS[k]
    return dict(dict(fill=fill, stroke=stroke, color=color, header=True, size=12), **kw)


def row(d, prefix, x, y, h, cells):
    """Adjacent boxes: cells = [(width, text, style), ...]. Returns the x after the last one."""
    for i, (w, text, style) in enumerate(cells):
        d.box(f"{prefix}{i}", x, y, w, h, text, **style)
        x += w
    return x


def sequence(d, actors, rows, top=80, step=44, gap=40, prefix="s", width=140, height=40):
    """Sequence diagram. actors = [(x, label, style)]; rows = [(from, to, label, colour, dashed)].
    A row ("note", x, text, colour) writes text at that time step; to may be "lost" to end halfway.
    Returns the y below the last row."""
    y = top + height + gap
    end = y + step * len(rows) - step // 3
    for i, (x, label, style) in enumerate(actors):
        d.line([(x, top + height), (x, end)], color="#CBD5E1", width=1.4, dashed=True)
        d.box(f"{prefix}{i}", x - width / 2, top, width, height, label, **style)
    for r in rows:
        if r[0] == "note":
            d.note(r[1], y + 4, r[2], size=11, color=r[3], anchor="middle", weight="bold")
        else:
            a, b, label, color, *rest = r
            xa = actors[a][0]
            lost = b == "lost"
            xb = (actors[1 - a][0] + xa) / 2 if lost else actors[b][0]
            s = 1 if xb > xa else -1
            d.line([(xa + 3 * s, y), (xb - 3 * s, y)], color=color, width=1.8, dashed=bool(rest and rest[0]), arrow=not lost)
            d.note((xa + actors[1 - a][0]) / 2 if lost else (xa + xb) / 2, y - 8, label, size=11, color="#334155", anchor="middle")
            if lost:
                d.note(xb + 8 * s, y + 5, "✕ lost", size=12, color=BAD, weight="bold", anchor="start" if s > 0 else "end")
        y += step
    return y


# ---------------------------------------------------------------- operating systems
PROC = {"P1": ("#DBEAFE", "#3B82F6"), "P2": ("#DCFCE7", "#22C55E"), "P3": ("#FFEDD5", "#F97316"), "P4": ("#F3E8FF", "#A855F7"),
        "P5": ("#FCE7F3", "#EC4899"), "idle": ("#F8FAFC", "#CBD5E1")}


def gantt(d, x, y, segments, scale, h=40, prefix="g", ticks=True, size=13):
    """Gantt chart. segments = [(process, start, end)]; scale = pixels per time unit. Returns the right edge."""
    for i, (n, a, b) in enumerate(segments):
        fill, stroke = PROC.get(n, PROC["idle"])
        d.box(f"{prefix}{i}", x + a * scale, y, (b - a) * scale, h, n, fill=fill, stroke=stroke, color="#0F172A", header=True, size=size)
    if ticks:
        for t in sorted({s for _, a, b in segments for s in (a, b)}):
            d.note(x + t * scale, y + h + 15, str(t), size=11, color=GREY, anchor="middle")
    return x + segments[-1][2] * scale


def column(d, prefix, x, y, w, cells):
    """Stacked boxes, for memory pictures. cells = [(height, text, style)]. Returns the y below the last one."""
    for i, (h, text, style) in enumerate(cells):
        d.box(f"{prefix}{i}", x, y, w, h, text, **style)
        y += h
    return y


def table(d, prefix, x, y, widths, rows, h=30, head=None, hot=(), size=12, mono=False):
    """A simple table. head = column titles; hot = {(row, col)} cells to highlight."""
    if head:
        cx = x
        for c, (w, t) in enumerate(zip(widths, head)):
            d.box(f"{prefix}h{c}", cx, y, w, h, t, fill="#1E293B", stroke="#1E293B", color="#F1F5F9", header=True, size=size); cx += w
        y += h
    for r, row_ in enumerate(rows):
        cx = x
        for c, (w, t) in enumerate(zip(widths, row_)):
            st = dict(OKBOX, align="center") if (r, c) in hot else dict(INFO, align="center", header=c == 0)
            d.box(f"{prefix}{r}_{c}", cx, y, w, h, str(t), **dict(st, size=size, mono=mono)); cx += w
        y += h
    return y


FREE = dict(fill="#F8FAFC", stroke="#94A3B8", color="#64748B", dashed=True, size=12)
KERNEL = dict(fill="#1E293B", stroke="#1E293B", color="#F1F5F9", header=True, size=12)


def proc(n, **kw):
    fill, stroke = PROC[n]
    return dict(dict(fill=fill, stroke=stroke, color="#0F172A", header=True, size=12), **kw)


def state(d, id, x, y, label, kind="app", w=120, h=48):
    d.box(id, x, y, w, h, label, **layer(kind, size=13))


# ---------------------------------------------------------------- object-oriented programming
_UML = {"class": ("#DBEAFE", "#3B82F6", "#1E3A8A"), "sub": ("#DCFCE7", "#22C55E", "#14532D"), "abstract": ("#F3E8FF", "#A855F7", "#581C87"),
        "interface": ("#FFEDD5", "#F97316", "#7C2D12"), "object": ("#FEF9C3", "#EAB308", "#713F12"), "grey": ("#F1F5F9", "#94A3B8", "#334155")}


def uml(d, id, x, y, w, name, fields=(), methods=(), kind="class", tag=None, size=12):
    """A UML class box: name, fields, methods. tag = text above the name, e.g. "interface". Returns its height."""
    fill, stroke, color = _UML[kind]
    tag = tag if tag is not None else {"interface": "«interface»", "abstract": "«abstract»"}.get(kind)
    top = 46 if tag else 32
    d.box(id, x, y, w, top, f"{name}\n{tag}" if tag else name, fill=fill, stroke=stroke, color=color, header=True, size=size + 1)
    h = top
    for part, rows in (("f", fields), ("m", methods)):
        if rows:
            ph = len(rows) * (size + 5) + 12
            d.box(id + part, x, y + h, w, ph, "\n".join(rows), fill="#FFFFFF", stroke=stroke, color="#1E293B", mono=True, align="left", size=size)
            h += ph
    return h


def inherit(d, parent, bus, children, dashed=False):
    """Children joined on one horizontal line (y = bus) that ends in a hollow triangle at the parent (x, y)."""
    px, py = parent
    for x, y in children:
        d.line([(x, y), (x, bus)], dashed=dashed)
    xs = [x for x, _ in children] + [px]
    d.line([(min(xs), bus), (max(xs), bus)], dashed=dashed)
    d.line([(px, bus), (px, py)], head="inherit", dashed=dashed)


def arr(d, a, b, color=HOT, width=2, dashed=False):
    d.line([a, b], color=color, width=width, arrow=True, dashed=dashed)


def obj(d, id, x, y, w, name, fields, kind="object"):
    """An object on the heap: title and field values. Returns its height."""
    return uml(d, id, x, y, w, name, fields, (), kind, tag="")


def var(d, id, x, y, name, w=110, h=40, kind="grey"):
    """A variable on the stack that holds a reference."""
    f, s, c = _UML[kind]
    d.box(id, x, y, w, h, name, fill=f, stroke=s, color=c, header=True, size=13)


def chip(d, id, x, y, w, h, text, kind, size=12, header=True, dashed=False):
    f, s, c = _UML[kind]
    d.box(id, x, y, w, h, text, fill=f, stroke=s, color=c, header=header, size=size, dashed=dashed)


def steps(d, items, y=100, x=30, w=215, gap=25, h=120):
    """Boxes in a row joined by arrows. items = [(text, style)]."""
    for i, (text, style) in enumerate(items):
        d.box(f"st{i}", x + i * (w + gap), y, w, h, text, **style)
        if i:
            arr(d, (x + i * (w + gap) - gap + 1, y + h / 2), (x + i * (w + gap) - 2, y + h / 2), width=2.4)


# ---------------------------------------------------------------- databases
def rel(d, p, x, y, name, head, rows, widths, good=(), bad=(), hot=(), h=27, size=12, note=""):
    """A database table with its name above. good/bad/hot = rows (int) or cells (row, col) to colour.
    y is the top of the column titles. Returns the y below the last row."""
    if name:
        d.note(x, y - 8, name, size=13, color="#1E3A8A", weight="bold")
    if note:
        d.note(x + sum(widths), y - 8, note, size=11, color=GREY, anchor="end")
    cx = x
    for c, (w, t) in enumerate(zip(widths, head)):
        d.box(f"{p}h{c}", cx, y, w, h, t, fill="#1E293B", stroke="#1E293B", color="#F1F5F9", header=True, size=size); cx += w
    y += h
    for r, row_ in enumerate(rows):
        cx = x
        for c, (w, t) in enumerate(zip(widths, row_)):
            pick = lambda s: r in s or (r, c) in s
            st = OKBOX if pick(good) else BADBOX if pick(bad) else WARN if pick(hot) else INFO
            d.box(f"{p}{r}_{c}", cx, y, w, h, str(t), **dict(st, align="center", header=False, size=size)); cx += w
        y += h
    return y


def db(d, id, x, y, label, w=110, h=80, kind="class", size=13):
    """A database cylinder."""
    f, s, c = _UML[kind]
    d.box(id, x, y, w, h, label, fill=f, stroke=s, color=c, header=True, size=size, shape="cylinder")


def oval(d, id, x, y, w, h, text, kind="grey", dashed=False, double=False, size=12, header=False, underline=False):
    f, s, c = _UML[kind]
    d.box(id, x, y, w, h, text, underline=underline, fill="#FFFFFF" if kind == "grey" else f, stroke=s, color=c, size=size, shape="ellipse", dashed=dashed, double=double, header=header)


def rhomb(d, id, x, y, w, h, text, kind="interface", double=False, size=12):
    f, s, c = _UML[kind]
    d.box(id, x, y, w, h, text, fill=f, stroke=s, color=c, header=True, size=size, shape="diamond", double=double)
