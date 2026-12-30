"""Computer Networks: Physical, Data Link and Network layers."""
import math

from gen import Diagram
from kit import *

SUBJECT_DIR = "Computer Networks"


def physical(OUT):
    # ------------------------------------------------------------------ 1. media
    d = Diagram("transmission-media", "Transmission media: guided (wired) and unguided (wireless)", 1000, 500,
                "Cables guide the signal along a path. Wireless media send it through the air.")
    d.group("g", "asg", 30, 75, 940, 215, "Guided media: cross-sections of the three cable types")
    d.group("u", "internet", 30, 305, 940, 170, "Unguided media: the electromagnetic spectrum")
    # twisted pair
    for cx, c in ((92, "#EA580C"), (140, "#2563EB")):
        d.ring(cx, 185, 23, stroke=c, dashed=False, fill="#FFFFFF")
        d.ring(cx, 185, 9, stroke="#B45309", dashed=False, fill="#F59E0B")
    d.ring(116, 185, 56, stroke="#64748B", dashed=False)
    d.box("t1", 190, 118, 160, 136, "Twisted pair\ntwo copper wires,\ntwisted to cancel noise\nup to 100 m\nLANs, telephone lines", **dict(INFO, size=11))
    # coax
    for r, s, f in ((56, "#334155", "#E2E8F0"), (44, "#94A3B8", "#CBD5E1"), (34, "#94A3B8", "#FFFFFF"), (10, "#B45309", "#F59E0B")):
        d.ring(425, 185, r, stroke=s, dashed=False, fill=f)
    d.box("t2", 497, 118, 160, 136, "Coaxial\none copper core inside\na metal shield\na few hundred metres\ncable TV, broadband", **dict(INFO, size=11))
    for r, s, f in ((56, "#334155", "#FFEDD5"), (30, "#0891B2", "#CFFAFE"), (11, "#2563EB", "#60A5FA")):
        d.ring(732, 185, r, stroke=s, dashed=False, fill=f)
    d.box("t3", 802, 118, 155, 136, "Optical fibre\nlight in a glass core,\nimmune to EM noise\n100 km and more\nbackbone, undersea", **dict(INFO, size=11))
    cells = [("Radio waves", "3 kHz – 1 GHz", "all directions, passes through walls", "AM/FM radio, TV", "#DBEAFE", 300),
             ("Microwaves", "1 – 300 GHz", "more directional, needs a clear path", "Wi-Fi, mobile, satellite, Bluetooth", "#E0E7FF", 320),
             ("Infrared", "300 GHz – 400 THz", "short range, blocked by walls", "TV remotes, sensors", "#FEE2E2", 290)]
    x = 45
    for i, (n, f, p, u, col, w) in enumerate(cells):
        d.box(f"s{i}", x, 340, w, 92, f"{n}\n{f}\n{p}\n{u}", fill=col, stroke="#94A3B8", color="#1E293B", header=True)
        x += w
    d.line([(45, 450), (952, 450)], color=GREY, arrow=True)
    d.note(48, 466, "lower frequency", size=11, color=GREY)
    d.note(945, 466, "higher frequency", size=11, color=GREY, anchor="end")
    d.write(OUT)

    # ------------------------------------------------------------------ 2. performance
    d = Diagram("bandwidth-throughput-latency", "Bandwidth, throughput and latency", 1000, 400,
                "Bandwidth is how wide the road is. Throughput is how much really gets through. Latency is how long the trip takes.")
    d.note(200, 100, "How much", size=13, color="#0F172A", weight="bold")
    for i, (n, v, c, why) in enumerate((("Bandwidth", 100, "#93C5FD", "the maximum the link can carry"), ("Throughput", 72, "#6EE7B7", "minus congestion, loss, retransmissions"),
                                        ("Goodput", 65, "#FDBA74", "minus headers: useful data only"))):
        y = 112 + i * 48
        d.note(185, y + 24, n, size=12, color="#0F172A", weight="bold", anchor="end")
        d.box(f"b{i}", 200, y, v * 4.4, 38, f"{v} Mbps", fill=c, stroke=c, color="#0F172A", header=True)
        d.note(200 + v * 4.4 + 12, y + 24, why, size=12, color=GREY)
    d.note(200, 292, "How long", size=13, color="#0F172A", weight="bold")
    d.node("a", "laptop", 120, 300, "", size=48)
    d.node("b", "server", 650, 300, "", size=48)
    d.line([(178, 324), (640, 324)], color=HOT, width=2.4, arrow=True)
    d.note(410, 315, "one packet travels: 40 ms", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(410, 344, "latency = one way  ·  round-trip time (RTT) = there and back", size=11, color=GREY, anchor="middle")
    d.box("n", 730, 292, 240, 74, "They are independent\nA satellite link can have high\nbandwidth and still feel slow.", **dict(WARN, size=11))
    d.write(OUT)

    d = Diagram("four-delays", "The four delays that add up to latency", 1000, 400,
                "Example: a 1,500-byte packet on a 100 Mbps link, 2,000 km of fibre.")
    d.node("s", "laptop", 40, 130, "Sender")
    d.node("r", "router", 330, 130, "Router")
    d.node("t", "server", 890, 130, "Receiver")
    d.edge("s", "r")
    for i in range(5):
        d.box(f"q{i}", 425 + i * 26, 138, 22, 40, "", fill="#FDE68A" if i < 4 else "#FB923C", stroke="#D97706")
    d.line([(560, 158), (880, 158)], color=HOT, width=2.4, arrow=True)
    d.note(487, 126, "queue", size=11, color=GREY, anchor="middle")
    for i, (n, w, f, v) in enumerate((("① Processing", "read the header, pick a route", "depends on the router", "a few µs"),
                                      ("② Queuing", "wait behind other packets", "depends on congestion", "0 to many ms"),
                                      ("③ Transmission", "push all the bits onto the link", "packet size ÷ bandwidth", "12,000 b ÷ 100 Mbps = 0.12 ms"),
                                      ("④ Propagation", "the signal travels the distance", "distance ÷ signal speed", "2,000 km ÷ 200,000 km/s = 10 ms"))):
        d.box(f"c{i}", 30 + i * 238, 238, 226, 100, f"{n}\n{w}\n{f}\n{v}", **dict([INFO, WARN, layer("dl", align="left"), BLUEBOX][i], size=12))
    d.line([(360, 208), (180, 234)], color="#94A3B8", dashed=True)
    d.line([(478, 182), (400, 234)], color="#94A3B8", dashed=True)
    d.line([(565, 164), (610, 234)], color="#94A3B8", dashed=True)
    d.line([(740, 164), (820, 234)], color="#94A3B8", dashed=True)
    d.note(500, 370, "A faster link shrinks only ③. Moving the server closer shrinks only ④.", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 3. line coding + modulation
    bits = [1, 0, 1, 1, 0, 0, 1]
    X0, W = 230, 100

    def grid(d, top, bottom):
        for i, b in enumerate(bits):
            d.line([(X0 + i * W, top), (X0 + i * W, bottom)], color="#E2E8F0", width=1, dashed=True)
            d.note(X0 + i * W + W / 2, top - 6, str(b), size=16, color="#0F172A", weight="bold", anchor="middle")
        d.line([(X0 + 7 * W, top), (X0 + 7 * W, bottom)], color="#E2E8F0", width=1, dashed=True)

    d = Diagram("line-coding", "Line coding: turning bits into voltages", 1000, 400, "The same bits, 1 0 1 1 0 0 1, sent in three different ways.")
    grid(d, 105, 365)

    def levels(y, seq, color):
        pts = []
        for i, lv in enumerate(seq):
            x = X0 + i * W / 2
            pts += [(x, y - lv * 24), (x + W / 2, y - lv * 24)]
        d.line([(X0, y), (X0 + 7 * W, y)], color="#CBD5E1", width=1)
        d.line(pts, color=color, width=2.6)

    nrz = [v for b in bits for v in ((1, 1) if b else (-1, -1))]
    man = [v for b in bits for v in ((-1, 1) if b else (1, -1))]
    cur, dm = 1, []
    for b in bits:                                  # transition at the start of the bit = 0, none = 1; always one mid-bit
        if b == 0:
            cur = -cur
        dm += [cur, -cur]
        cur = -cur
    for y, n, t, s, c in ((150, "NRZ-L", "1 = high, 0 = low", nrz, BLUE), (235, "Manchester", "1 = low → high\n0 = high → low", man, GOOD),
                          (320, "Differential\nManchester", "0 = change at the start\n1 = no change at the start", dm, PURPLE)):
        nl = n.count("\n")
        d.note(30, y - 12 - 6 * nl, n, size=13, color=c, weight="bold")
        d.note(30, y + 6 + 8 * nl, t, size=11, color=GREY)
        levels(y, s, c)
    d.note(500, 388, "Both Manchester codes change in the middle of every bit, so the receiver can always recover the clock.", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("digital-modulation", "Digital modulation: bits change a carrier wave", 1000, 470,
                "Each scheme changes a different property of the wave: its height, its speed or its phase.")
    grid(d, 105, 435)

    def wave(y, amp, freq, phase, color):
        pts = []
        for i, b in enumerate(bits):
            for k in range(0, 41):
                u = k / 40
                pts.append((X0 + (i + u) * W, y - amp(b) * math.sin(2 * math.pi * freq(b) * u + phase(b))))
        d.line([(X0, y), (X0 + 7 * W, y)], color="#E2E8F0", width=1)
        d.line(pts, color=color, width=2.2)

    for y, n, t in ((150, "ASK", "changes the amplitude\n1 = tall, 0 = small"), (235, "FSK", "changes the frequency\n1 = fast, 0 = slow"),
                    (320, "PSK", "changes the phase\n1 = flipped by 180°")):
        d.note(30, y - 14, n, size=14, color="#0F172A", weight="bold")
        d.note(30, y + 4, t, size=11, color=GREY)
    wave(150, lambda b: 28 if b else 8, lambda b: 2, lambda b: 0, HOT)
    wave(235, lambda b: 26, lambda b: 4 if b else 2, lambda b: 0, BLUE)
    wave(320, lambda b: 26, lambda b: 2, lambda b: math.pi if b else 0, PURPLE)
    d.box("q", 30, 372, 900, 62, "QAM = amplitude + phase together\n16-QAM has 16 different symbols, so each one carries 4 bits. 64-QAM carries 6 and 256-QAM carries 8. Used in Wi-Fi, 4G/5G and cable.", **OKBOX)
    d.write(OUT)

    # ------------------------------------------------------------------ multiplexing
    d = Diagram("multiplexing", "Multiplexing: many users, one channel", 1000, 390, "Four users (A–D) share the same link in three different ways.")
    cols = [("#BFDBFE", "#3B82F6"), ("#BBF7D0", "#22C55E"), ("#FED7AA", "#F97316"), ("#E9D5FF", "#A855F7")]
    for i, (n, cap) in enumerate((("FDM: split the frequency", "Everyone sends at the same time,\neach in their own band.\nRadio, cable TV. In fibre: WDM."),
                                  ("TDM: split the time", "Everyone uses the full band,\neach in their own time slot.\nTelephone networks."),
                                  ("CDM: split by code", "Everyone sends together, always.\nA unique code separates them.\n3G mobile networks."))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 75, 304, 285, n)
        gx, gy, gw, gh = x + 45, 110, 235, 145
        d.line([(gx, gy - 6), (gx, gy + gh), (gx + gw + 12, gy + gh)], color=GREY)
        d.note(gx + gw, gy + gh + 16, "time →", size=11, color=GREY, anchor="end")
        d.note(gx - 8, gy + 10, "f", size=12, color=GREY, anchor="end")
        for k in range(4):
            f, s = cols[k]
            if i == 0:
                d.box(f"c{i}{k}", gx + 4, gy + k * 36, gw, 31, "ABCD"[k], fill=f, stroke=s, color="#0F172A", header=True)
        if i == 1:
            for k in range(8):
                f, s = cols[k % 4]
                d.box(f"c{i}{k}", gx + 4 + k * 29.5, gy, 26, 139, "ABCD"[k % 4], fill=f, stroke=s, color="#0F172A", header=True)
        if i == 2:
            for k in range(4):
                f, s = cols[k]
                d.box(f"c{i}{k}", gx + 4 + k * 14, gy + k * 14, gw - 46, 97, "" if k < 3 else "A + B + C + D\nseparated by code", fill=f, stroke=s, color="#0F172A", header=True)
        d.note(x + 152, 292, cap, size=12, color="#334155", anchor="middle")
    d.write(OUT)


def datalink(OUT):
    d = Diagram("ethernet-frame", "An Ethernet frame, field by field", 1000, 360, "The header says where to go, the trailer proves nothing was damaged.")
    fields = [(92, "Preamble\n+ SFD\n8 bytes", "phy"), (120, "Destination\nMAC\n6 bytes", "dl"), (120, "Source\nMAC\n6 bytes", "dl"), (90, "Type\n2 bytes", "dl"),
              (370, "Payload\nthe IP packet, 46 to 1,500 bytes", "net"), (148, "FCS\nCRC-32 check\n4 bytes", "dl")]
    row(d, "f", 30, 85, 84, [(w, t, layer(k)) for w, t, k in fields])
    d.line([(122, 178), (122, 190), (970, 190), (970, 178)], color="#9A3412", width=1.6)
    d.note(546, 210, "counted as the frame: 64 to 1,518 bytes", size=12, color="#9A3412", weight="bold", anchor="middle")
    for i, (t, st) in enumerate((("Preamble + SFD\n7 bytes of 10101010 and one\n10101011: \"a frame starts now\"", INFO), ("MAC addresses\n48 bits, e.g. 3C:52:82:4A:10:07\nThe first 24 bits name the maker", layer("dl", align="left")),
                                 ("Type\nWhat is inside: 0x0800 = IPv4,\n0x86DD = IPv6, 0x0806 = ARP", layer("dl", align="left")), ("FCS\nThe receiver recomputes the CRC.\nNo match: it drops the frame", layer("dl", align="left")))):
        d.box(f"n{i}", 30 + i * 238, 232, 226, 84, t, **st)
    d.note(500, 340, "A payload shorter than 46 bytes is padded, so that a collision can always be detected.", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ ARQ
    d = Diagram("arq-comparison", "What happens when frame 2 is lost?", 1000, 570, "Three flow-control protocols, the same loss.")
    A, B = layer("app"), layer("net")
    for i, (n, cap, st) in enumerate((("Stop-and-Wait", "Sends one frame, then waits.\nSimple, but the link sits idle.", WARN), ("Go-Back-N", "Throws away 3 and 4, although they\narrived. Resends everything from 2.", BADBOX),
                                      ("Selective Repeat", "Keeps 3 and 4 in a buffer.\nResends only frame 2.", OKBOX))):
        x = 30 + i * 318
        d.group(f"g{i}", "plain", x, 75, 304, 470, n)
        xa, xb = x + 55, x + 249
        d.box(f"a{i}", xa - 40, 105, 80, 30, "Sender", **A)
        d.box(f"b{i}", xb - 40, 105, 80, 30, "Receiver", **B)
        d.line([(xa, 135), (xa, 470)], color="#CBD5E1", dashed=True)
        d.line([(xb, 135), (xb, 470)], color="#CBD5E1", dashed=True)
        d.box(f"c{i}", x + 14, 478, 276, 54, cap, **dict(st, header=False))

        def send(y, t, color=BLUE, lost=False):
            if lost:
                d.line([(xa, y), (xa + 55, y + 7)], color=BAD, width=1.8)
                d.note(xa + 60, y + 11, "✕ lost", size=11, color=BAD, weight="bold")
            else:
                d.line([(xa, y), (xb - 3, y + 24)], color=color, width=1.8, arrow=True)
            d.note(xa - 8, y + 4, t, size=12, color=color if not lost else BAD, weight="bold", anchor="end")

        def ack(y, t, color=GOOD):
            d.line([(xb, y), (xa + 3, y + 22)], color=color, width=1.4, dashed=True, arrow=True)
            d.note(xb + 8, y + 4, t, size=11, color=color)

        def timeout(y0, y1):
            d.line([(xa + 9, y0), (xa + 9, y1)], color=HOT, width=3)
            d.note(xa + 16, (y0 + y1) / 2 + 4, "timeout", size=11, color="#9A3412", weight="bold")

        if i == 0:
            send(150, "1"); ack(180, "ACK 1"); send(212, "2", lost=True); timeout(222, 288); send(296, "2", HOT); ack(326, "ACK 2"); send(358, "3"); ack(388, "ACK 3")
        else:
            send(150, "1"); send(172, "2", lost=True); send(194, "3", "#94A3B8" if i == 1 else BLUE); send(216, "4", "#94A3B8" if i == 1 else BLUE)
            ack(184, "ACK 1")
            if i == 1:
                d.note(xb + 8, 222, "drop 3", size=11, color=BAD); d.note(xb + 8, 244, "drop 4", size=11, color=BAD)
                timeout(236, 296); send(304, "2", HOT); send(326, "3", HOT); send(348, "4", HOT); ack(384, "ACK 4")
            else:
                d.note(xb + 8, 222, "keep 3", size=11, color=GOOD); d.note(xb + 8, 244, "keep 4", size=11, color=GOOD)
                timeout(236, 296); send(304, "2", HOT); ack(340, "ACK 2")
                d.note(x + 152, 400, "2, 3 and 4 are delivered in order", size=11, color="#166534", weight="bold", anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ CSMA
    d = Diagram("csma-cd-vs-ca", "Sharing one channel: CSMA/CD and CSMA/CA", 1000, 495, "Both listen before they talk. They differ in how they deal with collisions.")
    for g, (kind, t, steps) in enumerate((("asg", "CSMA/CD  ·  old Ethernet with hubs: detect a collision and recover",
                                           [("Listen\nIs the cable free?", "app"), ("Send\nand keep listening", "tra"), ("Collision?\nStop, send a jam signal", "dl"), ("Wait a random time\nbinary exponential backoff", "phy")]),
                                          ("edge", "CSMA/CA  ·  Wi-Fi: avoid the collision in the first place",
                                           [("Listen\nIs the air free?", "app"), ("Wait\nDIFS + random backoff", "phy"), ("Send\noptionally RTS / CTS first", "tra"), ("Wait for an ACK\nno ACK: treat as collision", "net")]))):
        y = 75 + g * 190
        d.group(f"g{g}", kind, 30, y, 940, 178, t)
        for i, (s, k) in enumerate(steps):
            d.box(f"s{g}{i}", 55 + i * 230, y + 45, 200, 58, s, **layer(k))
            if i:
                d.edge(f"s{g}{i-1}", f"s{g}{i}", width=1.8)
        d.line([(845, y + 106), (845, y + 135), (155, y + 135), (155, y + 107)], color=HOT, width=1.8, dashed=True, arrow=True)
        d.note(500, y + 154, "try again" if g == 0 else "no ACK: double the backoff window and try again", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(500, 466, "A radio can't hear others while it is sending, so Wi-Fi can't detect collisions. Modern switched, full-duplex Ethernet has none.", size=12, color=GREY, anchor="middle")
    d.write(OUT)


def network(OUT):
    # ------------------------------------------------------------------ 1. headers
    def bitmap(d, pre, x, y, w, rows, h=30):
        for r, (hh, cells) in enumerate(rows):
            cx = x
            for c, (bits, t, st) in enumerate(cells):
                cw = w * bits / 32
                d.box(f"{pre}{r}_{c}", cx, y, cw, h * hh, t, **dict(st, header=False, size=11))
                cx += cw
            y += h * hh
        return y

    K, G, R = layer("net"), dict(fill="#F1F5F9", stroke="#94A3B8", color="#475569"), dict(BADBOX, align="center")
    d = Diagram("ipv4-vs-ipv6-header", "IPv4 header vs IPv6 header", 1000, 470, "Each row is 32 bits (4 bytes). IPv6 has longer addresses but fewer fields.")
    d.note(255, 90, "IPv4: 20 bytes (up to 60 with options)", size=13, color="#0F172A", weight="bold", anchor="middle")
    d.note(745, 90, "IPv6: always 40 bytes", size=13, color="#0F172A", weight="bold", anchor="middle")
    bitmap(d, "a", 30, 100, 450, [(1, [(4, "Version", K), (4, "IHL", R), (8, "DSCP / ECN", K), (16, "Total length", K)]),
                                  (1, [(16, "Identification", R), (3, "Flags", R), (13, "Fragment offset", R)]),
                                  (1, [(8, "TTL", K), (8, "Protocol", K), (16, "Header checksum", R)]),
                                  (1, [(32, "Source address (32 bits)", layer("app"))]), (1, [(32, "Destination address (32 bits)", layer("app"))]),
                                  (1, [(32, "Options (0 to 40 bytes)", R)])])
    bitmap(d, "b", 520, 100, 450, [(1, [(4, "Version", K), (8, "Traffic class", K), (20, "Flow label (new)", OKBOX | dict(align="center"))]),
                                   (1, [(16, "Payload length", K), (8, "Next header", K), (8, "Hop limit", K)]),
                                   (4, [(32, "Source address (128 bits)", layer("app"))]), (4, [(32, "Destination address (128 bits)", layer("app"))])])
    d.box("t", 30, 302, 450, 98, "Red fields were dropped from the IPv6 header\n• checksum: TCP, UDP and the link layer already check\n• fragmentation: only the sender does it (extension header)\n• options (and so IHL): now in extension headers", **BADBOX)
    d.note(500, 432, "Same job, new name:  TTL → Hop limit   ·   Protocol → Next header   ·   DSCP/ECN → Traffic class", size=12, color="#0F172A", weight="bold", anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 2. subnetting
    d = Diagram("subnetting", "Subnetting: one /24 becomes four /26 networks", 1000, 380, "Borrow 2 host bits: 2² = 4 subnets, each with 2⁶ = 64 addresses (62 usable).")
    d.box("n", 30, 80, 940, 46, "192.168.1.0/24   ·   256 addresses", **layer("net", size=15))
    C = [layer("app"), layer("tra"), layer("dl"), layer("phy")]
    for i in range(4):
        x, b = 30 + i * 236, i * 64
        d.line([(x + 116, 128), (x + 116, 150)], color=GREY, arrow=True)
        d.box(f"s{i}", x, 154, 232, 112, f"192.168.1.{b}/26\nnetwork     .{b}\nhosts     .{b + 1} – .{b + 62}\nbroadcast     .{b + 63}", **dict(C[i], size=13))
    d.note(120, 303, "last octet:", size=12, color=GREY, anchor="end")
    for i, (w, t, k) in enumerate(((120, "2 borrowed bits", "tra"), (360, "6 host bits", "dl"))):
        d.box(f"b{i}", 135 + (0 if i == 0 else 120), 284, w, 32, t, **layer(k))
    d.note(630, 296, "mask: 255.255.255.192  (11000000)", size=12, color="#0F172A", weight="bold")
    d.note(630, 314, "block size: 256 − 192 = 64", size=12, color="#0F172A", weight="bold")
    d.note(500, 354, "Shortcut: subnets start at multiples of the block size: 0, 64, 128, 192.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("supernetting", "Supernetting: four /24 networks become one /22 route", 1000, 360, "The first 22 bits are the same in all four, so one routing entry can stand for them all.")
    for i in range(4):
        y = 85 + i * 48
        d.box(f"a{i}", 30, y, 180, 40, f"192.168.{i}.0/24", **layer("app"))
        d.box(f"b{i}", 230, y, 200, 40, "192.168.000000", **dict(layer("net", header=False), mono=True, size=13))
        d.box(f"c{i}", 430, y, 46, 40, f"{i:02b}", **dict(layer("dl"), mono=True, size=13))
        d.line([(484, y + 20), (590, 177)], color="#94A3B8")
    d.box("s", 594, 145, 200, 64, "192.168.0.0/22\n1,024 addresses", **layer("net", size=15))
    d.node("r", "router", 880, 148, "One route\ninstead of four")
    d.edge("s", "r", width=2)
    d.note(330, 298, "22 bits in common", size=12, color="#065F46", weight="bold", anchor="middle")
    d.note(453, 298, "2 differ", size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(500, 334, "Works only if the networks are next to each other, the same size, a power of two in number, and start on a multiple of the block.", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 3. routing algorithms
    d = Diagram("distance-vector", "Distance vector: A learns the network from its neighbours", 1000, 440, "A only talks to B and D. It adds the cost of the link to what each neighbour tells it.")
    P = dict(A=(60, 110), B=(230, 110), C=(400, 110), D=(60, 290), E=(400, 290))
    for n, (x, y) in P.items():
        d.node(n, "router", x, y, n, size=48)
    for a, b, c in (("A", "B", 4), ("B", "C", 3), ("A", "D", 2), ("C", "E", 1), ("D", "E", 5)):
        d.edge(a, b, str(c), arrow=False, width=2, color=HOT if a == "A" else "#94A3B8")
    def table(p, x, title, rows, st):
        d.box(p, x, 85, 220, 34, title, **st)
        d.box(p + "h", x, 119, 220, 28, "to       cost     next hop", **dict(CODE))
        for i, (to, c, nh, hot) in enumerate(rows):
            d.box(f"{p}{i}", x, 147 + i * 34, 220, 34, f"{to:<9}{c:<9}{nh}", **dict(OKBOX if hot else INFO, mono=True, header=False, size=12))
    table("t", 500, "A at the start", [("B", "4", "B", 0), ("D", "2", "D", 0), ("C", "∞", "–", 0), ("E", "∞", "–", 0)], CHIP)
    table("u", 750, "A after one exchange", [("B", "4", "B", 0), ("D", "2", "D", 0), ("C", "7", "B", 1), ("E", "7", "D", 1)], CHIP)
    d.line([(724, 215), (745, 215)], color=HOT, width=2, arrow=True)
    d.box("w1", 500, 305, 470, 78, "Bellman–Ford at work\nto C via B:  4 (A–B) + 3 (B's cost) = 7\nto E via D:  2 (A–D) + 5 (D's cost) = 7", **OKBOX)
    d.note(500, 416, "The other way round costs 8 for both, so nothing changes in the next exchange: A has converged.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("count-to-infinity", "Count to infinity: bad news travels slowly", 1000, 430, "Every link costs 1. The link between B and C fails, and B believes A's old information.")
    for i, n in enumerate("ABC"):
        d.node(n, "router", 60 + i * 170, 110, n, size=50)
    d.edge("A", "B", "1", arrow=False, width=2)
    d.edge("B", "C", "✕", arrow=False, width=2, color=BAD, dashed=True)
    d.box("why", 30, 220, 420, 92, "What goes wrong\nB lost its route to C. A still says \"I reach C in 2\".\nB can't know that A's route goes through B itself,\nso it believes A. Then A updates from B, and so on.", **BADBOX)
    d.box("fix", 30, 324, 420, 78, "Fixes\nSplit horizon: A never tells B a route it learned from B\nPoison reverse: A tells B that route costs ∞", **OKBOX)
    d.note(480, 100, "Cost to reach C", size=13, color="#0F172A", weight="bold")
    d.box("h", 480, 110, 490, 30, "", **CODE)
    for x, t in ((570, "step"), (740, "A says"), (890, "B says")):
        d.note(x, 130, t, size=12, color="#E2E8F0", anchor="middle", weight="bold")
    for i, (s, a, b, c) in enumerate((("before the failure", "2", "1", 0), ("link fails, B asks A", "2", "2 + 1 = 3", 2), ("A hears from B", "3 + 1 = 4", "3", 1),
                                      ("B hears from A", "4", "4 + 1 = 5", 2), ("…", "…", "…", 0), ("RIP gives up", "16 = ∞", "16 = ∞", 3))):
        y = 140 + i * 43
        d.box(f"r{i}", 480, y, 180, 43, s, **dict(INFO, header=False))
        d.box(f"a{i}", 660, y, 160, 43, a, **dict(BADBOX if c in (1, 3) else INFO, header=c in (1, 3), align="center"))
        d.box(f"b{i}", 820, y, 150, 43, b, **dict(BADBOX if c in (2, 3) else INFO, header=c in (2, 3), align="center"))
    d.write(OUT)

    d = Diagram("dijkstra-example", "Dijkstra from A: always settle the closest node next", 1000, 430, "The orange links form the shortest-path tree. The label under each router is its final distance.")
    P = dict(A=(50, 190), B=(210, 110), C=(210, 290), E=(420, 110), D=(420, 290))
    dist = dict(A=0, B=2, C=3, E=5, D=6)
    for n, (x, y) in P.items():
        d.node(n, "router", x, y, f"{n}  ·  {dist[n]}", size=48)
    for a, b, c, t in (("A", "B", 2, 1), ("A", "C", 6, 0), ("B", "C", 1, 1), ("B", "D", 4, 1), ("B", "E", 3, 1), ("D", "E", 1, 0)):
        d.edge(a, b, str(c), arrow=False, width=3 if t else 1.6, color=HOT if t else "#CBD5E1")
    d.box("h", 520, 85, 450, 30, "", **CODE)
    cx = (565, 645, 710, 775, 840, 915)
    for x, t in zip(cx, ("settle", "A", "B", "C", "D", "E")):
        d.note(x, 105, t, size=12, color="#E2E8F0", anchor="middle", weight="bold")
    for i, (s, vals, ch) in enumerate((("start", "0 ∞ ∞ ∞ ∞", ""), ("A", "0 2 6 ∞ ∞", "BC"), ("B", "0 2 3 6 5", "CDE"), ("C", "0 2 3 6 5", ""), ("E", "0 2 3 6 5", ""), ("D", "0 2 3 6 5", ""))):
        y = 115 + i * 40
        d.box(f"r{i}", 520, y, 450, 40, "", **INFO)
        d.note(cx[0], y + 25, s, size=13, color="#0F172A", weight="bold", anchor="middle")
        for n, x, v in zip("ABCDE", cx[1:], vals.split()):
            d.note(x, y + 25, v, size=13, color="#9A3412" if n in ch else GREY, weight="bold" if n in ch else "normal", anchor="middle")
    d.note(500, 402, "A to C directly costs 6, but A → B → C costs 2 + 1 = 3. The bold numbers are the ones that improved in that step.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 4. routing protocols
    d = Diagram("igp-vs-egp", "OSPF inside a network, BGP between networks", 1000, 430, "The Internet is a set of autonomous systems (AS). Each one chooses its own inside protocol.")
    for i, (x, kind, t) in enumerate(((30, "net", "AS 64500  ·  your ISP"), (365, "edge", "AS 64501  ·  transit provider"), (700, "asg", "AS 64502  ·  a website"))):
        d.group(f"g{i}", kind, x, 80, 270, 240, t)
        for j, (dx, dy) in enumerate(((25, 60), (195, 60), (110, 150))):
            d.node(f"r{i}{j}", "router", x + dx, 80 + dy - 10, "", size=46)
        for a, b in ((0, 1), (0, 2), (1, 2)):
            d.edge(f"r{i}{a}", f"r{i}{b}", arrow=False, color="#64748B")
        d.note(x + 135, 300, ("OSPF or IS-IS inside", "IS-IS inside", "OSPF inside")[i], size=12, color=GREY, anchor="middle")
    d.edge("r01", "r10", "BGP", both=True, color=HOT, width=2.4)
    d.edge("r11", "r20", "BGP", both=True, color=HOT, width=2.4)
    d.box("a", 30, 340, 460, 62, "IGP (interior): RIP, OSPF, EIGRP, IS-IS\nFinds the fastest path. One owner controls every router.", **layer("tra", align="left"))
    d.box("b", 510, 340, 460, 62, "EGP (exterior): BGP\nFollows policy and contracts. Different owners on each side.", **layer("dl", align="left"))
    d.write(OUT)

    d = Diagram("ospf-areas", "OSPF areas: every area connects to the backbone", 1000, 400, "Routers keep a full map of their own area only, which keeps the maps small.")
    d.group("a1", "edge", 30, 80, 250, 250, "Area 1")
    d.group("a0", "net", 335, 80, 330, 250, "Area 0  ·  backbone")
    d.group("a2", "asg", 720, 80, 250, 250, "Area 2")
    for n, x, y, l in (("i1", 60, 130, "Internal"), ("i2", 60, 225, "Internal"), ("b1", 282, 175, "ABR"), ("c1", 474, 115, "Backbone"),
                       ("as", 474, 225, "ASBR"), ("b2", 668, 175, "ABR"), ("j1", 890, 130, "Internal"), ("j2", 890, 225, "Internal")):
        d.node(n, "router", x, y, l, size=50)
    for a, b in (("i1", "b1"), ("i2", "b1"), ("i1", "i2"), ("b1", "c1"), ("b1", "as"), ("c1", "b2"), ("as", "b2"), ("b2", "j1"), ("b2", "j2")):
        d.edge(a, b, arrow=False)
    d.node("net", "internet", 590, 336, "", size=40)
    d.note(638, 361, "other networks (e.g. through BGP)", size=11, color=GREY)
    d.edge("as", "net", both=True, color=HOT, width=2)
    d.note(30, 356, "ABR: joins an area to the backbone", size=12, color="#0F172A")
    d.note(30, 376, "ASBR: joins OSPF to outside routes", size=12, color="#0F172A")
    d.write(OUT)

    # ------------------------------------------------------------------ 5. multicast
    d = Diagram("igmp-multicast", "IGMP: only the hosts that joined get the stream", 1000, 430, "The server sends one copy. Routers copy it only towards networks with members of the group.")
    d.node("s", "video", 50, 180, "Video server\nsends to 239.1.1.1", size=56)
    d.node("r1", "router", 300, 180, "Router", size=52)
    d.edge("s", "r1", "1 stream", color=HOT, width=2.4)
    for i, (y, t, k, j) in enumerate(((75, "Network 1", "edge", "YNY"), (250, "Network 2", "panel", "NNN"))):
        d.group(f"g{i}", k, 480, y, 490, 150, t)
        d.node(f"w{i}", "switch", 505, y + 45, "", size=44)
        d.edge("r1", f"w{i}", color=HOT if i == 0 else "#CBD5E1", width=2.4 if i == 0 else 1.6, arrow=i == 0, dashed=i == 1)
        for n, c in enumerate(j):
            x = 640 + n * 115
            d.node(f"h{i}{n}", "host" if c == "Y" else "desktop", x, y + 45, "joined" if c == "Y" else "not joined", size=44)
    d.note(610, 106, "IGMP join: \"I want 239.1.1.1\"", size=12, color="#0E7490", weight="bold")
    d.note(610, 385, "nobody joined, so the router sends nothing here", size=12, color=GREY)
    d.box("n", 30, 320, 400, 72, "One stream, any number of viewers\nWith unicast, 1,000 viewers need 1,000 copies.\nWith multicast, each link carries one.", **OKBOX)
    d.write(OUT)

    # ------------------------------------------------------------------ 6. NAT
    d = Diagram("nat-pat", "NAT with ports (PAT): a whole home behind one public address", 1000, 460, "The router rewrites the source address on the way out and restores it on the way back.")
    d.group("lan", "net", 30, 80, 270, 250, "Private network 192.168.1.0/24")
    d.node("a", "laptop", 55, 115, "Laptop\n.10 : 2345", size=48)
    d.node("b", "mobile", 55, 225, "Phone\n.11 : 2345", size=48)
    d.node("r", "router", 400, 170, "NAT router\npublic IP 203.0.113.5", size=56)
    d.node("w", "server", 860, 170, "Web server\n198.51.100.20 : 443", size=56)
    d.edge("a", "r", color=BLUE, width=2)
    d.edge("b", "r", color=HOT, width=2)
    d.line([(470, 185), (845, 185)], color=BLUE, width=2, arrow=True)
    d.line([(470, 212), (845, 212)], color=HOT, width=2, arrow=True)
    d.note(655, 177, "from 203.0.113.5 : 50001", size=12, color="#1E3A8A", anchor="middle")
    d.note(655, 230, "from 203.0.113.5 : 50002", size=12, color="#9A3412", anchor="middle")
    d.box("h", 330, 290, 640, 30, "NAT table:   inside (private)                →   outside (public)", **CODE)
    d.box("t1", 330, 320, 640, 34, "             192.168.1.10 : 2345            →   203.0.113.5 : 50001", **dict(BLUEBOX, mono=True, header=False, size=11))
    d.box("t2", 330, 354, 640, 34, "             192.168.1.11 : 2345            →   203.0.113.5 : 50002", **dict(layer("dl", align="left", header=False), mono=True, size=11))
    d.note(500, 420, "Both devices picked port 2345. The router gives each its own public port, so replies find the right device.", size=12, color=GREY, anchor="middle")
    d.note(500, 438, "A stranger's packet to an unlisted port matches no row and is dropped.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ 7. journey
    d = Diagram("url-journey", "What happens when you open https://www.google.com", 1000, 410, "Five steps on a first visit. Caches and reused connections often let the browser skip the early ones.")
    steps = [("① DNS", "Name → IP address", "UDP 53", "dns", "dl"), ("② TCP", "SYN, SYN-ACK, ACK", "1 round trip", "gateway", "tra"),
             ("③ TLS 1.3", "certificate + keys", "1 round trip", "lock", "net"), ("④ HTTP", "GET /  →  200 OK", "1 round trip", "server", "app"), ("⑤ Render", "HTML → DOM → pixels", "in the browser", "browser", "phy")]
    for i, (n, a, b, ic, k) in enumerate(steps):
        x = 30 + i * 190
        d.box(f"b{i}", x, 85, 175, 150, "", **layer(k))
        d.node(f"i{i}", ic, x + 63, 98, "", size=48)
        d.note(x + 87, 172, n, size=15, color="#0F172A", weight="bold", anchor="middle")
        d.note(x + 87, 194, a, size=12, color="#334155", anchor="middle")
        d.note(x + 87, 214, b, size=11, color=GREY, anchor="middle")
        if i:
            d.line([(x - 14, 160), (x - 2, 160)], color=HOT, width=2, arrow=True)
    d.note(30, 272, "Underneath, every packet makes the same trip:", size=13, color="#0F172A", weight="bold")
    hops = [("lap", "laptop", "Your laptop\nARP finds the router"), ("rt", "router", "Home router\nNAT rewrites the IP"), ("isp", "router", "ISP routers\nOSPF inside, BGP outside"), ("bb", "internet", "Backbone\nTTL drops at each hop"), ("sv", "server", "Google's server\n142.250.192.46")]
    for i, (n, ic, l) in enumerate(hops):
        d.node(n, ic, 95 + i * 190, 292, l, size=46)
        if i:
            d.edge(hops[i - 1][0], n)
    d.write(OUT)


def build(root):
    physical(root / "Physical Layer" / "diagrams")
    datalink(root / "Data Link Layer" / "diagrams")
    network(root / "Network Layer" / "diagrams")
