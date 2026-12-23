---
original: 4520bc59c149
---
# A small desk next to the CPU

As the video says, main memory, or DRAM, takes about 100 nanoseconds to respond, which is too long for a modern CPU. According to the Wikipedia article on caches, a 4 GHz processor can wait hundreds of clock cycles to get data that’s in DRAM. And the CPU goes to memory all the time. In the previous class you saw that every pass through the cycle starts by fetching an instruction from a mailbox, and that LDA, STA, ADD and SUB also read or write another one.

The way out is a small, fast memory next to the CPU, the **cache**, which keeps copies of recently used mailboxes. It costs more per location, which is why it’s small.

## The cache in this class

We’ll keep using the Little Man Computer, with its 100 mailboxes from 00 to 99. We’ll add a toy cache to it, a model you can follow by hand.

- It has **10 lines** (*cache lines*), numbered 0 to 9. Each line holds a copy of **one** mailbox.
- Each mailbox has **only one possible line**, the one matching its last digit. Mailbox 37 can only go to line 7. That’s how a **direct-mapped** cache works: block $i$ goes to line $i \bmod n$, where $n$ is the number of lines. Here, $n = 10$.
- Along with the copy, the line stores a **tag**, the mailbox’s first digit. If line 7 has tag 3, it holds a copy of mailbox 37.

Every time the CPU reads or writes a mailbox, it checks that mailbox’s line.

- If the line has that mailbox’s tag, it’s a **hit**. The cache responds quickly.
- If the line is empty or has a different tag, it’s a **miss**. The cache requests the mailbox from memory, which is slow, and copies it into that line. Whatever was in the line is overwritten.

In this class, a write with STA counts the same as a read. It’s one access, and afterward the mailbox is copied into its line. When memory gets updated after a write to the cache is a separate design decision that we won’t follow here.

```mermaid
flowchart LR
  accTitle: What the cache does with each access
  accDescr: The CPU requests a mailbox. The cache checks the line for its last digit. If the tag matches, it’s a hit and the cache responds quickly. If not, it’s a miss: the cache fetches the mailbox from memory, copies it into the line and responds.
  A[The CPU requests a mailbox] --> B[Check the line for its last digit]
  B -->|the tag matches| C[Hit: the cache responds]
  B -->|empty or another tag| D[Miss: fetch from memory]
  D --> E[Copy into the line]
  E --> F[Respond]
```

## A worked example

This is the club program from the previous class. It takes up mailboxes 00 to 07 and stores the two numbers in 08 and 09. The inputs are 30 and 18. The cache starts out empty.

My prediction is that since the program doesn’t repeat anything, almost everything will be a miss. This time I’ll write down **every** access in order, not just the instructions. Each instruction fetch is an access, and STA, LDA and SUB each add one more.

| # | Access | Mailbox | Line | What was in the line | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | fetch INP | 00 | 0 | empty | miss |
| 2 | fetch STA 08 | 01 | 1 | empty | miss |
| 3 | write | 08 | 8 | empty | miss |
| 4 | fetch INP | 02 | 2 | empty | miss |
| 5 | fetch STA 09 | 03 | 3 | empty | miss |
| 6 | write | 09 | 9 | empty | miss |
| 7 | fetch LDA 08 | 04 | 4 | empty | miss |
| 8 | read | 08 | 8 | 08 (tag 0) | **hit** |
| 9 | fetch SUB 09 | 05 | 5 | empty | miss |
| 10 | read | 09 | 9 | 09 (tag 0) | **hit** |
| 11 | fetch OUT | 06 | 6 | empty | miss |
| 12 | fetch HLT | 07 | 7 | empty | miss |

Twelve accesses, two hits. The only hits are reads of mailboxes the program had written earlier. The other ten are the first time each mailbox is touched, and no cache can hold something that was never requested. These are called **compulsory misses**.

## One line, one mailbox

Here’s another fictional case. A program reads mailbox 08, then 18, then 08 again. Both end in 8, so they share line 8.

| Access | Line 8 before | Result | Line 8 after |
| --- | --- | --- | --- |
| read 08 | empty | miss | 08 |
| read 18 | 08 | miss | 18 |
| read 08 | 18 | miss | 08 |

Three misses, even though the other nine lines are empty. 18 evicted 08, and then 08 evicted 18. This is a **conflict miss**. It happens in this cache because each mailbox has only one possible line. The third kind is the **capacity miss**, when the program uses more mailboxes at once than fit in the cache.

## How much you gain

Is a cache worth it if it sometimes misses? That depends on how often it misses. If the cache takes $t_c$, a miss adds the time to go to memory, $t_m$, and $f$ is the fraction of accesses that miss, the average access time is

$$
t_{\text{avg}} = t_c + f \cdot t_m
$$

This is called the *average memory access time* (AMAT). You always pay for the cache because it’s checked first. You pay for memory only on misses.

Here’s an example from the MIT course in the bibliography. The cache takes 4 cycles and memory takes 100. If the cache hits on 9 out of 10 accesses, $f = 0.1$ and the average time is $4 + 0.1 \cdot 100 = 14$ cycles, compared with 100 without a cache. For the club program, $f = 10/12$, and the cache barely helps: $4 + \frac{10}{12} \cdot 100 \approx 87$ cycles.

A cache pays off when a program uses the same mailboxes again. In the practice exercise you’ll see what happens with a program that repeats itself.

> **Sources.** The definitions of hit and miss, direct mapping and the three kinds of miss are adapted from [Caché (informática)](https://es.wikipedia.org/w/index.php?title=Cach%C3%A9_%28inform%C3%A1tica%29&oldid=176308265) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The average time formula and the example of 4 and 100 cycles come from Chris Terman’s [annotated slides for unit 14](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) of Computation Structures, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). We shortened and translated the material and added our own 10-line cache, diagram, traces and club calculations.
