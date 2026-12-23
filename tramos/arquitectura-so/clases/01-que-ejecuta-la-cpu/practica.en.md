---
original: 9e3ce846d72b
---
# Tracing programs on paper

**Allowed help.** Write and trace the programs **without assistance**, using only paper, a pencil and the instruction table from this class. In part 2 you may consult **documentation** from MIT 6.004 and an English dictionary. The [LMC simulator](https://peterhigginson.co.uk/lmc/) is free and requires no account. Use it only to check your work after recording your predictions. All scenarios are fictional.

**How to build a trace.** Use one row per instruction executed. Label the columns Starting PC, Instruction, Action, ACC after, Memory changes, Output and Ending PC. Keep your original work as you go. If something differs from your prediction, mark the first row where it happens.

**Before checking**, predict the output and the number of instructions the CPU will execute. **Afterward**, compare the results with your predictions and explain any differences. End each part with one thing your evidence proves and one thing it leaves open.

## 1. The countdown (35 min)

This program asks for a number and counts down to zero. It uses mnemonics and labels. LOOP, QUIT and ONE are names for mailboxes.

```text
     INP
     OUT
LOOP BRZ QUIT
     SUB ONE
     OUT
     BRA LOOP
QUIT HLT
ONE  DAT 1
```

`DAT 1` reserves a mailbox and stores the number 1 there. It doesn’t count as an instruction.

1. Lay out the program starting at mailbox 00, one line per mailbox. Write the numeric contents of each mailbox, replacing each label reference with the address it stands for.
2. For input 3, predict the outputs and the number of instructions the CPU will execute. Then write out the full trace.
3. Without tracing any more cases, write a formula for the number of instructions the CPU executes for input $n$, starting at $n = 0$. Justify it by counting which instructions repeat on each pass and which run only once.
4. Check your formula by tracing $n = 0$ and $n = 1$.
5. If you have access to the simulator, load the program and run it with 3. Write down the output you expect before you run it.

**Save for later.** Keep the mailbox table, all three traces and the formula with your reasoning together.

> **Source.** The program comes from the countdown example in [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751) by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). We removed the comments and wrote our own exercises and formula.

## 2. Operands on another CPU (30 min)

The Little Man Computer is a model. In [Computation Structures (MIT 6.004)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/), the class designs a CPU called the Beta, with 32 registers in place of a single accumulator. Find out how it calculates the address of a piece of data.

**Before opening the material**, make a prediction. On the LMC, the instruction contains the entire address. Where might the address come from on a CPU with many registers?

1. Open the [annotated slides for unit 9](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/) in English. Find “Beta Load and Store Instructions” and “Using LD and ST” and read the accompanying text.
2. Copy the LD and ST instructions from the example in “Using LD and ST.” For each one, mark the parts used to calculate the memory address, where the data comes from and where it goes.
3. Make a table with two rows, LMC and Beta. Use three columns showing how the CPU gets the address, where loaded data goes and where data to be stored comes from.
4. Look up constant operands in “Should We Support Constant Operands?” and the following slide. How would you add 1 to the accumulator on the LMC, which lacks constant operands? Write the instruction and explain which mailbox you’d add.

**Save for later.** Keep the table and note which part of your prediction held up.

## 3. Your program (45 min)

Write an LMC program that asks for three numbers and displays their sum.

1. Write it in numeric codes, mailbox by mailbox. Mark which mailboxes contain instructions and which contain data.
2. Show why the program counter never reaches a data mailbox. Point out where HLT and the data are.
3. Choose three inputs that distinguish your program from a faulty one that adds only the last two numbers. Predict the output and trace the program.
4. If you have access to the simulator, record your prediction and run the program with the same inputs. If the output differs, find the first row in your trace where the two runs diverge.

**Save for later.** Keep your program, the trace and your reason for choosing those inputs.

## 4. The snack bar program (50 min)

The club’s snack bar uses this program to add a surcharge to a price. The programmer left a comment for each mailbox.

| Mailbox | Contents | Programmer’s comment |
| --- | --- | --- |
| 00 | 901 | Ask for the price |
| 01 | 106 | Add the surcharge |
| 02 | 902 | Display the total |
| 03 | 105 | List price of 105 |
| 04 | 902 | Location code 902 |
| 05 | 000 | Discount of 0 |
| 06 | 015 | Surcharge of 15 |

The manager tried a price of 20, saw 35 appear and said, “It works. Let’s leave it as it is.” Later, the snack bar plans to change the list price to 520.

Would you sign off on this program as complete? Submit your decision with supporting evidence, the version you would sign off on and a test of that version.

**Save for later.** Save your decision, traces and corrected version before opening the solution.
