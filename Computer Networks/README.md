# Computer Networks

How data gets from one program to another, across a room or across the world: the layers, the devices, the addresses and the protocols, with the questions interviewers ask about them.

**New to the subject?** Read the sections in order. **Short on time?** Start with the lessons marked ⭐, which come up most often in interviews.

![What happens when you open https://www.google.com](Network%20Layer/diagrams/url-journey.svg)

---

## Lessons

### 1. Basics

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is Computer Networking](Basics/1.%20What%20is%20Computer%20Networking.md) | Explain what a network is made of and what it is for |
| 2 | [Important Terms](Basics/2.%20Important%20Terms.md) | Use bandwidth, throughput, delay, frame and packet correctly |
| 3 | [Types of Networks](Basics/3.%20Types%20of%20Networks.md) | Tell PAN, LAN, MAN and WAN apart |
| 4 | [Network Topologies](Basics/4.%20Network%20Topologies.md) | Compare bus, star, ring, mesh, tree and hybrid |
| 5 | [Web vs Internet](Basics/5.%20Web%20vs%20Internet.md) | Explain why the Web is only one service on the Internet |
| 6 | [Networking Devices](Basics/6.%20Networking%20Devices.md) ⭐ | Say what a hub, switch, router and gateway do, and at which layer |

### 2. Models and core protocols

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [OSI Model](OSI%20Models/1.%20OSI%20Model.md) ⭐ | Name all seven layers with their job, data unit and protocols |
| 2 | [TCP/IP Model](OSI%20Models/2.%20TCP-IP%20Model.md) ⭐ | Map TCP/IP to OSI and explain encapsulation |
| 3 | [IPv4 Addressing](OSI%20Models/3.%20IPv4%20Addressing.md) | Read an address, its mask, its class and the special ranges |
| 4 | [Network Protocols](OSI%20Models/4.%20Network%20Protocols.md) | Place the common protocols and their ports |
| 5 | [ARP Protocol](OSI%20Models/5.%20ARP%20Protocol.md) ⭐ | Explain how an IP address becomes a MAC address |
| 6 | [ICMP Protocol](OSI%20Models/6.%20ICMP%20Protocol.md) | Explain how ping and traceroute work |

### 3. Physical Layer

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Transmission Media](Physical%20Layer/1.%20Transmission%20Media.md) | Choose between copper, fibre and wireless |
| 2 | [Throughput, Bandwidth and Latency](Physical%20Layer/2.%20Throughput%20Bandwidth%20Latency.md) ⭐ | Calculate transmission and propagation delay |
| 3 | [Modulation and Multiplexing](Physical%20Layer/3.%20Modulation%20and%20Multiplexing.md) | Explain line coding, ASK/FSK/PSK/QAM and FDM/TDM/CDM |

### 4. Data Link Layer

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Framing and Error Detection](Data%20Link%20Layer/1.%20Framing%20and%20Error%20Detection.md) | Work out parity, checksum, CRC and Hamming codes by hand |
| 2 | [Flow Control and Sliding Window](Data%20Link%20Layer/2.%20Flow%20Control%20and%20Sliding%20Window.md) | Compare Stop-and-Wait, Go-Back-N and Selective Repeat |
| 3 | [MAC Protocols and Ethernet](Data%20Link%20Layer/3.%20MAC%20Protocols%20and%20Ethernet.md) | Explain CSMA/CD, CSMA/CA, switches, STP and VLANs |

### 5. Network Layer

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [IPv4 vs IPv6 Addressing](Network%20Layer/1.%20IPv4%20vs%20IPv6%20Addressing.md) | Compare the addresses and headers, and explain the transition |
| 2 | [Subnetting, Supernetting and CIDR](Network%20Layer/2.%20Subnetting%20Supernetting%20CIDR.md) ⭐ | Solve subnetting questions step by step |
| 3 | [Routing Algorithms](Network%20Layer/3.%20Routing%20Algorithms.md) ⭐ | Run Bellman–Ford and Dijkstra; explain count-to-infinity |
| 4 | [Routing Protocols](Network%20Layer/4.%20Routing%20Protocols.md) | Compare RIP, OSPF and BGP |
| 5 | [IP Protocol Concepts](Network%20Layer/5.%20IP%20Protocol%20Concepts.md) | Summarize ARP, RARP, ICMP and IGMP |
| 6 | [NAT](Network%20Layer/6.%20NAT.md) ⭐ | Explain how a whole home shares one public address |
| 7 | [How the Internet Works](Network%20Layer/7.%20How%20the%20Internet%20Works.md) ⭐ | Answer "What happens when you type a URL and press Enter?" |

### 6. Transport Layer

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Transport Layer Overview](Transport%20Layer/1.%20Transport%20Layer%20Overview.md) ⭐ | Explain ports and sockets, and choose between TCP and UDP |
| 2 | [UDP Protocol](Transport%20Layer/2.%20UDP%20Protocol.md) | Say what UDP leaves out, and why that is useful |
| 3 | [TCP Protocol](Transport%20Layer/3.%20TCP%20Protocol.md) ⭐ | Explain the handshake, teardown, flow control and congestion control |

### 7. Application Layer

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [DNS](Application%20Layer/1.%20DNS.md) ⭐ | Trace a lookup from the browser to the authoritative server |
| 2 | [HTTP vs HTTPS](Application%20Layer/2.%20HTTP%20vs%20HTTPS.md) ⭐ | Use methods and status codes; explain the TLS handshake |
| 3 | [Email Protocols](Application%20Layer/3.%20Email%20Protocols.md) | Explain what SMTP, POP3 and IMAP each do |
| 4 | [FTP and TFTP](Application%20Layer/4.%20FTP%20and%20TFTP.md) | Explain active and passive mode |
| 5 | [DHCP](Application%20Layer/5.%20DHCP.md) | Walk through DORA, leases and relays |
| 6 | [SSH and Telnet](Application%20Layer/6.%20SSH%20and%20Telnet.md) | Explain why SSH replaced Telnet, and how key login works |

---

## Checklist

- [ ] I can draw the OSI and TCP/IP models and place ten protocols on them
- [ ] I can explain the difference between a hub, a switch and a router
- [ ] I can find the network, broadcast and host range of any address and prefix
- [ ] I can explain why MAC addresses change at every hop and IP addresses don't
- [ ] I can compute a CRC and the utilization of Stop-and-Wait
- [ ] I can explain distance vector vs link state, and OSPF vs BGP
- [ ] I can draw the TCP handshake and teardown with their states
- [ ] I can explain flow control vs congestion control
- [ ] I can trace a DNS lookup and a TLS 1.3 handshake
- [ ] I can tell the whole story of a URL in two minutes

The full topic list is in the **[Computer Networks Roadmap](CN%20Roadmap.md)**.

---

## Diagrams

Every diagram is original. Each `.svg` has an editable `.drawio` file with the same name in the section's `diagrams/` folder. They are generated by the `cn_*.py` files in [`tools/diagrams`](../tools/diagrams).

## Further reading

- **Computer Networking: A Top-Down Approach**, Kurose and Ross
- **Computer Networks**, Tanenbaum and Wetherall
- [GeeksforGeeks: Computer Network Tutorial](https://www.geeksforgeeks.org/computer-network-tutorials/)
- [System Design Principles: Networking](https://github.com/BenGJ10/System-Design-Principles/blob/main/Networking/README.md): the same protocols from a system design point of view

---

[Back to the main guide](../README.md)
