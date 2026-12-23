---
original: 4288e756d8d0
---
# One process, two threads

## A program that doesn’t always give the same answer

In a Computerphile video, Steve Bagley, from the University of Nottingham, shows a program that adds up the numbers from 1 to 1,000,000 split between two parts that run at the same time: one adds the first half and the other the second half, both into the same variable. He runs it four times and gets four different numbers. Then he writes it with a single part that does the whole sum, and it gives the same number every time.

A program that always adds the same numbers should always give the same result. Before going on, write down what you think happens to the variable: you’ll confirm or correct it in the second reading. First you need to know what those two parts are and what they share.

In class 4, a process had a single point of execution: a program counter that says which instruction comes next. The summing program does two parts of the work at once, inside the same program. For that, it needs something more than a process.

## What a thread is

A **thread** is a line of execution inside a process. A process with several threads has several program counters: each thread fetches and executes its own instructions. The book *Operating Systems: Three Easy Pieces* sums it up like this: each thread is very much like a separate process, with one difference: threads **share the same address space**, and so they can reach the same data.

What belongs to each thread and what belongs to the process:

- **Each thread’s own:** its program counter, its registers and its **stack**, with its local variables and the return addresses of its functions. It also has an identifier of its own.
- **The process’s, shared by all its threads:** the address space, that is, the instructions, the global data and the **heap**; the open files; the process identifier (PID) and its parent’s.

When the operating system goes from one thread to another, it does a context switch, as between processes: it saves the registers of the one leaving and loads those of the one coming in. It saves them in a **thread control block** (TCB), one per thread, just as a process’s went to its control block. But there’s a difference: if both threads belong to the same process, the address space is the same, and **there’s no need to switch page tables**.

```mermaid
flowchart TB
  accTitle: What a process shares with its threads and what each thread has
  accDescr: The process has a single address space, with instructions, global data and heap, and its open files. Both threads use it. Thread 1 has its program counter, its registers and its stack; thread 2 has its own.
  P[Process: instructions, global data, heap and open files]
  H1[Thread 1: program counter, registers and stack 1] --> P
  H2[Thread 2: program counter, registers and stack 2] --> P
```

## What they’re for

The book gives two reasons for using threads. The first is **parallelism**: with several CPUs, each thread can do part of the work at the same time. The second is **not getting stuck on slow input and output**: while one thread waits for the disk or the network, another thread of the same program can use the CPU. It’s what two processes did in class 4, but inside one program.

Both things could be done with several processes. Threads are a good fit when the parts have to share a lot of data; for separate tasks that share little, the book says processes are the sounder choice.

## A worked case

Here’s a fictional case, with the decimal model from classes 2 and 4: pages of 10, the first digit of a virtual address is the page, physical memory has 30 frames, from 00 to 29, and the physical address is frame × 10 + offset.

The `adder` program runs as a single process, 3120, with two threads. Since threads share the address space, there’s **a single page table**, the process’s. Each thread needs its stack, so the table has a stack page for each one:

| Page | What it holds | Frame | Permissions |
| --- | --- | --- | --- |
| 0 | instructions | 12 | read and execute |
| 1 | global data | 05 | read and write |
| 2 | thread 1’s stack | 17 | read and write |
| 3 | thread 2’s stack | 23 | read and write |

Both threads run the same function, which adds into the global variable `total`, stored at virtual address 15, and keeps its own count in a local variable, `mine`, 4 positions from the start of its stack. Let’s follow the two variables:

1. `total`: 15 is on page 1, offset 5. Both threads translate with the same table, and page 1 is in frame 05: the physical address is $5 \times 10 + 5 = 55$, 055, for both.
2. Thread 1’s `mine`: its stack is page 2, so the variable is at virtual 24. Page 2 is in frame 17: $17 \times 10 + 4 = 174$.
3. Thread 2’s `mine`: its stack is page 3, so the variable is at virtual 34. Page 3 is in frame 23: $23 \times 10 + 4 = 234$.

When thread 1 adds 1 to `total`, it writes to 055, and thread 2 reads 055: it sees the change. When thread 1 adds 1 to its `mine`, it writes to 174; thread 2 uses 234, which didn’t change. The same line of the program, `mine = mine + 1`, reaches different places because each thread has its own stack pointer.

Compare with class 4, where the `counter` program ran as two processes, 2301 and 2302, each with its own table:

| | Two processes (`counter`, class 4) | Two threads of one process (`adder`) |
| --- | --- | --- |
| Page tables | One per process | Just one, the process’s |
| The global variable at 15 | 055 in one, 085 in the other: each has its own | 055 in both: it’s the same one |
| The instructions | The same frame, with no write permission | The same frame, with no write permission |
| The stack | One per process, in its table | One per thread, on different pages of the same table |
| Identifier | A PID for each | The same PID; each thread has its own identifier |

> **Sources.** The program that adds with two threads comes from the stretch from 04:10 to 06:55 of [Multithreading Code](https://www.youtube.com/watch?v=7ENFeb-J75k), by Steve Bagley on Computerphile, which we only link to (it has no open license) and retell in our own words. The definition of a thread, what each thread has, the thread control block, the fact that there’s no need to switch page tables, each thread’s stack and the two reasons for using threads come from the introduction and §26.1 of chapter 26 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), by Remzi and Andrea Arpaci-Dusseau, which we only link to (it has no open license) and summarize in our own words. That threads share memory and open files, and that the program counter, the stack and the registers belong to each one, is adapted from the “Kernel threads” section of [Thread (computing)](https://en.wikipedia.org/w/index.php?title=Thread_%28computing%29&oldid=1390936256), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That they share the PID, the parent’s PID and the open file descriptors comes from the [pthreads(7)](https://man7.org/linux/man-pages/man7/pthreads.7.html) man page, “Description” section, which we only link to. Changes: we cut and reorder the Wikipedia article. The `adder` program, its table, the diagram and the translations are our own.
