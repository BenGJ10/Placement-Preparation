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
