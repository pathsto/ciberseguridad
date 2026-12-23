---
original: fd0237615ad0
---
# A reference solution

Parts 1 to 3 depend on your computer: here is the reasoning your numbers have to support.

## 1. Your host, before installing

**CPU.** Calculate the two rules separately: half the threads and the physical cores. With two threads per core they give the same number; with one, they differ, and following both means taking the smaller one. For a server with no desktop, 1 or 2 virtual CPUs are enough to start with.

**Memory.** The calculation is “free memory with the usual things open minus the base memory,” and it has to leave the host something to work with. With 1 GB or 2 GB, Debian with no desktop meets what its guide recommends.

**The image.** VirtualBox runs the guest’s instructions directly on the real CPU, so the guest has to be written for that CPU: its manual says that on an Arm host you have to use an Arm system. And on Arm, VirtualBox 7.2 only runs on macOS with an Apple processor and, as an experimental feature, on Windows 11: with Linux on Arm, part 2 goes on another computer.

## 2. Debian in VirtualBox

- `nproc` shows the number you chose, and changes when you change it with the machine powered off.
- The total in `free -m` comes out a little below the base memory: it doesn’t count some reserved areas or the kernel’s code.
- `systemd-detect-virt` answers `oracle`, the name it uses for VirtualBox: the guest can tell it’s in a virtual machine.
- `uname -m` shows `x86_64` on an amd64 image and `aarch64` on an arm64 one: the same architecture as the host.
- The host’s free memory: according to the VirtualBox manual, base memory isn’t available to the host while the machine runs, so you expected it to drop by about that much. If it dropped less, don’t treat that as a refutation based on one measurement: each tool counts “free” in its own way. Write down which column you looked at and repeat.

**What it doesn’t show.** That the guest sees 2 CPUs says nothing about how much real CPU time it gets.

> **Source for parts 1 and 2.** The two rules for CPUs, base memory and the need for an Arm system on an Arm host come from the [VirtualBox 7.2 manual](https://www.virtualbox.org/manual/) by Oracle (sections “Creating a New Virtual Machine,” “Processor Tab” and [“Arm Host Limitations”](https://www.virtualbox.org/manual/topics/installation.html#arm-host-limitations)), which we only link to. What Debian needs with no desktop comes from the [Debian GNU/Linux Installation Guide](https://www.debian.org/releases/stable/amd64/ch03s04.en.html), §3.4. What the commands show comes from [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html), [free(1)](https://man7.org/linux/man-pages/man1/free.1.html), [proc_meminfo(5)](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html) and [systemd-detect-virt(1)](https://man7.org/linux/man-pages/man1/systemd-detect-virt.1.html), which we only link to. The reasoning is our own.

## 3. What gets virtualized

According to the text: a virtual machine uses its own kernel, boots a complete operating system, carries the app, its libraries and the whole system, and is separated by the hardware boundary the hypervisor creates, which is the stronger separation. A container is a process: it uses the host’s kernel, shared with the other containers, doesn’t boot any system (which is why it starts in about a second), carries the app and the files it needs, and is separated by the kernel it shares.

On macOS and Windows, Docker Desktop runs Linux containers inside a small Linux virtual machine: a Linux container needs a Linux kernel to share, and the macOS or Windows kernel isn’t one.

`uname -r` inside shows Debian’s kernel, different from the host’s: the virtual machine booted its own.

> **Source.** [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/) by Docker, section “Containers versus virtual machines,” which we only link to; the table and the summary are our own.

## 4. From the guest program to real memory

| # | Access | Page → guest frame → guest physical → real frame | Result |
| --- | --- | --- | --- |
| 1 | J reads 03 | 0 → 3 → 33 → 21 | real 213 |
| 2 | J writes 17 | 1 → 7 → 77 → 18 | real 187 |
| 3 | J reads 22 | 2: on North’s disk | two faults, one at each level; when repeated, real 292 |
| 4 | J reads 41 | 4: unassigned | exception; North’s Linux decides |
| 5 | Q reads 05 | 0 → 1 → 15 → 00 | real 005 |
| 6 | Q reads 47 | 4 → 2 → 27 → 26 | real 267 |
| 7 | Q reads 57 | 5 → 3 → 37 → 18 | real 187 |
| 8 | Q reads 12 | 1: on South’s disk | guest page fault; South’s Linux handles it |

**Access 3, step by step.**

1. J’s page 2 is on North’s disk: a guest page fault. North’s Linux handles it.
2. North’s Linux reads the page from its disk. That disk is a file on the host, so the read jumps to the hypervisor.
3. North’s Linux copies it into its free guest frame, 5. But the hypervisor’s table says guest frame 5 is on the host’s disk: now there’s a fault for the hypervisor. The hypervisor gives it real frame 29, and its table now says “5 → real frame 29.” North’s Linux doesn’t find out.
4. North’s Linux writes “page 2 → guest frame 5” in J’s table and the instruction is repeated: 22 goes to guest physical 52 and to real $29 \times 10 + 2 = 292$.

A detail in step 3: the hypervisor may not know that North’s Linux is going to overwrite all of frame 5, so it may waste time bringing in from the disk contents that nobody will read. This case isn’t one of the examples in the book in the bibliography, which gives the idle loop and pages zeroed twice: it’s our own case of the same idea, the **information gap**. The hypervisor knows little about what the guest system is doing. We say “may not know” because the hypervisor itself emulates the disk read in step 2: if that read writes straight into frame 5, the hypervisor could notice.

**The host report: I wouldn’t sign it.** Accesses 2 and 7 go to the same real address, 187: what J writes to its 17, Q reads from its 57. There’s nothing odd about J’s and Q’s tables; the problem is in the hypervisor’s tables. South’s puts its guest frame 3 in real frame 18, and North’s puts its guest frame 7 there. Each machine having its own Linux and its own tables isn’t enough: what decides which real memory each one shares is the hypervisor’s table. You had to compare the real frame columns.

**The correction.** Give South’s guest frame 3 a free real frame that doesn’t appear in any other table: 05, the one still free after access 3 used 29. **The test:** translate Q’s 57 again, which now goes to 057, and J’s 17, which still goes to 187, and check that a write by J to its 17 doesn’t change what Q reads from its 57.

**What it doesn’t show.** The tables show which real memory each virtual machine can name. They don’t show whether the hypervisor has bugs: escaping from a virtual machine by exploiting a flaw in the hypervisor or its virtual hardware is a known class of attack.

> **Sources.** The information gap comes from appendix B, “Virtual Machine Monitors,” of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf) by Remzi and Andrea Arpaci-Dusseau, which we only link to. Virtual machine escape comes from [Hipervisor](https://es.wikipedia.org/w/index.php?title=Hipervisor&oldid=176741053) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The tables, traces and summaries are our own, and so is the frame 5 case.
