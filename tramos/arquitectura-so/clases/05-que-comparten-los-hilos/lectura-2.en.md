---
original: e0a52b530b35
---
# When two threads touch the same variable

Sharing data is the advantage of threads and also their problem. In the program at the start of the first reading, two threads added into the same variable and each run gave a different result. This block explains why.

## One line, three instructions

The line `total = total + 1` looks like a single step, but the CPU executes it in three instructions, as on the Little Man Computer from class 1:

1. Load the value of `total` from memory into a register.
2. Add 1 to the register.
3. Store the register in `total`.

Each thread has its own registers: the operating system saves them and loads them again at every context switch. And a context switch can come at any moment, when the system timer goes off, including between instruction 1 and instruction 3.

The book follows this case. `total` holds 50. Thread 1 loads 50 into its register and adds 1: its register holds 51. Before it stores it, the timer goes off, and the system saves thread 1’s registers in its control block. Now thread 2 runs: it loads `total`, which is still 50, adds 1 and stores 51. When thread 1 comes back, it picks up where it was: it stores its register, which holds 51. The addition was done twice and `total` ended up at 51, not 52: **one addition was lost**.

## Four words

The book names the problem with four terms, which come from Edsger Dijkstra:

- **Race condition:** the result depends on when each thread runs. With bad luck, it comes out wrong.
- **Indeterminate:** a program with race conditions can give a different result on each run, like the summing program from the first reading.
- **Critical section:** the piece of code that uses shared data and that two threads shouldn’t execute at the same time. Here, the three instructions.
- **Mutual exclusion:** the guarantee that, if one thread is in the critical section, no other gets in. It’s what’s missing.

What we want is for the three instructions to be **atomic**: for all of them to happen together, as if they were one, or for none of them to happen. How to achieve that is left for later.

## The chapter’s simulator

Chapter 26 comes with another simulator, `x86.py`, which you’ll use in the practice exercise. Its rules, in our own words:

- It runs short programs in a simplified version of x86 machine language, with four registers, `%ax`, `%bx`, `%cx` and `%dx`, and a program counter.
- `mov 2000, %ax` loads into `%ax` what’s at address 2000; `add $1, %ax` adds 1 to it; `mov %ax, 2000` stores `%ax` at 2000.
- Memory is one and the same for all threads. **Registers belong to each thread**: `-a bx=1` puts 1 in each one’s `%bx`.
- With `-t 2` two threads run, and with `-i 2` the system switches between them every 2 instructions. With `-M 2000` it shows what’s at address 2000, and with `-R ax`, the `%ax` register of the thread that’s running. The values on each row are the ones left **after** that row’s instruction.

The program [`looping-race-nolock.s`](https://github.com/remzi-arpacidusseau/ostep-homework/blob/master/threads-intro/looping-race-nolock.s) does the book’s addition in a loop. Open it alongside: it’s seven instructions, at addresses 1000 to 1006. The first three are the addition: `mov 2000, %ax`, `add $1, %ax` and `mov %ax, 2000`, the critical section. The next three, `sub`, `test` and `jgt`, subtract 1 from `%bx` and go back to the start while `%bx` is greater than 0, so `%bx` says how many laps each thread does. The last one, `halt`, ends the thread.

## A worked case

`python3 x86.py -p looping-race-nolock.s -t 2 -a bx=1 -M 2000 -R ax -i 2 -c`: two threads, one lap each, a switch every 2 instructions. Address 2000 starts at 0, so it should end at 2. The first rows:

| Step | Thread 0 | Thread 1 | 2000 | `%ax` of the running thread |
| --- | --- | --- | --- | --- |
| 1 | `mov 2000, %ax` | | 0 | 0 |
| 2 | `add $1, %ax` | | 0 | 1 |
| | switch | switch | | |
| 3 | | `mov 2000, %ax` | 0 | 0 |
| 4 | | `add $1, %ax` | 0 | 1 |
| | switch | switch | | |
| 5 | `mov %ax, 2000` | | 1 | 1 |
| 6 | `sub $1, %bx` | | 1 | 1 |
| | switch | switch | | |
| 7 | | `mov %ax, 2000` | 1 | 1 |

Read it like this:

1. Thread 0 loads the 0 and adds 1: its `%ax` holds 1, but it hasn’t stored it yet. Switch.
2. Thread 1 loads 2000, which is still 0: its `%ax` starts at 0, not 1, because it’s a different register. It adds 1. Switch.
3. Thread 0 picks up with its `%ax` at 1 and stores it: 2000 holds 1.
4. Thread 1 picks up with its `%ax` at 1 and stores it: 2000 is still 1. Thread 0’s addition was lost.

The rest of the run doesn’t touch 2000: the final value is 1, not 2. The switch came inside both threads’ critical section.

$$\text{lost additions} = \text{expected value} - \text{final value} = 2 - 1 = 1$$

Now finish it yourself, on paper, without reading on. The same program and the same threads, with a switch every 3 instructions (`-i 3`). Build the table step by step up to the last `mov %ax, 2000`, with the value of 2000 and the `%ax` of the running thread, and say what the final value is. It goes into the check.

> **Sources.** The three instructions of the addition, the case of the two threads with `counter` at 50 (figure 26.7), the four terms and their origin with Dijkstra, and the wish for atomicity come from §26.3, §26.4, §26.5 and the “Key Concurrency Terms” box in chapter 26 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), by Remzi and Andrea Arpaci-Dusseau. The simulator’s rules and the `looping-race-nolock.s` program come from the [README and files of threads-intro](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro), by the same authors. We only link to both (they have no open license) and summarize them in our own words; from the program we name only the instructions of the addition, so the trace can be followed. The table in the worked case comes from running `x86.py` with `-c`; the table and its reading are our own.
