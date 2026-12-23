---
original: 0b168c080bf3
---
# The path of a piece of data

**Allowed help.** Work **without assistance** in parts 1, 3 and 4, using paper, a pencil and the rules from this class. In part 2 you may consult **documentation**: the annotated slides from MIT 6.004 and an English dictionary. Everything is free and requires no account. All scenarios are fictional.

**Before you check**, write down what you expect: how many hits, which physical address, which exception. **Afterward**, compare and explain any difference. End each part with one thing your evidence proves and one thing it doesn’t.

The rules are the ones from the class. The cache has 10 lines, each address goes to the line matching its last digit, and the tag is whatever comes before it. A write counts as one access, just like a read. In virtual memory, pages hold 10 locations, the first digit of a virtual address is the page and the physical address is $\text{frame} \times 10 + \text{offset}$.

## 1. A loop that repeats (40 min)

This is the countdown from the previous class, already placed in mailboxes. There’s no virtual memory yet. Addresses go straight to the cache, which starts out empty.

| Mailbox | Contents | Mnemonic |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 902 | OUT |
| 02 | 706 | BRZ 06 |
| 03 | 207 | SUB 07 |
| 04 | 902 | OUT |
| 05 | 602 | BRA 02 |
| 06 | 000 | HLT |
| 07 | 001 | data: 1 |

1. With input 3, the CPU executes 16 instructions, as the trace in the previous class showed. Before going on, write down how many memory accesses you expect in total and how many hits.
2. Trace the accesses using the columns from the worked example in the first reading: number, access, mailbox, line, what was in the line and result.
3. Without doing any more traces, write a formula for the number of accesses and another for the number of hits with input $n$, for $n$ from 1 up. Justify them. Which accesses repeat on each pass through the loop? How many different mailboxes are touched? Check your formulas with $n = 1$.
4. With a 4-cycle cache and a 100-cycle memory, calculate the average access time for $n = 3$ and for $n = 100$.
5. Someone tidied up the program and moved the data value 1 to mailbox 13. The instruction in 03 is now 213 (SUB 13), and 07 is no longer used. Everything else is the same. Before tracing it, write down how many hits you expect with input 3. Then do the trace.
6. Write the formula for the number of misses in this version for $n$ from 1 up, and calculate the average time for $n = 100$. How many times slower is the average access than in the original version?
7. Decide which mailboxes the data value could go in without adding misses and which it couldn’t. Justify your answer with the lines the loop uses.

**To pick up later:** keep the two traces, the formulas and the list of good and bad mailboxes for the data value together.

## 2. Cache and virtual memory in another source (35 min)

Units 14 and 16 of the course [Computation Structures (MIT 6.004)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) cover caches and virtual memory in English, with the same reasoning as this class but with real caches and pages.

**Before opening the material**, write down two ways you think the cache resembles main memory when it holds pages from the disk, and one way you think they differ.

1. Open the [annotated slides for unit 14](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/). In “Example: How High of a Hit Ratio?”, find what hit rate is needed for an average time of 5 cycles, with 4 and 100 cycles. Before reading the answer, calculate it with the formula from this class. Also write down what hit rate was measured on real programs and with which benchmark suite.
2. In “Direct-Mapped Cache Problem: Conflict Misses”, find how much the hit rate drops in the example and why. Relate it to the version of the program with the data value in 13 from part 1.
3. Open the [annotated slides for unit 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/). In “Extending the Memory Hierarchy (continued)” and “Impact of Enormous Miss Penalty”, find how much slower the disk is than DRAM and which three design decisions the text draws from that difference. Also find out who handles a miss, the hardware or the software.
4. Make a table with two rows, cache and virtual memory, and five columns: what gets copied, where the copy can go, who resolves a miss, how much a miss costs and when changes are written to the level below.
5. In “Page Map Arithmetic” and its example, redo the calculations yourself for 32-bit virtual addresses, 30-bit physical addresses and 4 KB pages: how many virtual pages there are, how many physical frames and how many entries the page table has.

**To pick up later:** save the table, the calculations and which part of your prediction was confirmed.

## 3. Two programs’ accesses (40 min)

Two programs, P and Q, run on the same computer. These are their page tables. R is read, W is write and X is execute.

| Page | P’s table | Q’s table |
| --- | --- | --- |
| 0 | frame 04, R X | frame 21, R X |
| 1 | frame 17, R W | frame 11, R W |
| 2 | on the disk, R W | unallocated |
| 3 | frame 09, R X | frame 09, R X |
| 4 | unallocated | unallocated |
| 5 | unallocated | frame 17, R W |
| 6 to 9 | unallocated | unallocated |

If a page has to be brought in from the disk, the operating system uses frame 28, which is free, and the page keeps its permissions.

1. Before translating, mark which of these accesses you think will end in an exception and what kind: page fault, permission or unallocated page.
2. For each access, write down the page, the permission it needs and the physical address, or the exception. If there’s a page fault, write down what the table looks like afterward and the physical address when the instruction is repeated.

| # | Program | Access | Virtual address |
| --- | --- | --- | --- |
| 1 | P | fetch instruction | 03 |
| 2 | P | read | 15 |
| 3 | P | write | 15 |
| 4 | P | write | 07 |
| 5 | P | read | 26 |
| 6 | Q | fetch instruction | 03 |
| 7 | Q | read | 15 |
| 8 | Q | fetch instruction | 34 |
| 9 | Q | write | 34 |
| 10 | Q | fetch instruction | 18 |
| 11 | Q | read | 70 |

3. Compare accesses 1 and 6, and 2 and 7. Same virtual address, same physical address? Compare access 8 with the same access made by P.

**Q’s report.** The person who installed Q wrote, “P and Q are isolated. Each one has its own page table, so Q can’t read or change P’s data.” Decide whether you’d sign this. Submit your decision with the evidence from the tables, the correction you’d make and the test that shows the difference.

**To pick up later:** save the translation table and your assessment of the report before opening the solution.

## 4. From the program to the cache, step by step (45 min)

Now let’s put it all together. The CPU produces a virtual address. The TLB keeps recent translations. If it doesn’t have this one, the MMU reads the page table. The cache receives the **physical address**, and its line is the last digit of that address. If the cache misses, main memory is read. If the page wasn’t there, the operating system and the disk step in.

1. Draw the path of an access with all its branches: the TLB hits or misses, the page is present or not, the permission is enough or not, the cache hits or misses. Next to each step, write down who handles it: a circuit (TLB, MMU, cache) or the operating system. You can do this on paper.
2. Use the tables from part 3. At the start, the TLB has room for several translations but holds only the one for P’s page 0 (frame 04), and line 5 of the cache holds a copy of physical address 175. P makes these three accesses, in order: it reads 15, reads 05 and reads 15 again. Before following them, write down for each one what you expect in the TLB, which physical address comes out and whether the cache hits.
3. Follow the three accesses through your drawing, box by box, and write down what the TLB and line 5 look like after each one.
4. The third access has a result you may not have expected. Explain why it happens, using what translation does with the offset.
5. Write down which parts of this path program P can see and which it can’t. If P can only measure how long each access takes, what could it deduce, and what couldn’t it?

**To pick up later:** save the drawing, the trace of the three accesses and your explanation of the third one.
