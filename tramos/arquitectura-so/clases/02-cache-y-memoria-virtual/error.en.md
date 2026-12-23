---
original: b203210c4240
---
# The explanation in the report

Here’s a fictional case. A program, K, runs with virtual memory in the class model: pages of 10, the first digit of the virtual address is the page and the physical address is $\text{frame} \times 10 + \text{offset}$. This is its page table (R is read, W is write and X is execute).

| Page | Status | Permissions |
| --- | --- | --- |
| 0 | frame 21 | R X |
| 1 | frame 05 | R W |
| 2 | on the disk | R W |
| 3 to 9 | unallocated | |

The cache is the one from the class. It has 10 lines, works with the **physical** address and puts each address in the line matching its last digit. It starts out empty. K makes these accesses, in order: it fetches the instruction at 03, reads 17, writes to 17, reads 25 and fetches the instruction at 04.

Someone asked for an explanation of what happens in these accesses and got this one, orderly and confident. **It contains three incorrect claims.**

- **A.** Virtual address 17 goes to physical address 057.
- **B.** Writing to 03 is allowed. Page 0 can be read, and if a page can be read, it can be written.
- **C.** Virtual address 03 goes to physical address 213.
- **D.** Fetching the instruction at 04 is a cache miss, even though 04 is on the same page as 03.
- **E.** Since page 2 isn’t in memory, reading 25 is a program error, and the operating system ends the program.
- **F.** If the cache went from hitting on 90% of accesses to 95%, with 4 cycles for the cache and 100 for memory, the average time would drop by half.
- **G.** The write to 17, right after reading it, is a cache hit, because physical address 057 is already in line 7.
- **H.** K’s virtual addresses 07 and 17 compete for the same cache line, even though they’re on different pages and in different frames.

Before doing any calculations, write down your verdict on each claim. Then translate each address, follow the cache and do whatever calculations you need. For each incorrect claim, write the calculation, translation or table row that refutes it, along with the claim you would sign. For each correct claim, point out what supports it. Save your assessment before opening the solution.
