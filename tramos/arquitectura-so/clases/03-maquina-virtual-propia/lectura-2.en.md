---
original: 7ead51ef5be8
---
# Two tables for every address

The guest’s instructions run on the real CPU, so its memory accesses go through the real MMU. But North’s Linux believes it has a physical memory of its own, starting at 0, and builds its tables as if it owned the machine. That memory is really host memory that the hypervisor gave it.

## Three kinds of address

- The **virtual address** of a program in the guest: the one its instructions use.
- The **guest physical address**: the one the guest system believes is physical. We write “physical” in quotes when we need to remember that.
- The **real address** (also called the *host physical address* or *machine address*): the actual place in the host’s memory.

That’s why there are **two tables**:

1. The guest system’s table, one per program: program page → guest frame.
2. The hypervisor’s table, one per virtual machine: guest frame → real frame.

The offset is kept in both steps.

## The model in this class

We’ll use a decimal model, a fictional one: pages of 10, the first digit of a virtual address is the page and the second is the offset. The host’s real memory has 300 locations, in 30 frames of 10, numbered 00 to 29.

The virtual machine North has 100 locations of “physical” memory, in 10 **guest frames**, numbered 0 to 9. A program, J, runs inside North. These are the two tables:

| J’s page | Built by North’s Linux |
| --- | --- |
| 0 | guest frame 3 |
| 1 | guest frame 7 |
| 2 | on North’s disk |
| 3 to 9 | unassigned |

The table the hypervisor builds for North, guest frame → real frame: 0 → 04; 1 → 09; 2 → 13; 3 → 21; 4 → 02; 5 → on the host’s disk; 6 → 16; 7 → 18; 8 → 27; 9 → 12.

## A worked example

J reads its address 14.

```mermaid
flowchart LR
  accTitle: How address 14 of J reaches real memory
  accDescr: Virtual address 14 of J is on page 1, offset 4. The table of J, built by the Linux in North, puts page 1 in guest frame 7: the guest physical address is 74. The hypervisor table for North puts guest frame 7 in real frame 18: the real address is 184.
  A[Virtual 14 of J] -->|table of J: page 1 in frame 7| B[Guest physical 74]
  B -->|table of North: frame 7 in real frame 18| C[Real 184]
```

1. Address 14 is on page 1, with offset 4.
2. J’s table puts page 1 in guest frame 7: the guest physical address is $7 \times 10 + 4 = 74$. Up to here, this is everything North’s Linux knows.
3. North’s table puts guest frame 7 in real frame 18: the real address is $18 \times 10 + 4 = 184$.

The 4 at the end goes through both tables unchanged: real = real frame × 10 + offset.

Now finish one yourself on paper, before you read on: J reads its address 06. Write down the page, the guest frame, the guest physical address, the real frame and the real address. Then write down what happens if J reads its address 25, and who has to sort it out. Both are in the check.

## Who walks the two tables

Translating twice makes every access more expensive. One software solution is the **shadow page table**, which goes straight from the guest’s virtual address to the real one, but the hypervisor has to update it every time the guest changes its tables. Today’s CPUs walk both tables in hardware: this is **Second Level Address Translation** (SLAT), which Intel calls EPT; AMD, RVI; and ARM, stage 2 tables. The cost shows up when the tables have to be walked: with multilevel tables, if the guest physical address is the same size as the virtual one and the pages in both tables are too, the number of levels to walk doubles. That’s why caching the values of the intermediate levels of both tables matters more.

## What the guest can’t name

North’s Linux is in charge of J’s table: it can put any page in any of its guest frames, 0 to 9. But it doesn’t write the hypervisor’s table. It’s the same as with a program, which doesn’t write the table its operating system builds for it, one level down.

> **Sources.** The three kinds of address and the two tables, one for the guest system per program and one for the hypervisor per virtual machine, come from appendix B, “Virtual Machine Monitors,” of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf) by Remzi and Andrea Arpaci-Dusseau, which we only link to (it has no open license). Guest memory as host memory, the shadow page table, second level address translation, its names at Intel, AMD and ARM, and the doubling of levels with caching of the intermediate levels are adapted from [Second Level Address Translation](https://en.wikipedia.org/w/index.php?title=Second_Level_Address_Translation&oldid=1389216975) by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). We shortened the article; North’s decimal model, its tables, the diagram and the case to finish are our own.
