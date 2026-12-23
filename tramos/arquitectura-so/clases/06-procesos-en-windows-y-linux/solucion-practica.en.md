---
original: 0b02d9933bf4
---
# Reference solution: two systems, one table

Compare with yours part by part. What matters is that each conclusion comes from evidence and that you say what it doesn’t show.

## 1. The table of contents and the documentation

**The table of contents** (chapter and section of *Windows Internals, Part 1*):

| Topic | Where |
| --- | --- |
| How a process is created | Chapter 3, “Creating a process” and “Flow of CreateProcess” |
| What happens when it ends | Chapter 3, “Terminating a process” |
| What’s inside a thread | Chapter 4, “Thread internals” |
| How to look at what a thread is doing | Chapter 4, “Examining thread activity” |
| The stacks | Chapter 5, “Stacks” |
| The working set | Chapter 5, “Working sets” |
| Address translation | Chapter 5, “Address translation” |

**About Processes and Threads**, with its equivalent on Linux according to classes 4 and 5:

| Windows | Linux |
| --- | --- |
| Process: virtual address space | The address space, with its page table (classes 2 and 4) |
| Executable code | The program’s instructions (class 4) |
| Open handles to system objects | The file descriptors in `/proc/<PID>/fd`, similar but not the same (class 4) |
| Security context | Not covered yet |
| Process identifier | The PID |
| Environment variables | Not covered yet |
| Priority class | Not covered yet |
| Minimum and maximum working set size | Not covered yet; the resident set is the `RSS` |
| At least one thread | A thread group with at least one (class 5) |
| Thread: exception handlers | Not covered yet |
| Thread priority | Not covered yet |
| Thread local storage | Each thread’s local storage, on its stack (figure 26.1 of the book, class 5) |
| Thread identifier | The TID |
| Context: registers, kernel stack, environment block, user stack | Each thread’s registers and stack (class 5); the kernel stack and the environment block, not yet |

**Terminating a Process** (section “How Processes are Terminated”): a thread calls `ExitProcess`; the last thread ends; a thread calls `TerminateProcess`; in a console process, Ctrl+C or Ctrl+Break; the system shuts down or the user logs off. At the top of the page: the system doesn’t end the process’s children. **Terminating a Thread**: if the thread is the only active one in the process, the process ends.

**pthread_exit(3)**, “Description” section: after the last thread of a process ends, the process ends as if it called `exit` with status 0. It’s the same rule.

## 2. Processes on your Linux

Your numbers will be different. What to expect:

| Row | Where | What to expect |
| --- | --- | --- |
| Process identifier | `PID` in `ps`, `Tgid` and `Pid` in `status` | The same number in the three rows of `ps -L` and in `Tgid` |
| Thread identifiers | `LWP` in `ps -L`, the folders in `/proc/<PID>/task` | Three different numbers |
| Which is the main thread | The `LWP` equal to the PID | The one that started the program and runs `main` |
| How many threads | `NLWP` and `Threads` | 3: the main one, A and B |
| Parent, while it lives | `PPID`, `PPid` | Your shell |
| Parent, after it ends | `PPID` of the orphan | 1 or the PID of a *subreaper* |
| What it has open | `/proc/<PID>/fd` | Few descriptors: at least 0, 1 and 2, the terminal |
| Physical memory | `RSS`, `VmRSS` | The same number in the three rows of `ps -L` and in `VmRSS`: it belongs to the process |

**The orphan.** The `sleep` kept running after its `bash` ended, and its `PPID` stopped being the parent’s: it became 1 or that of a *subreaper*, a process that asked to adopt the orphans of its descendants. The `_exit(2)` page says so: the children of a process that ends are inherited by `init` or by the nearest *subreaper*. What the output doesn’t show is what would happen with another kind of parent, like a shell that controls the terminal: when a terminal closes, its foreground processes receive `SIGHUP`.

**The `exec`.** The number the `bash` showed and the PID of `sleep 601` are the same, and its `PPID` is your shell: `execve` replaced the program without creating another process, and the PID isn’t among the attributes that aren’t kept. There was no orphan, because the process’s parent never ended.

## 3. A Windows listing

With the listing for option B:

- **Process:** 9412, `PING.EXE`. **Threads:** 3, with identifiers 9416, 2196 and 7720. **Main thread:** the output isn’t enough to tell; no thread identifier has anything to do with 9412, and the documentation doesn’t relate them.
- **Parent:** `ParentProcessId` 8836, the `cmd.exe` from the first command. `Get-Process -Id 8836` doesn’t find it: that `cmd.exe` ended as soon as it opened `ping`, and `ping` kept going. Windows didn’t end it, and `ParentProcessId` kept the 8836.
- **If a process with number 8836 had shown up**, it wouldn’t be the parent just for having that number: identifiers are reused. You’d have to compare its `CreationDate` with that of `ping`, as the `Win32_Process` documentation suggests; if it was created later, it didn’t create it.
- **What it has open:** 78 handles. **Memory:** 4180 KiB of working set.

The comparison:

| Row | Classification | Why |
| --- | --- | --- |
| Process identifier | The same under another name | PID and `ProcessId` identify the process while it lives |
| Thread identifiers | The same under another name | The TID and each thread’s `Id` are unique in the system |
| Which is the main thread | Different | On Linux its TID equals the PID; on Windows there’s no documented rule |
| How many threads | The same under another name | `NLWP` and `ThreadCount` |
| Parent, while it lives | The same under another name | `PPID` and `ParentProcessId` |
| Parent, after it ends | Different | Linux gives it a new parent; Windows keeps the number of the one that created it |
| What it has open | Similar but not directly comparable | A handle can be a file, a thread, an event or another object; a descriptor is an open file, a pipe or something used as a file |
| Physical memory | Similar but not directly comparable | Both count the process’s physical pages, also the shared ones, and each system has its own libraries |

## 4. Marta’s report

- **“Three processes, 6648 KiB”: I wouldn’t sign it.** The three rows of `ps -L` have the same PID and `NLWP` 3: it’s one process with three threads, as on Windows. The `RSS` repeats in each row because it belongs to the process, as you saw with `threads` in part 2: the physical memory is 2216 KiB, and even that number counts pages shared with other processes. Nor is there evidence that it’s heavier than on Windows: the Windows working set in the third reading was 5832 KiB, and not even that comparison is enough, because each system counts its own libraries. What I’d sign: “On Linux, `copias` is one process with three threads and uses up to 2216 KiB of physical memory; I didn’t compare its private memory with that on Windows.”
- **“The parent that didn’t exist shows an injection”: I wouldn’t sign it.** That `ParentProcessId` says 5904 and that 5904 doesn’t exist is what you’d expect: `noche.cmd` ends every night as soon as it launches `copias.exe`, Windows doesn’t end the child and `ParentProcessId` keeps the number of the one that created it. That once 5904 was `notepad` is also expected: identifiers are reused, as in option B of part 3. To suspect something odd, you’d first have to compare the `CreationDate` of the `notepad` with that of `copias.exe`, and even then a parent that doesn’t match doesn’t prove an injection. What I’d sign: “The antivirus warning comes from a `ParentProcessId` that points to a parent that already ended, as happens every night with `noche.cmd`; it isn’t evidence of an injection.” **It can’t be checked from the virtual machine** what the antivirus saw or when each process was created that morning: that would take Windows and its logs.
- **“`exec ./copias`, no orphan”: I’d sign it, with a clarification.** With `exec`, `copias` becomes the same process as `noche.sh`, with its PID, like `sleep 601` in part 2: no child is created, so none is left orphaned. The clarification: its parent will be whatever launched `noche.sh`, and for that process the “script” doesn’t end until `copias` ends. What the program that launches the nightly backups does with that can’t be checked without knowing which one it is.

> **Sources.** The sections of the table of contents come from the [Windows Internals, Part 1](https://www.microsoftpressstore.com/store/windows-internals-part-1-system-architecture-processes-9780735684188) page at Microsoft Press, which we only link to. The lists of what a process and a thread have, and what ends a process or a thread, come from [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads), [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process) and [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread); what concerns `ParentProcessId` and `CreationDate`, from the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process); the types of handle, from [Inheritance](https://learn.microsoft.com/en-us/windows/win32/procthread/inheritance). All are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: trimming. We only link to the man pages [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html), [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html), [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html) and [exit(3)](https://man7.org/linux/man-pages/man3/exit.3.html). The listing for option B and Marta’s case are our own.
