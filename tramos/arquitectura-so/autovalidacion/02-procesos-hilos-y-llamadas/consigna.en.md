---
original: 4a4f377e6a67
---

# Challenge 2 · Relate processes, threads and system calls in Linux and Windows

It covers classes 4 to 7 and can be solved with what you have seen up to class 7.

**If you did only the essential classes, there is a shorter version.** Threads use class 5, and Windows, class 6. They are to go deeper: you can skip 1a, 1b, 1e, what the threads share and parts 3 and 4. Do 1c and 1d only for Linux, the table of `read` calls and the prediction with two processes. Validate with “essential”.

A program runs on Linux and on Windows, and sometimes it gets the total wrong. With saved output from both systems, you reconstruct which processes and threads there are, what they asked the kernel for and where the count was lost. Then you validate your work with an agent or with the solution for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 4 to 7 and the pages they link to are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. **You do not need Linux or Windows:** all the output is here.
- **How long it takes.** About an hour and three quarters. This is an estimate: we have not measured it yet. You can stop after any part and there is no limit on attempts.
- **It does not block anything.** You can go on to class 8 or to another stage even if you have not finished it.

## The case

Fictional case. A birdwatching group writes down in a file what it sees every ten minutes. `tally`, a program of its own, adds up how many birds there were. The same code is compiled for Linux and for Windows, and it does this:

```text
main thread:
    opens the file, only once
    creates threads A and B, and waits for both to finish
    writes "total: " and the value of total

A and B, each on its own:
    own = 0                          (local variable)
    repeat:
        reads up to 100 bytes from the file the main thread opened
        if it got 0 bytes, stops repeating
        own = own + the birds in the lines it read
    writes its name and own
    total = total + own              (total is global and starts at 0)
```

`total = total + own` is three CPU instructions: **load** `total` into a register, **add** `own` to it and **store** the register in `total`.

The file is `sightings.txt`. It has 14 lines of 20 bytes each, counting the end of the line: 280 bytes.

```text
07:00 lapwing    04
07:10 heron      07
07:20 ovenbird   02
07:30 parakeet   08
07:40 lapwing    03
07:50 kiskadee   06
08:00 heron      01
08:10 caracara   09
08:20 parakeet   05
08:30 ovenbird   02
08:40 lapwing    03
08:50 parakeet   06
09:00 heron      01
09:10 kiskadee   07
```

**The output was prepared:** we wrote it for the case, based on the documentation. It does not come from machines we ran.

### A run on Linux, with `strace`

Without the loader's lines, and with the `clone3` options trimmed:

```text
$ strace -f -e trace=openat,clone3,read,write ./tally sightings.txt
openat(AT_FDCWD, "sightings.txt", O_RDONLY) = 3
clone3({flags=CLONE_VM|CLONE_FILES|CLONE_THREAD|..., ...}, 88) = 2152
clone3({flags=CLONE_VM|CLONE_FILES|CLONE_THREAD|..., ...}, 88) = 2153
[pid 2152] read(3, "07:00 lapwing    04\n07:10 heron "..., 100) = 100
[pid 2153] read(3, "07:50 kiskadee   06\n08:00 heron "..., 100) = 100
[pid 2152] read(3, "08:40 lapwing    03\n08:50 parake"..., 100) = 80
[pid 2153] read(3, "", 100) = 0
[pid 2153] write(1, "B: 23\n", 6) = 6
[pid 2152] read(3, "", 100) = 0
[pid 2152] write(1, "A: 41\n", 6) = 6
[pid 2151] write(1, "total: 41\n", 10) = 10
```

`CLONE_FILES` means that the new thread uses the same descriptor table as the one that created it.

### A run on Windows, with the same file

```text
PS> .\tally.exe sightings.txt
A: 47
B: 17
total: 64
```

### Another night, both systems while they count large files

Here each `tally` was launched from a terminal or from a script, never at machine startup.

On Linux:

```text
$ ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd -C tally
    PID    PPID     LWP NLWP STAT   RSS CMD
   2390       1    2390    3 Sl    1936 ./tally winter.txt
   2390       1    2392    3 Rl    1936 ./tally winter.txt
   2390       1    2393    3 Dl    1936 ./tally winter.txt
   2401    2366    2401    3 Sl    1920 ./tally autumn.txt
   2401    2366    2404    3 Dl    1920 ./tally autumn.txt
   2401    2366    2405    3 Rl    1920 ./tally autumn.txt
$ ps -o pid,ppid,cmd -p 2366
    PID    PPID CMD
   2366    2360 bash
```

On Windows, with dates as year-month-day:

```text
PS> Get-CimInstance Win32_Process -Filter "Name='tally.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, CreationDate

ProcessId ParentProcessId ThreadCount HandleCount CreationDate
--------- --------------- ----------- ----------- ------------
     7316            4488           3          91 2026-12-03 21:40:12

PS> (Get-Process -Id 7316).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
5076        Wait
7320     Running
8844        Wait

PS> Get-CimInstance Win32_Process -Filter "ProcessId=4488" |
>>   Format-Table ProcessId, Name, CreationDate

ProcessId Name        CreationDate
--------- ----        ------------
     4488 mspaint.exe 2026-12-03 22:05:31
```

## What to do

**1. Who is who.** Use the listings from the other night. Answer each question with the detail that decides it. If **it cannot be known** from this, say so and explain what is missing or why.

- a. How many `tally` processes are there on each system, and how many threads does each one have?
- b. Which is the main thread of each process?
- c. What happened to the process that launched each `tally`? There are three cases.
- d. How much physical memory do the two Linux copies take up together?
- e. How many files does `tally.exe` have open?

**2. What they asked the kernel for.** Use the trace.

- Make a table with the five `read` calls, in order: which thread, from which byte it reads, how many bytes it gets, which lines it gets and where the offset ends up.
- Both threads use descriptor 3 and ask for the same thing. Why do they not read the same thing? And why is there no `openat` from the threads?
- Someone changes the program: instead of two threads, the main thread creates **two processes**, and each one opens `sightings.txt` on its own and does what a thread did before. Predict how many `read` calls there are in total on the file, what each one returns and which number each process writes.

**3. Where the count was lost.**

- Which total is right for `sightings.txt`? What was lost in the Linux run?
- Write **one order** of the six steps (A loads, A adds, A stores, B loads, B adds, B stores) that ends in the 41 in the trace. Write down the value of `total` and of the register of the thread that is running after each step.
- Why do those six steps not appear in the trace?
- Someone concludes: “It came out right on Windows, so the bug is in Linux”. Answer them.

**4. The fix and the test.**

- Propose a change in the program that always gives the right total. Words are enough, or pseudocode like the one in the case.
- Explain why, with your change, **no order** loses a sum. “I ran it many times” is not a reason.
- Say which test you would do, which result would show you that the fix does not work, and what the test does not prove if it goes well.

## What you have to achieve

1. **You read the listings without making things up.** The five answers have their detail, and the ones that cannot be known are named.
2. **You follow the calls.** The table of `read` calls is right, you explain what the threads share and you predict what happens with two processes.
3. **You find the bug.** Your order ends in 41, you explain what the trace does not show and you answer the conclusion about Windows.
4. **Your fix works in any order,** with its reason and a test that says how far it goes.

## What you hand in

A single text with the four parts numbered. Tables can be written as one row per line with commas.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button, which keeps the spaces in the output. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can misread a column, take for granted something the listing does not say or approve too much. Do not believe it without looking:

- **A detail from the listings:** check it in the column it names. If it cannot point to the column, be suspicious.
- **A sum of birds:** check it with the lines of `sightings.txt`.
- **Your order of steps:** check it on paper, with three boxes: `total`, A's register and B's register.
- **If it says your fix fails,** ask for the exact order of steps and follow it. If it says it works, ask why no order breaks it.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the answers with their details, the table of `read` calls, how to check your order and three fixes that work. That is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific detail that shows it and that you checked. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know whether a row is a process or a thread.** Look at which column repeats and which does not. Go back to [reading 1 of class 6](../../clases/06-procesos-en-windows-y-linux/lectura-1.en.md).
- **The Windows parent does not make sense.** Compare the two creation dates. Go back to [reading 2 of class 6](../../clases/06-procesos-en-windows-y-linux/lectura-2.en.md).
- **You do not know from which byte each `read` starts.** The offset starts at 0 and moves forward with what is read. Go back to [reading 2 of class 7](../../clases/07-llamadas-al-sistema/lectura-2.en.md).
- **Your order gives 64 or 23.** Look at who stores last and what it had loaded. Go back to [reading 2 of class 5](../../clases/05-que-comparten-los-hilos/lectura-2.en.md).
- **You cannot think of a fix.** The problem appears because two threads write the same variable. Do both of them need to write it? Do they need to be able to do it at the same time?
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part where you got stuck.

> **Source:** the case, the program, the file and the output are our own. The format of the output follows the manual pages [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html) and [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html), which are only linked, and the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
