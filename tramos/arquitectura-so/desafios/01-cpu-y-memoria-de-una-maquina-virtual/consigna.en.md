---
original: 73496d94ecc0
---

A short program runs inside a virtual machine. You follow it from the instruction to real memory, find out why the cache barely helps it, fix that, and decide how much CPU and memory to give the machine.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 1 uses class 1, and parts 3 and 4 use class 2. They are to go deeper: you can skip them. Do parts 2 and 5. Part 2 does not need the trace: each access gives its address.
-->

- **Allowed help: your classes.** You can reread classes 1 to 3. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. You do not need a virtual machine and there is nothing to install.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case, with the decimal model from the classes. The virtual machine **Cumbre** runs on a laptop, with Debian. Inside it, a program adds up the kilos of glass that reach a recycling center: one number goes in for each bag, then a 0 to finish, and the total comes out.

| Address | Contents | Name |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 705 | BRZ 05 |
| 02 | 132 | ADD 32 |
| 03 | 332 | STA 32 |
| 04 | 600 | BRA 00 |
| 05 | 532 | LDA 32 |
| 06 | 902 | OUT |
| 07 | 000 | HLT |
| 32 | 000 | data: the total |

These are **virtual** addresses. The instructions are the ones from class 1: INP overwrites the accumulator with the input, ADD adds what is at that address to it, STA stores it there, LDA loads it, BRZ branches if the accumulator is 0 and BRA always branches.

**The program's table,** built by Cumbre's Debian. R is read, W is write and X is execute.

| Page | Guest frame | Permissions |
| --- | --- | --- |
| 0 | 6 | R X |
| 1 | on Cumbre's disk | R W |
| 2 | not assigned | |
| 3 | 4 | R W |
| 4 to 9 | not assigned | |

**Cumbre's table,** built by the hypervisor. Guest frame → real frame: 0 → 11; 1 → 08; 2 → 26; 3 → 19; 4 → on the host's disk; 5 → 02; 6 → 15; 7 → 20.

If Cumbre's Debian needs a guest frame, it uses frame 5, which is free. If the hypervisor needs a real frame, it uses frame 23, which is also free.

**The rules.** Pages and frames have 10 places. The first digit of a virtual address is the page and the second one, the offset. The guest physical address is guest frame × 10 + offset, and the real one, real frame × 10 + offset.

**The cache.** It has 10 lines and works with the **real** address: each one goes to the line of its last digit. Fetching an instruction is one access; reading or writing a piece of data is another. Looking in the cache costs 2 cycles, always. A miss adds 60.

## What to do

**1. Follow the CPU.** The inputs are **40, 25 and 0**, in that order. Do the full trace up to HLT: one row per instruction, with the PC at the start, the instruction, the accumulator afterwards, the memory that changes and the PC at the end. Write down the output.

**2. Get to real memory.** For each access, write the guest physical address, the real address and who steps in: **nobody** (the CPU and its MMU are enough), **Cumbre's Debian** or **the hypervisor**. If there is an exception and the access does not happen, say why. They go in this order, and whatever is brought into memory stays there for the next ones.

- a. Fetch the instruction at 03.
- b. Read 32, for the first time.
- c. Write to 32.
- d. Read 14.
- e. Write to 07.
- f. Read 45.

**3. Count what the cache does.** The program starts again from scratch, with the same three inputs. Pages 0 and 3 are already in memory, the total is 0 again and the cache starts **empty**.

- List all the accesses in order, with their real address and whether they are a hit or a miss.
- Work out the average access time.
- **Before doing another trace,** predict how many accesses and how many misses there are if the input is **50 numbers other than 0** and then the 0. Explain where each count comes from.

**4. Fix the conflict.** You can move the total to **another address in page 3** and change only what is needed for the program to keep adding correctly. The rest of page 3 is free. This has to be true: with more numbers, **the number of misses does not grow**.

- Write the address you choose and each instruction that changes, with its new contents.
- Say how many misses there are with the three inputs and how many with the 50 numbers and the 0.
- Someone suggests something else: “Leave the program as it is. Have the hypervisor put the total in another real frame and the conflict goes away”. Does it work? Explain it with the calculation.
- Another person suggests moving the total to 08, which is empty. What happens?

**5. Share out the laptop.** It has **8 physical cores, without hyperthreading** (8 threads in total), and **12 GB** of memory. **Two** virtual machines will run at the same time, Cumbre and Mirador, both with Debian and no desktop. The laptop's own programs use **5 GB** and have to keep working.

These are the rules here: the VirtualBox manual asks you not to assign a virtual machine more than half of the host's threads, or more CPUs than there are physical cores. The Debian guide asks for 512 MB as a minimum and recommends 1 GB.

- Someone suggests 8 CPUs and 5 GB for each one: “10 GB fit in 12”. Say what is wrong, with the calculations.
- Write how you would share it: CPU and memory for each one, and how much the host has left.
- With your choice, what will `nproc` and the total in `free -m` show inside Cumbre?
- Who executes the program's ADD? And what happens when Cumbre's Debian writes to its disk? One or two sentences for each.

## What you hand in

A single text with the five parts numbered. Tables can be written as one row per line with commas: `00, 901, 40, , 01`.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the full tables, which addresses work and how to decide whether your split is good enough.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A row of the trace:** use the instruction table from class 1 and the row above it.
   - **A real address:** use both tables. The offset has to be the same in the three numbers.
   - **A hit or a miss:** look for the last earlier access to that line. It is a hit only if it was to the same real address.
   - **Your split:** add it up. The two virtual machines plus the 5 GB do not go over 12.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all five objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, only objectives 2 and 5 count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all five parts in a single message, without personal data.<!-- con-niveles  In the essential version, only 2 and 5.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, skip an access or call something achieved when it is not. Do not believe it without looking:

- Ask it for the row, the access number or the calculation it used to decide. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **The trace never ends.** After a branch that is taken, the next row is the one at the branch address. Go back to [reading 1 of class 1](../../clases/01-que-ejecuta-la-cpu/lectura-1.en.md).
- **You do not know who steps in.** Ask yourself which of the two tables is missing the entry. Each table has a single owner. Go back to [reading 2 of class 3](../../clases/03-maquina-virtual-propia/lectura-2.en.md).
- **Your number of accesses does not add up.** ADD, STA and LDA make two: fetching the instruction and using the data. Go back to [reading 1 of class 2](../../clases/02-cache-y-memoria-virtual/lectura-1.en.md).
- **You cannot see what grows with 50 numbers.** Compare your first round with the second: the misses in the second one are the ones that repeat.
- **You do not know how much memory to assign.** Start with what the host cannot give up. Go back to [reading 3 of class 3](../../clases/03-maquina-virtual-propia/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the program and the tables are our own. The machine and its instructions are adapted from Wikipedia contributors, [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and program of our own. The rules for assigning resources come from the VirtualBox manual, by Oracle: [“Creating a New Virtual Machine”](https://www.virtualbox.org/manual/topics/create-vm.html) and [“Processor Tab”](https://www.virtualbox.org/manual/topics/BasicConcepts.html). The minimums, from the [Debian installation guide](https://www.debian.org/releases/stable/amd64/ch03s04.en.html), §3.4. Both are only linked. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
