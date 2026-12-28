---
original: a79593c2a61a
---

Each part has the solution to that part: you can read one and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** parts 2 and 5 are enough.
-->

## 1. The trace

| PC at the start | Instruction | Accumulator afterwards | Memory that changes | PC at the end |
| --- | --- | --- | --- | --- |
| 00 | 901 INP | 40 | | 01 |
| 01 | 705 BRZ 05 | 40 | | 02 |
| 02 | 132 ADD 32 | 40 | | 03 |
| 03 | 332 STA 32 | 40 | 32 becomes 40 | 04 |
| 04 | 600 BRA 00 | 40 | | 00 |
| 00 | 901 INP | 25 | | 01 |
| 01 | 705 BRZ 05 | 25 | | 02 |
| 02 | 132 ADD 32 | 65 | | 03 |
| 03 | 332 STA 32 | 65 | 32 becomes 65 | 04 |
| 04 | 600 BRA 00 | 65 | | 00 |
| 00 | 901 INP | 0 | | 01 |
| 01 | 705 BRZ 05 | 0 | | 05 |
| 05 | 532 LDA 32 | 65 | | 06 |
| 06 | 902 OUT | 65 | | 07 |
| 07 | 000 HLT | 65 | | 08 |

There are 15 instructions and the output is **65**.

**Objective 1 is “achieved”** if the fifteen rows are there and your numbers match. If you left the last PC empty because the machine had already halted, that is fine.

## 2. The addresses

| Access | Guest physical | Real | Who steps in |
| --- | --- | --- | --- |
| a. Fetch 03 | 63 | 153 | Nobody. Both tables have the entry and the page can be executed |
| b. Read 32, first time | 42 | 232 | **The hypervisor.** Guest frame 4 is on the host's disk. It brings it to real frame 23 |
| c. Write to 32 | 42 | 232 | Nobody. It is already in memory and the page can be written |
| d. Read 14 | 54 | 024 | **Cumbre's Debian.** It is missing from its table. It brings the page from its disk to guest frame 5, which is real frame 02 |
| e. Write to 07 | | | It does not happen: page 0 does not have write permission. There is an exception, which Cumbre's Debian handles |
| f. Read 45 | | | It does not happen: page 4 is not assigned. There is an exception, which Cumbre's Debian handles |

**How to tell b from d.** In b, Cumbre's Debian does not notice: its table says the page is in memory. In d, the table that does not have it is its own. To bring it in, it reads its disk, and that disk is a file on the host: that also goes through the hypervisor. If you wrote that down, it is right.

**Objective 2 is “achieved”** if the four real addresses match and, for all six accesses, you said who steps in, with a reason that names the table or the permission.

## 3. The cache

| # | Access | Real | Result | | # | Access | Real | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | fetch 00 | 150 | miss | | 11 | read 32 | 232 | **miss** |
| 2 | fetch 01 | 151 | miss | | 12 | fetch 03 | 153 | hit |
| 3 | fetch 02 | 152 | miss | | 13 | write 32 | 232 | hit |
| 4 | read 32 | 232 | miss | | 14 | fetch 04 | 154 | hit |
| 5 | fetch 03 | 153 | miss | | 15 | fetch 00 | 150 | hit |
| 6 | write 32 | 232 | hit | | 16 | fetch 01 | 151 | hit |
| 7 | fetch 04 | 154 | miss | | 17 | fetch 05 | 155 | miss |
| 8 | fetch 00 | 150 | hit | | 18 | read 32 | 232 | hit |
| 9 | fetch 01 | 151 | hit | | 19 | fetch 06 | 156 | miss |
| 10 | fetch 02 | 152 | **miss** | | 20 | fetch 07 | 157 | miss |

There are **20 accesses and 11 misses**. Average time: 2 + 60 × 11 / 20 = **35 cycles**.

152 and 232 end in 2: they share line 2 and push each other out in every round.

**With 50 numbers and the 0: 356 accesses and 107 misses.**

- **Accesses.** Each number takes a round of 7: five instructions and two uses of the total. The end takes 6: fetching 00, 01, 05, 06 and 07, and reading the total. 7 × 50 + 6 = 356.
- **Misses.** The first round has 6. Each of the next 49 has 2, the ones from the conflict. The end adds 3: 155, 156 and 157. 6 + 2 × 49 + 3 = 107.

The average time stays at about 20 cycles. More rounds do not bring it close to 2, because the conflict repeats in all of them.

**Objective 3 is “achieved”** if the twenty accesses, the average time and the two numbers of the prediction match, and your reason separates what repeats from what happens only once.

## 4. The fix

The total has to go to a line that the round does not use. The round uses lines 0 to 4. **Five addresses work:**

| Total at | Does it work? | Misses with 40, 25 and 0 | Misses with 50 numbers and 0 |
| --- | --- | --- | --- |
| 30 or 31 | No | 13 | 109 |
| 32 (original) | No | 11 | 107 |
| 33 or 34 | No | 12 | 108 |
| **35** | Yes | 10 | 10 |
| **36, 37, 38 or 39** | Yes | 9 | 9 |

With 35 there is one more: at the end, fetching 05 pushes the total out just before it is read. It happens only once, so it does not grow.

**What changes.** The three instructions that use that address. If you chose 38: 02 becomes 138, 03 becomes 338 and 05 becomes 538. With another address, the last two digits are the ones of yours. If you forgot 05, the program adds correctly and shows something else.

**“Have the hypervisor put it in another real frame”.** It does not work. The line is the last digit of the real address, and that digit is the offset. The offset goes through both tables unchanged. In frame 29, for example, the total would go to 292: line 2 again.

**“Move it to 08”.** 08 is in page 0, which can be read and executed, but not written. The first STA 08 causes an exception. The permission is there so that nobody overwrites the code.

**Objective 4 is “achieved”** if your address is one of the five, you changed the three instructions, your misses are the ones in the table and you answered the two suggestions with their reasons.

## 5. The split

**The suggestion has two faults.**

- **CPU.** Half of 8 threads is 4, and there are 8 physical cores. The 4 is the limit that counts: with 8 for each one, it breaks the first rule.
- **Memory.** 5 + 5 = 10 GB, and 12 − 10 = 2 GB for a host that uses 5. It is 3 short: it will spend its time moving memory to disk. The fact that 10 fits in 12 is not enough.

**Your split works** if all of this is true:

- Each virtual machine has 1 to 4 CPUs.
- Each one has at least 512 MB, and preferably 1 GB or more.
- The two together do not go over 7 GB, so the host has 5 or more left.

For example, 2 CPUs and 2 GB for each one leave 8 GB for the host. 4 CPUs and 4 GB for Cumbre, and 2 CPUs and 2 GB for Mirador, are fine too: 6 are left.

**What is seen inside Cumbre.** `nproc` shows the CPUs you assigned to it. The total in `free -m` is a bit less than the assigned memory, because it does not count what the kernel reserves for itself.

**Who executes what.** The real CPU executes the ADD, directly: it is an ordinary instruction. When Cumbre's Debian writes to its disk, the CPU jumps to the hypervisor, which writes to a file on the host and gives control back.

**Objective 5 is “achieved”** if you found the two faults with their calculations, your split meets the three points and you answered the four things about the inside.

## What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All five objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all five in the full version, and 2 and 5 in the essential one.--> Keep your work.
- **Any of them “not yet”:** fix it and repeat that part. If you had to copy the solution, close it and do it again another day with the total at 33.
- **If an assistant told you something else,** ask it for the access number or the row, and follow it with this page. If your calculation matches the one here, the assistant was wrong.

> **Source:** the program, the tables and the calculations are our own. The traces were checked with a Python program that follows the rules of the case. That the virtual machine's memory is no longer available to the host, and the rules for the CPU, come from the [VirtualBox manual](https://www.virtualbox.org/manual/topics/create-vm.html), by Oracle, and the minimums, from the [Debian installation guide](https://www.debian.org/releases/stable/amd64/ch03s04.en.html), §3.4; both are only linked.
