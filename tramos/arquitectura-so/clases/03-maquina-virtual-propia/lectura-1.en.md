---
original: d3273311390f
---
# A computer inside a program

In the video, the hypervisor builds several machines out of a single server, each with its own operating system, and they don’t know about each other. You’re going to build one like that, and to use it well it helps to know who runs what happens inside.

## The pieces

- The real computer is the **host**. The virtual machine, with its operating system, is the **guest**.
- The **hypervisor**, also called a **virtual machine monitor** (VMM), is the software that shares the real hardware among the guests.
- A **type 1** hypervisor runs directly on the hardware, like KVM, Hyper-V or VMware ESXi. A **type 2** hypervisor is an application on a host operating system, like VirtualBox, VMware Workstation or QEMU. In the practice exercise you’ll use VirtualBox: type 2.

## The problem

An operating system is written to be in charge of the machine. For each program it builds a **page table**, which says which frame of physical memory holds each page of the program and what can be done with it. On every access, a part of the CPU, the MMU, translates the address with that table. If the page isn’t in memory or a permission is missing, the MMU raises an exception: the CPU jumps to the operating system, which handles it. The operating system also talks to the disk and the network card. For that it uses **privileged instructions**, which can only run in the CPU’s most privileged mode.

If the guest system ran with that privilege on the real CPU, it would be in charge of the real computer, including the memory of the host and of the other guests. And simulating every instruction with a program would be very slow.

## Direct execution, with traps

The way out is **limited direct execution**. The hypervisor makes the CPU jump to the guest’s first instruction and lets it run **directly on the real CPU**, but with less privilege than the guest thinks it has. Additions, jumps, reads and writes of its own memory: the real CPU runs all of that, without translating anything.

When the guest tries a privileged operation, the CPU doesn’t carry it out: it jumps to the hypervisor, just as an MMU exception jumps to the operating system. The hypervisor does whatever is needed on the guest’s behalf and lets it continue where it was. This is called **trap and emulate**.

```mermaid
flowchart LR
  accTitle: Who runs each guest instruction
  accDescr: The real CPU fetches the next guest instruction. If it is an ordinary instruction, the CPU runs it itself and moves on. If it is privileged, the CPU does not run it: it jumps to the hypervisor, which emulates it and returns control to the guest at the next instruction.
  A[The real CPU fetches the next guest instruction] --> B{Is it privileged?}
  B -->|no| C[The real CPU runs it, directly]
  B -->|yes| D[Jump to the hypervisor]
  D --> E[The hypervisor emulates it]
  E --> F[The guest continues]
  C --> F
```

In 1974, Gerald Popek and Robert Goldberg wrote down what a hypervisor has to achieve: a program must behave as it would on an equivalent real machine, the hypervisor must control all the resources, and the vast majority of instructions must run without the hypervisor stepping in. And they showed when it’s possible: if every instruction that could affect the hypervisor is privileged, it always jumps to the hypervisor. The x86 architecture didn’t meet that condition. Between 2005 and 2006, Intel and AMD added extensions, VT-x and AMD-V, that let the hypervisor run at a higher privilege level than the guest.

## A worked example

Here’s a fictional case. Linux runs in a virtual machine we’ll call North. These are five things that happen inside, and who runs them:

| # | What the guest does | Who runs it | Why |
| --- | --- | --- | --- |
| 1 | A program adds two numbers | The real CPU, directly | It’s an ordinary instruction |
| 2 | The program reads a piece of data from its memory | The real CPU, directly | An ordinary read; the address is translated (you’ll see how in the next section) |
| 3 | The program jumps to the start of a loop | The real CPU, directly | It changes the program counter, nothing more |
| 4 | North’s Linux, while booting, installs its exception handlers | Jump to the hypervisor | It’s a privileged operation: the hypervisor writes down where they are, so it can later pass on the exceptions meant for the guest |
| 5 | North’s Linux writes a block to its disk | Jump to the hypervisor | The guest’s disk isn’t a real disk: VirtualBox stores it as a file on the host |

Three out of five run directly. In a real program, almost every instruction is like the ones in rows 1 to 3: that’s Popek and Goldberg’s third condition, and it’s why the work of a guest program runs on the real CPU and not in a simulation.

Watch out for row 5: the guest system thinks it’s talking to a disk, but every access goes through the hypervisor, which reads or writes a file on the host. That’s why a VirtualBox virtual machine created on Windows can run on Linux: it’s a set of files.

## The virtual machine’s CPUs

When you create the virtual machine, you choose how many **virtual CPUs** (vCPUs) the guest sees. A virtual CPU isn’t a separate circuit: it’s time on a real CPU, which the hypervisor shares among the virtual machines just as an operating system shares the CPU among programs. To switch from one machine to another, it saves the entire state of the one leaving, including the privileged state, and loads the state of the one coming in. With 2 virtual CPUs on a host with 4 cores, at any moment at most 2 cores are running North’s instructions.

> **Sources.** The types of hypervisor, the VT-x and AMD-V extensions and the hypervisor’s privilege level are adapted from [Hipervisor](https://es.wikipedia.org/w/index.php?title=Hipervisor&oldid=176741053) and [Virtualización x86](https://es.wikipedia.org/w/index.php?title=Virtualizaci%C3%B3n_x86&oldid=176165506) in Spanish. The English article [x86 virtualization](https://en.wikipedia.org/w/index.php?title=X86_virtualization&oldid=1385928524) also dates VT-x and AMD-V to 2005 and 2006. The three properties and Popek and Goldberg’s condition come from [Popek and Goldberg virtualization requirements](https://en.wikipedia.org/w/index.php?title=Popek_and_Goldberg_virtualization_requirements&oldid=1389745096). All are by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Limited direct execution, installing the exception handlers and switching machines come from appendix B, “Virtual Machine Monitors,” of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf) by Remzi and Andrea Arpaci-Dusseau, which we only link to (it has no open license). That the guest’s disk is a file in the virtual machine’s folder and that a machine created on Windows can run on Linux come from the [VirtualBox 7.2 manual](https://www.virtualbox.org/manual/) by Oracle (sections “Creating a New Virtual Machine” and “About Oracle VirtualBox”), which we only link to and summarize in our own words. We shortened, translated and reordered the Wikipedia articles; the diagram and North’s case are our own.
