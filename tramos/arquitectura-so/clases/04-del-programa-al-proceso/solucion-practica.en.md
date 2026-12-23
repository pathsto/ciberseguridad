---
original: 470e6998a3ba
---
# Reference solution: two copies of your program

Compare with yours part by part. What matters is that each conclusion comes from evidence and that you say what it doesn’t show.

## 1. The definition in the book

- **Informal definition:** “a running program,” in the introduction to the chapter and again in §4.1. The book adds that the program on disk is a lifeless thing that waits, and that it’s the operating system that gets it running.
- **Machine state (§4.1):** the memory the process can address, its address space; the registers, with the program counter and the stack and frame pointers; and I/O information, such as open files.
- **Before `main()` (§4.3):** load the code and static data (on current systems, bit by bit, as they’re used), set aside the stack and put `argc` and `argv` on it, set aside a heap, set up input and output (on Unix, three open descriptors) and jump to `main()`.
- **States (§4.4, figure 4.2):** *running*, *ready* and *blocked*. From ready to running, *scheduled*; from running to ready, *descheduled*; from running to blocked, when it starts an input and output; from blocked to ready, when it finishes.
- **xv6’s `proc` (§4.5, figure 4.5):** the memory and its size, the kernel stack, the state, the PID, the parent, the open files, the current directory and the context, with the registers saved to stop and resume the process. The context is what the reading called saving the registers in the control block; the state and the PID, what `ps` shows in STAT and PID.
- **Comparison:** the book defines a process by what it does, a program that runs; the Wikipedia definition puts in the foreground what the system has to manage: a state and associated resources. Both say the same thing from different sides.

## 2. Two copies in your virtual machine

Your numbers will be different. What to expect:

| Question | Copy 1 and copy 2 | Why |
| --- | --- | --- |
| PID | Different | Each process has its own, and the kernel gives a new one to each process it creates |
| PPID | The same: your shell’s PID, the one `echo $$` showed | Your shell created both when you typed the command |
| STAT | `S` in both copies and both `sleep`s; `R+` in `ps`; `Ss` in your shell | Each copy waits for its `sleep` to finish, and each `sleep` waits for the time to pass: both are waiting for an event. `ps` is the one running when it takes the snapshot |
| Open files | 0, 1 and 2 in both, pointing to the same terminal (for example `/dev/tty1`, or `/dev/pts/0` if you logged in over SSH) | The three standard files. In our test, 255 also showed up, pointing to `espera.sh` itself. That’s our own observation, not something the manual states: bash(1) doesn’t say which number it uses to read a script, but it warns that redirections using descriptors greater than 9 may conflict with the ones the shell uses internally. Everything points to `bash` keeping it open to read the script |
| `VmRSS` and `Threads` | Similar, and 1 thread in each | Same program, same work |
| `/usr/bin/bash` in `maps` | It appears in both, with the same inode; the virtual addresses may or may not match (in our test they didn’t) | The inode says it’s the same file; the virtual addresses belong to each process |

- **What shows it’s the same program:** the `/usr/bin/bash` regions have the same device and the same inode in both copies, and `CMD` says the same thing.
- **What you can’t know:** whether `bash`’s instruction region is in the same physical frames. `maps` shows virtual addresses and the file, not frames. That the system can share them comes from the first reading, not from this output.
- **The `kill` of a `sleep`:** the “Terminated” that shows up in the terminal is printed by the copy of the script, which is the one that was waiting for that `sleep` and reports that a signal ended it (in our test, “Terminated sleep 600”). That copy goes on to the next line; since there isn’t one, it finishes with the status of its last command, 143, which is 128 plus 15, the number of the signal `kill` sends if you don’t ask for another one (SIGTERM). Your interactive shell may report afterward, on its own, that the job finished, with a line like “[1]- Exit 143 bash espera.sh.” The other copy and its `sleep` carry on as before, with the same PID: what happens to one process doesn’t happen to another of the same program.

What this evidence doesn’t show: how much physical memory the two copies take up together, or in what order the CPU ran them.

## 3. Traces with the simulator

**a.** `-P c3:i,c1 -L 3`: 9 ticks, CPU busy 6, 66.67 %.

| Tick | Process 0 | Process 1 |
| --- | --- | --- |
| 1 to 3 | RUN:cpu | READY |
| 4 | DONE | RUN:io |
| 5 to 7 | DONE | BLOCKED |
| 8 | DONE | RUN:io_done |
| 9 | DONE | RUN:cpu |

In ticks 5 to 7 the CPU goes unused: process 0 has already finished and there’s no other ready process.

`-P i,c1:c3 -L 3`: 6 ticks, CPU busy 6, 100 %.

| Tick | Process 0 | Process 1 |
| --- | --- | --- |
| 1 | RUN:io | READY |
| 2 to 4 | BLOCKED | RUN:cpu |
| 5 | RUN:io_done | DONE |
| 6 | RUN:cpu | DONE |

The same jobs take 6 ticks instead of 9: process 0’s input and output overlaps with process 1’s CPU.

**b.** `-P i,i:c4 -L 2`: 10 ticks, CPU busy 8, 80 %. Process 0 starts its first input and output in tick 1; process 1 runs in ticks 2 to 5, even though process 0 is ready from tick 4, because it isn’t taken off. Process 0 does `io_done` in tick 6 and its second input and output in tick 7; in ticks 8 and 9 it’s blocked and there’s nobody else: the CPU goes unused. `io_done` in tick 10.

**c.** `-P i,c2:i,c2 -L 3`: 10 ticks, CPU busy 8, 80 %. Process 0 starts in tick 1 and process 1 in tick 2; in ticks 3 and 4 both are blocked and the CPU goes unused. Process 0 does `io_done` in tick 5 and its two `cpu` in ticks 6 and 7; process 1, ready from tick 6, does `io_done` in tick 8 and its `cpu` in ticks 9 and 10. The simulator lets both inputs and outputs proceed at once: the IOs column shows 2 in ticks 3 and 4.

**Rule:** the one that does input and output should start. While it waits, the other uses the CPU; the other way around, the wait comes when there’s nobody left to make use of it.

## 4. Julián’s report

I wouldn’t sign it. The simulator’s numbers:

| How they run | Command | Backup finishes | Compression finishes | Total | CPU use |
| --- | --- | --- | --- | --- | --- |
| One after the other, backup first (Julián) | `-P i,i,i:c6 -L 3 -S SWITCH_ON_END` | tick 15 | tick 21 | 21 | 57.14 % |
| Compression first, with any rule | `-P c6:i,i,i -L 3` | tick 21 | tick 6 | 21 | 57.14 % |
| Mixed, default rules | `-P i,i,i:c6 -L 3` | tick 18 | tick 7 | 18 | 66.67 % |
| Mixed, the backup comes back right away | `-P i,i,i:c6 -L 3 -I IO_RUN_IMMEDIATE` | tick 15 | tick 9 | 15 | 80 % |

- Julián’s proposal is the slowest: while the backup waits for the disk, the CPU goes unused.
- Mixing them with the default rules already lowers the total, but the backup finishes later than on its own: after its first read, the compression holds the CPU for six ticks in a row and the other two reads don’t overlap with anything.
- What decides it isn’t whether they’re mixed, but what happens when a read finishes. With `-I IO_RUN_IMMEDIATE`, the backup gets the CPU back as soon as each read finishes and asks for the next one right away: neither job finishes later than with Julián’s proposal, and the total drops from 21 to 15.

**What I’d propose:** run them together and give the CPU to the backup as soon as each read finishes. **What the simulator doesn’t let you check:** the cost of the context switch, which is Julián’s argument: the simulator doesn’t count it. To know whether it matters, you’d have to measure both jobs on the real server, together and separately.

> **Sources.** The sections cited are from chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) by Remzi and Andrea Arpaci-Dusseau; the traces and numbers come from running [process-run.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/cpu-intro), by the same authors, with `-c -p`; we only link to both. The `maps` columns come from [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html); the warning about descriptors greater than 9, from the “Redirection” section of [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), and the status of 128 plus the signal number, from its “Exit Status” section; we only link to both pages. What to expect in part 2 was checked with the same script on a computer running Linux, not in the class 3 virtual machine. Julián’s case is our own.
