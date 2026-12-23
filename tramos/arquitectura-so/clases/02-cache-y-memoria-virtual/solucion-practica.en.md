---
original: c73a4a8b8d29
---
# A reference solution

Compare this with what you wrote. If you arrived at a different formula or drawing and your trace supports it, that counts too.

## 1. A loop that repeats

With input 3 there are 19 accesses: the 16 instruction fetches and 3 reads of the data value, one for each SUB. H is a hit and M is a miss.

| # | Access | Mailbox | Line | Result |
| --- | --- | --- | --- | --- |
| 1 | fetch INP | 00 | 0 | M |
| 2 | fetch OUT | 01 | 1 | M |
| 3 | fetch BRZ | 02 | 2 | M |
| 4 | fetch SUB | 03 | 3 | M |
| 5 | read the data | 07 | 7 | M |
| 6 | fetch OUT | 04 | 4 | M |
| 7 | fetch BRA | 05 | 5 | M |
| 8 | fetch BRZ | 02 | 2 | H |
| 9 | fetch SUB | 03 | 3 | H |
| 10 | read the data | 07 | 7 | H |
| 11 | fetch OUT | 04 | 4 | H |
| 12 | fetch BRA | 05 | 5 | H |
| 13 | fetch BRZ | 02 | 2 | H |
| 14 | fetch SUB | 03 | 3 | H |
| 15 | read the data | 07 | 7 | H |
| 16 | fetch OUT | 04 | 4 | H |
| 17 | fetch BRA | 05 | 5 | H |
| 18 | fetch BRZ (jumps) | 02 | 2 | H |
| 19 | fetch HLT | 06 | 6 | M |

Eight misses and eleven hits.

**The formulas.** In the previous class you saw that the CPU executes $4n + 4$ instructions. Each pass through the loop also adds one read of the data value, so there are

$$
(4n + 4) + n = 5n + 4
$$

accesses. The misses are the compulsory ones. The program touches 8 different mailboxes (00 to 07), and none of them shares a line with another, so after the first time they always hit. For $n \geq 1$ there are 8 misses and $5n - 4$ hits. With $n = 1$: 9 accesses, 8 misses and 1 hit (the BRZ that jumps). With $n = 0$ there’s no loop and all 4 accesses miss, which is why the formula starts at 1.

**Average time.** With $n = 3$, $f = 8/19$ and the average time is $4 + \frac{8}{19} \cdot 100 \approx 46$ cycles. With $n = 100$ there are 504 accesses and still 8 misses: $4 + \frac{8}{504} \cdot 100 \approx 5.6$ cycles. The more passes through the loop, the more the cost of the compulsory misses gets spread out.

**The data value in 13.** Now SUB 13 reads a mailbox in line 3, the same line as the instruction in 03. On each pass, fetching 03 evicts 13, and reading 13 evicts 03.

| # | Access | Mailbox | Line | Result |
| --- | --- | --- | --- | --- |
| 1 to 7 | INP, OUT, BRZ, SUB, data, OUT, BRA | 00, 01, 02, 03, 13, 04, 05 | | 7 M |
| 8 | fetch BRZ | 02 | 2 | H |
| 9 | fetch SUB | 03 | 3 | M (13 was there) |
| 10 | read the data | 13 | 3 | M (03 was there) |
| 11 and 12 | OUT, BRA | 04, 05 | | 2 H |
| 13 | fetch BRZ | 02 | 2 | H |
| 14 | fetch SUB | 03 | 3 | M |
| 15 | read the data | 13 | 3 | M |
| 16 and 17 | OUT, BRA | 04, 05 | | 2 H |
| 18 | fetch BRZ (jumps) | 02 | 2 | H |
| 19 | fetch HLT | 06 | 6 | M |

Twelve misses and seven hits. For $n \geq 1$: the 8 compulsory misses plus 2 for each pass after the first, $8 + 2(n - 1) = 2n + 6$ misses. With $n = 100$ that’s 206 out of 504: $4 + \frac{206}{504} \cdot 100 \approx 44.9$ cycles, about 8 times the 5.6 of the original version. Moving a single data value multiplied the average time by 8 without changing any instruction or the output.

**Where the data value goes.** The loop uses lines 2, 3, 4 and 5 over and over. A data value in a mailbox ending in 2, 3, 4 or 5 (12, 13, 14, 15, 22…) collides with the loop. One ending in 7, 8 or 9 doesn’t collide with anything. One ending in 0, 1 or 6 (10, 11, 16) doesn’t add misses either. It shares a line with 00, 01 or 06, which are fetched only once, at the beginning or the end. I checked this with traces for 10, 16 and 17: 8 misses with $n = 3$.

**What this doesn’t prove.** This cache holds one mailbox per line. Real caches bring in blocks of several words, have several possible lines per address and have several levels. The idea that a cache hits when the program repeats and misses when two addresses compete for a line still holds. The numbers don’t.

## 2. Cache and virtual memory in another source

1. With the formula, $4 + f \cdot 100 = 5$, so $f = 0.01$. The cache needs to hit on 99% of accesses. That’s what the slide says. The text reports that in a simulation of the SPEC CPU2000 benchmark suite, a standard-size level 1 cache hit on 97.5% of some 10 trillion accesses.
2. In the example, changing a few addresses makes the hit rate drop from 100% to 0%, and the text says the program would run 10 times slower. It’s the same as the data value in 13. The addresses of the loop and of the data go to the same line and evict each other, with the cache almost empty.
3. Accessing the disk takes about 100,000 times longer than accessing DRAM. From that, the text draws three decisions: lots of freedom to place a page in any frame (high associativity), large blocks (the pages) and writing to the disk only when a modified page is replaced. Hits are handled by hardware and misses by software. With a disk that slow, running thousands of instructions to handle a miss is still fast by comparison.
4. One possible table:

| | What gets copied | Where it can go | Who resolves a miss | What a miss costs | When it’s written below |
| --- | --- | --- | --- | --- | --- |
| Cache | A block of DRAM (one mailbox, in this class) | In one fixed line or a few | A circuit | Going to DRAM: 100 cycles in the MIT example | Depends on the write policy |
| Virtual memory | A page from the disk | In any frame | The operating system | Going to the disk: about 100,000 times as long as DRAM | When a modified page is replaced |

5. With $p = 12$, there are $2^{32-12} = 2^{20}$ virtual pages and $2^{30-12} = 2^{18}$ physical frames, and the table has one entry per virtual page, $2^{20}$, about a million. The slide adds that each entry holds the frame number plus two more bits, 20 bits in all, and that the table takes up about 20 million bits. That’s why it’s stored in main memory and not in a separate circuit.

> **Source.** [Computation Structures, units 14 and 16, annotated slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) by Chris Terman, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). The summaries and table are our own.

## 3. Two programs’ accesses

| # | Program | Access | Page | Needs | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | P | fetch 03 | 0 | X | physical 043 |
| 2 | P | read 15 | 1 | R | physical 175 |
| 3 | P | write 15 | 1 | W | physical 175 |
| 4 | P | write 07 | 0 | W | exception: P’s page 0 doesn’t have write permission |
| 5 | P | read 26 | 2 | R | page fault: the operating system copies page 2 into frame 28, the table now reads “frame 28, R W” and, when the instruction is repeated, physical 286 |
| 6 | Q | fetch 03 | 0 | X | physical 213 |
| 7 | Q | read 15 | 1 | R | physical 115 |
| 8 | Q | fetch 34 | 3 | X | physical 094 |
| 9 | Q | write 34 | 3 | W | exception: page 3 doesn’t have write permission |
| 10 | Q | fetch 18 | 1 | X | exception: Q’s page 1 doesn’t have execute permission |
| 11 | Q | read 70 | 7 | R | exception: Q’s page 7 is unallocated; the operating system decides |

P’s 03 goes to 043 and Q’s goes to 213. P’s 15 goes to 175 and Q’s goes to 115. Same virtual address, different places. Both programs’ 34 goes to 094, because frame 09 is in both tables, with permission to read and execute. It’s a frame shared on purpose, for example the code of a library, and neither program can change it (access 9).

**Q’s report: I wouldn’t sign it.** Q’s page 5 is in frame 17, with write permission, and frame 17 is P’s page 1, the one with its data. Here’s the proof. P’s virtual 15 goes to $17 \times 10 + 5 = 175$, and Q’s virtual 55 also goes to 175. If Q writes to its 55, it changes what P has at its 15. Each program having its own table isn’t enough. What decides is which frames appear in each table. To catch this, you had to compare the frame columns, not just notice that there are two tables.

**The correction.** Give Q’s page 5 a free frame that doesn’t appear in any other table. If sharing frame 17 was intentional, leave it in Q with read permission only, and even then Q could read P’s data. Someone would have to decide whether that’s wanted. **The test:** after the change, translate P’s 15 and Q’s 55 again and check that they give different physical addresses, and that a write by Q to its 55 doesn’t change what P reads at its 15.

**What this doesn’t prove.** The tables show what each program can name. They don’t show whether the operating system has bugs, or what happens to whatever is left in a frame when it’s assigned to another program.

## 4. From the program to the cache, step by step

Here’s one possible path.

```mermaid
flowchart TD
  accTitle: The path of a memory access, from the virtual address to the cache
  accDescr: The CPU produces a virtual address. If the TLB has the translation, it is used; if not, the MMU reads the page table. If the page isn’t present, there’s a page fault, the operating system brings it in from the disk and the instruction is repeated. If the permission is missing, there’s an exception and the operating system decides. With the physical address, the cache either hits and responds, or misses and main memory is read.
  A[CPU: virtual address] --> B{Does the TLB have the page?}
  B -->|yes| E{Is the permission enough?}
  B -->|no| C[MMU: read the page table]
  C --> D{Is the page in memory?}
  D -->|no| F[Page fault: the operating system brings the page from the disk]
  F --> A
  D -->|yes| G[Store the translation in the TLB]
  G --> E
  E -->|no| H[Exception: the operating system decides]
  E -->|yes| I[Physical address]
  I --> J{Does the cache hit?}
  J -->|yes| K[The cache responds]
  J -->|no| L[Read main memory and copy into the line]
```

Circuits handle the TLB, the MMU and the cache. The operating system handles page faults and exceptions.

P’s three accesses:

| Access | TLB | Physical | Line 5 before | Cache | TLB and line 5 after |
| --- | --- | --- | --- | --- | --- |
| read 15 | misses: it only has page 0; the table gives frame 17 | 175 | 175 | hits | TLB with pages 0 and 1; line 5 with 175 |
| read 05 | hits: page 0, frame 04; permission R is enough | 045 | 175 | misses | line 5 with 045 |
| read 15 | hits: page 1, frame 17 | 175 | 045 | misses | line 5 with 175 |

**Why the third one misses.** Translation preserves the offset, and in this model the offset is the last digit, which is the one that picks the cache line. So every virtual address ending in 5 ends up at a physical address ending in 5 and in line 5, whatever its page. P’s 05 and 15 compete for the same line, even though they’re in different frames. The MIT course takes advantage of this same fact the other way around. If the bits that pick the line are inside the offset, the cache can start looking while the MMU translates.

**What P sees.** None of this. P sees only its virtual addresses and the values it reads. It doesn’t see the TLB, the table, the cache or the physical addresses. If it measures how long each access takes, it might suspect that one was a miss at some level because it took longer. From that alone, it can’t tell at which level it missed or why.

> **Source.** That the cache works with physical addresses, and that it can look up the line in parallel with the translation when the line bits are in the offset, comes from [unit 16 of Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) (slides “Using Caches with Virtual Memory” and “Best of Both Worlds: Overlapped Operation”) by Chris Terman, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). The diagram, tables and traces are our own.
