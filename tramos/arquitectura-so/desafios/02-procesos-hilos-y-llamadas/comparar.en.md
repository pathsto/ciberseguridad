---
original: 07781033da2f
---

Each part has the solution to that part: you can read one and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** in part 1 look at c, without 7316 on Windows, and d. In part 2, the table and the prediction with two processes. If they match, and c and d have their detail, objectives 1 and 2 are “achieved”. What the threads share and parts 3 and 4 do not count.
-->

## 1. Who is who

| Question | Answer | Detail that decides it |
| --- | --- | --- |
| a. Processes and threads | Linux: two processes, 2390 and 2401, with three threads each. Windows: one, 7316, with three threads | On Linux there are two different PIDs and `NLWP` says 3. On Windows there is one row, `ThreadCount` says 3 and the list shows three |
| b. Main thread | Linux: 2390 and 2401. Windows: **it cannot be known** | On Linux, the main thread's `LWP` is the same as the PID. On Windows each thread has its own identifier, with no documented relation to the process's |
| c. Who launched it | 2390: it finished. 2401: it is the `bash` 2366 and it is still alive. 7316: it finished | 2390 has `PPID` 1: `init` adopted it. 2366 appears in `ps`. The current 4488 is `mspaint.exe`, created **after** `tally.exe`: it got a number that had become free |
| d. Memory of the two copies | **It cannot be known.** At most, 1936 + 1920 = 3856 KiB | `RSS` includes pages the two can share, such as the program's own. And it counts once per process, not once per row |
| e. Open files on Windows | **It cannot be known** | `HandleCount` says 91, but a handle can also be to a thread, a process or an event |

**Objective 1 is “achieved”** if the five match and each one has its detail. The most common mistakes are giving `mspaint.exe` as the parent, pointing to thread 7320 because it is running, or adding up the six rows of `RSS`.

## 2. What they asked the kernel for

| `read` | Thread | From byte | Gets | Lines | Birds | Offset afterwards |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A (2152) | 0 | 100 | 1 to 5 | 24 | 100 |
| 2 | B (2153) | 100 | 100 | 6 to 10 | 23 | 200 |
| 3 | A (2152) | 200 | 80 | 11 to 14 | 17 | 280 |
| 4 | B (2153) | 280 | 0 | none | | 280 |
| 5 | A (2152) | 280 | 0 | none | | 280 |

A adds 24 + 17 = 41 and B adds 23: what each one wrote. We know that 2152 is A because it is the one that writes “A: 41”.

**Why they do not read the same thing.** The file was opened only once, so there is a single offset. Threads share what the process has open: 3 is the same open file for both. What one reads moves the offset of the other. That is also why no other `openat` is needed.

**With two processes that each open the file.** There are two open files, each with its own offset. Each process reads the whole file: 100, 100, 80 and 0. That is **8** `read` calls in total, and each process writes **64**. The work is no longer shared out. Also, each one has its own `total` variable, so the main one's is still 0.

**Objective 2 is “achieved”** if the table and the three details of the prediction match, and your explanation says there is a single shared offset.

## 3. Where the count was lost

**The total is 64:** 41 + 23. In the Linux run, B's sum was lost.

**One order that ends in 41:**

| Step | `total` | A's register | B's register |
| --- | --- | --- | --- |
| A loads | 0 | 0 | |
| B loads | 0 | 0 | 0 |
| B adds | 0 | 0 | 23 |
| B stores | 23 | 0 | 23 |
| A adds | 23 | 41 | 23 |
| A stores | **41** | 41 | 23 |

Nine orders end in 41. **Yours works** if three things are true:

- The six steps are there, and each thread does its own in order: loads, adds, stores.
- A **loads before** B stores. That is why it does not see the 23.
- A **stores after** B. That is why it overwrites it.

If you got 23, the last one to store was B. If you got 64, one thread did its three steps before the other one loaded.

**Why it is not in the trace.** `strace` shows system calls. Loading, adding and storing are ordinary instructions, which the CPU executes in user mode without asking the kernel for anything. The trace only shows the result: `total: 41`.

**“It came out right on Windows, so the bug is in Linux”.** No. The code is the same, and on both systems the threads of a process share the global variables. In that Windows run the order happened to be a good one. The blocks were also shared out differently: 24 + 23 = 47 for A and 17 for B. With another order, Windows loses a sum too.

**Objective 3 is “achieved”** if your order meets the three points with its values noted correctly, and you answered the questions about the trace and about Windows.

## 4. The fix and the test

Three fixes that work:

1. **Only one of them adds.** Each thread leaves its count in a different variable, and the main thread does `total = own_A + own_B` once both have finished. Nobody else writes `total`.
2. **Mutual exclusion.** A thread cannot start the three steps while the other one is in the middle of them. **All three** have to be protected: if only the store is, both can still load 0.
3. **A single thread.** It reads and adds everything. There is nobody to get mixed up with. The chance to share out the work is lost.

If yours is a different one, look for an order that breaks it. Ask yourself: can a thread load `total` and store it after the other one changed it? If it can, the fix does not work. Waiting a second between one thread and the other does not prevent it: it only makes it less likely.

**A reason that is enough,** for the first one: “`total` is written only once, in the main thread, and only when A and B have finished. Each thread writes only its own variable. There are no two stores that can overwrite each other, in any order”.

**A test that is enough:** run `tally` many times with `sightings.txt` on both systems and compare each total with 64, worked out by hand. A single different total shows that the fix does not work. If they all give 64, that does not prove that no bad order is left: it may just not have come up. The reason takes care of that, not the test.

**Objective 4 is “achieved”** if you cannot find an order that breaks your fix, your reason holds for all the orders and your test has the three parts.

## What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and 1 and 2 in the essential one.--> Keep your work.
- **Any of them “not yet”:** fix it and repeat that part. If you had to copy the solution, close it and do it again another day. In part 3, look for an order that ends in 23.
- **If an assistant told you something else,** ask it for the column, the line of the trace or the order of steps it relies on, and check it with this page.

> **Source:** the case, the tables and the fixes are our own. That threads share open descriptors comes from [pthreads(7)](https://man7.org/linux/man-pages/man7/pthreads.7.html) and from `CLONE_FILES` in [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html). That each `open` creates an open file with its own offset, from [open(2)](https://man7.org/linux/man-pages/man2/open.2.html). The manual pages are only linked. That Windows reuses identifiers and that it is a good idea to compare `CreationDate`, from the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The critical section and mutual exclusion were covered with chapter 26 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), which is only linked. The twenty possible orders were checked with a Python program.
