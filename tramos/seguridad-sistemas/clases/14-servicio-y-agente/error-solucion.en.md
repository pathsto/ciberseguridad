---
original: 2bd4934becf2
---
# Solution: the guide for adding another agent

The wrong ones are **2**, **4** and **8**.

## The three wrong ones

**2. Withdrawing a permission changes nothing in the token.** The signature passes just as before. What cuts it off is the gate finding its `jti` on the list. **Evidence and smallest test:** `python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:11` answers `acepta`. With `p-118` at the end, which puts it on the list, it answers `retirado`, and not `firma`: it’s the same token. **What was needed:** telling the token apart from the list, which is somewhere else.

**4. The agent can do what Teo lent it, not what Teo can do.** `scope` decides, not the name in `sub`. **Evidence and smallest test:** Irupé can read the payments, and `python pedir.py prestado agente-riego leer pagos/jornales.csv 10:05` answers `permiso`. **What was needed:** looking for the exact permission on the list.

**8. The outermost `act` decides, which is who’s acting now.** The inner ones tell where the task has been, and §4.1 of RFC 8693 says they aren’t used to decide. **Evidence and smallest test:** `python check.py`, with a gate that takes the inner one, marks `llama el agente anterior de la cadena` (the previous agent in the chain calls) and also `el agente, que recibió la tarea de otro agente` (the agent, which received the task from another agent). **What was needed:** reading the chain from the outside.

## The correct ones that look like them

- **1** is correct: it’s step 3 of the gate. If it didn’t compare them, a copied permission would work.
- **3** is correct: the `prestado` log has the four rejections because of `permiso`. They’re the lines that say most about an agent going off course.
- **5** is correct: it’s the lab’s `valvulas` permission, which comes out as `destinatario`.
- **6** is correct: there’s a single name because it represents nobody.
- **7** is correct, and it looks like 4: both talk about acting on Teo’s behalf. The permission says what he lent it; it doesn’t say what he asked it to do.
- **9** is correct: no explanation from the agent goes into `decidir`. The action and the file are the request; the reason isn’t there.

The wrong ones aren’t the longest on the list: the longest, 9, is correct.
