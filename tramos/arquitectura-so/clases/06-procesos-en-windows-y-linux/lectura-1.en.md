---
original: ad94b0f3db0c
---
# A process for Windows, a process for Linux

## Two listings of the same program

Fictional case. The hardware store from the opening question uses `copias`, a program made for this class that backs up the shop’s files every night. It has three threads: the main one, which hands out the work, one that copies and another that compresses. It runs in the Debian virtual machine and, compiled for Windows, on the front-counter computer. On both, a nightly script launches it: `noche.sh` on Linux, which runs `bash` with PID 1302, and `noche.cmd` on Windows, which runs `cmd.exe` with PID 5904.

One night, while it’s copying, someone looks at both systems. On Linux, with the `ps -L` from class 5:

```text
$ ps -L -o pid,ppid,lwp,nlwp,stat,cmd -C copias
    PID    PPID     LWP NLWP STAT CMD
   1310    1302    1310    3 Sl   ./copias
   1310    1302    1312    3 Sl   ./copias
   1310    1302    1313    3 Sl   ./copias
```

On Windows, in PowerShell, with two commands: the first asks the `Win32_Process` class for the process’s data and the second asks `Get-Process` for the list of threads.

```text
PS> Get-CimInstance Win32_Process -Filter "Name='copias.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name

ProcessId ParentProcessId ThreadCount HandleCount Name
--------- --------------- ----------- ----------- ----
     6248            5904           3          97 copias.exe

PS> (Get-Process -Id 6248).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
6252        Wait
7016        Wait
3480     Running
```

Three rows in one listing, one in the other. Is it the same program built another way, or does each system call something different a “process”? To answer, you need to know what each system says.

## What a process is for Windows

The Windows documentation separates the two things clearly. A **process** brings together the resources needed to run a program: a virtual address space, executable code, open *handles* to system objects, a security context, a unique process identifier, environment variables, a priority class, minimum and maximum working set sizes, and **at least one thread**. Every process starts with a single thread, the **primary thread**, and any of its threads can create others.

A **thread** is what the system schedules for execution: what runs is the thread, not the process. All the threads of a process share its address space and its resources. Each thread also has its exception handlers, its priority, its local storage, a unique thread identifier and its **context**: its registers, a kernel-mode stack and a user stack inside the process’s address space.

It’s the same split as in class 5: the registers and the stack belong to each thread; the memory and what’s open, to the process. A **handle** is how a process uses a system object: a file, but also a thread, another process or an event. Each handle is an entry in a table the system keeps, and `HandleCount` says how many the process has open.

## What a process is for Linux

The Linux kernel tells the story another way, though it ends up in the same place. A thread is created with the `clone` call and an option, `CLONE_THREAD`, that puts it in the **thread group** of its creator. All the threads in a group share one PID, which inside the kernel is called the **TGID** (thread group identifier), and `getpid` returns that number. Each thread also has its **TID**, unique in the whole system, which in `ps` is the `LWP` column. The first thread in the group has a TID equal to the PID.

That’s why the `clone` man page calls the threads in a group “processes,” and `ps` without `-L` shows just one: what makes a process, for the tools and for whoever uses the system, is sharing the PID.

| | Windows | Linux |
| --- | --- | --- |
| Identifies the process | `ProcessId`, the PID | The PID, which is the TGID of the thread group |
| Identifies each thread | A thread identifier unique in the system | The TID (`LWP` in `ps`); the first thread’s equals the PID |
| How many threads it has | `ThreadCount` | `NLWP` in `ps`, `Threads` in `/proc/<PID>/status` |
| What it has open | Handles to system objects (`HandleCount`) | File descriptors (`/proc/<PID>/fd`) |
| Who created it | `ParentProcessId` | `PPID` |

```mermaid
flowchart TB
  accTitle: The same program on Windows and on Linux
  accDescr: On Windows, process 6248 has the address space and the handles, and its three threads, 6252, 7016 and 3480, share them. On Linux, thread group 1310 has the address space and the descriptors, and its three threads, 1310, 1312 and 1313, share them.
  W[Windows: process 6248, with address space and handles]
  W1[Thread 6252] --> W
  W2[Thread 7016] --> W
  W3[Thread 3480] --> W
  L[Linux: thread group 1310, with address space and descriptors]
  L1[Thread 1310] --> L
  L2[Thread 1312] --> L
  L3[Thread 1313] --> L
```

## A worked case: the two listings of `copias`

1. **Linux.** The three rows have the same PID, 1310, and `NLWP` says 3: it’s **one process with three threads**. The thread with `LWP` 1310 is the main one, because its TID equals the PID; 1312 and 1313 are the ones it created later.
2. **Windows.** There’s a single row, `ProcessId` 6248, with `ThreadCount` 3, and the `Get-Process` list shows three thread identifiers: it’s also **one process with three threads**.
3. **Which is the main thread on Windows?** None of the three is numbered 6248. The Windows documentation gives each thread its own identifier and doesn’t say the main thread’s has anything to do with the process’s. With this list alone, there’s no way to tell which one it is.
4. **The parent.** `PPID` 1302 and `ParentProcessId` 5904 say the same thing on both systems: who created the process, the `bash` of `noche.sh` and the `cmd.exe` of `noche.cmd`.
5. **What doesn’t compare.** The 97 handles aren’t 97 files: a handle can be a file, a thread or an event. To compare with Linux you’d have to look at what each one is.

The difference in rows comes from the tools: `ps -L` shows one row per thread and `Win32_Process`, one per process. The program is the same and built the same way on both systems: one process, three threads, one address space they share.

> **Sources.** What a process has and what a thread has on Windows, the primary thread and the fact that threads share the address space are adapted from [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads); that the process identifier and the thread identifier are unique in the system, from [Process Handles and Identifiers](https://learn.microsoft.com/en-us/windows/win32/procthread/process-handles-and-identifiers) and [Thread Handles and Identifiers](https://learn.microsoft.com/en-us/windows/win32/procthread/thread-handles-and-identifiers); what `ProcessId`, `ParentProcessId`, `ThreadCount` and `HandleCount` are, and that each handle is an entry in a table, from the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process); that there are handles to files, processes, threads and events, among others, from the list in [Inheritance](https://learn.microsoft.com/en-us/windows/win32/procthread/inheritance). All are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: trimming and reordering. The thread group, the TGID and the fact that `getpid` returns it come from the description of `CLONE_THREAD` in the [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html) man page, and the first thread’s TID, from [gettid(2)](https://man7.org/linux/man-pages/man2/gettid.2.html), “Description” section; we only link to both and summarize them in our own words. The `copias` program, the scripts, the listings, the table and the diagram are our own.
