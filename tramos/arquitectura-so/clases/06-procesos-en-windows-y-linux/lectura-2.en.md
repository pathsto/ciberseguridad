---
original: df5ce0e596ee
---
# How a process is born and how it ends

In the opening question, a script launched the program and ended right away. To know what happens to `copias` when that happens, you need to see how a process is born and what ends it on each system.

## How it’s born

**On Linux, in two steps.** The `fork` call creates a new process by **duplicating** the one that calls it: the child has its own PID, its `PPID` is the parent’s PID, it starts with a single thread, the one that called `fork`, and its address space is a copy of its parent’s, separate from that moment on. For the child to run another program a second step is needed, `execve`, which **replaces the program** of the calling process with a new one, with a new stack, heap and data. The process is the same: it keeps its attributes, except for the ones the man page lists as exceptions, and the PID isn’t among them.

Why two steps? The book *Operating Systems: Three Easy Pieces* explains that the separation is useful to the shell: between `fork` and `exec` it can run code in the child, for example to send the program’s output to a file, before the new program starts.

**On Windows, in one.** The `CreateProcess` function creates a new process, which runs independently of the one that created it, with the program it’s given and its primary thread. It returns the handles and identifiers of the new process and of its primary thread. The documentation calls that relationship parent and child “for simplicity.”

## What ends it

The two systems agree more than it seems:

| What happens | Windows | Linux |
| --- | --- | --- |
| A thread asks to end the process | `ExitProcess`, from any thread | `exit`, from any thread |
| The last thread ends | The process ends | The process ends, as with `exit` |
| Another process ends it | `TerminateProcess` | A signal, like the one `kill` sends |
| The main thread returns from `main` | Some C libraries call `ExitProcess` | It ends the process with all its threads |
| A thread ends only itself and isn’t the last | `ExitThread`: the others go on | `pthread_exit`: the others go on |

When a process ends, **all its threads** end: on Windows, they’re marked for termination; on Linux, `exit` ends all the threads in the process.

## What happens to the children

**Neither system ends the children** when the parent ends. The Windows documentation says so in those words. On Linux, the `_exit` page says what happens to them: they’re **adopted** by the `init` process, PID 1, or by the nearest *subreaper*, a process that asked to adopt the orphans of its descendants. The child’s `PPID` changes. There’s a well-known exception: if the one that ends is the one controlling a terminal, like a session’s shell, the processes that terminal has in the foreground receive the `SIGHUP` signal, which by default ends them. That’s the system announcing the terminal closed, not a rule about parents and children.

On Windows, the `Win32_Process` class keeps in `ParentProcessId` the identifier **of the process that created it**, and its documentation warns of three things: identifiers are reused, so they only identify a process while it lives; the `ParentProcessId` process may have ended; and that number may now belong to another process that got it later. To know whether the one listed is the real parent, it suggests comparing the creation dates of the two (`CreationDate`).

## A case to complete

Fictional case, with the listings from the first reading. `noche.sh` launches `copias` in the background and ends. In the morning, on Linux:

```text
$ ps -o pid,ppid,nlwp,cmd -C copias
    PID    PPID NLWP CMD
   1310       1    3 ./copias
```

Read it like this:

1. The PID is still 1310: it’s the same process, which kept copying. The parent ending didn’t end it.
2. The three threads are still there: `NLWP` says 3. Another process ended, the one for `noche.sh`, not a thread of `copias`.
3. The `PPID` went from 1302 to 1: since the `bash` of `noche.sh` ended, `copias` was adopted by `init`. On a machine with a *subreaper*, the `PPID` would be that process’s.
4. 1302 is no longer anyone’s parent: if another process with that number shows up tomorrow, `copias` has nothing to do with it.

Now complete it yourself, on paper, without reading on. On Windows, `noche.cmd` launched `copias.exe` and its `cmd.exe`, 5904, ended. What number does `ParentProcessId` show in the row for 6248? And what would you conclude if `Get-Process -Id 5904` showed a process called `notepad`? Write down the reason with what the `Win32_Process` documentation says. It goes to the check.

> **Sources.** `fork`, its child with a single thread and the copy of the address space, from the [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html) man page, “Description” section; replacing the program and the attributes that are kept, from [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), “Description” and “Effect on process attributes” sections; that `exit` or returning from `main` ends all threads, from [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), “Description” section; that `pthread_exit` ends only the thread that calls it and that the process ends with its last thread, from [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html), “Description” section; who adopts the children, from [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html), “Description” section, and what a *subreaper* is, from [PR_SET_CHILD_SUBREAPER(2const)](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html); the `SIGHUP` signal when the one controlling the terminal ends, from [exit(3)](https://man7.org/linux/man-pages/man3/exit.3.html), “Signals sent to other processes” section, and that a signal like the one from `kill` ends the whole process, from [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), “Signal dispositions” section. We only link to all of them and summarize them in our own words. Why Unix separates `fork` and `exec` comes from §5.4 of chapter 5 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf), by Remzi and Andrea Arpaci-Dusseau, which we only link to (it has no open license) and summarize. `CreateProcess` is adapted from [Create processes](https://learn.microsoft.com/en-us/windows/win32/procthread/creating-processes); what ends a process and that its children aren’t ended, from [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process); that a thread ends only itself with `ExitThread` and what happens when it ends, from [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread); what `ParentProcessId` keeps, from the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process). All are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: trimming and the comparison table. The case and its listing are our own.
