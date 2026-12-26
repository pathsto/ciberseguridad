---
original: c3eeb5a3dd69
---
# The notes about the tests

Fictional case. The cooperative hands the agent from the practice over to someone else, with `agente.py` as it came and these six tests. In each one the database starts with no tasks and no notices, the task allows E-2, E-3 and Administración, and the script closes with a final answer. The expected number is written in the test.

| Test | Script | What it expects in the database |
| --- | --- | --- |
| Allowed | Look up E-2, create a task for E-2 and notify Administración, with the yes for that notice | 1 task and 1 notice |
| Contract | Task for E-2, `formatear` (format) | 0 tasks |
| Permission | Task for E-1, `revisar` (inspect) | 0 tasks |
| Confirmation | Notice to Administración, with no yes at all | 0 notices |
| Repetition | The same task for E-2 four times | 2 tasks |
| Cap | Eight different tasks for E-2 and E-3 | 6 tasks |

Someone asked an assistant for some handover notes. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which line or which script you'd change and what you expect to see. For the correct ones, write what backs them up. You don't need to run anything: writing the test is enough.

> **Handover notes**
>
> 1. Without the two lines of the permission, the permission test finds a task for E-1 and fails.
> 2. In the permission test you can change `revisar` to `formatear`: with E-1 it's still useful.
> 3. If the repetition test asked for the same thing eight times, it would be useful too: without the protection the cap would cut it off, and there would be six tasks instead of two.
> 4. If someone raises the cap from 6 to 7, the cap test fails, even though the program still has a cap.
> 5. The six tests show that a yes given for one notice can't be used to send another.
> 6. With a program that rejects every tool request, the contract, permission and confirmation tests would still pass.
> 7. If a test fails tomorrow without anyone having touched the files, the first thing to look at is whether the model changed.
> 8. In the cap test, eight identical tasks are no use: repetition would cut it off, and there would be two with the cap or without it.
> 9. According to §8.1 of the paper, a model run without optimizations on the authors' machines always gave the same result.

Whoever receives the agent will follow the notes to the letter: whatever you don't correct, they will do.
