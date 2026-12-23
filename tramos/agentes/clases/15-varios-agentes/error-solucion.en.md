---
original: 70bf3f2b39a3
---
# Solution: the notes on the three set-ups

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The contract checks that the job is complete, not that it was read properly.** **Evidence and smallest test:** `python3 ver.py coordina 4`. The second job brings `"desde"` with `08:00` and origin `persona`, the program hands it over and the task is left for 08:00. The person had written “8 at night”. **What it took:** separating “nothing is missing” from “it's what was asked for”.

**5. Asking for it isn't enough: the task also has to allow it.** **Evidence and smallest test:** `python3 ver.py coordina 5`. The job asks for `crear_tarea` and the answer is `rechazado: crear_tarea no está en el permiso` (rejected: not in the permission). The task was a query. **What it took:** asking where the permission comes from. If asking were enough, any coordinator could give itself whatever it wanted through the helper.

**8. Seeing the database is no use if the reviewer understands the same thing.** **Evidence and smallest test:** `python3 tabla.py misma-lectura`. The reviewer looks at the database and the failure in case 4 stays silent. **What it took:** thinking about what it compares with. It looks at the right data and compares it with a wrong reading of the request.

## The correct ones that look like them

- **1** is correct: the job had no `desde`, the helper put `cualquiera` (any) and the person had said “any time”.
- **3** is correct, and it looks like 8. It talks about what happened in that run: five are met before and after, and the `calladas` column goes from 1 to 0. Statement 8 promises that it will always happen.
- **4** is correct: there were 32 and there are 36. Five jobs are returned, and in case 5 one call is saved.
- **6** is correct: the program offers it the tools in `PARA_REVISAR` and rejects those that aren't there.
- **7** is correct: in case 1 they make the same number, two, and in the others the coordinator makes more. You count them with `ver.py`: each `pide` and each `contesta` is a call.
- **9** is correct: the successes come from what `modelos.py` says.

The wrong ones aren't the longest on the list: the longest, number 3, is correct.
