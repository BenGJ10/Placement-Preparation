"""Generate paired draw.io (.drawio) + SVG diagrams from one layout spec.

Icons are a coloured tile with a white glyph from the MIT-licensed Tabler icon set. The same tile
is embedded in both files (as an image in draw.io), so both look the same.

Setup once:  cd tools && npm install
Build:       python3 tools/diagrams/build.py
"""
import base64
import html
import math
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

TOOLS = Path(__file__).resolve().parent.parent
TABLER_DIR = TOOLS / "node_modules" / "@tabler" / "icons" / "icons" / "outline"

# Icons: key -> (tabler glyph, tile colour)
TILES = {
    "laptop": ("device-laptop", "#475569"),
    "desktop": ("device-desktop", "#475569"),
    "mobile": ("device-mobile", "#475569"),
    "printer": ("printer", "#475569"),
    "headphones": ("headphones", "#475569"),
    "browser": ("browser", "#475569"),
    "user": ("user", "#475569"),
    "host": ("device-desktop", "#0EA5E9"),
    "server": ("server", "#EA580C"),
    "router": ("router", "#7C3AED"),
    "switch": ("network", "#0891B2"),
    "bridge": ("building-bridge-2", "#0891B2"),
    "hub": ("topology-star", "#64748B"),
    "repeater": ("antenna-bars-5", "#64748B"),
    "modem": ("wave-sine", "#64748B"),
    "ap": ("wifi", "#0891B2"),
    "nic": ("plug-connected", "#0891B2"),
    "gateway": ("arrows-exchange", "#DB2777"),
    "firewall": ("wall", "#DC2626"),
    "internet": ("world", "#2563EB"),
    "dns": ("world-www", "#2563EB"),
    "satellite": ("satellite", "#2563EB"),
    "city": ("building-skyscraper", "#B45309"),
    "office": ("building", "#B45309"),
    "home": ("home", "#B45309"),
    "lock": ("lock", "#16A34A"),
    "attacker": ("spy", "#DC2626"),
    "mail": ("mail", "#16A34A"),
    "folder": ("folders", "#0369A1"),
    "terminal": ("terminal-2", "#0F172A"),
    "video": ("video", "#DB2777"),
    "game": ("device-gamepad-2", "#7C3AED"),
    "dot": ("point", "#0EA5E9"),
    "cpu": ("cpu", "#0F766E"),
    "ram": ("cpu-2", "#0F766E"),
    "disk": ("database", "#0369A1"),
    "file": ("file-text", "#16A34A"),
    "app": ("app-window", "#2563EB"),
    "gear": ("settings", "#475569"),
    "power": ("power", "#DC2626"),
    "chip": ("cpu", "#7C3AED"),
    "users": ("users", "#475569"),
    "box": ("box", "#0EA5E9"),
    "clock": ("clock", "#D97706"),
    "car": ("car", "#2563EB"),
    "ghost": ("ghost", "#64748B"),
    "code": ("code", "#0F172A"),
    "philosopher": ("user", "#7C3AED"),
}


def tile_svg(key, size=64):
    glyph, color = TILES[key]
    raw = (TABLER_DIR / f"{glyph}.svg").read_text()
    inner = re.sub(r"^.*?<svg[^>]*>", "", raw, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner).strip()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">'
            f'<rect width="64" height="64" rx="12" fill="{color}"/>'
            f'<g transform="translate(14 14) scale(1.5)" fill="none" stroke="#FFFFFF" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>')


def tile_style(key):
    b64 = base64.b64encode(tile_svg(key).encode()).decode()
    return ("shape=image;verticalLabelPosition=bottom;verticalAlign=top;labelBackgroundColor=none;html=1;"
            "aspect=fixed;imageAspect=0;fontSize=12;fontColor=#232F3E;"
            f"image=data:image/svg+xml,{b64};")


GROUP_STYLES = {
    # name: (stroke, fill, dashed, font color)
    "region": ("#00A4A6", "#F2FBFB", True, "#007F80"),
    "az": ("#147EBA", "#F3F8FC", True, "#147EBA"),
    "asg": ("#ED7100", "#FFF8F1", True, "#C45C00"),
    "panel": ("#545B64", "#FAFAFA", False, "#232F3E"),
    "net": ("#7C3AED", "#F7F3FF", True, "#6D28D9"),
    "internet": ("#2563EB", "#F3F7FF", True, "#1D4ED8"),
    "secure": ("#DC2626", "#FFF5F5", True, "#B91C1C"),
    "edge": ("#0891B2", "#F0FBFD", True, "#0E7490"),
    "plain": ("#CBD5E1", "#FFFFFF", False, "#334155"),
}

FONT = "Helvetica, Arial, sans-serif"


def _text_lines(x, y, text, size=12, weight="normal", color="#232F3E", anchor="middle", lh=15):
    out = []
    for i, line in enumerate(text.split("\n")):
        out.append(
            f'<text x="{x}" y="{y + i * lh}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(line)}</text>'
        )
    return "".join(out)


def _ray_exit(ox, oy, l, t, r, b, dx, dy):
    c = []
    if dx > 0: c.append((r - ox) / dx)
    if dx < 0: c.append((l - ox) / dx)
    if dy > 0: c.append((b - oy) / dy)
    if dy < 0: c.append((t - oy) / dy)
    return min(c)


def _clip(ox, oy, l, t, r, b, icon_bottom, tx, ty, pad=6):
    """Where the ray from the icon centre toward (tx,ty) leaves the node (icon + label strip)."""
    dx, dy = tx - ox, ty - oy
    if dx == 0 and dy == 0:
        return ox, oy
    if icon_bottom is None:
        s = _ray_exit(ox, oy, l - pad, t - pad, r + pad, b + pad, dx, dy)
        return ox + dx * s, oy + dy * s
    # Two stacked boxes: icon (narrow) on top, label strip (wide) below.
    half = icon_bottom - oy  # icon half-size
    s1 = _ray_exit(ox, oy, ox - half - pad, t - pad, ox + half + pad, icon_bottom, dx, dy)
    y1 = oy + dy * s1
    if y1 < icon_bottom - 1e-6:  # left the icon through its sides/top
        return ox + dx * s1, y1
    s2 = _ray_exit(ox, oy, l - pad, t - pad, r + pad, b + pad, dx, dy)
    return ox + dx * s2, oy + dy * s2


WATERMARK = "bengj"

# UML line ends -> draw.io arrow style
UML_HEADS = {"inherit": "block;endFill=0;endSize=14", "aggregate": "diamondThin;endFill=0;endSize=20",
             "compose": "diamondThin;endFill=1;endSize=20", "uses": "open;endFill=0;endSize=10"}


def _uml_head(a, b, kind, color, width):
    """Returns (where the line must stop, the SVG of the head) for a UML line end at b coming from a."""
    n = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    at = lambda back, side: (b[0] - ux * back - uy * side, b[1] - uy * back + ux * side)
    shape = {"inherit": [at(15, 8), b, at(15, -8)], "uses": [at(11, 6), b, at(11, -6)]}.get(kind, [b, at(11, 6), at(22, 0), at(11, -6)])
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in shape)
    if kind == "uses":
        return b, f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"/>'
    return at(15 if kind == "inherit" else 22, 0), (f'<polygon points="{pts}" fill="{color if kind == "compose" else "#FFFFFF"}" '
                                                     f'stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def _shape_svg(b, inset, dash):
    """The outline of a box; inset > 0 draws the inner border of a double shape."""
    x, y, w, h = b["x"] + inset, b["y"] + inset, b["w"] - 2 * inset, b["h"] - 2 * inset
    paint = f'fill="{b["fill"]}" stroke="{b["stroke"]}" stroke-width="1.4"{dash}'
    if b["shape"] == "ellipse":
        return f'<ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w / 2}" ry="{h / 2}" {paint}/>'
    if b["shape"] == "diamond":
        k = w / h if inset else 0  # keep the inner border parallel
        return f'<polygon points="{x + w / 2},{y} {x + w - k},{y + h / 2} {x + w / 2},{y + h} {x + k},{y + h / 2}" {paint}/>'
    if b["shape"] == "cylinder":
        e = min(12, h / 5)
        return (f'<path d="M{x},{y + e} v{h - 2 * e} a{w / 2},{e} 0 0 0 {w},0 v{-(h - 2 * e)}" {paint}/>'
                f'<ellipse cx="{x + w / 2}" cy="{y + e}" rx="{w / 2}" ry="{e}" {paint}/>')
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{7 if not inset else 4}" {paint}/>'


# box shapes -> draw.io base style
SHAPES = {"rect": "rounded=1;arcSize=8;", "ellipse": "ellipse;", "diamond": "rhombus;", "cylinder": "shape=cylinder3;size=12;"}


class Diagram:
    def __init__(self, name, title, width, height, subtitle=None):
        self.name, self.title, self.w, self.h, self.subtitle = name, title, width, height, subtitle
        self.nodes, self.groups, self.edges, self.notes = {}, {}, [], []
        self.boxes, self.rings, self.lines = {}, [], []

    def node(self, id, icon, x, y, label, size=56):
        self.nodes[id] = dict(icon=icon, x=x, y=y, label=label, size=size)

    def group(self, id, kind, x, y, w, h, label):
        self.groups[id] = dict(kind=kind, x=x, y=y, w=w, h=h, label=label)

    def edge(self, src, dst, label="", dashed=False, both=False, color="#545B64", points=(), arrow=True, width=1.6):
        """points: optional waypoints [(x, y), ...] for bent edges. arrow=False draws a plain line."""
        self.edges.append(dict(src=src, dst=dst, label=label, dashed=dashed, both=both, color=color,
                               points=list(points), arrow=arrow, width=width))

    def box(self, id, x, y, w, h, text, fill="#F8FAFC", stroke="#94A3B8", color="#1E293B", size=12,
            align="center", header=False, mono=False, dashed=False, shape="rect", double=False, underline=False):
        """A shape with text: rect, ellipse, diamond or cylinder. header=True makes the first line bold.
        double=True draws a second border inside (weak entities in ER diagrams)."""
        self.boxes[id] = dict(x=x, y=y, w=w, h=h, text=text, fill=fill, stroke=stroke, color=color, size=size,
                              align=align, header=header, mono=mono, dashed=dashed, shape=shape, double=double, underline=underline)

    def ring(self, cx, cy, r, stroke="#94A3B8", dashed=True, width=2, fill="none"):
        self.rings.append(dict(cx=cx, cy=cy, r=r, stroke=stroke, dashed=dashed, width=width, fill=fill))

    def line(self, points, color="#545B64", width=1.6, dashed=False, arrow=False, head=None):
        """A freeform polyline (waves, charts, axes, bus cables). head: a UML end, one of UML_HEADS."""
        self.lines.append(dict(points=list(points), color=color, width=width, dashed=dashed, arrow=arrow, head=head))

    def poly(self, points, fill, stroke="none"):
        """A filled polygon (overlap of circles, areas in charts)."""
        self.lines.append(dict(points=list(points), color=stroke, width=1.6, dashed=False, arrow=False, head=None, fill=fill))

    def note(self, x, y, text, size=12, color="#545B64", weight="normal", anchor="start"):
        self.notes.append(dict(x=x, y=y, text=text, size=size, color=color, weight=weight, anchor=anchor))

    # ---------- geometry helpers ----------
    def _box(self, id):
        """(origin_x, origin_y, left, top, right, bottom) - origin is the icon centre; box includes the label."""
        if id in self.nodes:
            n = self.nodes[id]
            lines = n["label"].count("\n") + 1 if n["label"] else 0
            cx, cy = n["x"] + n["size"] / 2, n["y"] + n["size"] / 2
            bottom = n["y"] + n["size"] + lines * 15 + 4
            # Below the icon the box is as wide as the label, so lines never cut through text.
            lw = max((len(l) for l in n["label"].split("\n")), default=0) * 3.3
            half = n["size"] / 2
            if lw > half:
                # Choose the side crossing on the label strip only when the ray goes downward past the icon.
                return cx, cy, cx - lw, n["y"], cx + lw, bottom, n["y"] + n["size"]
            return cx, cy, n["x"], n["y"], n["x"] + n["size"], bottom, None
        g = self.boxes.get(id) or self.groups[id]
        return (g["x"] + g["w"] / 2, g["y"] + g["h"] / 2, g["x"], g["y"], g["x"] + g["w"], g["y"] + g["h"], None)

    def _route(self, e):
        """Return the list of points for an edge, clipped at both ends."""
        S, T = self._box(e["src"]), self._box(e["dst"])
        pts = e["points"]
        first = pts[0] if pts else (T[0], T[1])
        last = pts[-1] if pts else (S[0], S[1])
        pad_s = 3 if (e["src"] in self.groups or e["src"] in self.boxes) else 6
        pad_t = 3 if (e["dst"] in self.groups or e["dst"] in self.boxes) else 6
        a = _clip(*S, first[0], first[1], pad=pad_s)
        b = _clip(*T, last[0], last[1], pad=pad_t)
        return [a, *pts, b]

    # ---------- SVG ----------
    def svg(self):
        p = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}">',
            '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>'
            '<marker id="arrg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#545B64"/></marker></defs>',
            f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="10" fill="#FFFFFF" stroke="#D5DBDB"/>',
            _text_lines(24, 34, self.title, size=18, weight="bold", anchor="start"),
        ]
        if self.subtitle:
            p.append(_text_lines(24, 54, self.subtitle, size=12, color="#545B64", anchor="start"))
        for gid, g in self.groups.items():
            stroke, fill, dashed, fc = GROUP_STYLES[g["kind"]]
            dash = ' stroke-dasharray="6 4"' if dashed else ""
            p.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" rx="6" '
                     f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>')
            p.append(_text_lines(g["x"] + 10, g["y"] + 18, g["label"], size=12, weight="bold", color=fc, anchor="start"))
        for r in self.rings:
            dash = ' stroke-dasharray="8 6"' if r["dashed"] else ""
            p.append(f'<circle cx="{r["cx"]}" cy="{r["cy"]}" r="{r["r"]}" fill="{r["fill"]}" stroke="{r["stroke"]}" '
                     f'stroke-width="{r["width"]}"{dash}/>')
        for l in self.lines:
            dash = ' stroke-dasharray="6 4"' if l["dashed"] else ""
            end = ' marker-end="url(#arrg)"' if l["arrow"] else ""
            pts, tip = list(l["points"]), ""
            if l["head"]:
                pts[-1], tip = _uml_head(pts[-2], pts[-1], l["head"], l["color"], l["width"])
            pl = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            if l.get("fill"):
                p.append(f'<polygon points="{pl}" fill="{l["fill"]}" stroke="{l["color"]}" stroke-width="{l["width"]}"/>')
                continue
            p.append(f'<polyline points="{pl}" fill="none" stroke="{l["color"]}" stroke-width="{l["width"]}" '
                     f'stroke-linejoin="round"{dash}{end}/>{tip}')
        for bid, b in self.boxes.items():
            dash = ' stroke-dasharray="6 4"' if b["dashed"] else ""
            p.append(_shape_svg(b, 0, dash))
            if b["double"]:
                p.append(_shape_svg(b, 5, dash))
            lines = b["text"].split("\n")
            lh = b["size"] + 5
            y0 = b["y"] + b["h"] / 2 - (len(lines) - 1) * lh / 2 + b["size"] * 0.36
            if b["shape"] == "cylinder":  # centre the text in the body, below the lid
                y0 += min(12, b["h"] / 5)
            fam = "Menlo, Consolas, 'Courier New', monospace" if b["mono"] else FONT
            for i, line in enumerate(lines):
                bold = b["header"] and i == 0
                if b["align"] == "left":
                    x, anchor = b["x"] + 10, "start"
                else:
                    x, anchor = b["x"] + b["w"] / 2, "middle"
                p.append(f'<text x="{x}" y="{y0 + i * lh:.1f}" font-family="{FONT if bold else fam}" '
                         f'font-size="{b["size"]}" font-weight="{"bold" if bold else "normal"}" fill="{b["color"]}" '
                         f'text-anchor="{anchor}"{' text-decoration="underline"' if b["underline"] else ""} xml:space="preserve">{escape(line)}</text>')
        for e in self.edges:
            pts = self._route(e)
            dash = ' stroke-dasharray="6 4"' if e["dashed"] else ""
            start = ' marker-start="url(#arrg)"' if e["both"] else ""
            end = ' marker-end="url(#arrg)"' if e["arrow"] else ""
            pl = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            p.append(f'<polyline points="{pl}" fill="none" stroke="{e["color"]}" stroke-width="{e["width"]}"'
                     f'{dash}{end}{start}/>')
            if e["label"]:
                # label sits on the longest segment
                segs = list(zip(pts, pts[1:]))
                (x1, y1), (x2, y2) = max(segs, key=lambda sg: math.dist(*sg))
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                lines = e["label"].split("\n")
                bw = max(len(l) for l in lines) * 6.4 + 10
                bh = len(lines) * 14 + 6
                p.append(f'<rect x="{mx - bw / 2:.1f}" y="{my - bh / 2:.1f}" width="{bw:.1f}" height="{bh}" '
                         f'rx="3" fill="#FFFFFF" fill-opacity="0.92"/>')
                p.append(_text_lines(mx, my - bh / 2 + 15, e["label"], size=11, color="#545B64", lh=14))
        for n in self.nodes.values():
            inner = re.sub(r'^<svg[^>]*>', '', tile_svg(n["icon"]))[:-6]
            p.append(f'<svg x="{n["x"]}" y="{n["y"]}" width="{n["size"]}" height="{n["size"]}" viewBox="0 0 64 64">{inner}</svg>')
            p.append(_text_lines(n["x"] + n["size"] / 2, n["y"] + n["size"] + 16, n["label"], size=12))
        for t in self.notes:
            p.append(_text_lines(t["x"], t["y"], t["text"], size=t["size"], color=t["color"],
                                 weight=t["weight"], anchor=t["anchor"]))
        p.append(f'<text x="{self.w - 12}" y="{self.h - 9}" font-family="{FONT}" font-size="10" '
                 f'fill="#AAB7B8" text-anchor="end" letter-spacing="0.5">{WATERMARK}</text>')
        p.append("</svg>")
        return "\n".join(p)

    # ---------- draw.io ----------
    def drawio(self):
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']

        def val(s):
            return html.escape(s.replace("\n", "<br>"), quote=True)

        cells.append(f'<mxCell id="title" value="{val(self.title)}" style="text;html=1;fontSize=18;fontStyle=1;'
                     f'align=left;verticalAlign=middle;fontColor=#232F3E;" vertex="1" parent="1">'
                     f'<mxGeometry x="20" y="16" width="{self.w - 40}" height="26" as="geometry"/></mxCell>')
        if self.subtitle:
            cells.append(f'<mxCell id="subtitle" value="{val(self.subtitle)}" style="text;html=1;fontSize=12;'
                         f'align=left;verticalAlign=middle;fontColor=#545B64;" vertex="1" parent="1">'
                         f'<mxGeometry x="20" y="42" width="{self.w - 40}" height="20" as="geometry"/></mxCell>')
        for gid, g in self.groups.items():
            stroke, fill, dashed, fc = GROUP_STYLES[g["kind"]]
            style = (f"rounded=1;arcSize=2;html=1;whiteSpace=wrap;fillColor={fill};strokeColor={stroke};strokeWidth=1.5;"
                     f"dashed={1 if dashed else 0};verticalAlign=top;align=left;spacingLeft=10;spacingTop=2;"
                     f"fontStyle=1;fontSize=12;fontColor={fc};container=0;")
            cells.append(f'<mxCell id="{gid}" value="{val(g["label"])}" style="{style}" vertex="1" parent="1">'
                         f'<mxGeometry x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" as="geometry"/></mxCell>')
        for i, r in enumerate(self.rings):
            cells.append(f'<mxCell id="ring{i}" value="" style="ellipse;html=1;fillColor={r["fill"]};strokeColor={r["stroke"]};'
                         f'strokeWidth={r["width"]};dashed={1 if r["dashed"] else 0};" vertex="1" parent="1">'
                         f'<mxGeometry x="{r["cx"] - r["r"]}" y="{r["cy"] - r["r"]}" width="{2 * r["r"]}" '
                         f'height="{2 * r["r"]}" as="geometry"/></mxCell>')
        for bid, b in self.boxes.items():
            raw = b["text"].split("\n")
            if b["mono"]:
                raw = [l.replace(" ", "\u00a0") for l in raw]
            lines = [html.escape(l) for l in raw]
            if b["header"] and lines:
                lines[0] = f"<b>{lines[0]}</b>"
            if b["underline"]:
                lines = [f"<u>{l}</u>" for l in lines]
            value = html.escape("<br>".join(lines), quote=True)
            fam = "fontFamily=Courier New;" if b["mono"] else ""
            base = ("shape=ext;double=1;rounded=0;" if b["double"] and b["shape"] == "rect" else SHAPES[b["shape"]] + ("double=1;" if b["double"] else ""))
            style = (f"{base}whiteSpace=wrap;html=1;fillColor={b['fill']};strokeColor={b['stroke']};"
                     f"fontColor={b['color']};fontSize={b['size']};align={b['align']};spacingLeft=8;"
                     f"dashed={1 if b['dashed'] else 0};{fam}")
            cells.append(f'<mxCell id="{bid}" value="{value}" style="{style}" vertex="1" parent="1">'
                         f'<mxGeometry x="{b["x"]}" y="{b["y"]}" width="{b["w"]}" height="{b["h"]}" as="geometry"/></mxCell>')
        for nid, n in self.nodes.items():
            style = tile_style(n["icon"])
            cells.append(f'<mxCell id="{nid}" value="{val(n["label"])}" style="{style}" vertex="1" parent="1">'
                         f'<mxGeometry x="{n["x"]}" y="{n["y"]}" width="{n["size"]}" height="{n["size"]}" as="geometry"/></mxCell>')
        for i, e in enumerate(self.edges):
            style = (f"endArrow={'classic' if e['arrow'] else 'none'};html=1;rounded=0;strokeColor={e['color']};"
                     f"strokeWidth={e['width']};fontSize=11;"
                     f"fontColor=#545B64;labelBackgroundColor=#FFFFFF;"
                     + ("dashed=1;" if e["dashed"] else "") + ("startArrow=classic;" if e["both"] else ""))
            cells.append(f'<mxCell id="e{i}" value="{val(e["label"])}" style="{style}" edge="1" parent="1" '
                         f'source="{e["src"]}" target="{e["dst"]}"><mxGeometry relative="1" as="geometry">'
                         + ("<Array as=\"points\">" + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in e["points"])
                            + "</Array>" if e["points"] else "") + '</mxGeometry></mxCell>')
        for i, l in enumerate(self.lines):
            if l.get("fill"):
                xs, ys = [x for x, _ in l["points"]], [y for _, y in l["points"]]
                x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
                co = ",".join(f"[{(x - x0) / w:.3f},{(y - y0) / h:.3f}]" for x, y in l["points"])
                cells.append(f'<mxCell id="l{i}" value="" style="shape=mxgraph.basic.polygon;polyCoords=[{co}];polyline=0;html=1;'
                             f'fillColor={l["fill"]};strokeColor={l["color"]};" vertex="1" parent="1">'
                             f'<mxGeometry x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" as="geometry"/></mxCell>')
                continue
            (x1, y1), *mid, (x2, y2) = l["points"]
            style = (f"endArrow={UML_HEADS[l['head']] if l['head'] else 'classic' if l['arrow'] else 'none'};html=1;rounded=0;strokeColor={l['color']};"
                     f"strokeWidth={l['width']};" + ("dashed=1;" if l["dashed"] else ""))
            cells.append(f'<mxCell id="l{i}" value="" style="{style}" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                         f'<mxPoint x="{x1:.1f}" y="{y1:.1f}" as="sourcePoint"/><mxPoint x="{x2:.1f}" y="{y2:.1f}" as="targetPoint"/>'
                         + ('<Array as="points">' + "".join(f'<mxPoint x="{x:.1f}" y="{y:.1f}"/>' for x, y in mid) + "</Array>" if mid else "")
                         + '</mxGeometry></mxCell>')
        for i, t in enumerate(self.notes):
            lines = t["text"].split("\n")
            w = max(len(l) for l in lines) * t["size"] * 0.56 + 10
            h = len(lines) * (t["size"] + 4) + 4
            x = t["x"] - {"middle": w / 2, "end": w}.get(t["anchor"], 0)
            align = {"middle": "center", "end": "right"}.get(t["anchor"], "left")
            cells.append(f'<mxCell id="n{i}" value="{val(t["text"])}" style="text;html=1;fontSize={t["size"]};'
                         f'align={align};verticalAlign=top;fontColor={t["color"]};fontStyle={1 if t["weight"] == "bold" else 0};" '
                         f'vertex="1" parent="1"><mxGeometry x="{x:.0f}" y="{t["y"] - t["size"]}" width="{w:.0f}" '
                         f'height="{h}" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="watermark" value="{WATERMARK}" style="text;html=1;fontSize=10;align=right;'
                     f'verticalAlign=middle;fontColor=#AAB7B8;" vertex="1" parent="1">'
                     f'<mxGeometry x="{self.w - 92}" y="{self.h - 22}" width="80" height="16" as="geometry"/></mxCell>')
        body = "".join(cells)
        return (f'<mxfile host="Electron" type="device"><diagram id="{self.name}" name="{html.escape(self.title, quote=True)}">'
                f'<mxGraphModel dx="1000" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" '
                f'arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" pageHeight="{self.h}" '
                f'background="#FFFFFF" math="0" shadow="0"><root>{body}</root></mxGraphModel></diagram></mxfile>\n')

    def write(self, outdir):
        outdir = Path(outdir)
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / f"{self.name}.svg").write_text(self.svg())
        (outdir / f"{self.name}.drawio").write_text(self.drawio())
