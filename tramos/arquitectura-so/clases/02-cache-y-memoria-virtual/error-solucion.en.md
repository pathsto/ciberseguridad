---
original: 9bd9e7ba5e89
---
# Solution: the explanation in the report

Here are the translations and the cache, access by access.

| Access | Page | Permission | Physical | Cache |
| --- | --- | --- | --- | --- |
| fetch 03 | 0, frame 21 | X: yes | 213 | line 3 empty: miss |
| read 17 | 1, frame 05 | R: yes | 057 | line 7 empty: miss |
| write 17 | 1, frame 05 | W: yes | 057 | line 7 holds 057: hit |
| read 25 | 2, on the disk | | | page fault; when repeated, the physical address is in the new frame and ends in 5 |
| fetch 04 | 0, frame 21 | X: yes | 214 | line 4 empty: miss |

The incorrect claims are **B**, **E** and **F**.

- **B is wrong.** Page 0 has permissions R and X, without W, so writing to 03 causes an exception. Each permission is checked separately, and code is marked without write permission precisely so that nobody overwrites it. The claim I’d sign: “Writing to 03 isn’t allowed, because page 0 doesn’t have write permission.” Among K’s accesses, the only write is to 17, and that one is allowed because page 1 has W.
- **E is wrong.** Page 2 isn’t unallocated. It’s on the disk. Reading 25 causes a page fault. The operating system brings the page into a frame, updates the table and repeats the instruction, which works this time. The program carries on and just takes longer. The claim I’d sign: “Reading 25 causes a page fault. The operating system brings page 2 from the disk into a frame, updates the table and the instruction runs again.” To catch this, you had to check page 2’s status in the table. “On the disk” isn’t the same as “unallocated.” The operating system may end a program for accessing an unallocated page, like page 3. A page that’s on the disk, on the other hand, gets brought in.
- **F is wrong.** At 90%, $t_{\text{avg}} = 4 + 0.1 \cdot 100 = 14$ cycles. At 95%, $4 + 0.05 \cdot 100 = 9$. It drops from 14 to 9, not by half, because the cache’s 4 cycles are always paid. What does drop by half is the part due to misses, from 10 cycles to 5. The claim I’d sign: “The average time would drop from 14 to 9 cycles.” This one is the most convincing because “half the misses” sounds like “half the time.”

The correct claims and what supports them:

- **A:** page 1, frame 05: $5 \times 10 + 7 = 57$, physical address 057.
- **C:** page 0, frame 21: $21 \times 10 + 3 = 213$.
- **D:** 04 goes to physical address $21 \times 10 + 4 = 214$, which goes to line 4. The cache stores addresses, not pages. Fetching 03 left 213 in the cache, in line 3, and nothing brought 214 into line 4. Neither did 25. When it’s repeated, its physical address ends in 5 and goes to line 5. Line 4 is still empty, so it’s a miss.
- **G:** reading 17 left 057 in line 7. The write goes to the same physical address and hits.
- **H:** 07 goes to $21 \times 10 + 7 = 217$ and 17 goes to 057. Both end in 7 and go to line 7. Translation preserves the offset, which here is the last digit, so two virtual addresses with the same last digit always share a line. It sounds odd because they’re in different frames, and that’s why you have to check it instead of dismissing it.
