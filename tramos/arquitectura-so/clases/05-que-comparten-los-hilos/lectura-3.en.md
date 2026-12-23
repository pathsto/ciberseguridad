---
original: 56063384c35d
---
# The threads on your Linux

In the practice exercise you’ll look at the threads of a program of your own in the virtual machine from class 3. This block gives you the tools and a case to decide on your own.

## One PID, several thread identifiers

On Linux, all the threads of a process have the same PID, but each one has its own **thread ID** (TID). In a single-threaded process, the TID equals the PID. In a process with several, the first thread, the one that started the program, has a TID equal to the PID; the ones it creates afterward get new TIDs.

A C program creates a thread with `pthread_create`, which tells it which function to run. After creating it, there’s no knowing which goes next, the one that created it or the new one. With `pthread_join`, one thread waits for another to finish. If the program ends, because a thread calls `exit` or because the main thread returns from `main`, all its threads end.

## Looking with ps -L

With `-L`, `ps` shows one row per thread instead of one per process:

```sh
ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
```

- `LWP`: the thread’s identifier. The name comes from *light weight process*.
- `NLWP`: how many threads the process has.
- In `STAT`, the `l` after the state letter marks a process with several threads.

The other columns are the ones from class 4.

## Looking in /proc

- In `/proc/<PID>/status`, the `Threads` line says how many threads the process has, and `Tgid`, the thread group identifier, which is the PID.
- `/proc/<PID>/task/` has one folder per thread, named with the TID. Inside are the same files as in `/proc/<PID>`. What all the process’s threads share looks the same in every folder; what belongs to each thread can differ, like the state in its `status`.

## A case to decide

Here’s a fictional case. Ana logs into her Debian virtual machine and compiles a program of her own, `threads`. The program creates two threads, A and B. Each one adds 1000 times into a global variable, `total`, and keeps its own count in a local variable, `mine`; then it shows the virtual address of the two variables and waits 600 seconds. Ana runs it in the background, with `./threads 1000 600 &`, and the program shows:

```text
PID 941
A: &total=0x55d1c3a4c010 &mine=0x7f3a2b7fee3c mine=1000
B: &total=0x55d1c3a4c010 &mine=0x7f3a2affde3c mine=1000
```

Right away she runs `ps`:

```text
    PID    PPID     LWP NLWP STAT   RSS CMD
    920     905     920    1 Ss    5104 -bash
    941     920     941    3 Sl    1480 ./threads 1000 600
    941     920     943    3 Sl    1480 ./threads 1000 600
    941     920     944    3 Sl    1480 ./threads 1000 600
    946     920     946    1 R+    4300 ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
```

On paper, without reading on, write down:

- how many processes and how many threads `threads` has, and which row is the thread that started the program;
- what the two lines for A and B say about what the threads share and what each one has;
- whether you can add up the three `RSS` rows and say the program takes up 4440 KiB of physical memory;
- whether you expect `/proc/941/task/943/maps` and `/proc/941/task/944/maps` to show the same thing or something different.

Decide it alone, without help: the check asks about these points.

## To take away

- A thread is a line of execution inside a process: it has its program counter, its registers and its stack, and it shares with the other threads the instructions, the global data, the heap and the open files.
- The threads of a process translate with the same page table: a global variable is the same for all of them, and there are no permissions that separate them from each other.
- An addition to a shared variable is several instructions. If the system switches threads in the middle, an addition can be lost, and the result changes from one run to the next: it’s a race condition.
- On Linux, `ps -L` and `/proc/<PID>/task` show each process’s threads, with the same PID and a thread identifier for each one.

> **Sources.** The TID, how it relates to the PID and the first thread’s TID come from the [gettid(2)](https://man7.org/linux/man-pages/man2/gettid.2.html) man page, “Description” and “Notes” sections; `pthread_create`, `pthread_join`, the fact that there’s no knowing which thread goes next and that `exit` or returning from `main` ends all threads, from [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), “Description” and “Notes” sections. The `ps` options and columns come from [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), “Thread display,” “Process state codes” and “Standard format specifiers” sections; `Threads` and `Tgid`, from [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html), and the `task` folder, from [proc_pid_task(5)](https://man7.org/linux/man-pages/man5/proc_pid_task.5.html). We only link to all of them and summarize them in our own words. Ana’s case, her program and its outputs are our own.
