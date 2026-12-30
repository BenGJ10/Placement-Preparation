"""Computer Networks: Basics and OSI Models."""
import math

from gen import Diagram
from kit import *

SUBJECT_DIR = "Computer Networks"


def basics(OUT):
    # ------------------------------------------------------------------ 1. what is networking
    d = Diagram("simple-network", "A small network: devices share one connection to the Internet", 1000, 440,
                "Every device talks to the others through the switch or Wi-Fi, and to the outside world through the router.")
    d.group("lan", "panel", 330, 80, 640, 320, "Home or office network (LAN)")
    d.node("net", "internet", 40, 205, "Internet")
    d.node("fw", "firewall", 190, 205, "Firewall\n(filters traffic)")
    d.node("r", "router", 380, 205, "Wi-Fi router")
    d.node("sw", "switch", 600, 280, "Switch")
    d.node("lap", "laptop", 600, 115, "Laptop")
    d.node("ph", "mobile", 780, 115, "Phone")
    d.node("pc", "desktop", 790, 225, "Desktop")
    d.node("pr", "printer", 890, 280, "Printer")
    d.node("srv", "server", 780, 320, "File server", size=50)
    d.edge("net", "fw", both=True)
    d.edge("fw", "r", both=True)
    d.edge("r", "lap", dashed=True, both=True, color=PURPLE)
    d.edge("r", "ph", dashed=True, both=True, color=PURPLE, points=[(700, 205)])
    d.edge("r", "sw", both=True)
    d.edge("sw", "pc", both=True)
    d.edge("sw", "pr", both=True)
    d.edge("sw", "srv", both=True)
    d.note(40, 340, "━━  cable", size=12, color=GREY)
    d.note(40, 362, "╌╌  Wi-Fi", size=12, color=PURPLE)
    d.write(OUT)

    # ------------------------------------------------------------------ 2. important terms
    d = Diagram("frame-and-packet", "A frame carries a packet, which carries your data", 1000, 380,
                "Each layer wraps what it gets from the layer above and adds its own header.")
    d.box("f", 30, 85, 940, 130, "", **layer("dl"))
    d.note(45, 107, "Frame (Layer 2): used on one link, rebuilt at every hop", size=12, color="#9A3412", weight="bold")
    d.box("fh", 45, 122, 150, 78, "Ethernet header\nsource MAC\ndestination MAC", **layer("dl", fill="#FFFFFF"))
    d.box("p", 210, 122, 610, 78, "", **layer("net"))
    d.box("ph", 220, 132, 165, 58, "IP header\nsource + dest. IP, TTL", **layer("net", fill="#FFFFFF"))
    d.box("th", 395, 132, 165, 58, "TCP / UDP header\nports, checksum", **layer("tra", fill="#FFFFFF"))
    d.box("dt", 570, 132, 240, 58, "Your data\ne.g. an HTTP request", **layer("app", fill="#FFFFFF"))
    d.box("fc", 835, 122, 120, 78, "Trailer\nCRC check", **layer("dl", fill="#FFFFFF"))
    d.line([(210, 206), (210, 236), (820, 236), (820, 206)], color="#065F46")
    d.note(515, 254, "Packet (Layer 3): travels end to end, across networks", size=12, color="#065F46", weight="bold", anchor="middle")
    d.box("a", 30, 280, 460, 68, "MAC addresses change at every hop\nEach router removes the old frame and builds a new one\nfor the next link.", **layer("dl", align="left"))
    d.box("b", 510, 280, 460, 68, "IP addresses stay the same all the way\nThey name the original sender and the final receiver\n(unless NAT rewrites them).", **layer("net", align="left"))
    d.write(OUT)

    # ------------------------------------------------------------------ 3. types of networks
    d = Diagram("network-types", "Network types by the area they cover", 1000, 490,
                "Each larger network connects many of the smaller ones inside it.")
    d.group("wan", "internet", 30, 75, 940, 385, "WAN  ·  Wide Area Network")
    d.group("man", "edge", 50, 125, 700, 315, "MAN  ·  Metropolitan Area Network")
    d.group("lan", "net", 70, 175, 460, 245, "LAN  ·  Local Area Network")
    d.group("pan", "asg", 90, 225, 215, 175, "PAN  ·  Personal Area Network")
    d.node("p", "mobile", 110, 260, "", size=44)
    d.node("h", "headphones", 235, 260, "", size=44)
    d.edge("p", "h", dashed=True, both=True, color=HOT)
    d.note(197, 340, "about 1–10 m", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(197, 360, "Bluetooth, USB", size=12, color="#9A3412", anchor="middle")
    d.node("pc", "desktop", 330, 215, "", size=44)
    d.node("ap", "ap", 450, 215, "", size=44)
    d.edge("pc", "ap", arrow=False)
    d.note(418, 320, "one building or campus", size=12, color="#6D28D9", weight="bold", anchor="middle")
    d.note(418, 340, "Ethernet, Wi-Fi", size=12, color="#6D28D9", anchor="middle")
    d.node("o1", "office", 550, 205, "", size=44)
    d.node("o2", "office", 680, 205, "", size=44)
    d.edge("o1", "o2", arrow=False)
    d.note(638, 320, "one city, up to about 50 km", size=12, color="#0E7490", weight="bold", anchor="middle")
    d.note(638, 340, "Metro Ethernet, cable TV", size=12, color="#0E7490", anchor="middle")
    d.node("c", "internet", 790, 205, "", size=44)
    d.node("s", "satellite", 895, 145, "", size=44)
    d.node("c2", "city", 895, 245, "", size=44)
    d.edge("c", "s", dashed=True, arrow=False)
    d.edge("c", "c2", arrow=False)
    d.note(862, 320, "countries and continents", size=12, color="#1D4ED8", weight="bold", anchor="middle")
    d.note(862, 340, "fibre, satellite, the Internet", size=12, color="#1D4ED8", anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 4. topologies
    d = Diagram("topologies", "The six network topologies", 1000, 575,
                "How the devices are wired together decides the cost, the speed and what happens when something fails.")
    caps = {"bus": ("Bus", "one shared cable", "cable breaks → all down"),
            "star": ("Star", "everything meets at a switch", "switch fails → all down"),
            "ring": ("Ring", "each device has two neighbours", "one break can stop the ring"),
            "mesh": ("Mesh", "every pair is linked: n(n−1)/2", "survives failures, costly"),
            "tree": ("Tree", "stars joined in levels", "root fails → branches cut off"),
            "hybrid": ("Hybrid", "a mix, here two stars on a bus", "flexible, more complex")}
    pos = {}
    for i, (k, (name, a, b)) in enumerate(caps.items()):
        x, y = 30 + (i % 3) * 318, 75 + (i // 3) * 240
        pos[k] = (x, y)
        d.group(k, "plain", x, y, 304, 228, name)
        d.note(x + 152, y + 196, a, size=12, color="#1E293B", anchor="middle")
        d.note(x + 152, y + 214, b, size=11, color=GREY, anchor="middle")
    S = 26

    def dot(id, cx, cy, icon="host", s=S):
        d.node(id, icon, cx - s / 2, cy - s / 2, "", size=s)

    def wire(a, b, color="#94A3B8"):
        d.line([a, b], color=color, width=2)

    x, y = pos["bus"]
    wire((x + 25, y + 105), (x + 279, y + 105), "#EA580C")
    for i in range(5):
        cx, cy = x + 52 + i * 50, y + (62 if i % 2 == 0 else 148)
        wire((cx, cy), (cx, y + 105)); dot(f"bus{i}", cx, cy)
    x, y = pos["star"]
    c = (x + 152, y + 105)
    for i in range(6):
        a = math.radians(60 * i)
        q = (c[0] + 95 * math.cos(a), c[1] + 62 * math.sin(a)); wire(c, q); dot(f"star{i}", *q)
    dot("starc", *c, icon="switch", s=34)
    x, y = pos["ring"]
    c = (x + 152, y + 107)
    pts = [(c[0] + 90 * math.cos(math.radians(60 * i - 90)), c[1] + 62 * math.sin(math.radians(60 * i - 90))) for i in range(6)]
    for i in range(6):
        wire(pts[i], pts[(i + 1) % 6]); dot(f"ring{i}", *pts[i])
    x, y = pos["mesh"]
    c = (x + 152, y + 112)
    pts = [(c[0] + 88 * math.cos(math.radians(72 * i - 90)), c[1] + 66 * math.sin(math.radians(72 * i - 90))) for i in range(5)]
    for i in range(5):
        for j in range(i):
            wire(pts[i], pts[j])
    for i, q in enumerate(pts):
        dot(f"mesh{i}", *q)
    x, y = pos["tree"]
    root = (x + 152, y + 52)
    mids = [(x + 80, y + 100), (x + 224, y + 100)]
    for i, m in enumerate(mids):
        wire(root, m)
        for j, dx in enumerate((-40, 0, 40)):
            wire(m, (m[0] + dx, y + 152)); dot(f"tl{i}{j}", m[0] + dx, y + 152)
        dot(f"tm{i}", *m, icon="switch", s=30)
    dot("troot", *root, icon="switch", s=30)
    x, y = pos["hybrid"]
    wire((x + 25, y + 150), (x + 279, y + 150), "#EA580C")
    for i, cx in enumerate((x + 85, x + 219)):
        c = (cx, y + 105)
        wire(c, (cx, y + 150))
        for j, (dx, dy) in enumerate(((-45, 0), (45, 0), (-28, -48), (28, -48))):
            q = (cx + dx, c[1] + dy); wire(c, q); dot(f"hy{i}{j}", *q)
        dot(f"hyc{i}", *c, icon="switch", s=30)
    d.write(OUT)

    # ------------------------------------------------------------------ 5. web vs internet
    d = Diagram("web-on-internet", "The Web is one service running on the Internet", 1000, 400,
                "The Internet is the network itself. The Web, email, games and calls all use it.")
    d.group("svc", "plain", 30, 75, 940, 145, "Services: what people use")
    for i, (n, ic, t, p) in enumerate((("web", "browser", "The Web", "HTTP, HTTPS"), ("em", "mail", "Email", "SMTP, IMAP, POP3"),
                                       ("ft", "folder", "File transfer", "FTP, SFTP"), ("ss", "terminal", "Remote login", "SSH"),
                                       ("vc", "video", "Voice, video", "SIP, RTP"), ("gm", "game", "Online games", "custom, often UDP"))):
        x = 85 + i * 152
        if n == "web":
            d.box("hl", x - 38, 98, 126, 110, "", fill="#EFF6FF", stroke="#3B82F6", color="#1E3A8A")
        d.node(n, ic, x, 108, f"{t}\n{p}", size=50)
    d.box("net", 30, 236, 940, 58, "The Internet: a network of networks\nTCP / UDP and IP move packets between any two devices", **layer("net"))
    d.box("phy", 30, 308, 940, 58, "Physical links and devices\nfibre, copper, Wi-Fi, mobile, undersea cables, routers, switches", **layer("phy"))
    d.write(OUT)

    # ------------------------------------------------------------------ 6. devices
    d = Diagram("network-devices", "Network devices and the layer they work at", 1000, 520,
                "The layer tells you what a device can read: raw signals, MAC addresses, IP addresses or whole messages.")
    rows = [("app", "Layers 4–7\nports, messages", [("gateway", "Gateway", "translates protocols"), ("firewall", "Firewall", "allows or blocks (L3–L7)")]),
            ("net", "Layer 3 · Network\nIP addresses", [("router", "Router", "joins networks, picks paths")]),
            ("dl", "Layer 2 · Data Link\nMAC addresses", [("switch", "Switch", "sends to one port"), ("bridge", "Bridge", "joins two segments"),
                                                         ("ap", "Access point", "Wi-Fi to wired LAN"), ("nic", "NIC", "connects one device")]),
            ("phy", "Layer 1 · Physical\nbits and signals", [("hub", "Hub", "copies to every port"), ("repeater", "Repeater", "regenerates the signal"),
                                                            ("modem", "Modem", "digital ↔ analog")])]
    for i, (k, lab, items) in enumerate(rows):
        y = 75 + i * 106
        d.box(f"l{i}", 30, y, 170, 96, lab, **layer(k))
        d.box(f"bg{i}", 210, y, 760, 96, "", **layer(k, fill="#FFFFFF"))
        for j, (ic, n, t) in enumerate(items):
            x = 225 + j * 187
            d.node(f"i{i}{j}", ic, x, y + 28, "", size=40)
            d.note(x + 48, y + 44, n, size=13, color="#0F172A", weight="bold")
            d.note(x + 48, y + 62, t, size=11, color=GREY)
    d.write(OUT)

    d = Diagram("hub-switch-router", "Hub vs switch vs router: where does the message go?", 1000, 430,
                "PC A sends a message to PC C.")
    for i, (ic, name, cap, st) in enumerate((("hub", "Hub", "Copies it to every port\nB and D receive it too and ignore it.\nWasteful, and anyone can listen.", BADBOX),
                                             ("switch", "Switch", "Sends it only to C\nIts MAC table says which port C is on.\nUnknown address? It floods once, then learns.", OKBOX),
                                             ("router", "Router", "Moves it to another network\nIt reads the destination IP address and\nchooses the next hop from its routing table.", BLUEBOX))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 75, 304, 325, name)
        cx = x + 152
        d.node(f"c{i}", ic, cx - 25, 170, "", size=50)
        if i < 2:
            for j, (n, px, py) in enumerate((("A", x + 25, 105), ("B", x + 239, 105), ("C", x + 239, 235), ("D", x + 25, 235))):
                d.node(f"p{i}{n}", "desktop", px, py, n, size=40)
            d.edge(f"p{i}A", f"c{i}", color=HOT, width=2)
            for n in "BCD":
                on = i == 0 or n == "C"
                d.edge(f"c{i}", f"p{i}{n}", color=HOT if on else "#CBD5E1", width=2 if on else 1.4, arrow=on)
        else:
            d.group("n1", "net", x + 12, 110, 92, 190, "10.0.1.0")
            d.group("n2", "edge", x + 200, 110, 92, 190, "10.0.2.0")
            d.node("r2A", "desktop", x + 38, 172, "A", size=40)
            d.node("r2C", "desktop", x + 226, 172, "C", size=40)
            d.edge("r2A", "c2", color=HOT, width=2)
            d.edge("c2", "r2C", color=HOT, width=2)
        d.box(f"t{i}", x + 12, 318, 280, 70, cap, **dict(st, size=11))
    d.write(OUT)


OSI = [("7", "Application", "app", "data", "HTTP, DNS, SMTP, FTP, SSH", "What the user's program says"),
       ("6", "Presentation", "app", "data", "TLS, JPEG, UTF-8, gzip", "Format, encryption, compression"),
       ("5", "Session", "app", "data", "RPC, NetBIOS", "Starts, keeps and ends a dialogue"),
       ("4", "Transport", "tra", "segment", "TCP, UDP", "Program to program (ports)"),
       ("3", "Network", "net", "packet", "IP, ICMP, OSPF · router", "Network to network (IP addresses)"),
       ("2", "Data Link", "dl", "frame", "Ethernet, Wi-Fi · switch", "Next device on this link (MAC)"),
       ("1", "Physical", "phy", "bits", "cables, radio · hub", "Signals on the wire or in the air")]


def osi(OUT):
    # ------------------------------------------------------------------ 1. OSI
    d = Diagram("osi-layers", "The OSI model: seven layers, each with one job", 1000, 520,
                "Data goes down the stack on the sender, across the wire, and back up the stack on the receiver.")
    d.note(120, 88, "Sender", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.note(880, 88, "Receiver", size=13, color="#0F172A", weight="bold", anchor="middle")
    for x, t in ((275, "Unit"), (430, "What it does"), (670, "Examples")):
        d.note(x, 88, t, size=12, color=GREY, weight="bold", anchor="middle")
    for i, (n, name, k, pdu, ex, job) in enumerate(OSI):
        y = 98 + i * 54
        d.box(f"a{i}", 45, y, 150, 46, f"{n}  {name}", **layer(k, size=13))
        d.box(f"b{i}", 805, y, 150, 46, f"{n}  {name}", **layer(k, size=13))
        d.box(f"m{i}", 230, y, 540, 46, "", **layer(k, fill="#FFFFFF"))
        d.note(275, y + 27, pdu, size=12, color="#0F172A", weight="bold", anchor="middle")
        d.note(430, y + 27, job, size=12, color="#334155", anchor="middle")
        d.note(670, y + 27, ex, size=12, color=GREY, anchor="middle")
    d.line([(28, 105), (28, 470)], color=HOT, width=2, arrow=True)
    d.line([(972, 470), (972, 105)], color=GOOD, width=2, arrow=True)
    d.line([(120, 478), (120, 494), (880, 494), (880, 480)], color=GREY, width=2, arrow=True)
    d.note(500, 489, "the physical medium carries the bits", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("encapsulation", "Encapsulation: every layer adds its own header", 1000, 420,
                "The receiver removes the headers in the opposite order (decapsulation).")
    H = {"eth": (110, "Ethernet", "dl"), "ip": (90, "IP", "net"), "tcp": (90, "TCP", "tra"), "data": (240, "HTTP request", "app"), "fcs": (70, "CRC", "dl")}
    steps = [("Application", "data", ["data"], "app", "the message itself"),
             ("Transport", "segment", ["tcp", "data"], "tra", "adds ports, sequence no."),
             ("Network", "packet", ["ip", "tcp", "data"], "net", "adds IP addresses, TTL"),
             ("Data Link", "frame", ["eth", "ip", "tcp", "data", "fcs"], "dl", "adds MACs and a CRC")]
    base = 230 + 110 + 90 + 90
    for i, (name, pdu, parts, k, why) in enumerate(steps):
        y = 80 + i * 66
        d.box(f"n{i}", 30, y, 170, 46, f"{name}\n{pdu}", **layer(k))
        w = sum(H[p][0] for p in parts if p not in ("data", "fcs"))
        row(d, f"r{i}", base - w, y, 46, [(H[p][0], H[p][1], layer(H[p][2])) for p in parts])
        d.note(842, y + 28, why, size=11, color=GREY)
        if i:
            d.line([(115, y - 19), (115, y - 2)], color=GREY, arrow=True)
    y = 80 + 4 * 66
    d.line([(115, y - 19), (115, y - 2)], color=GREY, arrow=True)
    d.box("bits", 30, y, 170, 46, "Physical\nbits", **layer("phy"))
    d.box("bb", 230, y, 600, 46, "0110100001110100 0111010001110000 0011101000101111 0010111101100101 …", **dict(CODE, align="center"))
    d.note(842, y + 28, "sends them as signals", size=11, color=GREY)
    d.write(OUT)

    # ------------------------------------------------------------------ 2. TCP/IP
    d = Diagram("tcpip-vs-osi", "How the TCP/IP model maps to the OSI model", 1000, 500,
                "Same journey, fewer boxes: TCP/IP folds the top three OSI layers into one.")
    for x, t in ((130, "OSI · 7 layers"), (375, "TCP/IP · 5 layers"), (620, "TCP/IP · 4 layers"), (850, "Protocols")):
        d.note(x, 88, t, size=13, color="#0F172A", weight="bold", anchor="middle")
    for i, (n, name, k, *_) in enumerate(OSI):
        d.box(f"o{i}", 30, 100 + i * 52, 200, 46, f"{n}  {name}", **layer(k, size=13))
    def tall(p, x, w, spec):
        for j, (a, b, t, k, al) in enumerate(spec):
            d.box(f"{p}{j}", x, 100 + a * 52, w, (b - a) * 52 - 6, t, **layer(k, size=13 if al else 12, header=al))
    tall("f", 275, 200, [(0, 3, "5  Application", "app", True), (3, 4, "4  Transport", "tra", True), (4, 5, "3  Network", "net", True),
                         (5, 6, "2  Data Link", "dl", True), (6, 7, "1  Physical", "phy", True)])
    tall("g", 520, 200, [(0, 3, "Application", "app", True), (3, 4, "Transport", "tra", True), (4, 5, "Internet", "net", True),
                         (5, 7, "Network Access", "dl", True)])
    tall("p", 765, 205, [(0, 3, "HTTP, HTTPS, DNS\nSMTP, IMAP, FTP\nSSH, DHCP, TLS", "app", False), (3, 4, "TCP, UDP", "tra", False),
                         (4, 5, "IP, ICMP, IGMP, ARP*", "net", False), (5, 7, "Ethernet, Wi-Fi, PPP\ncopper, fibre, radio", "dl", False)])
    d.note(500, 484, "* ARP sits between the Network and Data Link layers, so books place it in either one.", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 3. IPv4 addressing
    d = Diagram("ipv4-address", "Inside an IPv4 address: 192.168.1.10/24", 1000, 350,
                "32 bits, written as four numbers. The mask decides where the network part ends.")
    d.note(125, 115, "address", size=12, color=GREY, anchor="end")
    d.note(125, 171, "in binary", size=12, color=GREY, anchor="end")
    d.note(125, 227, "mask /24", size=12, color=GREY, anchor="end")
    for i, (o, m) in enumerate(((192, 255), (168, 255), (1, 255), (10, 0))):
        st = layer("net", size=18) if i < 3 else layer("dl", size=18)
        x = 140 + i * 208
        d.box(f"d{i}", x, 88, 200, 44, str(o), **st)
        d.box(f"b{i}", x, 144, 200, 44, f"{o:08b}", **dict(st, size=15, header=False, mono=True, fill="#FFFFFF"))
        d.box(f"m{i}", x, 200, 200, 44, f"{m:08b}", **dict(st, size=15, header=False, mono=True, fill="#FFFFFF"))
    d.line([(140, 256), (140, 268), (756, 268), (756, 256)], color="#065F46", width=2)
    d.line([(764, 256), (764, 268), (964, 268), (964, 256)], color="#9A3412", width=2)
    d.note(448, 292, "Network part: 24 bits → 192.168.1.0", size=13, color="#065F46", weight="bold", anchor="middle")
    d.note(864, 292, "Host part: 8 bits → 10", size=13, color="#9A3412", weight="bold", anchor="middle")
    d.note(500, 326, "2⁸ = 256 addresses  −  network address (.0)  −  broadcast address (.255)  =  254 usable hosts", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("ipv4-classes", "The old address classes, by their first bits", 1000, 420,
                "The first bits decide the class. Modern networks use CIDR instead, but interviewers still ask.")
    U = 21
    for i, (c, lead, net, rng, use) in enumerate((("A", "0", 8, "1 – 126", "16,777,214 hosts per network"), ("B", "10", 16, "128 – 191", "65,534 hosts per network"),
                                                  ("C", "110", 24, "192 – 223", "254 hosts per network"), ("D", "1110", 0, "224 – 239", "multicast groups"),
                                                  ("E", "1111", 0, "240 – 255", "reserved"))):
        y = 100 + i * 58
        d.box(f"c{i}", 30, y, 44, 44, c, **dict(CHIP, size=16))
        lw = max(44, len(lead) * 13 + 14)
        if net:
            d.box(f"l{i}", 84, y, lw, 44, lead, **dict(layer("tra"), mono=True, size=13))
            d.box(f"n{i}", 84 + lw, y, max(net * U - lw, 90), 44, f"network ({net} bits)" if net > 8 else "network (8)", **layer("net", header=False))
            x = 84 + lw + max(net * U - lw, 90)
            d.box(f"h{i}", x, y, 84 + 32 * U - x, 44, f"host ({32 - net} bits)", **layer("dl", header=False))
        else:
            d.box(f"l{i}", 84, y, lw, 44, lead, **dict(layer("tra"), mono=True, size=13))
            d.box(f"n{i}", 84 + lw, y, 32 * U - lw, 44, use, **layer("phy", header=False))
        d.note(775, y + 19, f"first number {rng}", size=12, color="#0F172A", weight="bold")
        d.note(775, y + 36, use if net else "no network / host split", size=11, color=GREY)
    d.note(84, 90, "32 bits →", size=11, color=GREY)
    d.note(500, 402, "127.x.x.x is kept for loopback, so class A stops at 126.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 4. protocols
    d = Diagram("protocol-map", "Which protocol runs on top of which", 1000, 420,
                "Read it from the bottom up. The number is the default port.")
    d.box("L1", 30, 80, 130, 120, "Application", **layer("app"))
    d.box("L2", 30, 215, 130, 50, "Transport", **layer("tra"))
    d.box("L3", 30, 280, 130, 50, "Network", **layer("net"))
    d.box("L4", 30, 345, 130, 50, "Data Link", **layer("dl"))
    tcp = [("HTTP", "80"), ("HTTPS", "443"), ("FTP", "21, 20"), ("SSH", "22"), ("SMTP", "25"), ("POP3", "110"), ("IMAP", "143"), ("BGP", "179")]
    for i, (n, p) in enumerate(tcp):
        d.box(f"t{i}", 180 + (i % 4) * 94, 80 + (i // 4) * 62, 86, 54, f"{n}\n{p}", **layer("app", fill="#FFFFFF"))
    d.box("dns", 562, 80, 86, 116, "DNS\n53\n(both)", **layer("app", fill="#FFFFFF"))
    for i, (n, p) in enumerate((("DHCP", "67, 68"), ("TFTP", "69"), ("SNMP", "161"), ("RIP", "520"))):
        d.box(f"u{i}", 662 + (i % 2) * 94, 80 + (i // 2) * 62, 86, 54, f"{n}\n{p}", **layer("app", fill="#FFFFFF"))
    d.box("tcp", 180, 215, 422, 50, "TCP\nreliable, ordered, connection first", **layer("tra"))
    d.box("udp", 610, 215, 232, 50, "UDP\nfast, no guarantees", **layer("tra"))
    d.box("ip", 180, 280, 662, 50, "IP\naddresses and routes every packet", **layer("net"))
    for i, (n, t) in enumerate((("ICMP", "errors, ping"), ("IGMP", "multicast"), ("OSPF", "routing"))):
        d.box(f"x{i}", 855, 80 + i * 62, 115, 54, f"{n}\n{t}", **layer("net", fill="#FFFFFF"))
    d.line([(912, 262), (912, 305), (846, 305)], color="#065F46", arrow=True)
    d.note(918, 287, "directly", size=11, color="#065F46")
    d.note(918, 301, "on IP", size=11, color="#065F46")
    d.box("eth", 180, 345, 662, 50, "Ethernet, Wi-Fi\nMAC addresses, one link at a time", **layer("dl"))
    d.box("arp", 855, 345, 115, 50, "ARP\nIP → MAC", **layer("dl", fill="#FFFFFF"))
    d.write(OUT)

    # ------------------------------------------------------------------ 5. ARP
    d = Diagram("arp-exchange", "ARP: finding the MAC address behind an IP address", 1000, 430,
                "A (192.168.1.10) wants to send to 192.168.1.20 but doesn't know its MAC address.")
    for i, (t, kind) in enumerate((("① Request: broadcast to everyone", "asg"), ("② Reply: unicast, only to A", "edge"))):
        x = 30 + i * 478
        d.group(f"g{i}", kind, x, 75, 462, 330, t)
        d.node(f"a{i}", "host", x + 30, 190, "A\n.10  AA:AA…", size=50)
        d.node(f"s{i}", "switch", x + 195, 190, "Switch", size=50)
        for j, (n, l) in enumerate((("b", "B  .20"), ("c", "C  .30"), ("e", "D  .40"))):
            d.node(f"{n}{i}", "host" if n == "b" else "desktop", x + 355, 105 + j * 90, l, size=46)
    for n in "bce":
        d.edge("s0", f"{n}0", color=HOT, width=2)
        d.edge("s1", f"{n}1", color="#CBD5E1", arrow=False)
    d.edge("a0", "s0", color=HOT, width=2)
    d.edge("b1", "s1", color=GOOD, width=2)
    d.edge("s1", "a1", color=GOOD, width=2)
    d.box("q", 50, 300, 262, 62, "Who has 192.168.1.20? Tell .10\nto FF:FF:FF:FF:FF:FF (all devices)", **dict(WARN, size=11))
    d.box("r", 528, 300, 262, 62, "192.168.1.20 is at BB:BB:BB:BB:BB:BB\nA saves this in its ARP cache", **dict(OKBOX, size=11))
    d.write(OUT)

    d = Diagram("arp-gateway", "Sending to another network: ARP finds the router, not the server", 1000, 400,
                "The IP addresses stay the same end to end. The MAC addresses change on every link.")
    d.group("n1", "net", 30, 75, 410, 150, "Network 192.168.1.0/24")
    d.group("n2", "edge", 560, 75, 410, 150, "Network 192.168.2.0/24")
    d.node("a", "host", 80, 115, "A  ·  192.168.1.10\nMAC AA", size=52)
    d.node("r", "router", 474, 115, "Router (gateway)\nMAC R1 | MAC R2", size=52)
    d.node("b", "server", 860, 115, "Server  ·  192.168.2.50\nMAC BB", size=52)
    d.edge("a", "r", "frame 1", color=HOT, width=2)
    d.edge("r", "b", "frame 2", color=HOT, width=2)
    st = dict(layer("dl"), header=False)
    for i, (x, sm, dm) in enumerate(((60, "AA", "R1"), (545, "R2", "BB"))):
        d.box(f"m{i}", x, 250, 190, 60, f"source MAC  {sm}\ndest. MAC  {dm}", **layer("dl", header=False))
        d.box(f"p{i}", x + 190, 250, 205, 60, "source IP  192.168.1.10\ndest. IP  192.168.2.50", **layer("net", header=False))
    d.note(257, 332, "frame 1: addressed to the router", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(742, 332, "frame 2: a new frame, same packet inside", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(500, 370, "A sees that 192.168.2.50 is outside its own subnet, so it asks ARP for the gateway's MAC address (192.168.1.1).", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 6. ICMP
    d = Diagram("traceroute-ttl", "How traceroute finds every router on the path", 1000, 430,
                "It sends probes with TTL 1, 2, 3… Each router that drops a probe reveals itself with an ICMP message.")
    xs = [90, 330, 570, 810]
    for i, (n, ic, l) in enumerate((("s", "laptop", "You"), ("r1", "router", "Router 1"), ("r2", "router", "Router 2"), ("t", "server", "Destination"))):
        d.node(n, ic, xs[i] - 25 + 25, 80, l, size=50)
        d.line([(xs[i] + 25, 160), (xs[i] + 25, 385)], color="#CBD5E1", dashed=True)
    for i, (h, t) in enumerate((("TTL = 1", "Time Exceeded (type 11)"), ("TTL = 2", "Time Exceeded (type 11)"), ("TTL = 3", "reached: Port Unreachable or Echo Reply"))):
        y = 190 + i * 74
        x0, x1 = xs[0] + 25, xs[i + 1] + 25
        d.line([(x0, y), (x1 - 15, y)], color=HOT, width=2, arrow=True)
        d.line([(x1, y + 28), (x0 + 4, y + 28)], color=GOOD if i == 2 else BLUE, width=1.6, dashed=True, arrow=True)
        d.note(x0 + 12, y - 8, h, size=12, color="#9A3412", weight="bold")
        d.note(x1 - 12, y + 21, t, size=11, color="#166534" if i == 2 else "#1E3A8A", anchor="end")
        for k in range(1, i + 1):
            d.box(f"k{i}{k}", xs[k] + 12, y - 11, 26, 22, str(i + 1 - k), **dict(CHIP, size=11))
        d.box(f"z{i}", xs[i + 1] + 12, y - 11, 26, 22, "0" if i < 2 else "✓", **dict(BADBOX if i < 2 else OKBOX, align="center", size=11))
    d.note(500, 412, "The small numbers show the TTL left after each router subtracts 1. At 0 the packet is dropped.", size=11, color=GREY, anchor="middle")
    d.write(OUT)


def build(root):
    basics(root / "Basics" / "diagrams")
    osi(root / "OSI Models" / "diagrams")
