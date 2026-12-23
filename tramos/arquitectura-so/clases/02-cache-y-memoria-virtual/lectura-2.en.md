---
original: fad6f1ea2637
---
# Addresses that go through a table

Several programs run on a computer at the same time, and each one was written as though it had all of memory to itself, starting at address 0. On top of that, everything they ask for together may not fit in main memory. The disk has plenty of room, but according to the MIT course it’s about 100,000 times slower than DRAM, as the video said about the magnetic disk.

The solution, which according to Wikipedia is an essential part of most current operating systems, is **virtual memory**.

## Two kinds of address

- A **virtual address** is the one the program uses, the one that appears in its instructions and its program counter.
- A **physical address** is the address of the real location in main memory.

Between the CPU and memory sits a circuit, the **memory management unit** (MMU), which translates every virtual address into a physical one on every access: when fetching an instruction and when reading or writing data. The translation changes **the address**, the name of the location, not the value stored there. It’s the difference between address and value from the previous class, now with one more step.

## Pages and frames

Translating address by address would take an enormous table. That’s why virtual memory is divided into **pages** and physical memory into **frames** of the same size. A virtual address has two parts:

- the **page number**, which says which page it’s on;
- the **offset**, which says where it is within the page.

For each program, the operating system builds a **page table** that says, for each page, whether it’s in main memory and in which frame. The MMU looks up the page number in that table, gets the frame and attaches the same offset. The offset doesn’t change, because the position inside the frame is the same as inside the page.

## The model in this class

We’ll stay in decimal so you can work by hand. This is a fictional model.

- Each program sees 100 virtual addresses, from 00 to 99, in pages of 10. The **first digit is the page number** and the **second is the offset**. Address 47 is on page 4, at position 7.
- Physical memory has 300 locations, from 000 to 299, in 30 frames of 10, numbered 00 to 29.
- The physical address is

$$
\text{physical} = \text{frame} \times 10 + \text{offset}
$$

This is the page table for one program, program A.

| Page | In memory? | Frame |
| --- | --- | --- |
| 0 | yes | 12 |
| 1 | yes | 07 |
| 2 | no: it’s on the disk | |
| 3 to 9 | unallocated | |

```mermaid
flowchart LR
  accTitle: How program A’s virtual address 05 is translated
  accDescr: Virtual address 05 is split into page 0 and offset 5. Program A’s page table says page 0 is in frame 12. Frame 12 with the same offset gives physical address 125.
  V[Virtual address 05] --> P[Page 0]
  V --> D[Offset 5]
  P --> T[A’s table: page 0 in frame 12]
  T --> F[Physical address 125]
  D --> F
```

Here’s a worked example. Program A reads its address 05. The page is 0 and the offset is 5. The table says page 0 is in frame 12. The physical address is $12 \times 10 + 5 = 125$.

Now finish this one yourself on paper before you read on. Program A reads its address 18. Write down the page, the offset, the frame and the physical address. Then write down what happens if it reads its address 27. Both go into the check.

## In binary

Real computers do the same thing in binary. The page size is a power of 2. If a page has $2^p$ locations, the lowest $p$ bits of the address are the offset and the rest is the page number. With $n$-bit addresses, there are

$$
2^{n-p}
$$

virtual pages, and the page table has one entry for each. The MIT course gives 4 KB to 16 KB as a typical page size. With pages of $2^{12} = 4096$ bytes and 32-bit virtual addresses, the offset takes 12 bits and the page number $32 - 12 = 20$. The table has $2^{20}$ entries, about a million.

## A cache for the table

The page table is in main memory, so every access would cost two: one to read the table entry and another for the data. To avoid this, the CPU keeps recently used translations in a cache of its own, the **TLB** (*translation lookaside buffer*). According to the MIT course, it usually hits on more than 99% of accesses, because a program uses only a few pages at a time.

> **Sources.** Adapted from [Memoria virtual](https://es.wikipedia.org/w/index.php?title=Memoria_virtual&oldid=171377864) and [Paginación de memoria](https://es.wikipedia.org/w/index.php?title=Paginaci%C3%B3n_de_memoria&oldid=164595704) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The disk that’s 100,000 times slower, the typical page size, the calculation for 32 bits with 4 KB pages and the TLB hit rate come from Chris Terman’s [annotated slides for unit 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) of Computation Structures, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). We shortened and translated the material and added our own decimal model, program A’s table, diagram and exercise.
