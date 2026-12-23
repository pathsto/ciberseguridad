---
original: 611af404acd0
---
# Your virtual machine, from start to finish

**Help allowed: documentation** in parts 1 to 3: the VirtualBox and Debian manuals, Docker’s text and the man pages. In part 4, **no help**: paper, pencil and the rules from this class. Everything is free and needs no account: the VirtualBox base package (GPL 3 license, without the “Extension Pack”) and Debian are downloaded from their websites.

**Before checking**, write down what you expect: what a command shows, which real address comes out, who handles a fault. **Afterward**, compare and explain the difference. End each part with something your evidence shows and something it doesn’t. What you do in parts 1 and 2 is the start of the log for this stage’s server: keep it.

## 1. Your host, before installing (25 min)

1. Write down these details of your computer: operating system, CPU architecture (x86_64, also called amd64, or Arm64), physical cores, threads (logical processors), total memory, free memory with what you normally have open, and free disk space. Where to look: on Linux, `lscpu` (the lines “Architecture,” “CPU(s),” “Core(s) per socket” and “Thread(s) per core”), `free -h` and `df -h ~`. On macOS, the Apple menu, “About This Mac,” and in Terminal `uname -m` and `sysctl -n hw.physicalcpu hw.logicalcpu hw.memsize`. On Windows, Task Manager, “Performance” tab, under CPU and Memory. Save the output or a screenshot.
2. With the two rules in the VirtualBox manual, calculate the maximum number of virtual CPUs. If they give different numbers, explain why and which one you follow.
3. With your free memory and what Debian needs with no desktop, decide on the base memory and write down how much the host has left while the virtual machine runs.
4. Choose the Debian image: amd64 if your CPU is x86_64, arm64 if it’s Arm64. Use what you learned in the first reading to explain why the other one doesn’t work in VirtualBox. Note: according to “Host and Guest Combinations” in the manual, on Arm VirtualBox 7.2 only runs on macOS with an Apple processor and, as an experimental feature, on Windows 11; it doesn’t run on Linux on Arm, so you’ll do part 2 on another computer. Also, the manual’s table of guest operating systems goes up to Debian 12: Debian 13 isn’t listed, so write down any differences you find when you install it.
5. **Before installing**, write down what you expect `nproc`, the total in `free -m` and `systemd-detect-virt` to show inside the virtual machine.

**To pick up later:** keep together the host details, the calculations, the assignment you chose and the three predictions.

## 2. Debian in VirtualBox (65 min)

1. Install VirtualBox from [virtualbox.org](https://www.virtualbox.org/wiki/Downloads). Download the network installation image (*netinst*) for your architecture from [debian.org](https://www.debian.org/distrib/netinst); the installation needs a connection.
2. Create the virtual machine with the CPU and memory you decided on and a disk of at least 4 GB, following “Creating a New Virtual Machine” in the [VirtualBox manual](https://www.virtualbox.org/manual/topics/create-vm.html) if you need to. If it warns that hardware virtualization isn’t available, write down the message: it’s usually turned on in the firmware (UEFI or BIOS).
3. Install Debian without a desktop environment. Write down every decision: machine name, user, partitions, software selected.
4. Once inside, run `nproc`, `free -m`, `systemd-detect-virt` and `uname -m`, and copy the output. Compare it with your predictions from part 1. In particular, explain the difference between the total in `free -m` and the base memory you assigned.
5. On the host, look at the free memory with the virtual machine off and on, with the same things open. **Before** you do, write down how much you expect it to drop.
6. Shut down the virtual machine (`sudo poweroff` or `systemctl poweroff`). In “Settings,” “System,” change the number of CPUs. **Before starting it**, write down what `nproc` will show. Check it, and then set it back to what you decided.

If your computer can’t run a virtual machine, do this part on another one you have access to, and meanwhile go on with parts 3 and 4.

**To pick up later:** leave the virtual machine powered off and keep the output, the screenshots and the installation log.

## 3. What gets virtualized (30 min)

Containers are covered in class 10. **Before reading**, write down what you think a container has of its own and what it shares with the host.

1. Read “Containers versus virtual machines” in [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/) by Docker.
2. Make a table with two rows, virtual machine and container, and five columns: which kernel it uses, what it boots when it starts, what it carries inside, what separates it from the others, and which separation is stronger, according to the text.
3. According to the text, where does Docker Desktop run Linux containers on macOS and Windows? Explain why with what you saw in this class.
4. Does your virtual machine use your host’s kernel or its own? **Before checking**, write down what you expect. Run `uname -r` inside and, if your host is Linux or macOS, on the host too. If it’s Windows, the output from inside is enough: the Windows kernel isn’t Linux, so the virtual machine can’t be using the host’s.

**To pick up later:** keep the table, the answer about Docker Desktop and the two `uname -r` outputs.

## 4. From the guest program to real memory (40 min)

On paper, with the class model: pages of 10, the first digit is the page, and the host’s real memory has 30 frames, 00 to 29. Two fictional virtual machines run on the host. North is the one from the reading, with 10 guest frames (0 to 9), and its program J. South is smaller: 5 guest frames (0 to 4), and program Q runs in it.

The programs’ tables, built by each guest system:

- **J** (North’s Linux): page 0 → guest frame 3; 1 → guest frame 7; 2 → on North’s disk; 3 to 9 unassigned.
- **Q** (South’s Linux): page 0 → guest frame 1; 1 → on South’s disk; 4 → guest frame 2; 5 → guest frame 3; the rest unassigned.

The hypervisor’s tables, guest frame → real frame:

- **North** (the one from the reading): 0 → 04; 1 → 09; 2 → 13; 3 → 21; 4 → 02; 5 → on the host’s disk; 6 → 16; 7 → 18; 8 → 27; 9 → 12.
- **South**: 0 → 25; 1 → 00; 2 → 26; 3 → 18; 4 → 07.

North’s guest frame 5 is free: the program that used it has ended. If North’s Linux needs a guest frame, it uses that one. Real frames 29 and 05 are free: if the hypervisor needs one, it uses 29 first.

1. Before translating, mark which accesses you think end in a fault or an exception, and who handles it: the guest system or the hypervisor.
2. For each access, write down the page, the guest frame, the guest physical address, the real frame and the real address, or who handles the fault. If the fault is resolved, write down what the tables look like and the real address when the instruction is repeated. For access 8, it’s enough to say who handles it.

   The accesses: (1) J reads 03; (2) J writes to 17; (3) J reads 22; (4) J reads 41; (5) Q reads 05; (6) Q reads 47; (7) Q reads 57; (8) Q reads 12.

3. Compare accesses 2 and 7.

**The host report.** The host’s administrator wrote: “North and South are isolated: each has its own Linux and its own page tables, so nothing a program in South does can touch North’s memory.” Decide whether you’d sign it. Hand in your decision with the evidence from the tables, the correction you’d make and the test that shows the difference.

**To pick up later:** keep the translation table and your verdict before you open the solution.
