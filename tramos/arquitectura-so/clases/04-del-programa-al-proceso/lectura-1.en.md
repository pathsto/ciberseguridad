---
original: 96d98787e5d5
---
# One program, two processes

In the video, the Apollo computer had more jobs than it could handle at once, and its software chose which ones went on. Your computer does something similar all the time: it has a few CPUs and dozens of open programs. To share the CPUs out, the operating system needs to know what each running thing is.

## Program and process

A **program** is a file: instructions and some data stored on disk, which do nothing while they sit there. A **process** is a program in execution. Here’s the analogy Andrew Tanenbaum proposes: the recipe for a cake is the program, the cook is the CPU, the ingredients are the inputs, and the process is the activity of reading the recipe, fetching the ingredients and baking.

That’s why the same program can give rise to several processes: if you open the same calculator twice, there’s one file on disk and two processes.

## What a process has

To describe a process at a given moment, you take an inventory of what it reads or changes while it runs:

- **Its memory**, the **address space**: the program’s instructions, its fixed data, the **heap**, where it asks for memory while it runs, and the **stack**, with local variables and the return addresses of functions.
- **Its registers**: among them the program counter, which says which instruction comes next, and the stack pointer.
- **Its open files**: on Unix-like systems, every process starts with three, standard input, standard output and standard error, which let it read from the keyboard and write to the screen.

On top of that, the operating system gives it a number that identifies it while it exists, the **process ID** (**PID**). The kernel uses a counter that goes up with each new process; when it reaches a limit, it starts over and looks for numbers no process is using.

## From disk to CPU

To turn a program into a process, the operating system:

1. Brings the instructions and the fixed data from disk into memory. Current systems don’t load everything up front: they bring in each page when it’s used. If it isn’t there yet, there’s a **page fault** and the operating system gets it from the disk.
2. Sets aside the stack and puts on it the arguments the program was called with.
3. Sets aside a first heap, a small one.
4. Opens the three standard files.
5. Jumps to the program’s first instruction. From there on, the process runs.

## A worked example

Here’s a fictional case, with the decimal model from class 3: pages of 10, the first digit of a virtual address is the page, physical memory has 30 frames, from 00 to 29, and the physical address is frame × 10 + offset. No virtual machine: one table per process.

On disk there’s a program, `counter`, that takes up three pages: page 0 with the instructions, page 1 with the data and page 2 with the stack. You run it twice. The operating system creates two processes, with PIDs 2301 and 2302, and builds a table for each:

| Page of `counter` | What it holds | Process 2301 | Process 2302 |
| --- | --- | --- | --- |
| 0 | instructions | frame 12, read and execute | frame 12, read and execute |
| 1 | data | frame 05, read and write | frame 08, read and write |
| 2 | stack | frame 17, read and write | frame 21, read and write |

Both processes keep their count at virtual address 15. Let’s follow that address in each:

1. Address 15 is on page 1, with offset 5.
2. In process 2301, page 1 is in frame 05: the physical address is $5 \times 10 + 5 = 55$, that is, 055.
3. In process 2302, page 1 is in frame 08: the physical address is $8 \times 10 + 5 = 85$, that is, 085.

The same virtual address, two places in memory. When 2301 adds 1 to its count, it writes to 055; 2302 reads 085, which didn’t change.

Now the instructions. Both look for their first instruction at virtual address 03: page 0, offset 3. Both tables put page 0 in frame 12, so both read physical address 123. It’s the same idea as in the review: two tables can lead to the same frame. Here that’s useful, because the program’s instructions don’t change while it runs, and storing them only once saves memory. That’s why page 0 has permission to read and execute, but not to write.

| | The same in both? | Why |
| --- | --- | --- |
| The `counter` file on disk | Yes | There’s only one program |
| The PID | No | Each process has its own |
| The frame for the instructions | Yes, frame 12 | The instructions don’t change: they’re shared, without write permission |
| The frames for the data and the stack | No | Each process writes its own |
| The registers | No | Each process has its own program counter, even if it sometimes has the same value |
| The open files | No | Each one has its own, even if both have the screen open |

> **Sources.** The definition of a process, the cake analogy by Andrew Tanenbaum, and the fact that two runs of the same program use the same memory region for the code are adapted from [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043) in Spanish; the English article “Process (computing)” doesn’t have the analogy or the shared code. The PID and how the kernel assigns it are adapted from [Process identifier](https://en.wikipedia.org/w/index.php?title=Process_identifier&oldid=1361741948). Both are by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The inventory of a process (memory, registers and open files) and the steps to create one come from chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) by Remzi and Andrea Arpaci-Dusseau, §4.1 and §4.3, which we only link to (it has no open license) and summarize in our own words. Changes: we shortened and reordered the Wikipedia articles and translated the Spanish one; the `counter` program, its tables and the translations are our own.
