"""Helpers for data structure and algorithm pictures: arrays, grids, pointers, trees and graphs."""
import math

from kit import *
from kit import _UML

W = 1000
C = lambda s, **k: dict(s, **dict(dict(align="center"), **k))
P = lambda s, **k: dict(s, **dict(dict(header=False), **k))
RED = ("#FEE2E2", "#EF4444", "#7F1D1D")
WHITE = ("#FFFFFF", "#94A3B8", "#0F172A")
DARK = ("#1E293B", "#1E293B", "#F1F5F9")


def _kind(k):
    return {"red": RED, "white": WHITE, "dark": DARK}.get(k) or _UML[k]


def cell(d, id, x, y, w, h, text, kind="white", size=15, bold=True, dashed=False, shape="rect"):
    f, s, c = _kind(kind)
    d.box(id, x, y, w, h, str(text), fill=f, stroke=s, color=c, header=bold, size=size, dashed=dashed, shape=shape)


def cells(d, p, x, y, vals, kinds=None, w=46, h=42, idx=False, size=15, label="", base="white", lw=8):
    """An array. kinds = {index: kind}. idx=True writes the index below. label stands on the left.
    Returns a function i -> x of the centre of cell i."""
    kinds = kinds or {}
    if label:
        d.note(x - lw, y + h / 2 + 5, label, size=13, weight="bold", color="#334155", anchor="end")
    for i, v in enumerate(vals):
        if v is None:
            continue
        cell(d, f"{p}{i}", x + i * w, y, w, h, v, kinds.get(i, base), size)
        if idx:
            d.note(x + (i + .5) * w, y + h + 15, str(i), size=11, color=GREY, anchor="middle")
    return lambda i: x + (i + .5) * w


def ptr(d, x, y, text, color=HOT, up=True, n=24, size=13):
    """An arrow whose tip is at (x, y). up=True: comes from below, with the text below it."""
    s = 1 if up else -1
    d.line([(x, y + s * n), (x, y)], color=color, width=2.2, arrow=True)
    if text:
        d.note(x, y + (n + 15 if up else -n - 6), text, size=size, color=color, weight="bold", anchor="middle")


def grid(d, p, x, y, rows, w=44, h=36, kinds=None, size=14, rows_head=None, cols_head=None, base="white", bold=True):
    """A matrix. kinds = {(row, col): kind}. Returns f(r, c) -> centre of a cell."""
    kinds = kinds or {}
    for r, row_ in enumerate(rows):
        if rows_head:
            d.note(x - 10, y + (r + .5) * h + 5, str(rows_head[r]), size=13, weight="bold", color="#334155", anchor="end")
        for c, v in enumerate(row_):
            if v is None:
                continue
            cell(d, f"{p}{r}_{c}", x + c * w, y + r * h, w, h, v, kinds.get((r, c), base), size, bold)
    for c, t in enumerate(cols_head or []):
        d.note(x + (c + .5) * w, y - 8, str(t), size=13, weight="bold", color="#334155", anchor="middle")
    return lambda r, c: (x + (c + .5) * w, y + (r + .5) * h)


def ball(d, id, x, y, text, kind="class", r=20, size=14, dashed=False):
    """A round node with its centre at (x, y)."""
    cell(d, id, x - r, y - r, 2 * r, 2 * r, text, kind, size, True, dashed, "ellipse")


def link(d, a, b, r=20, color="#64748B", width=2, dashed=False, arrow=True, label="", off=(0, -8), lcolor=None, r2=None, size=13):
    """A line between two round nodes that ends at their borders."""
    n = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    r2 = r if r2 is None else r2
    d.line([(a[0] + ux * r, a[1] + uy * r), (b[0] - ux * (r2 + 2), b[1] - uy * (r2 + 2))], color=color, width=width, dashed=dashed, arrow=arrow)
    if label != "":
        d.note((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], str(label), size=size, weight="bold", color=lcolor or color, anchor="middle")


def btree(d, p, vals, x, y, w, dy=62, kinds=None, r=19, base="class", hot=(), hotc=HOT, size=14, dashed=()):
    """A binary tree from its level order (None = missing; children of i are 2i+1 and 2i+2).
    hot = nodes whose edge to the parent is highlighted. Returns {index: (x, y)}."""
    kinds, pos = kinds or {}, {}
    for i, v in enumerate(vals):
        if v is None:
            continue
        lv = (i + 1).bit_length() - 1
        k = i + 1 - (1 << lv)
        pos[i] = (x + w * (k + .5) / (1 << lv), y + lv * dy)
    for i, q in pos.items():
        if i and (i - 1) // 2 in pos:
            h = i in hot
            link(d, pos[(i - 1) // 2], q, r, hotc if h else "#94A3B8", 3 if h else 1.8, i in dashed, False)
    for i, q in pos.items():
        ball(d, f"{p}{i}", *q, vals[i], kinds.get(i, base), r, size)
    return pos


def graph(d, p, nodes, edges, kinds=None, r=20, directed=False, base="class", size=14):
    """nodes = {name: (x, y)}; edges = [(a, b, options)] with options for link()."""
    kinds = kinds or {}
    for a, b, *o in edges:
        o = dict(o[0]) if o else {}
        link(d, nodes[a], nodes[b], r, **dict(dict(arrow=directed), **o))
    for n, q in nodes.items():
        ball(d, f"{p}{n}", *q, n, kinds.get(n, base), r, size)


def mid(d, x, y, text, size=13, color="#334155", weight="normal"):
    d.note(x, y, text, size=size, color=color, weight=weight, anchor="middle")


def ok(d, x, y, text, size=13, anchor="middle"):
    d.note(x, y, text, size=size, color="#166534", weight="bold", anchor=anchor)


def bad(d, x, y, text, size=13, anchor="middle"):
    d.note(x, y, text, size=size, color="#991B1B", weight="bold", anchor=anchor)


def bars(d, p, x, base, vals, w=40, unit=20, kinds=None, gap=0, labels=True):
    """Bars that stand on y = base. Returns i -> centre x."""
    kinds = kinds or {}
    for i, v in enumerate(vals):
        if v:
            cell(d, f"{p}{i}", x + i * (w + gap), base - v * unit, w, v * unit, v if labels else "", kinds.get(i, "class"), 13)
    d.line([(x - 8, base), (x + len(vals) * (w + gap) + 8, base)], color="#334155", width=2)
    return lambda i: x + i * (w + gap) + w / 2


def calltree(d, name, n, x, y, step, dy, colors, w=62, h=34, size=12, stop=1):
    """The recursion tree of f(n) = f(n - 1) + f(n - 2), laid out so that nothing overlaps."""
    k = [0]

    def go(n, y):
        left = go(n - 1, y + dy) if n > stop else None
        me = (x + k[0] * step, y); i = k[0]; k[0] += 1
        right = go(n - 2, y + dy) if n > stop else None
        for q in (left, right):
            if q:
                d.line([(me[0], y + h / 2), (q[0], q[1] - h / 2)], color="#94A3B8", width=1.8)
        cell(d, f"ct{i}", me[0] - w / 2, y - h / 2, w, h, f"{name}({n})", colors[n], size)
        return me
    go(n, y)
