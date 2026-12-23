---
original: 42c4c0b2be73
---
# Solution: the report on the Delta machine

The wrong ones are **3**, **5** and **7**.

- **Claim 3 is wrong.** The hypervisor doesn’t translate the guest’s instructions: with limited direct execution, Debian’s ordinary instructions, such as additions, jumps and reads of its memory, are run directly by the real CPU. Only privileged operations jump to the hypervisor. Translating every instruction is what an emulator does, and that’s why an emulator is much slower. The one I’d sign: “Debian’s ordinary instructions are run directly by the real CPU; only privileged operations, like accessing the disk or the network, jump to the hypervisor.”
- **Claim 5 is wrong.** 61 is on page 6, with offset 1. H’s table puts page 6 in guest frame 2: the guest physical address is $2 \times 10 + 1 = 21$. That’s where the claim stopped. The hypervisor’s table is missing, and it puts guest frame 2 in real frame 09: the real address is $9 \times 10 + 1 = 91$, that is, 091. The one I’d sign: “H’s 61 goes to guest physical 21 and to real address 091.” 021 is what Delta’s Debian believes, not a place in real memory.
- **Claim 7 is wrong.** Both of the manual’s rules give 6: half of the 12 threads, and the 6 physical cores not counting threads. The one I’d sign: “According to the VirtualBox manual, Delta shouldn’t get more than 6 virtual CPUs.” Having 12 threads doesn’t justify 12 virtual CPUs: the manual counts half.

The correct ones and what supports them:

- **1:** the VirtualBox manual says base memory is claimed from the host at startup and isn’t available to it while the machine runs: $16 - 4 = 12$ GB for everything else.
- **2:** 35 is on page 3, offset 5; guest frame 8, guest physical 85; real frame 14, real $14 \times 10 + 5 = 145$.
- **4:** according to Docker’s text, each virtual machine boots its complete operating system, with its kernel, and the containers on a machine share that machine’s kernel.
- **6:** according to its man page, the total in `free` doesn’t count some reserved areas or the kernel’s code: it comes out a little below the memory assigned.
- **8:** Delta’s Debian can only put H’s pages in guest frames, and each one goes through the hypervisor’s table, which the guest doesn’t write. If a real frame isn’t in that table, no address of H names it.

> **Sources.** Base memory and the two rules for CPUs come from the [VirtualBox 7.2 manual](https://www.virtualbox.org/manual/topics/create-vm.html) by Oracle (sections “Creating a New Virtual Machine” and “Processor Tab”); the kernel of virtual machines and containers, from [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/) by Docker; the total in `free`, from [free(1)](https://man7.org/linux/man-pages/man1/free.1.html). We only link to all three. Delta’s case, its tables and the translations are our own.
