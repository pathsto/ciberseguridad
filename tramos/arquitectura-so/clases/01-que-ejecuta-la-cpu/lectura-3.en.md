---
original: 4cbd03a95632
---
# One mailbox, two ways to read it

## A number doesn’t tell you what it is

The Little Man Computer stores instructions and data in the same memory, both as three-digit numbers. This stored-program design is known as the [von Neumann architecture](https://en.wikipedia.org/wiki/Von_Neumann_architecture). According to MIT’s Computation Structures course, almost all modern computers use some version of it.

A mailbox has no label saying “data” or “instruction.” What matters is how the CPU reaches it.

- When an instruction such as LDA or ADD names the mailbox, the CPU reads its contents as **data**.
- When the program counter points to the mailbox, the CPU fetches its contents as an **instruction** and tries to execute whatever it finds.

That’s why the programmer has to keep the program counter from reaching a data mailbox. If it gets there, the machine will treat the number as a command.

## Why this matters for security

Suppose a program takes a number from the input tray and stores it in a mailbox that the program counter later reaches. The machine executes that number. Whoever entered it has chosen an instruction for the CPU to run, deliberately or by accident. Some malicious software aims to do just that on real computers by getting its own code into another program’s data area and causing it to run, for instance through a [buffer overflow](https://en.wikipedia.org/wiki/Buffer_overflow).

To help prevent this, many CPUs support the [NX bit](https://en.wikipedia.org/wiki/NX_bit) (*No eXecute*). It lets the system mark regions of memory as data only. The CPU can’t execute instructions there. Later classes in this stage cover how the operating system uses this feature.

## Key points

- The CPU repeats a cycle. It fetches the instruction the program counter points to, adds 1 to the counter and executes the instruction. A taken branch changes the counter.
- In instructions such as ADD, the last two digits identify a mailbox. The CPU uses the contents of that mailbox as the operand.
- STA overwrites the destination mailbox. LDA leaves the source mailbox unchanged.
- How the CPU reaches a number determines whether it’s data or an instruction. If the LMC’s program counter reaches data, the machine tries to execute it.

## One extra line

In this fictional example adapted from Wikipedia, someone added a second OUT to the club program to display the result twice. Inserting it before HLT moved HLT from mailbox 07 to 08. Nobody updated the instructions that store the numbers. They still write to 08 and 09.

| Mailbox | Contents | Mnemonic |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 308 | STA 08 |
| 02 | 901 | INP |
| 03 | 309 | STA 09 |
| 04 | 508 | LDA 08 |
| 05 | 209 | SUB 09 |
| 06 | 902 | OUT |
| 07 | 902 | OUT |
| 08 | 000 | HLT |
| 09 | 000 | (unused) |

The first input is 600 and the second is 2. Before going on, trace the program on paper using the columns from the first reading. Stop when the program counter returns to a mailbox it’s already visited or when the machine halts. Record what mailbox 08 holds the moment the program counter reaches it.

Work it out on your own, without help. The next check asks what happens.

> **Sources.** We adapted the extra instruction and the input 600 from “Etiquetas” in [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704). The discussion of separating code and data draws on [Bit NX](https://es.wikipedia.org/w/index.php?title=Bit_NX&oldid=173685273). Both articles are by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). We shortened and translated the material, made the extra instruction a second OUT and supplied the second input and tracing exercise. The observation about how widely modern computers use stored programs comes from Chris Terman’s [annotated slides for unit 9](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/) of Computation Structures, MIT OpenCourseWare. We link to the slides only ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).
