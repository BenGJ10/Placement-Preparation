"""Computer Networks: Transport and Application layers."""
from gen import Diagram
from kit import *

SUBJECT_DIR = "Computer Networks"
C, S = layer("app", size=13), layer("dl", size=13)


def transport(OUT):
    # ------------------------------------------------------------------ 1. overview
    d = Diagram("ports-and-sockets", "Ports: one computer, many conversations", 1000, 430, "IP delivers a packet to the right machine. The port number delivers it to the right program.")
    d.group("c", "edge", 30, 80, 300, 250, "Your laptop  ·  192.168.1.10")
    d.group("s", "asg", 670, 80, 300, 250, "Server  ·  203.0.113.80")
    for i, (ic, n, p, q, col) in enumerate((("browser", "Browser tab 1", "51001", "443  web server", BLUE), ("browser", "Browser tab 2", "51002", "443  web server", BLUE), ("mail", "Mail app", "51003", "25  mail server", GOOD))):
        y = 112 + i * 70
        d.node(f"a{i}", ic, 50, y, "", size=44)
        d.note(106, y + 26, n, size=12, color="#0F172A", weight="bold")
        d.box(f"p{i}", 246, y + 6, 70, 32, p, **CHIP)
        if i != 1:
            d.box(f"q{i}", 690, y + (6 if i else 6), 150, 32 if i else 102, q, **layer("dl", fill="#FFFFFF"))
            d.node(f"b{i}", "server" if i == 0 else "mail", 880, y + (35 if i == 0 else 0), "", size=44)
        d.line([(320, y + 22), (686, y + 22)], color=col, width=2, arrow=True)
        d.note(503, y + 15, f"192.168.1.10:{p}  →  203.0.113.80:{'443' if i < 2 else '25'}", size=11, color="#334155", anchor="middle")
    d.box("k", 30, 346, 940, 58, "A TCP connection is identified by four values: source IP, source port, destination IP, destination port\nBoth tabs reach port 443, but their source ports differ, so the server keeps the two conversations apart.", **OKBOX)
    d.write(OUT)

    d = Diagram("tcp-vs-udp", "TCP vs UDP: the same three messages", 1000, 450, "Message 2 is lost on the way in both cases.")
    for i, (kind, t) in enumerate((("net", "TCP: everything arrives, in order"), ("asg", "UDP: fast, but nobody checks"))):
        x = 30 + i * 478
        d.group(f"g{i}", kind, x, 75, 462, 350, t)
        xa, xb = x + 85, x + 375
        end = 345
        d.line([(xa, 142), (xa, end)], color="#CBD5E1", dashed=True); d.line([(xb, 142), (xb, end)], color="#CBD5E1", dashed=True)
        d.box(f"a{i}", xa - 50, 106, 100, 34, "Sender", **C); d.box(f"b{i}", xb - 50, 106, 100, 34, "Receiver", **S)
        def arrow(y, t, a, b, col, dash=False, lost=False):
            s = 1 if b > a else -1
            e = a + s * 165 if lost else b - 3 * s
            d.line([(a + 3 * s, y), (e, y)], color=col, width=1.8, dashed=dash, arrow=not lost)
            d.note((xa + xb) / 2 if not lost else a + 82, y - 6, t, size=11, color="#334155", anchor="middle")
            if lost:
                d.note(e + 6, y + 4, "✕ lost", size=12, color=BAD, weight="bold")
        if i == 0:
            arrow(168, "SYN, SYN-ACK, ACK (set up first)", xa, xb, PURPLE)
            for y, t, a, b, c2, *r in ((200, "message 1", xa, xb, BLUE), (228, "message 2", xa, xb, BAD, False, True), (256, "message 3", xa, xb, BLUE),
                                       (284, "ACK: \"I'm still waiting for 2\"", xb, xa, GOOD, True), (312, "message 2 again", xa, xb, HOT), (340, "ACK: \"got 1, 2 and 3\"", xb, xa, GOOD, True)):
                arrow(y, t, a, b, c2, *r)
        else:
            arrow(200, "message 1", xa, xb, BLUE); arrow(228, "message 2", xa, xb, BAD, False, True); arrow(256, "message 3", xa, xb, BLUE)
            d.note((xa + xb) / 2, 305, "no setup, no ACKs, no retransmission", size=12, color=GREY, anchor="middle")
        d.box(f"n{i}", x + 14, 360, 434, 52, ("The app receives 1, 2, 3\nWeb pages, payments, email, file transfer", "The app receives 1, 3 and must cope with the gap\nLive calls, online games, DNS lookups")[i], **(OKBOX if i == 0 else WARN))
    d.write(OUT)

    # ------------------------------------------------------------------ 2. headers
    d = Diagram("tcp-udp-headers", "UDP header (8 bytes) vs TCP header (20 bytes or more)", 1000, 420, "Each row is 32 bits. The extra TCP fields are what pay for reliability.")
    T = layer("tra", header=False)
    def rows(pre, x, y, w, rr, h=34):
        for r, cells in enumerate(rr):
            cx = x
            for c, (b, t, st) in enumerate(cells):
                d.box(f"{pre}{r}_{c}", cx, y + r * h, w * b / 32, h, t, **dict(st, header=False, size=11)); cx += w * b / 32
    G = dict(OKBOX, align="center")
    d.note(230, 92, "UDP", size=14, color="#0F172A", weight="bold", anchor="middle")
    d.note(735, 92, "TCP", size=14, color="#0F172A", weight="bold", anchor="middle")
    rows("u", 30, 102, 400, [[(16, "Source port", T), (16, "Destination port", T)], [(16, "Length", T), (16, "Checksum", T)]])
    rows("t", 500, 102, 470, [[(16, "Source port", T), (16, "Destination port", T)], [(32, "Sequence number", G)], [(32, "Acknowledgement number", G)],
                              [(4, "Offset", T), (4, "Reserved", T), (8, "Flags", G), (16, "Window size", G)], [(16, "Checksum", T), (16, "Urgent pointer", T)], [(32, "Options (0 to 40 bytes): MSS, window scale, SACK…", T)]])
    d.box("n1", 30, 190, 400, 116, "Shared by both\nPorts: which program sent it, which one receives it\nChecksum: was it damaged on the way?\n\nUDP adds nothing else, so there is little overhead\nand nothing to set up.", **INFO)
    d.box("n2", 30, 322, 940, 70, "What TCP adds (green)\nSequence and acknowledgement numbers: ordering, loss detection, retransmission   ·   Window size: flow control\nFlags: SYN opens, FIN closes, ACK confirms, RST aborts, PSH delivers now, URG marks urgent data", **OKBOX)
    d.write(OUT)

    # ------------------------------------------------------------------ 3. TCP
    d = Diagram("tcp-handshake", "The TCP three-way handshake", 1000, 400, "Both sides prove they can send and receive, and agree on their starting sequence numbers.")
    y = sequence(d, [(230, "Client", C), (640, "Server", S)], [
        (0, 1, "SYN    seq = x", BLUE), (1, 0, "SYN-ACK    seq = y,  ack = x + 1", HOT), (0, 1, "ACK    ack = y + 1", GOOD), (0, 1, "data can flow in both directions", GREY, True)], top=80, step=56)
    for x, a, rr in ((205, "end", ((140, "CLOSED"), (190, "SYN_SENT"), (246, "ESTABLISHED"))), (665, "start", ((140, "LISTEN"), (190, "SYN_RCVD"), (302, "ESTABLISHED")))):
        for yy, t in rr:
            d.note(x, yy, t, size=11, color="#5B21B6", weight="bold", anchor=a)
    d.box("w", 780, 120, 190, 150, "Why three, not two?\nAfter two messages the\nserver still doesn't know\nthat its SYN-ACK arrived.\nThe third one confirms\nthe server's number y.", **WARN)
    d.note(500, 382, "Cost: one full round trip before the first byte of data.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("tcp-teardown", "Closing a TCP connection: four steps", 1000, 440, "Each direction is closed on its own, so each side sends its own FIN.")
    sequence(d, [(230, "Client", C), (640, "Server", S)], [
        (0, 1, "FIN    \"I have no more data\"", BLUE), (1, 0, "ACK", GOOD, True), ("note", 435, "the server may still send its remaining data", GREY),
        (1, 0, "FIN    \"I'm done too\"", HOT), (0, 1, "ACK", GOOD, True)], top=80, step=54)
    for x, a, rr in ((205, "end", ((140, "ESTABLISHED"), (180, "FIN_WAIT_1"), (232, "FIN_WAIT_2"), (342, "TIME_WAIT"), (392, "CLOSED"))), (665, "start", ((140, "ESTABLISHED"), (180, "CLOSE_WAIT"), (318, "LAST_ACK"), (392, "CLOSED")))):
        for yy, t in rr:
            d.note(x, yy, t, size=11, color="#5B21B6", weight="bold", anchor=a)
    d.box("w", 780, 110, 190, 136, "TIME_WAIT (2 × MSL)\nThe side that closes first\nwaits, in case its last ACK\nwas lost, and so that old\nsegments die out before\nthe port pair is reused.", **WARN)
    d.box("w2", 780, 260, 190, 84, "Many CLOSE_WAIT?\nThe server's program\nforgot to close its\nsockets.", **BADBOX)
    d.note(500, 426, "If the server has nothing left to send, steps 2 and 3 are often sent together as one FIN-ACK.", size=11, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("tcp-sliding-window", "Flow control: the sliding window", 1000, 380, "The receiver says how much room it has. The sender never has more than that in flight.")
    st = [dict(OKBOX, align="center"), dict(layer("dl")), dict(BLUEBOX, align="center"), dict(layer("phy"))]
    def strip(p, y, acked, sent, win, note):
        for k in range(1, 13):
            s = st[0] if k <= acked else st[1] if k <= sent else st[2] if k <= acked + win else st[3]
            d.box(f"{p}{k}", 150 + (k - 1) * 66, y, 62, 44, str(k), **dict(s, size=14))
        x0, x1 = 150 + acked * 66 - 2, 150 + (acked + win) * 66 - 2
        d.line([(x0, y - 8), (x1, y - 8), (x1, y + 52), (x0, y + 52), (x0, y - 8)], color=HOT, width=2.6)
        d.note((x0 + x1) / 2, y - 14, note, size=12, color="#9A3412", weight="bold", anchor="middle")
    d.note(30, 134, "Before", size=13, color="#0F172A", weight="bold")
    strip("a", 108, 2, 5, 5, "window = 5 segments")
    d.note(30, 246, "After ACK for", size=13, color="#0F172A", weight="bold"); d.note(30, 264, "3 and 4", size=13, color="#0F172A", weight="bold")
    strip("b", 220, 4, 5, 5, "the window slides by 2")
    for i, (t, s) in enumerate((("sent and acknowledged", st[0]), ("sent, waiting for ACK", st[1]), ("may be sent now", st[2]), ("must wait", st[3]))):
        d.box(f"k{i}", 150 + i * 200, 300, 186, 28, t, **dict(s, size=11, header=False))
    d.note(500, 354, "If the receiver's buffer fills up, it advertises window = 0 and the sender pauses until it opens again.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("tcp-congestion", "Congestion control: how TCP finds the right speed", 1000, 480, "The congestion window (cwnd) grows until packets get lost, then shrinks. This is the classic TCP Reno behaviour.")
    X, Y, U, V = 80, 400, 41, 13
    cw = [1, 2, 4, 8, 16, 17, 18, 19, 20, 10, 11, 12, 13, 14, 1, 2, 4, 7, 8, 9, 10]
    P = [(X + i * U, Y - v * V) for i, v in enumerate(cw)]
    d.line([(X, 105), (X, Y), (X + 21 * U, Y)], color=GREY, width=1.6)
    for v in (4, 8, 12, 16, 20):
        d.line([(X, Y - v * V), (X + 20.6 * U, Y - v * V)], color="#F1F5F9", width=1); d.note(X - 8, Y - v * V + 4, str(v), size=11, color=GREY, anchor="end")
    for i in range(0, 21, 2):
        d.note(X + i * U, Y + 16, str(i), size=11, color=GREY, anchor="middle")
    d.note(X + 21 * U, Y + 34, "round trips →", size=12, color=GREY, anchor="end"); d.note(X - 52, 98, "cwnd (segments)", size=12, color=GREY)
    for a, b, v in ((0, 8, 16), (8.3, 13, 10), (14, 20.5, 7)):
        d.line([(X + a * U, Y - v * V), (X + b * U, Y - v * V)], color="#A855F7", width=1.4, dashed=True)
    d.note(X + 0.2 * U, Y - 16 * V - 6, "ssthresh = 16", size=11, color="#7C3AED"); d.note(X + 11.2 * U, Y - 10 * V + 16, "ssthresh = 10", size=11, color="#7C3AED"); d.note(X + 17.6 * U, Y - 7 * V + 16, "ssthresh = 7", size=11, color="#7C3AED")
    for a, b, c in ((0, 4, BLUE), (4, 8, GOOD), (8, 9, BAD), (9, 13, GOOD), (13, 14, BAD), (14, 17, BLUE), (17, 20, GOOD)):
        d.line(P[a:b + 1], color=c, width=3)
    for q in P:
        d.ring(q[0], q[1], 3.2, stroke="#0F172A", dashed=False, width=1.4, fill="#FFFFFF")
    d.note(P[2][0] + 12, P[2][1] - 4, "slow start", size=12, color="#1E3A8A", weight="bold"); d.note(P[2][0] + 12, P[2][1] + 11, "×2 every round trip", size=11, color="#1E3A8A")
    d.note(P[6][0] - 8, P[6][1] - 34, "congestion avoidance: +1 each", size=12, color="#166534", weight="bold", anchor="middle")
    d.box("e1", 442, 112, 210, 62, "3 duplicate ACKs\nmild loss: cut cwnd in half\n(fast retransmit + recovery)", **dict(BADBOX, size=11))
    d.box("e2", 672, 112, 210, 62, "Timeout\nserious loss: cwnd back to 1,\nslow start again", **dict(BADBOX, size=11))
    d.line([(505, 176), (X + 8.5 * U + 6, Y - 15.4 * V)], color=BAD, dashed=True); d.line([(735, 176), (X + 13.5 * U + 6, Y - 8 * V)], color=BAD, dashed=True)
    d.note(X, Y + 58, "Both events also set ssthresh to half of the current cwnd. Many systems now use CUBIC or BBR, but the idea of probing for the limit is the same.", size=11, color=GREY)
    d.write(OUT)

    d = Diagram("fast-retransmit", "Fast retransmit: three duplicate ACKs reveal a loss", 1000, 460, "The ACK number always means \"the next byte I'm waiting for\". Each segment here carries 100 bytes.")
    sequence(d, [(230, "Sender", C), (640, "Receiver", S)], [
        (0, 1, "seq 100", BLUE), (0, "lost", "seq 200", BAD), (0, 1, "seq 300", BLUE), (0, 1, "seq 400", BLUE), (0, 1, "seq 500", BLUE),
        (0, 1, "seq 200 again, without waiting for the timer", HOT), (1, 0, "ACK 600: everything has arrived", GOOD, True)], top=78, step=44, gap=36)
    for i, (y, t, c) in enumerate(((158, "ACK 200", GOOD), (246, "ACK 200   duplicate 1", HOT), (290, "ACK 200   duplicate 2", HOT), (334, "ACK 200   duplicate 3", HOT))):
        d.note(660, y, t, size=12, color=c, weight="bold")
    d.box("n", 820, 200, 160, 118, "The receiver keeps\n300, 400 and 500 in\nits buffer. It repeats\nACK 200 because 200\nis still missing.", **dict(INFO, header=False, size=11))
    d.write(OUT)


def application(OUT):
    # ------------------------------------------------------------------ DNS
    d = Diagram("dns-hierarchy", "The DNS tree: who knows what", 1000, 430, "A name is read from right to left, from the root down to the host.")
    N = {"root": (430, 80, 140, "Root  ( . )", "phy"), "com": (150, 170, 110, ".com", "tra"), "org": (330, 170, 110, ".org", "tra"), "in": (560, 170, 110, ".in", "tra"), "net": (740, 170, 110, ".net", "tra"),
         "goog": (60, 260, 130, "google", "net"), "amz": (220, 260, 130, "amazon", "net"), "wiki": (380, 260, 130, "wikipedia", "net"), "ac": (560, 260, 110, "ac", "net"),
         "www": (20, 350, 90, "www", "app"), "mail": (130, 350, 90, "mail", "app"), "iitb": (560, 350, 110, "iitb", "app")}
    for a, b, h in (("root", "com", 1), ("root", "org", 0), ("root", "in", 0), ("root", "net", 0), ("com", "goog", 1), ("com", "amz", 0), ("org", "wiki", 0), ("in", "ac", 0), ("goog", "www", 1), ("goog", "mail", 0), ("ac", "iitb", 0)):
        (x1, y1, w1, *_), (x2, y2, w2, *_) = N[a], N[b]
        d.line([(x1 + w1 / 2, y1 + 40), (x2 + w2 / 2, y2)], color=HOT if h else "#94A3B8", width=2.6 if h else 1.4)
    for k, (x, y, w, t, l) in N.items():
        hot = k in ("root", "com", "goog", "www")
        d.box(k, x, y, w, 40, t, **dict(layer(l, size=14), **({"stroke": HOT} if hot else {})))
    for y, t in ((80, "Root servers\n13 names, 1,000+ machines"), (170, "TLD servers\none set per ending"), (260, "Authoritative servers\nhold the real records"), (350, "Hosts and subdomains\nrecords in the zone")):
        a, b = t.split("\n"); d.note(870, y + 16, a, size=12, color="#0F172A", weight="bold", anchor="start"); d.note(870, y + 32, b, size=10.5, color=GREY)
    d.note(420, 412, "www.google.com.  =  www  →  google  →  com  →  root", size=13, color="#9A3412", weight="bold", anchor="middle")
    d.w = 1040
    d.write(OUT)

    d = Diagram("dns-resolution", "How www.google.com becomes an IP address", 1000, 470, "You ask once (recursive query). The resolver does the running around (iterative queries).")
    d.node("b", "laptop", 50, 210, "Browser + OS\n(checks its cache)", size=56)
    d.node("r", "dns", 350, 210, "Recursive resolver\nISP, 8.8.8.8, 1.1.1.1", size=56)
    d.edge("b", "r", "① www.google.com?\n⑧ 142.250.192.46", both=True, color=BLUE, width=2)
    for i, (y, n, q, a, k) in enumerate(((90, "Root server", "② who knows .com?", "③ ask the .com servers", "phy"), (210, "TLD server (.com)", "④ who knows google.com?", "⑤ ask Google's name server", "tra"),
                                         (330, "Authoritative server", "⑥ address of www?", "⑦ 142.250.192.46, TTL 300", "net"))):
        d.node(f"s{i}", "server", 800, y, n, size=56)
        yr = 238 + (i - 1) * 14
        d.line([(420, yr - 5), (560, y + 18), (792, y + 18)], color=HOT, width=1.8, arrow=True)
        d.line([(792, y + 40), (560, y + 40), (434, yr + 7)], color=GOOD, width=1.6, dashed=True, arrow=True)
        d.note(676, y + 11, q, size=12, color="#9A3412", weight="bold", anchor="middle"); d.note(676, y + 56, a, size=12, color="#166534", anchor="middle")
    d.note(500, 440, "Every answer is cached for its TTL, so most lookups stop at step ① or never leave your computer.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ HTTP
    d = Diagram("http-request-response", "HTTP: one request, one response", 1000, 380, "The client asks, the server answers. The server remembers nothing about the previous request (stateless).")
    d.node("c", "browser", 40, 150, "Client\n(browser)", size=60)
    d.node("s", "server", 900, 150, "Web server", size=60)
    d.box("q", 170, 90, 300, 110, "GET /index.html HTTP/1.1\nHost: www.example.com\nAccept: text/html\n\n(no body)", **CODE)
    d.box("a", 530, 170, 300, 124, "HTTP/1.1 200 OK\nContent-Type: text/html\nContent-Length: 3056\n\n<!DOCTYPE html> ...", **CODE)
    d.line([(110, 145), (166, 145)], color=BLUE, width=2.2); d.line([(474, 145), (892, 145)], color=BLUE, width=2.2, arrow=True)
    d.line([(892, 232), (834, 232)], color=GOOD, width=2.2); d.line([(526, 232), (110, 232)], color=GOOD, width=2.2, arrow=True)
    d.note(680, 136, "request", size=12, color="#1E3A8A", weight="bold", anchor="middle"); d.note(320, 224, "response", size=12, color="#166534", weight="bold", anchor="middle")
    for i, (t, st) in enumerate((("Request line / status line\nmethod + path, or status code", BLUEBOX), ("Headers\nextra information, one per line", WARN), ("Blank line, then the body\nthe content itself, if any", OKBOX))):
        d.box(f"k{i}", 30 + i * 318, 312, 304, 46, t, **dict(st, size=11))
    d.write(OUT)

    d = Diagram("tls-handshake", "HTTPS: the TLS 1.3 handshake", 1000, 485, "One round trip to agree on keys and prove who the server is. Then everything is encrypted.")
    sequence(d, [(210, "Browser", C), (640, "Server", S)], [
        (0, 1, "TCP handshake (SYN, SYN-ACK, ACK)", "#94A3B8", True), (0, 1, "ClientHello: ciphers I support + my key share", BLUE), (1, 0, "ServerHello: chosen cipher + my key share", HOT),
        (1, 0, "encrypted: certificate + signature + Finished", GOOD), (0, 1, "encrypted: Finished + GET / (the HTTP request)", GOOD), (1, 0, "encrypted: 200 OK, the page", GOOD)], top=80, step=50)
    d.box("n1", 760, 110, 215, 96, "Asymmetric first\nThe key shares (Diffie–Hellman)\nlet both sides compute the same\nsecret without ever sending it.", **dict(WARN, size=11))
    d.box("n2", 760, 218, 215, 96, "The browser checks\nsigned by a trusted CA?\nright domain name?\nnot expired, not revoked?", **dict(BLUEBOX, size=11))
    d.box("n3", 760, 326, 215, 80, "Symmetric after\nThe shared secret encrypts the\ndata (AES, ChaCha20), because\nit is much faster.", **dict(OKBOX, size=11))
    d.note(425, 468, "TLS 1.2 needed two round trips. TLS 1.3 needs one, and can resume with zero.", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    # ------------------------------------------------------------------ email
    d = Diagram("email-flow", "The journey of an email from Ben to Asha", 1000, 400, "SMTP pushes the message all the way to the recipient's server. IMAP or POP3 pulls it from there.")
    for n, ic, x, l in (("a", "laptop", 40, "Ben's mail app"), ("m1", "mail", 290, "Ben's mail server\nsmtp.ben.example"), ("m2", "mail", 600, "Asha's mail server\nmx.asha.example"), ("b", "mobile", 890, "Asha's phone")):
        d.node(n, ic, x, 160, l, size=58)
    d.node("dns", "dns", 445, 75, "DNS", size=44)
    d.edge("a", "m1", "① SMTP\nport 587", color=HOT, width=2.2)
    d.edge("m1", "m2", "③ SMTP\nport 25", color=HOT, width=2.2)
    d.edge("m2", "b", "④ IMAP 993\nor POP3 995", color=BLUE, width=2.2, both=True)
    d.edge("m1", "dns", dashed=True, both=True)
    d.note(505, 95, "② MX record of asha.example?", size=11, color=GREY)
    for i, (t, st) in enumerate((("SMTP: push\nSends mail from app to server, and from\nserver to server.", layer("dl", align="left")), ("POP3: download\nCopies mail to one device, then usually\ndeletes it from the server.", INFO), ("IMAP: synchronize\nMail stays on the server. Every device\nsees the same folders and read marks.", BLUEBOX))):
        d.box(f"k{i}", 30 + i * 318, 295, 304, 76, t, **st)
    d.write(OUT)

    # ------------------------------------------------------------------ FTP
    d = Diagram("ftp-active-passive", "FTP uses two connections: active vs passive mode", 1000, 470, "Commands always go to port 21. The modes differ in who opens the data connection.")
    for i, (kind, t, rows_, cap, st) in enumerate((("asg", "Active mode: the server connects back", [(0, 1, "control  →  port 21", BLUE), (0, 1, "PORT: \"I'm listening on 50123\"", BLUE), (1, 0, "data: from port 20 to 50123", BAD), ("note", 0, "✕ the client's firewall or NAT often blocks this", BAD)],
                                                    "The server opens a connection to the client.\nHome routers and firewalls drop it.", BADBOX),
                                                   ("net", "Passive mode: the client opens both", [(0, 1, "control  →  port 21", BLUE), (0, 1, "PASV: \"tell me where to connect\"", BLUE), (1, 0, "\"use my port 60200\"", BLUE), (0, 1, "data: to port 60200", GOOD)],
                                                    "The client opens both connections.\nWorks through NAT, so it is today's default.", OKBOX))):
        x = 30 + i * 478
        d.group(f"g{i}", kind, x, 75, 462, 370, t)
        rows_ = [(r[0], x + 231, *r[2:]) if r[0] == "note" else r for r in rows_]
        sequence(d, [(x + 80, "Client", C), (x + 380, "Server", S)], rows_, top=108, step=50, gap=38, prefix=f"s{i}", width=110, height=34)
        d.box(f"c{i}", x + 14, 378, 434, 54, cap, **dict(st, header=False))
    d.write(OUT)

    # ------------------------------------------------------------------ DHCP
    d = Diagram("dhcp-dora", "DHCP: how a new device gets its IP address (DORA)", 1000, 420, "The client has no address yet, so it broadcasts. The server listens on UDP 67, the client on UDP 68.")
    sequence(d, [(210, "New laptop", C), (640, "DHCP server", S)], [
        (0, 1, "D  Discover: \"Is there a DHCP server?\"   (broadcast)", BLUE), (1, 0, "O  Offer: \"You can have 192.168.1.105\"", HOT), (0, 1, "R  Request: \"I'll take 192.168.1.105\"   (broadcast)", BLUE), (1, 0, "A  Acknowledge: \"It's yours for 24 hours\"", GOOD)], top=80, step=60)
    d.note(182, 172, "no IP yet", size=11, color=BAD, weight="bold", anchor="end"); d.note(182, 352, "192.168.1.105", size=11, color="#166534", weight="bold", anchor="end")
    d.box("n", 760, 90, 215, 128, "What the laptop receives\nIP address\nsubnet mask\ndefault gateway\nDNS servers\nlease time", **OKBOX)
    d.box("n2", 760, 232, 215, 112, "Why broadcast the Request?\nSeveral servers may have made\nan offer. The broadcast tells the\nothers that theirs was not taken,\nso they can reuse the address.", **dict(WARN, size=11))
    d.note(425, 400, "The lease is renewed at 50% of its time (T1), and at 87.5% with any server that answers (T2).", size=12, color=GREY, anchor="middle")
    d.write(OUT)

    d = Diagram("dhcp-relay", "DHCP relay: one server for many networks", 1000, 340, "Routers don't forward broadcasts, so a relay turns them into a normal unicast packet.")
    d.group("n1", "edge", 30, 80, 330, 170, "Network 10.0.5.0/24")
    d.node("c", "laptop", 60, 130, "New laptop", size=52)
    d.node("r", "router", 420, 130, "Router as DHCP relay\n10.0.5.1", size=52)
    d.node("s", "server", 860, 130, "DHCP server\n10.0.1.10", size=52)
    d.edge("c", "r", "① broadcast Discover", color=HOT, width=2)
    d.edge("r", "s", "② unicast, giaddr = 10.0.5.1", color=BLUE, width=2)
    d.box("n", 510, 222, 460, 78, "How does the server choose the right range?\nIt reads giaddr (gateway IP address), sees 10.0.5.1, and offers\nan address from the 10.0.5.0/24 pool.", **OKBOX)
    d.write(OUT)

    # ------------------------------------------------------------------ SSH
    d = Diagram("ssh-vs-telnet", "Telnet vs SSH: what someone on the network sees", 1000, 430, "Both give you a command line on a remote machine. Only one keeps it private.")
    for i, (kind, n, port, txt, st) in enumerate((("secure", "Telnet", "port 23", "login: ben\npassword: hello123\n$ cat salary.txt", BADBOX), ("net", "SSH", "port 22", "8f 3a c1 90 e7 5b 22\n4d 0e b8 71 f6 19 aa\nc3 58 2b 9d 64 e0 17", OKBOX))):
        y = 75 + i * 168
        d.group(f"g{i}", kind, 30, y, 940, 156, f"{n}  ·  TCP {port}")
        d.node(f"c{i}", "terminal", 70, y + 45, "You", size=52)
        d.node(f"s{i}", "server", 560, y + 45, "Remote server", size=52)
        d.edge(f"c{i}", f"s{i}", "plain text" if i == 0 else "encrypted", both=True, color=BAD if i == 0 else GOOD, width=2.4)
        d.node(f"x{i}", "attacker", 316, y + 98, "", size=36)
        d.box(f"b{i}", 690, y + 34, 260, 78, txt, **CODE)
        d.note(690, y + 132, "the eavesdropper reads everything" if i == 0 else "the eavesdropper sees only noise", size=12, color=BAD if i == 0 else "#166534", weight="bold")
    d.write(OUT)


def build(root):
    transport(root / "Transport Layer" / "diagrams")
    application(root / "Application Layer" / "diagrams")
