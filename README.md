# Placement Preparation

<div align="center">

<img src="assets/banner.svg" alt="Placement Preparation: CS fundamentals, from first concept to final round" width="100%">

<br/>

![Subjects](https://img.shields.io/badge/subjects-6-4F46E5?style=flat-square)
![Lessons](https://img.shields.io/badge/lessons-180-0EA5E9?style=flat-square)
![Code](https://img.shields.io/badge/code-C%2B%2B%20%2B%20SQL-10B981?style=flat-square)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-F59E0B?style=flat-square)

**[Roadmap](#roadmap)** &nbsp;·&nbsp;
**[Subjects](#subjects)** &nbsp;·&nbsp;
**[Study plans](#study-plans)** &nbsp;·&nbsp;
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
Use the **[2-week plan](#two-week-revision)**. It covers the topics that come up most, one subject at a time.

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
| 1 | **[Object-Oriented Programming](OOPs/README.md)** | Inheritance, polymorphism, virtual functions, abstract classes, C++ keywords, smart pointers, SOLID | 18 | 🔄 |
| 2 | **[Data Structures and Algorithms](DSA/README.md)** | Array patterns, linked lists, searching, sorting, recursion, trees, graphs, dynamic programming | 43 | 🔄 |
| 3 | **[Database Management Systems](DBMS/README.md)** | ER and relational models, keys, SQL, joins, indexes, normalization, ACID, concurrency control | 43 | 🔄 |
| 4 | **[Operating Systems](Operating%20Systems/README.md)** | Processes, scheduling, synchronization, deadlocks, paging, segmentation, virtual memory | 51 | 🔄 |
| 5 | **[Computer Networks](Computer%20Networks/README.md)** | OSI and TCP/IP, addressing, subnetting, routing, NAT, DNS, HTTP/HTTPS, DHCP | 25 | 🔄 |
| 6 | **[System Design](https://github.com/BenGJ10/System-Design-Principles)** | Scalability, databases, caching, messaging, reliability, case studies | Separate repo | ↗ |

🔄 Ready to read; diagrams, explanations and missing topics are being updated, one subject at a time.

---

## What to expect in each subject

| Subject | Questions you should be able to answer |
|---|---|
| **OOPs** | How does a virtual function call work? When do you choose composition over inheritance? |
| **DSA** | Which pattern fits this problem, and what are its time and space complexity? |
| **DBMS** | Why normalize to 3NF? What does an index cost you? Which problems does isolation prevent? |
| **OS** | Process or thread? How do you prevent a deadlock? What happens on a page fault? |
| **Networks** | What happens when you type a URL and press Enter? How many hosts fit in a /26? |
| **System Design** | How would you scale this service, and where will it break first? |

---

## Study plans

### Full course (8 weeks, about 2 hours a day)

Split each day in two: one hour of theory from the table, one hour of DSA practice.

| Week | Theory | DSA practice |
|:-:|---|---|
| 1 | [OOPs](OOPs/README.md) | [Arrays](DSA/README.md#various-array-patterns): two pointers, sliding window, prefix sum |
| 2 | [DBMS](DBMS/README.md): introduction, ER model, keys | [Searching](DSA/README.md#searching-algorithms) and [sorting](DSA/README.md#sorting-algorithms) |
| 3 | DBMS: SQL, with the [problem set](DBMS/SQL/README.md) | [Linked lists](DSA/README.md#linked-lists) and [recursion](DSA/README.md#recursion) |
| 4 | DBMS: normalization, ACID, concurrency control | [Trees](DSA/README.md#complete-trees) |
| 5 | [OS](Operating%20Systems/README.md): processes, scheduling | [Graphs](DSA/README.md#introduction-to-graphs) |
| 6 | OS: synchronization, deadlocks, memory management | [Dynamic programming](DSA/README.md#dynamic-programming): 1D and 2D |
| 7 | [Networks](Computer%20Networks/README.md): models, addressing, routing, application layer | Dynamic programming: strings, partitions |
| 8 | [System Design](https://github.com/BenGJ10/System-Design-Principles) basics, then mock interviews | Mixed problems, timed |

### Two-week revision

| Days | Focus |
|:-:|---|
| 1–2 | OOPs: [polymorphism](OOPs/Polymorphism/1.%20Overview%20of%20Polymorphism.md), [virtual functions](OOPs/Polymorphism/4.%20Virtual%20Functions%20and%20Inline%20Virtual%20Functions.md), [types of inheritance](OOPs/Inheritance/3.%20Types%20of%20Inheritance.md) |
| 3–5 | DBMS: [joins](DBMS/SQL/6.%20SQL%20Joins.md), [indexes](DBMS/SQL/8.%20SQL%20Indexes.md), [normalization](DBMS/RDBMS%20Design/4.%20Understand%20Normalisation.md), [ACID](DBMS/ACID%20Properties/6.%20Complete%20Overview.md) |
| 6–8 | OS: [process vs thread](Operating%20Systems/Process%20Management/2.%20Process%20vs%20Program%20vs%20Threads.md), [semaphores](Operating%20Systems/Process%20Synchronization/5.%20Semaphores.md), [deadlocks](Operating%20Systems/Deadlocks/1.%20Deadlocks%20in%20OS.md), [paging](Operating%20Systems/Memory%20Management/4.%20Paging%20in%20OS.md) |
| 9–11 | Networks: [OSI model](Computer%20Networks/OSI%20Models/1.%20OSI%20Model.md), [subnetting](Computer%20Networks/Network%20Layer/2.%20Subnetting%20Supernetting%20CIDR.md), [DNS](Computer%20Networks/Application%20Layer/1.%20DNS.md), [how the Internet works](Computer%20Networks/Network%20Layer/7.%20How%20the%20Internet%20Works.md) |
| 12–14 | Mock interviews and weak topics |

Solve two or three DSA problems on each of these days as well.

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
└── tools/                   ← script that generates the graphics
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
