---
original: b0d44fd3206c
---
# How much CPU and memory to give it

When you create the virtual machine for the practice exercise, you’ll choose two numbers: how many virtual CPUs and how much memory. This section gives you the rules and a case to decide for yourself.

## What the manuals say

**Memory.** In VirtualBox, the virtual machine’s memory is called **base memory**. What its manual says, in a few words of our own: VirtualBox reserves that memory every time the virtual machine starts, and the guest sees it as its computer’s memory. While the machine is running, that memory **belongs to the guest, not to the host**. That’s why there are two limits. If you give it too little, the virtual machine won’t manage to boot. If you give it so much that the host doesn’t have enough, the host spends its time moving memory to disk and practically grinds to a halt: the thrashing from the previous class.

The manual shows it with numbers: a 4 GB host that gives 2048 MB to a virtual machine is left with 2 GB for all its other programs while that machine runs.

The installation guide for Debian, the Linux in the practice exercise, recommends at least 512 MB of memory for an installation with **no desktop**, preferably 1 GB, and 4 GB of disk.

**CPU.** The VirtualBox manual gives two rules, in two different places:

- when creating the machine: don’t assign more than half the host’s **threads**;
- in the processor settings: don’t assign more CPUs than there are **physical cores**, not counting hyperthreads.

Many processors run two threads per physical core: the system then shows twice as many logical processors as cores. That’s why the two rules don’t always give the same number.

**To look from inside.** Once installed, the guest has commands to see what it got:

- `nproc` shows how many CPUs it can use;
- `free -m` shows memory in MiB (1 MiB is 1024 × 1024 bytes), based on what the kernel reports in `/proc/meminfo`. Its total is what’s called MemTotal there, and according to the man page for `/proc/meminfo` that isn’t all the physical memory: it’s the usable memory, physical memory minus some reserved areas and the kernel’s own code;
- `systemd-detect-virt` says whether it’s in a virtual machine and which one: in VirtualBox it answers `oracle`.

## A case to decide

Here’s a fictional case. Abril has a laptop with 4 physical cores, 8 threads and 8 GB of memory. Abril wants a virtual machine with Debian and no desktop for this stage’s server, and to keep using the browser and the editor on the host, which together take up about 3 GB. A classmate suggests giving the virtual machine 8 CPUs and 7 GB: “that way it runs as fast as possible.”

On paper, before you read on, write down:

- what happens to the host while the virtual machine runs with 7 GB;
- how many virtual CPUs each of the manual’s two rules allows on this laptop;
- what assignment you’d choose, with the calculations;
- Abril installs with 2048 MB and, inside, `free -m` says the total is 1967. Is the virtual machine missing memory?

Decide on your own, without help: the check asks about each point.

## Takeaways

- The hypervisor lets the guest run directly on the real CPU. Privileged operations, like touching the disk or installing exception handlers, jump to the hypervisor, which emulates them.
- A virtual CPU is time on a real CPU, shared out by the hypervisor just as an operating system shares the CPU among programs.
- Every access by a guest program goes through two tables: the guest system’s table takes the page to a guest frame, and the hypervisor’s takes that frame to a real frame. The hypervisor’s table decides which real memory the guest can touch.
- The memory you give a virtual machine is taken from the host while it runs. Assign it with calculations, not with “the more, the better.”

> **Sources.** Base memory, its effects on the host, the example of 4 GB and 2048 MB and the two rules for CPUs come from the [VirtualBox 7.2 manual](https://www.virtualbox.org/manual/topics/create-vm.html) by Oracle (sections “Creating a New Virtual Machine,” with its warning about base memory, and “Processor Tab”), which we only link to: what’s here is our own summary, not a quotation. The requirements for an installation with no desktop come from the [Debian GNU/Linux Installation Guide](https://www.debian.org/releases/stable/amd64/ch03s04.en.html), §3.4, by the Debian installer team, licensed under the GPL 2, which we only link to. What each command shows comes from its man page: [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html), [free(1)](https://man7.org/linux/man-pages/man1/free.1.html), [systemd-detect-virt(1)](https://man7.org/linux/man-pages/man1/systemd-detect-virt.1.html) and, for MemTotal, [proc_meminfo(5)](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html), which we only link to. We shortened the man pages; Abril’s case is our own.
