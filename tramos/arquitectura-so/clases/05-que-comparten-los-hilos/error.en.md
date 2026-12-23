---
original: ca6691bcde1f
---
# The report on the adder

Here’s a fictional case. For the lab report, someone put together three things from this class: the `adder` program from the first reading, one process, 3120, with two threads; the `x86.py` runs from the second reading, with `looping-race-nolock.s`; and Ana’s `ps -L` output from the third. The table for `adder`, so you don’t have to go back:

| Page | What it holds | Frame | Permissions |
| --- | --- | --- | --- |
| 0 | instructions | 12 | read and execute |
| 1 | global data | 05 | read and write |
| 2 | thread 1’s stack | 17 | read and write |
| 3 | thread 2’s stack | 23 | read and write |

They asked for an explanation and got this one, tidy and confident. **It has three wrong statements.**

1. Virtual address 13 goes to physical 053 in both of `adder`’s threads: both translate with the process’s table.
2. Virtual address 33 goes to physical 233 and 23, to 173, whether thread 1 or thread 2 uses them: even though each thread has its stack, there’s only one table.
3. If thread 1 writes to 33 by mistake, the MMU lets the write through and it overwrites thread 2’s stack: page 3 has write permission, and the table doesn’t say which thread each page belongs to.
4. When the operating system goes from thread 1 to thread 2 of `adder`, it saves thread 1’s registers in its thread control block, loads thread 2’s and switches to thread 2’s page table.
5. With `-a bx=2 -i 2`, 2000 ends at 4: each thread loads, adds and stores with its own `%ax`, so neither one overwrites the other’s addition.
6. With `-a bx=1 -i 3`, 2000 ends at 2. That proves `looping-race-nolock.s` doesn’t have a race condition: with two threads, the result is correct.
7. In Ana’s output, the three rows for `./threads 1000 600` have the same PID, 941, because they’re three threads of the same process.
8. In Ana’s output, the three threads use the same open files: if thread B closes its standard output, thread A can’t keep writing to the terminal through it either.

Before doing the math, write down your verdict for each statement. Then translate, trace and read the definitions you need. For each wrong statement, write the translation, the trace or the definition that refutes it, and the statement you would sign. For each correct statement, point out what backs it up. Keep your verdict before you open the solution.
