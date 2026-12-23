---
original: 66260eff0ee1
---
# Reference solution: two threads in your program

Compare with yours part by part. What matters is that each conclusion comes from evidence and that you say what it doesn’t show.

## 1. The chapter in the book

- **Thread and process (introduction):** a thread is very much like a separate process, with one difference: the threads of a process share the address space and can reach the same data. Each thread has its program counter and its registers.
- **Thread control block (introduction):** it saves the thread’s registers, like a process’s control block. When switching between two threads of the same process, the address space stays the same: there’s no need to switch page tables.
- **Figure 26.1:** a single-threaded process has one stack; a two-thread process has two stacks, spread out in the address space. What goes on a thread’s stack is its local storage (*thread-local storage*).
- **§26.1:** parallelism, to split the work among several CPUs, and not getting stuck on slow input and output, by overlapping it with other tasks of the same program. For separate tasks that share little data, processes are the sounder choice.
- **§26.3:** two threads each add 1 ten million times; the expected value is 20,000,000. Sometimes that’s what it gives, and other times 19,345,221 or 19,221,041: a different one on each run.
- **§26.4, figure 26.7:** `counter` holds 50; thread 1 loads and adds (its `eax` holds 51), a context switch saves its registers, thread 2 does the three instructions and stores 51, and thread 1 picks up and stores 51. The four terms: critical section, race condition, indeterminate and mutual exclusion.
- **Comparison:** Wikipedia and the book agree on what belongs to each thread: program counter, registers and stack. The book puts the emphasis on the fact that threads share the address space and on its cost, race conditions; Wikipedia adds that they share open files and that the process exists as long as one thread remains.

## 2. Two threads in your virtual machine

Your numbers will be different. What to expect:

| Question | Result | Why |
| --- | --- | --- |
| `&total` in A and in B | Same | It’s a global variable: a single address, in the process’s data |
| `&mine` in A and in B | Different | Each thread has its stack, and `mine` is local |
| `mine` at the end | The number of laps, in both | Nobody else writes to each thread’s stack |
| `total` at the end | With several CPUs, almost always less than expected, and a different number on each run. With a single CPU, it can give the expected value with a million laps and less with a hundred million | It’s the race condition from the second reading. With one CPU an addition is only lost if the thread switch falls inside the critical section, and a short loop can finish without any switch in the middle |
| Rows in `ps -L` | Three, with the same PID, NLWP 3 and STAT `Sl` | The main thread plus A and B. The `l` marks several threads; the `S`, that they’re waiting (`sleep`) |
| `Threads` and `Tgid` | 3, and the PID | One process, three threads |
| Each thread’s `fd` | 0, 1 and 2, pointing to the same terminal, in all three folders | Open files belong to the process |
| `maps` of two threads | `diff` prints nothing: the same | A single address space, with both stacks inside |
| `RSS` | The same number on all three rows | It’s the process’s memory, repeated for each thread |

In our test, on a Linux computer with 16 CPUs, `./threads 1000000` gave 1,068,036, 1,065,981 and 1,128,278, with 2,000,000 expected. Limited to a single CPU with `taskset -c 0`, it gave 2,000,000 three times with a million laps, and 157,298,522, 167,991,510 and 162,598,093 with a hundred million (expected: 200,000,000). The addresses of `mine` in A and B ended up about 8 MiB apart; `&total` was the same.

- **Against class 4:** the two copies of `espera.sh` had different PIDs, their own data memory and, in our test, different virtual addresses for `/usr/bin/bash`. Here the threads have the same PID, the same `maps` and the same `&total`.
- **The `kill`:** all three rows disappear. The signal goes to the process, and the default action for the one `kill` sends, terminate, ends the whole process, with all its threads.
- **What you can’t tell from this output:** which physical frames each page is in, or in what order the threads were interleaved on each run. That additions were lost you do know; which ones and when, you don’t.

## 3. Traces with the simulator

**a.** With `-a bx=2 -i 3`, 2000 ends at **4**, the correct value: each switch falls right after a `mov %ax, 2000` or outside the critical section. With `-i 4` it ends at **3**. The first switches fall after each thread’s `sub`, with no harm done. But on the second lap, thread 0 does `test`, `jgt`, `mov 2000, %ax` (loads 2) and `add` (its `%ax` holds 3) and the switch comes; thread 1 does the same and also gets to 3; then each one stores 3. One addition was lost.

**b.** With `-a bx=0,bx=0`, both threads add at 2000: both load 0, both add and both store 1. Final: 2000 = 1, 2001 = 0. With `-a bx=0,bx=1`, each thread adds at its own address: 2000 = 1 and 2001 = 1, with nothing lost, even though the interleaving is the same. The first case is `total`, a variable both use; the second is `mine`, one for each thread.

**c.** With `-s 1`, 2000 ends at **3**, half the expected value (6). Already on the first lap, thread 0 loads the 0 and a switch comes before its `add`: thread 1 does its whole lap and stores 1, and thread 0 picks up with its `%ax` at 0, adds and stores 1. Additions are lost the same way twice more: both threads load the same value before either one stores. With `-s 2`, it ends at **6**, the correct value, even though the switches fall inside the critical section: once when thread 1 had loaded 3 and added to get 4, and another time when it had loaded 5. In both cases, while it waited, the other thread only did `sub`, `test`, `jgt` or `halt`, which don’t touch 2000.

**Rule:** a switch can fall anywhere. An addition is lost when a thread has loaded the variable and, before it stores it, the other thread also loads it and stores it. A switch inside the critical section isn’t enough: the other thread has to enter its own in the meantime. That’s why the result depends on timing and changes from one run to the next.

## 4. Lucía’s ticket machine

I wouldn’t sign it. The three statements:

- **“I tested it fifty times and it was never repeated”:** that doesn’t show it won’t be repeated. Adding to the ticket number is a critical section with no mutual exclusion: it’s the same race condition as in part 3. In the simulator, with five tickets per counter and random switches, 2000 ends at 10 only with some seeds: with `-a bx=5 -i 20 -r`, 7 of seeds 0 to 49; with the others it stays between 5 and 9 (a lost ticket is a number that’s handed out twice). In the virtual machine, `threads` with one CPU gave the expected value with a million laps and not with a hundred million: a test that passes doesn’t show the bug isn’t there, only that no switch fell in just the right place.
- **“Each thread has its own registers”:** that’s true, and it’s exactly the problem. Each thread loads the ticket number into its register, adds and stores; if the other thread loads the same value before the store, both store the same number. Their own registers don’t protect the shared variable: they copy it.
- **“I’ll switch it to two processes”:** that makes it worse. Each process would have its own `ticket` variable, like the `counter` in class 4: both counters would give 1, 2, 3… and the number would be repeated always, not sometimes.

**What I’d propose:** keep the threads, which have to share the number, and make adding to the ticket atomic: only one thread at a time can be in those three instructions, with mutual exclusion. **What the simulator doesn’t let you check:** how many times a day a ticket would be repeated at the clinic, because it depends on how many people arrive together, how many CPUs the server has and when the real system switches threads. The simulator shows the bug can happen; it doesn’t say how often.

> **Sources.** The sections cited are from chapter 26 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), by Remzi and Andrea Arpaci-Dusseau; the traces come from running [x86.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro), by the same authors, with `-c`; we only link to both. That a signal’s action is the same for all threads comes from the “Signal dispositions” section of [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), which we only link to. What to expect in part 2 was checked with the same program on a Linux computer, compiled with another C compiler (`zig cc`), not in the virtual machine from class 3. Lucía’s case is our own.
