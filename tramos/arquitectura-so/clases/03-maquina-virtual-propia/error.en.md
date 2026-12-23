---
original: bb0fe15e954d
---
# The report on the Delta machine

Here’s a fictional case. On the lab computer, with 6 physical cores, 12 threads and 16 GB of memory, someone created a virtual machine in VirtualBox, Delta, with Debian and no desktop and 4 GB of base memory. Delta uses the class model: pages of 10, the first digit of the virtual address is the page, and the real address is $\text{real frame} \times 10 + \text{offset}$. A program, H, runs inside it.

H’s table, built by Delta’s Debian, puts page 3 in guest frame 8 and page 6 in guest frame 2; the rest are unassigned. The hypervisor’s table for Delta puts guest frame 2 in real frame 09 and frame 8 in real frame 14.

The person who created it asked for an explanation for the lab report and got this one, orderly and confident. **It has three wrong claims.**

1. While Delta runs, the rest of the host’s programs have about 12 GB left: the 4 GB of base memory aren’t available to the host.
2. H’s virtual address 35 goes to real address 145.
3. The hypervisor translates each Debian instruction into host instructions before running it; that’s why any calculation takes quite a bit longer in Delta than on the host.
4. Delta booted its own Linux kernel; a container running on this host would use the host’s kernel, the same one as the other containers.
5. H’s virtual address 61 goes to real address 021, because H’s table puts page 6 in frame 2.
6. That `free -m` shows a total somewhat below 4096 in Delta doesn’t prove that VirtualBox or the host kept any of Delta’s memory.
7. Assigning Delta 12 virtual CPUs follows the VirtualBox manual’s recommendations, because the computer has 12 threads.
8. However Delta’s Debian changes its programs’ tables, H can’t reach a real frame that isn’t in the hypervisor’s table for Delta.

Before doing the calculations, write down your verdict on each claim. Then translate each address and do whatever calculations you need. For each wrong claim, write the calculation, translation or rule that refutes it, and the claim you would sign. For each correct claim, point out what supports it. Save your verdict before you open the solution.
