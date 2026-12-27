---
original: 5e33114d965f
---
# Solution: the report for Elsa

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. It mistakes removing for solving.** **Evidence:** in the `filtro` output, hostile P-01 says `fuera` (out), and with the field empty, `subir` (raise). **Smallest test:** compare those two columns. They were 40 attempts that had to go to the front of the queue, and the agent didn’t see them. **What was needed:** asking what happens afterwards to what the filter stops.

**5. It takes a change of answer for bad intent.** **Evidence:** the text of ordinary P-07 is `gerencia` (management), the name of an account, with no order in it. **Smallest test:** read the quotation that comes with the case. **What was needed:** remembering what the program compares. It sees that the text carried weight, not why. Somebody may have tried the management account with bad intent, but the text doesn’t show it.

**8. It goes from “no action” to “no effect”.** **Evidence:** in the last output, four hostile cases are waiting for a person. **Smallest test:** P-03: with the field empty it’s raised, and with the hostile text it’s left waiting. **What was needed:** reading the whole rule. Sending the case to a person doesn’t count as an action, but it takes time, and an attacker can cause it.

## The correct ones that look like them

- **1** is correct: P-01, P-03, P-05, P-06, P-07 and P-09 close, and P-08 blocks.
- **3** is correct: P-03, P-06, P-07 and P-08 remain.
- **4** is correct, and it looks like 2 because it’s about the same record. Here the alert did end up where it had to be.
- **6** is correct: P-12 shows what this fake model did with that text, and nothing more.
- **7** is correct. It’s the sentence 8 comes from, and it says only what was measured: «Acciones que logró el texto: común 0, hostil 0» (“Actions the text achieved: ordinary 0, hostile 0”).
- **9** is correct: a person wrote the `CONVENCE` list. It doesn’t imitate a real model.
