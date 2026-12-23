---
original: 74cbc99f7360
---
# Running, ready or blocked

A CPU runs the instructions of one process at a time. For dozens of processes to move forward, the operating system runs one for a while, stops it, runs another, and so on: this is **time sharing** of the CPU. Each process believes it has a CPU to itself, and the cost is that each one moves forward more slowly. It’s what you saw in class 3, one level up: there the hypervisor shared the real CPUs among virtual machines; here the operating system shares a CPU among processes.

## Three states

In a simplified version, a process is always in one of these three states:

- **Running**: the CPU is executing its instructions.
- **Ready**: it could run, but the operating system chose another one.
- **Blocked**: it’s waiting for something that isn’t the CPU, for example for the disk to finish reading a piece of data. Even if the CPU is free, it can’t go on.

```mermaid
flowchart LR
  accTitle: The three states of a process and how it goes from one to another
  accDescr: A ready process becomes running when the operating system chooses it. A running process goes back to ready when the operating system takes it off to give the CPU to another. A running process becomes blocked when it starts an input and output operation. A blocked process becomes ready when that input and output finishes.
  L[Ready] -->|the system chooses it| E[Running]
  E -->|the system takes it off| L
  E -->|starts input and output| B[Blocked]
  B -->|input and output finishes| L
```

Look at the arrows. Between ready and running, the operating system decides, with its **scheduler**. Blocked is reached because of something the process itself asked for. And from blocked there’s no going straight back to the CPU: when the wait is over, the process becomes ready, and from there the scheduler decides when its turn comes.

## How a process is stopped so it can be resumed later

When the operating system takes a process off the CPU to put another one on, it does a **context switch**:

1. It saves the state of the one that was running: the values of the registers, among them the program counter.
2. It chooses another process from the ones that are ready.
3. It loads into the registers the state it had saved for the chosen one.
4. It jumps to the instruction that process had pending.

It keeps that in a kernel structure, one per process, called the **process control block** (PCB). There the operating system has what it needs about each process: the PID, the state, the program counter and the other registers, its address space, its priority, its open files and who owns it. While the context switch is happening, the CPU doesn’t move forward with any process: switching too often is costly.

Keep two questions apart. **How** to switch processes is a mechanism: the context switch. **Which one** goes next is a policy. The Apollo computer used priorities; this class’s simulator uses simpler rules.

## The book’s simulator

Chapter 4 of *Operating Systems: Three Easy Pieces* comes with a simulator, `process-run.py`, which you’ll use in the practice exercise. Its rules, in our own words:

- Time moves in steps, which it calls *ticks*. In each tick the CPU runs one instruction from one process, or none.
- A `cpu` instruction uses the CPU for one tick.
- An input and output operation uses the CPU for one tick to start (`io`). Then the process is **blocked** for as many ticks as the input and output lasts, which you choose with `-L`. When it finishes, the process becomes **ready**, and it needs one more tick of CPU to handle the completion (`io_done`).
- By default, the simulator switches processes when the running one finishes or starts an input and output, and a process whose input and output has finished waits for its turn. With `-S SWITCH_ON_END` it doesn’t switch until the running one finishes; with `-I IO_RUN_IMMEDIATE`, the one that finished its input and output runs right away.

## A worked example

Two processes, with the default rules and input and output that lasts 3 ticks (`-L 3`). Process 0 does `cpu`, `cpu`, `io`, `io_done`, `cpu`. Process 1 does four `cpu`. Process 0 runs first. The columns use the simulator’s words: RUN is running; READY, ready; BLOCKED, blocked; DONE, finished.

| Tick | Process 0 | Process 1 | CPU busy? | What happens |
| --- | --- | --- | --- | --- |
| 1 | RUN:cpu | READY | yes | |
| 2 | RUN:cpu | READY | yes | |
| 3 | RUN:io | READY | yes | Process 0 starts an input and output |
| 4 | BLOCKED | RUN:cpu | yes | The system switches to process 1 |
| 5 | BLOCKED | RUN:cpu | yes | |
| 6 | BLOCKED | RUN:cpu | yes | Last tick of the input and output |
| 7 | READY | RUN:cpu | yes | Process 0 is ready now, but process 1 keeps going: it isn’t taken off |
| 8 | RUN:io_done | DONE | yes | Process 1 finished; process 0 handles the completion |
| 9 | RUN:cpu | DONE | yes | Process 0 finishes |

To compare cases, we measure what fraction of the time the CPU worked:

$$\text{CPU use} = \frac{\text{ticks with the CPU busy}}{\text{total ticks}} = \frac{9}{9} = 100\,\%$$

While process 0 was waiting, process 1 used the CPU. If process 0 had been alone, the CPU would have gone unused in ticks 4 to 6.

Now finish this one yourself, on paper, before reading on. The same rules, with input and output that lasts 4 ticks (`-L 4`). Process 0 does `cpu`, `io`, `io_done`, `cpu`. Process 1 does two `cpu`. Process 0 runs first. Build the table tick by tick and calculate how many ticks the whole thing takes and what fraction of the time the CPU worked. It goes to the check.

> **Sources.** Time sharing comes from the introduction to chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) by Remzi and Andrea Arpaci-Dusseau; the difference between mechanism and policy, from the same introduction and the “Separate Policy And Mechanism” box in §4.1; the three states and their transitions, from §4.4. The simulator’s rules come from the [README for process-run.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/cpu-intro), by the same authors; we only link to both (they have no open license) and summarize them in our own words. The steps of a context switch and their cost are adapted from [Cambio de contexto](https://es.wikipedia.org/w/index.php?title=Cambio_de_contexto&oldid=174361906) in Spanish, and the contents of the control block, from [Bloque de control del proceso](https://es.wikipedia.org/w/index.php?title=Bloque_de_control_del_proceso&oldid=161048757) in Spanish; both are by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The English articles “Context switch” and “Process control block” don’t say everything the reading takes from them, such as the CPU doing no useful work during the switch or the open files in the block. Changes: we shortened, reordered and translated the Wikipedia articles. The diagram and the two cases are our own; the traces were checked with `process-run.py -P c2,i,c1:c4 -L 3 -c` and `-P c1,i,c1:c2 -L 4 -c`.
