---
original: b4071ad11d90
---
# The report on the counter

Here’s a fictional case. For the lab report, someone put together three things from this class: the `counter` program from the first reading, with its processes 2301 and 2302; the simulator runs from part 3 of the practice exercise, `-P c3:i,c1 -L 3` and `-P i,c1:c3 -L 3`; and Iván’s `ps` output from the third reading. The tables for `counter`, so you don’t have to go back:

| Page | What it holds | Process 2301 | Process 2302 |
| --- | --- | --- | --- |
| 0 | instructions | frame 12, read and execute | frame 12, read and execute |
| 1 | data | frame 05, read and write | frame 08, read and write |
| 2 | stack | frame 17, read and write | frame 21, read and write |

They asked for an explanation and got this one, orderly and confident. **It has three wrong claims.**

1. The `counter` file on disk isn’t a process: it becomes one when the operating system loads what it needs, builds its stack, opens the three standard files for it and jumps to its first instruction.
2. Virtual address 24 of process 2302 goes to physical address 174, the same as 2301’s, because both processes run the same program.
3. Virtual address 03 of both processes goes to physical address 123: they share the frame for the instructions, and neither can write there.
4. With `-P c3:i,c1 -L 3`, the whole thing takes 9 ticks and the CPU goes unused in 3 of them, because when process 1 starts its input and output there’s no other ready process left.
5. With `-P i,c1:c3 -L 3`, which has the same jobs in the other order, the whole thing takes 6 ticks.
6. When the operating system takes 2301 off the CPU to give 2302 its turn, 2301 becomes blocked until the scheduler chooses it again.
7. In Iván’s output, the `S` on both copies of `bash espera.sh` means each one is waiting for an event, for its `sleep` to finish, and not waiting for its turn on the CPU.
8. In Iván’s output, who created each `sleep 600` can be seen in its PID: the kernel gives each child the number after its parent’s, like 846, the child of 845.

Before doing the math, write down your verdict on each claim. Then translate, trace and read the definitions you need. For each wrong claim, write the translation, the trace or the definition that refutes it, and the claim you would sign. For each correct claim, point out what backs it up. Save your verdict before you open the solution.
