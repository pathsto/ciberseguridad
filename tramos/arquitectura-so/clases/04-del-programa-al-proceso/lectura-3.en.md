---
original: 0418bb5313b5
---
# The processes on your Linux

In the practice exercise you’ll look at real processes in the virtual machine from class 3. This block gives you the tools and a case to decide on your own.

## Who creates whom

Every process, except the first ones the system starts, is created by another process, its **parent**. When you type a command in the terminal, the **shell**, the program that reads what you type (on Debian, `bash`), asks the operating system for a new process for that command. On Unix-like systems, a process creates another with the `fork` system call, which makes a child almost identical to the parent; the child can then swap its program for another one.

In a `bash` script, the special variable `$$` holds the PID of the shell running it, and the variable `PPID`, the PID of its parent.

## Looking with ps

`ps` shows a snapshot of the processes at the moment it runs. With no selection options, it shows the ones that belong to your user and are associated with your terminal. With `-o` you choose the columns:

```sh
ps -o pid,ppid,stat,rss,cmd
```

- `PID` and `PPID`: the identifier of the process and that of its parent.
- `STAT`: the state.
- `RSS`: the resident set size, in KiB: the physical memory the process uses that isn’t on disk.
- `CMD`: the command with its arguments.

The first letter of `STAT` is the state. These are the ones you’ll see most, put in our own words from the `ps` man page:

| Letter | What it means |
| --- | --- |
| `R` | The process is running, or it’s in the queue of those that can run: it lumps running and ready together |
| `S` | It sleeps until something it’s waiting for happens, and a signal can wake it earlier |
| `D` | It sleeps and ignores signals until what it’s waiting for is over, which is usually input and output |
| `T` | A signal from the shell’s job control stopped it, like the one Ctrl+Z sends |
| `Z` | It has already finished, but its parent hasn’t collected the result yet: it’s a zombie process |

The letters after it add details: `s` marks a session leader, like the shell you logged in with, and `+` marks a process in the group that has the terminal in the foreground.

## Looking in /proc

Linux shows each process as a folder, `/proc/<PID>`. Three files are useful to you:

- `/proc/<PID>/status`: among other lines, `Name`, `State`, `Pid`, `PPid`, `VmRSS` (the resident memory) and `Threads`.
- `/proc/<PID>/fd/`: one entry for each open file, named with the number of its descriptor; each one is a link to the actual file.
- `/proc/<PID>/maps`: the process’s memory regions, one per line, with their virtual addresses, their permissions (`r` read, `w` write, `x` execute, and `p` if it’s private) and the file they come from, if they come from one.

## A case to decide

Here’s a fictional case. Iván logs into his Debian virtual machine, which has a single CPU, and writes this script, `espera.sh` (“wait” in Spanish):

```sh
#!/bin/bash
echo "Copy with PID $$; my parent is $PPID"
sleep 600
```

He runs it twice in the background, with `bash espera.sh &` and again `bash espera.sh &`, and right away runs `ps`:

```text
    PID    PPID STAT   RSS CMD
    812     790 Ss    5120 -bash
    845     812 S     3640 bash espera.sh
    846     845 S     1792 sleep 600
    848     812 S     3652 bash espera.sh
    849     848 S     1788 sleep 600
    851     812 R+    4210 ps -o pid,ppid,stat,rss,cmd
```

On paper, before reading on, write down:

- who the parent of each `bash espera.sh` and of each `sleep 600` is, and what each copy of the script did for its `sleep` to exist;
- what each copy showed in the `echo` line;
- why almost all of them are in `S` and only one is in `R`;
- whether you can add up 3640 and 3652 and say that the two copies of `bash` take up, together, 7292 KiB of physical memory.

Decide on your own, without help: the check asks about these points.

## Takeaways

- A program is a file; a process is that program in execution, with its PID, its registers, its address space and its open files. Two processes of the same program don’t share their data, even if they use the same virtual addresses.
- With one CPU, one process runs at a time. The operating system takes turns among them: the scheduler moves them between ready and running, and a process waiting for input and output stays blocked until it finishes.
- To take a process off the CPU and resume it, the system saves its registers in the process control block and loads them again when its turn comes.
- On Linux, `ps` and `/proc/<PID>` show each process’s PID, parent, state, memory and open files.

> **Sources.** That the shell asks for a new process for each command comes from chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) by Remzi and Andrea Arpaci-Dusseau, §4.2, which we only link to (it has no open license). Creation with `fork` is adapted from [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). `$$` and `PPID` come from the [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html) man page, sections “Special Parameters” and “Shell Variables,” which we only link to. The default selection of `ps`, its columns and the state codes come from [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html); the `/proc` files, from [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html), [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html) and [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html); we only link to all four pages. Changes: we summarize the man pages in our own words, without copying their text, and translated the Wikipedia article; Iván’s case, his script and the `ps` output are our own.
