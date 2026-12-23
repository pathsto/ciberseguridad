---
original: 4730426877d5
---
# The memory columns

In the practice you’ll build a table that compares a process on Linux and on Windows. One row is missing: how much physical memory each one uses. This block gives you the two definitions and a case for you to decide.

## The Windows working set

Windows calls the **working set** of a process the pages of its address space that were used recently. The documentation points out that it includes **shared and private data**, and that the shared data includes the pages with the instructions the program runs, also those of its libraries (the DLLs) and of the system. Each process has a minimum and a maximum size for its working set, and the system tries to keep at least the minimum in memory while the process is active.

`Get-Process` shows it in the `WS` column and keeps it, in bytes, in the `WorkingSet64` property.

## The Linux resident set

On Linux, the `RSS` column of `ps` is the **resident set size**: the physical memory, not counting what’s in the swap area, that a task uses, in KiB. In `/proc/<PID>/status`, the `VmRSS` line gives the same figure and the man page says it’s the sum of three parts: `RssAnon`, anonymous memory, which doesn’t come from a file; `RssFile`, memory-mapped files, like the program and its libraries; and `RssShmem`, shared memory.

## A case to decide

Fictional case, with `copias`. Another night, the owner of the hardware store launches two copies at once, one for each disk, on both systems. On Windows:

```text
PS> Get-Process -Name copias |
>>   Format-Table Id, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, @{n='Threads';e={$_.Threads.Count}}

  Id WS(K) Threads
  -- ----- -------
6248  5832     3
6904  5740     3
```

On Linux, already orphaned, as in the second reading:

```text
$ ps -o pid,ppid,nlwp,rss,cmd -C copias
    PID    PPID NLWP   RSS CMD
   1310       1    3  2216 ./copias
   1388       1    3  2204 ./copias
```

On paper, without reading on, write down:

- which column in each listing says how many threads each copy has and which one gives the physical memory;
- whether the two copies on Windows use a total of $5832 + 5740 = 11572$ KiB of physical memory;
- whether, when copy 6904 is closed, the physical memory in use on the front-counter computer drops by 5740 KiB;
- whether the difference between the 5832 KiB on Windows and the 2216 KiB on Linux is enough to say the Windows version wastes memory.

Decide on your own, without help: the check asks about these points.

## Takeaways

- On both systems, a process brings together the resources, like the address space and what’s open, and its threads are what runs. Windows says so in those words; Linux builds it with a group of threads that share a PID.
- To recognize them in a listing: on Linux, the main thread’s TID equals the PID; on Windows, each thread has its own identifier, with no documented relation to the process’s.
- Neither system ends the children when the parent ends. On Linux, the child gets `init` or a *subreaper* as its parent; on Windows, `ParentProcessId` keeps the number of the one that created it, even if it no longer exists or another process has it.
- The Windows working set and the Linux RSS say how much physical memory a whole process uses, with all its threads, and both definitions include pages the process can share with others.

> **Sources.** The working set, what it includes and its minimum and maximum sizes are adapted from [Process Working Set](https://learn.microsoft.com/en-us/windows/win32/procthread/process-working-set), by Microsoft, and the `WS` column from the “Notes” section of [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.5), by Microsoft, both [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: trimming. The `RSS` column comes from the [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html) man page, “Standard format specifiers” section, and `VmRSS` with its three parts, from [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html); we only link to both and summarize them in our own words. The case of the two copies and its listings are our own.
