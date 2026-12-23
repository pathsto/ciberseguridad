---
original: 4d4902b896c4
---
# Solution: the report on the counter

The wrong ones are **2**, **6** and **8**.

- **Claim 2 is wrong.** Address 24 is on page 2, the stack page, with offset 4. In process 2302, page 2 is in frame 21: the physical address is $21 \times 10 + 4 = 214$. Address 174 is 2301’s, whose page 2 is in frame 17: $17 \times 10 + 4 = 174$. Running the same program doesn’t put the stack in the same place: each process has its own table, and each one’s table puts the stack in its own frame. The one I’d sign: “Address 24 goes to 174 in 2301 and to 214 in 2302: each process has its own stack.” Claim 3 doesn’t have the same flaw because there both tables do put page 0 in the same frame, frame 12.
- **Claim 6 is wrong.** Taking a process off the CPU to give another its turn leaves it **ready**, not blocked: it could go on, but the scheduler chose another one. Blocked is a process waiting for something that isn’t the CPU, such as an input and output, and what gets it out of there isn’t the scheduler but the end of that wait. The one I’d sign: “2301 becomes ready; its program counter and registers stay in its control block until the scheduler chooses it again.” Claim 7 doesn’t mix up the states: `ps`’s `S` is precisely that of a process waiting for an event.
- **Claim 8 is wrong.** Who created whom is told by the PPID column: 846 has PPID 845. That the numbers are consecutive is a coincidence of the moment: the kernel gives each new process the next free number from a counter they all share, not its parent’s number plus one. If another process, any process on the machine, had been created between the copy and its `sleep`, the numbers wouldn’t be consecutive. And in the same output, 851, `ps`, has 812 as its parent, not 850. The one I’d sign: “Who created each `sleep 600` can be seen in its PPID: 846 is the child of 845 and 849, of 848.”

The correct ones and what backs them up:

- **1:** it’s the difference between program and process, with the steps the system takes before the program runs (§4.3 of chapter 4 of the book).
- **3:** address 03 is on page 0, offset 3; both tables put page 0 in frame 12, with permission to read and execute but not to write: $12 \times 10 + 3 = 123$.
- **4:** the trace from part 3 of the practice exercise: process 0 uses the CPU in ticks 1 to 3 and finishes; process 1 starts its input and output in tick 4 and is blocked from 5 to 7, with no other ready process; `io_done` in tick 8 and `cpu` in tick 9. Total 9, CPU unused for 3 ticks.
- **5:** process 0 starts the input and output in tick 1, process 1 uses the CPU from 2 to 4, and process 0 does `io_done` in tick 5 and `cpu` in tick 6.
- **7:** according to the `ps` man page, `S` is a process asleep until something it waits for happens. Each copy waits for its `sleep`; the ones waiting for the CPU show up with `R`.

> **Sources.** The steps to create a process come from chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), §4.3, and the traces, from [process-run.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/cpu-intro), both by Remzi and Andrea Arpaci-Dusseau, which we only link to; the state codes, from [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), which we only link to. How the PID is assigned is adapted from [Process identifier](https://en.wikipedia.org/w/index.php?title=Process_identifier&oldid=1361741948), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The report and its claims are our own.
