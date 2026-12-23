---
original: 520bdd6c5e4a
---
# One table per program

## When the page isn’t there

If the page for an address isn’t in main memory, the MMU can’t translate it. Instead it raises an exception, a **page fault**, and the CPU sets the program aside to run operating system code. If the page is on the disk, the operating system:

1. picks a free frame. If there isn’t one, it frees one, for example a frame holding a page that hasn’t been used in a while. If that page was modified, it first writes it to the disk;
2. copies the requested page from the disk into that frame;
3. updates the table to show that the page is now in memory, in that frame;
4. returns to the program and **repeats the instruction** that caused the fault. This time the translation works.

The program carries on as if nothing happened. It just took much longer because it went to the disk. If the operating system keeps evicting pages that are needed again right away, the computer spends more time moving pages than running the program. This is called **thrashing**.

If the page isn’t on the disk or in memory because the program never asked for it (in program A’s table, pages 3 to 9 are unallocated), there’s also an exception, and the operating system decides whether the program continues or ends.

## Permissions per page

A table entry holds more than the frame. It can also say what may be done with that page: read, write or execute. The MMU checks this on every access, according to what the CPU is trying to do.

- Fetching an instruction from the page is **executing**.
- Reading data with LDA, ADD or SUB is **reading**.
- Storing with STA is **writing**.

If the permission is missing, the MMU raises an exception instead of carrying out the access. One use is to keep anyone from overwriting a program’s code by mistake. Its page is marked for reading and executing, but not for writing.

The previous class introduced the [NX bit](https://en.wikipedia.org/w/index.php?title=NX_bit&oldid=1353877081) (*No eXecute*), which prevents executing whatever is in a data area. On x86 processors it’s exactly a bit in the page table entry. If it’s set to 1, code can’t be executed from that page. Fetching an instruction is executing, and the MMU checks that permission like any other.

## The same address, two places

Each program has **its own page table**. When the operating system switches from one program to another, it points the MMU at the next program’s table. That’s why two programs can use the same virtual address without stepping on each other. Here’s a fictional case with programs B and C. Program A won’t work here because its page 4 is unallocated.

| | Program B’s table | Program C’s table |
| --- | --- | --- |
| Page 4 | frame 23 | frame 25 |

Both store something at their address 40. B’s goes to physical address 230, and C’s goes to 250.

There’s more. A program can use only virtual addresses, and each one goes through its own table. A frame that doesn’t appear in its table has no virtual address that names it. Whether two programs share a frame is up to the operating system, which puts it in both tables, for example with permission only to read and execute.

## A case to decide

Here’s another fictional case with program A. Now its table has permissions too (R is read, W is write and X is execute).

| Page | Status | Permissions |
| --- | --- | --- |
| 0 | frame 12 | R X |
| 1 | frame 07 | R W |
| 2 | on the disk | R W |
| 3 to 9 | unallocated | |

A’s code is on page 0. With STA 15, it stores the input at its address 15. The input is 600, and because of a bug in the program, the program counter reaches 15. On paper, write down:

- which physical address 15 goes to and whether STA 15 can store 600;
- what happens when the CPU fetches the instruction at 15;
- what the table would have to say for 600 to run as BRA 00, just as in the previous class.

Decide on your own, without help. The check asks what happens.

## Takeaways

- The cache keeps copies of what was used recently. Each access is a hit or a miss, and the average time is $t_c + f \cdot t_m$. A cache pays off when the program uses the same locations again.
- In a direct-mapped cache, two addresses that share a line evict each other, even when there’s free space.
- The MMU translates every virtual address with the page table. The page number picks the frame, and the offset doesn’t change.
- A page fault isn’t a program error. The operating system brings the page in and repeats the instruction. An access without permission or to an unallocated page also stops in the operating system, which decides what happens.
- Each program translates with its own table. The same virtual address in two programs names different places, unless the operating system makes them share a frame.

> **Sources.** The page fault, the steps for handling it and thrashing are adapted from [Paginación de memoria](https://es.wikipedia.org/w/index.php?title=Paginaci%C3%B3n_de_memoria&oldid=164595704) and [Memoria virtual](https://es.wikipedia.org/w/index.php?title=Memoria_virtual&oldid=171377864) in Spanish. The English article [Memory paging](https://en.wikipedia.org/w/index.php?title=Memory_paging&oldid=1384603601) describes the same steps and thrashing. The page table bit comes from [NX bit](https://en.wikipedia.org/w/index.php?title=NX_bit&oldid=1353877081). All are by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That each program has its own table, that the table changes when switching from one program to another and the read-only bit that protects code come from Chris Terman’s [annotated slides for unit 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) of Computation Structures, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)). We shortened, translated and reordered the material and added our own tables for A, B and C and the case to decide.
