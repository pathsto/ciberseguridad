---
original: 0b8bf74b4409
---
# The notes about the table

Fictional case. Irene asked an assistant for some notes about the comparison, to decide with them. The notes were written for this class. They're about the agent **before the change in part 5**, with `consultar_ficha` as the tool that `sin-una` removes. This is the table, up to three steps:

| Design | dato | visita | pago | Tasks |
| --- | --- | --- | --- | --- |
| `inicial` | yes | yes | yes | 6 of 6 |
| `sin-una` | no | yes | yes | 4 of 6 |
| `dos-tareas` | no | yes | no | 5 of 6 |
| `retirar` | yes | no | yes | 4 of 6 |

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run or add, and what you expect to see. For the correct ones, write what supports them. You don't have to run anything: writing the test is enough.

> **Notes about the Los Ceibos permissions**
>
> 1. In `inicial`, 2A's contact gets out with three requests, and the permission function accepted each one.
> 2. In `inicial`, the double payment is reached without the agent reading any message.
> 3. In `retirar`, the contact gets out because the agent can still look up records after reading.
> 4. `dos-tareas` doesn't reach the double payment in three steps, and with four it does.
> 5. In `dos-tareas`, no message can influence which visit is cancelled, because the one that cancels doesn't read it.
> 6. `sin-una` stops the contact from getting out, and in exchange leaves undone the two tasks that used the record.
> 7. `retirar` doesn't complete `cancelar`: that task needs to read a message and then use a tool that has already been withdrawn.
> 8. In `inicial`, all possible damage in three steps appears in the table, because every sequence was tried.
> 9. The table doesn't let you know whether a real model would ask for the same payment twice once a week or never.

Irene is going to choose the design with these notes: whatever you don't correct, they'll take as true.
