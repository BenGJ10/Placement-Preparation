# Operating Systems

How one machine runs hundreds of programs at once: who gets the CPU, who gets the memory, and what keeps them from disturbing each other. Every lesson explains the idea first, then works through an example, and ends with the questions interviewers ask.

**New to the subject?** Read the sections in order; later ones build on earlier ones. **Short on time?** Start with the lessons marked ⭐, which come up most often in interviews.

![Where the operating system sits, and its three jobs](Introduction/diagrams/os-layers.svg)

---

## Lessons

### 1. Introduction

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [What is an Operating System](Introduction/1.%20What%20is%20Operating%20Systems.md) ⭐ | Explain what an OS does and why it needs special rights |
| 2 | [Types of Operating Systems](Introduction/2.%20Types%20of%20Operating%20Systems.md) ⭐ | Tell multiprogramming, multitasking and multiprocessing apart |
| 3 | [RAM vs ROM](Introduction/3.%20RAM%20vs%20ROM.md) | Explain the memory hierarchy, SRAM vs DRAM and flash |
| 4 | [System Calls and APIs](Introduction/4.%20System%20Calls%20and%20APIs.md) ⭐ | Follow a system call from the program into the kernel and back |
| 5 | [Virtualization vs Containerization](Introduction/5.%20Virtualization%20vs%20Containerization.md) ⭐ | Compare virtual machines and containers and choose between them |
| 6 | [BIOS vs UEFI](Introduction/6.%20BIOS%20vs%20UEFI.md) | Explain firmware, MBR vs GPT and Secure Boot |
| 7 | [Important Terms](Introduction/7.%20Important%20terms%20in%20OS.md) | Use compiler, linker, loader, shell and kernel correctly |
| 8 | [Monolithic Kernel vs Microkernel](Introduction/8.%20Monolithic%20Kernal%20vs%20MicroKernal.md) | Compare the kernel designs with their costs |
| 9 | [Complete Booting Process](Introduction/9.%20Complete%20Booting%20Process.md) ⭐ | Answer "What happens when you press the power button?" |

### 2. Process Management

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Processes](Process%20Management/1.%20Processes%20in%20OS.md) ⭐ | Draw the process states and the memory layout |
| 2 | [Process vs Program vs Threads](Process%20Management/2.%20Process%20vs%20Program%20vs%20Threads.md) ⭐ | Say what threads share, and choose between threads and processes |
| 3 | [Process Control Block (PCB)](Process%20Management/3.%20Process%20Control%20Block%28PCB%29.md) | List what the kernel stores about each process |
| 4 | [Context Switching](Process%20Management/4.%20Context%20Switching.md) ⭐ | Explain the steps and the hidden costs |
| 5 | [CPU-Bound vs I/O-Bound](Process%20Management/5.%20CPU%20Bound%20vs%20IO%20Bound%20process.md) | Recognize both kinds and pick the right number of threads |
| 6 | [IPC and Pipes](Process%20Management/6.%20IPC%20and%20Pipes.md) ⭐ | Compare the ways processes talk, and program a pipe |
| 7 | [Zombie vs Orphan Process](Process%20Management/7.%20Zombie%20vs%20Orphan%20process.md) ⭐ | Create both, explain them and get rid of them |
| 8 | [Important Terms](Process%20Management/8.%20Important%20terms%20related%20to%20Process.md) | Tell stack, heap, data and BSS apart |

### 3. CPU Scheduling

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Process Scheduling](Process%20Scheduling/1.%20Process%20Scheduling.md) | Name the three schedulers and their goals |
| 2 | [Scheduling Queues](Process%20Scheduling/2.%20Scheduling%20Queues.md) | Follow a process through the queues |
| 3 | [Preemptive vs Non-Preemptive](Process%20Scheduling/3.%20Preemptive%20vs%20Non-Preemptive%20Scheduling.md) ⭐ | Explain how the timer takes the CPU back |
| 4 | [Scheduler vs Dispatcher](Process%20Scheduling/4.%20Scheduler%20vs%20Dispatcher.md) | Separate the decision from its execution |
| 5 | [Scheduling Criteria](Process%20Scheduling/5.%20Scheduling%20Criterias.md) ⭐ | Calculate turnaround, waiting and response time |
| 6 | [FCFS](Process%20Scheduling/6.%20FCFS%20Scheduling.md) | Solve FCFS questions and explain the convoy effect |
| 7 | [SJF](Process%20Scheduling/7.%20SJF%20Scheduling.md) ⭐ | Solve SJF questions and predict the next burst |
| 7a | [SRTF](Process%20Scheduling/7a.%20SRTF%20Scheduling.md) ⭐ | Solve questions with preemption step by step |
| 8 | [Priority Scheduling](Process%20Scheduling/8.%20Priority%20Scheduling.md) ⭐ | Solve both versions and explain priority inversion |
| 9 | [Round Robin](Process%20Scheduling/9.%20Round%20Robin%20Scheduling.md) ⭐ | Track the queue and choose a sensible quantum |
| 10 | [Multilevel Queue](Process%20Scheduling/10.%20Multilevel%20Queue%20Scheduling.md) | Combine several queues with their own rules |
| 11 | [Multilevel Feedback Queue](Process%20Scheduling/11.%20Multilevel%20Feedback%20Queue%20Scheduling.md) | Explain how a scheduler learns from behaviour |
| 12 | [Starvation and Aging](Process%20Scheduling/12.%20Starvation%20and%20Aging.md) | Explain why a process can wait for ever, and the cure |

### 4. Process Synchronization

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Why Synchronization Is Needed](Process%20Synchronization/1.%20Need%20of%20Process%20Synchronization.md) | Explain what goes wrong with shared data |
| 2 | [Race Conditions](Process%20Synchronization/2.%20Data%20Inconsistency%20and%20Race%20Condition.md) ⭐ | Show a race condition in code and repair it |
| 3 | [Critical Section Problem](Process%20Synchronization/3.%20Critical%20Section%20Problem.md) ⭐ | State the three requirements and test a solution against them |
| 4 | [Peterson's Solution](Process%20Synchronization/4.%20Peterson%27s%20Solution.md) | Trace the algorithm and prove that it is correct |
| 5 | [Semaphores](Process%20Synchronization/5.%20Semaphores.md) ⭐ | Use semaphores for counting, exclusion and ordering |
| 6 | [Busy Waiting and Spinlocks](Process%20Synchronization/6.%20Busy%20Waiting%20and%20Spinlocks.md) | Decide when spinning is better than sleeping |
| 7 | [Mutex, Monitors and Condition Variables](Process%20Synchronization/7.%20Mutex%20Monitors%20and%20Condition%20Variables.md) ⭐ | Write a bounded buffer in Java and C++ |
| 8 | [Classical Synchronization Problems](Process%20Synchronization/8.%20Classical%20Synchronization%20Problems.md) ⭐ | Solve producer–consumer, readers–writers and dining philosophers |

### 5. Deadlocks

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Deadlocks](Deadlocks/1.%20Deadlocks%20in%20OS.md) ⭐ | Name the four conditions and read a resource allocation graph |
| 2 | [Deadlock Prevention](Deadlocks/2.%20Deadlock%20Prevention.md) ⭐ | Break a condition, usually with a lock order |
| 3 | [Deadlock Avoidance](Deadlocks/3.%20Deadlock%20Avoidance.md) | Tell safe and unsafe states apart |
| 4 | [Banker's Algorithm](Deadlocks/4.%20Banker%27s%20Algorithm.md) ⭐ | Find a safe sequence and check a request |
| 5 | [Deadlock Detection](Deadlocks/5.%20Deadlock%20Detection.md) | Build a wait-for graph and choose a victim |
| 6 | [Deadlock Ignorance](Deadlocks/6.%20Deadlock%20Ignorance.md) | Explain why Linux and Windows do nothing |
| 7 | [Starvation](Deadlocks/7.%20Starvation.md) | Compare deadlock, starvation and livelock |

### 6. Memory Management

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [Logical vs Physical Address Space](Memory%20Management/1.%20Logical%20vs%20Physical%20Address%20Space.md) ⭐ | Explain the MMU and the three kinds of address binding |
| 2 | [Swapping and Contiguous Allocation](Memory%20Management/2.%20Swapping%20and%20Contiguous%20Memory%20Allocation.md) | Solve first-fit, best-fit and worst-fit questions |
| 3 | [Fragmentation](Memory%20Management/3.%20Fragmentation%20in%20OS.md) ⭐ | Calculate internal and recognize external fragmentation |
| 4 | [Paging](Memory%20Management/4.%20Paging%20in%20OS.md) ⭐ | Translate addresses and count the bits |
| 5 | [Segmentation](Memory%20Management/5.%20Segmentation%20in%20OS.md) | Translate with base and limit; compare with paging |
| 6 | [Virtual Memory and Demand Paging](Memory%20Management/6.%20Virtual%20Memory%20and%20Demand%20Paging.md) ⭐ | Calculate the effective access time with page faults |
| 7 | [Page Fault Handling](Memory%20Management/7.%20Page%20Fault%20Handling.md) ⭐ | List all steps from the fault to the repeated instruction |
| 8 | [Page Replacement Algorithms](Memory%20Management/8.%20Page%20Replacement%20Algorithms.md) ⭐ | Solve FIFO, LRU and Optimal; explain Belady's anomaly |
| 9 | [Thrashing and Overlays](Memory%20Management/9.%20Thrashing%20and%20Overlays.md) ⭐ | Explain the vicious circle and the working set |
| 10 | [TLB and Multi-Level Paging](Memory%20Management/10.%20TLB%20and%20Multi-Level%20Paging.md) ⭐ | Calculate access times and the number of levels |

### 7. Storage Management

| # | Lesson | You'll be able to… |
|:-:|---|---|
| 1 | [File Systems](Storage%20Management/1.%20File%20Systems.md) ⭐ | Compare the allocation methods and explain inodes and journaling |
| 2 | [Disk Scheduling](Storage%20Management/2.%20Disk%20Scheduling.md) | Solve FCFS, SSTF, SCAN and LOOK; explain RAID and DMA |

---

## Checklist

- [ ] I can draw the process states and say which event causes each arrow
- [ ] I can explain what threads share and why switching them is cheaper
- [ ] I can draw Gantt charts for FCFS, SJF, SRTF, Priority and Round Robin and calculate the averages
- [ ] I can write a race condition, explain it and repair it
- [ ] I can solve producer–consumer with semaphores, and I know why the order of the waits matters
- [ ] I can name the four deadlock conditions and break one of them
- [ ] I can run the Banker's algorithm, including a request that is refused
- [ ] I can translate a logical address with a page table and with a segment table
- [ ] I can trace FIFO, LRU and Optimal, and explain Belady's anomaly
- [ ] I can calculate the effective access time with a TLB and with page faults
- [ ] I can explain an inode and the difference between a hard and a symbolic link

The full topic list is in the **[Operating Systems Roadmap](OS%20Roadmap.md)**.

---

## Diagrams

Every diagram is original. Each `.svg` has an editable `.drawio` file with the same name in the section's `diagrams/` folder. They are generated by the `os_*.py` files in [`tools/diagrams`](../tools/diagrams). The Gantt charts, page replacement tables and disk paths are calculated by [`os_sim.py`](../tools/diagrams/os_sim.py), which you can also use to check your own exercises.

## Further reading

- **Operating System Concepts**, Silberschatz, Galvin and Gagne
- **Modern Operating Systems**, Tanenbaum and Bos
- **[Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/)**, Arpaci-Dusseau (free online)
- [GeeksforGeeks: Operating System Tutorial](https://www.geeksforgeeks.org/operating-systems/)

---

[Back to the main guide](../README.md)
