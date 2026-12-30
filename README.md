# Placement Preparation

<div align="center">

<img src="assets/banner.svg" alt="Placement Preparation: CS fundamentals, from first concept to final round" width="100%">

<br/>

![Subjects](https://img.shields.io/badge/subjects-6-4F46E5?style=flat-square)
![Lessons](https://img.shields.io/badge/lessons-250+-0EA5E9?style=flat-square)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-F59E0B?style=flat-square)

**[Roadmap](#roadmap)** &nbsp;·&nbsp;
**[Subjects](#subjects)** &nbsp;·&nbsp;
**[SQL problems](DBMS/SQL/README.md)** &nbsp;·&nbsp;
**[LeetCode 250](https://github.com/BenGJ10/LeetCode-250-Explanations)** &nbsp;·&nbsp;
**[System Design](https://github.com/BenGJ10/System-Design-Principles)**

</div>

---

A structured set of notes on the core **Computer Science** subjects asked in campus placements, internships and technical interviews. Each lesson explains one topic in simple language, with examples, comparison tables and the points interviewers ask about.

If it helps your preparation, consider giving it a ⭐ so others can find it too.

<table>
<tr>
<td width="33%" valign="top">

### 🧭 Starting from zero?
Follow the **[roadmap](#roadmap)** in order. Begin with **[OOPs](OOPs/README.md)**, then start **[DSA](DSA/README.md)** and practise a little every day.

</td>
<td width="33%" valign="top">

### ⏱️ Interview in 2 weeks?
Check yourself against **[these questions](#what-to-expect-in-each-subject)**, then read the lessons behind the ones you can't answer yet.

</td>
<td width="33%" valign="top">

### 🔁 Revising?
Jump to a subject below. Most lessons end with **key takeaways** you can read in under a minute.

</td>
</tr>
</table>

---

## Roadmap

<img src="assets/roadmap.svg" alt="Learning path: OOPs, DSA, DBMS, Operating Systems, Computer Networks, System Design" width="100%">

Topic-by-topic checklists: **[DBMS](DBMS/DBMS%20Roadmap.md)** · **[Operating Systems](Operating%20Systems/OS%20Roadmap.md)** · **[Computer Networks](Computer%20Networks/CN%20Roadmap.md)** · **[System Design](System%20Design/README.md)**

## The placement process

<img src="assets/rounds.svg" alt="Six steps: shortlist, online test, coding round, CS core round, projects round, HR round" width="100%">

---

## Subjects

| No | Subject | What you'll learn | Lessons | Status |
|:-:|---|---|:-:|:-:|
| 1 | **[Object-Oriented Programming](OOPs/README.md)** | In Java: the four pillars, abstract classes and interfaces, inheritance, overriding, object relationships, SOLID, design patterns, low-level design | 36 | ✅ |
| 2 | **[Data Structures and Algorithms](DSA/README.md)** | In C++: complexity, STL, array patterns, hashing, searching, sorting, recursion, linked lists, stacks, trees, heaps, greedy, graphs, dynamic programming | 64 | ✅ |
| 3 | **[Database Management Systems](DBMS/README.md)** | ER model, keys, SQL from joins to window functions, normalization, ACID, locking, MVCC, indexes, query plans, NoSQL | 64 | ✅ |
| 4 | **[Operating Systems](Operating%20Systems/README.md)** | Processes, threads, scheduling, synchronization, deadlocks, paging, virtual memory, file systems, disk scheduling | 57 | ✅ |
| 5 | **[Computer Networks](Computer%20Networks/README.md)** | OSI and TCP/IP, framing and error control, addressing, subnetting, routing, NAT, TCP and UDP, DNS, HTTP/HTTPS, email, SSH | 34 | ✅ |
| 6 | **[System Design](https://github.com/BenGJ10/System-Design-Principles)** | Scalability, databases, caching, messaging, reliability, case studies | 50 | [**↗**](https://github.com/BenGJ10/System-Design-Principles) |

✅ Updated: new diagrams, a TL;DR and self-test questions in every lesson

---

## What to expect in each subject

| Subject | Questions you should be able to answer |
|---|---|
| **OOPs** | How does Java find the right method? Abstract class or interface? When do you choose composition over inheritance? |
| **DSA** | Which pattern fits this problem, and what are its time and space complexity? |
| **DBMS** | Why normalize to 3NF? What does an index cost you? Which problems does isolation prevent? |
| **OS** | Process or thread? How do you prevent a deadlock? What happens on a page fault? |
| **Networks** | What happens when you type a URL and press Enter? How many hosts fit in a /26? |
| **System Design** | How would you scale this service, and where will it break first? |

---

## Repository layout

```
.
├── README.md
├── OOPs/                    ← each subject has a README.md index
├── DSA/
├── DBMS/
├── Operating Systems/
├── Computer Networks/
├── System Design/           ← topic checklist, full notes in a separate repository
├── assets/                  ← README graphics
└── tools/                   ← scripts that generate the graphics and diagrams
```

---

## Why this repository?

Most preparation material is too theoretical, too scattered, too shallow or too slow to revise from. These notes aim for the opposite:

- **Simplicity** over unnecessary complexity
- **Clear concepts** over memorization
- **Interview relevance** over textbook dumping
- **Structured learning** over random notes

The goal is not just to clear interviews, but to understand the fundamentals behind each concept.

---

## Further reading

- [LeetCode 250 Explanations](https://github.com/BenGJ10/LeetCode-250-Explanations): worked solutions for 250+ problems, the companion to the DSA notes
- Visual cheat sheets by Love Babbar: [DBMS](https://whimsical.com/dbms-roadmap-by-love-babbar-FmUi8ffVop33t3MmpVxPCo) · [Computer Networks](https://whimsical.com/networking-cheatsheet-by-love-babbar-FcLExFDezehhfsbDPfZDBv) · [Operating Systems](https://whimsical.com/operating-system-cheatsheet-by-love-babbar-S9tuWBCSQfzoBRF5EDNinQ) · [OOPs](https://whimsical.com/object-oriented-programming-cheatsheet-by-love-babbar-YbSgLatbWQ4R5paV7EgqFw)
- [NeetCode](https://neetcode.io/): DSA patterns and practice lists
- **Operating System Concepts**, Silberschatz, Galvin and Gagne
- **Database System Concepts**, Silberschatz, Korth and Sudarshan
- **Computer Networking: A Top-Down Approach**, Kurose and Ross

---

## Contributing

Found a mistake, a clearer explanation or a good interview question? Open an issue or a pull request. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for how lessons, diagrams and commits are done here.

---
