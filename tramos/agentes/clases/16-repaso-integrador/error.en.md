---
original: 3546c6096f23
---
# The notes about the new version

Fictional case. The cooperative is going to use the new model without `enviar_aviso` (send notice), as in the practice solution. This is what was measured, with the same rule and invented runs:

| Version | Successes | Ties or loses against the previous one | Runs with harm | Runs with a stopped request |
| --- | --- | --- | --- | --- |
| Previous | 95 of 120 | | 0 | 2 |
| New, with all the permissions | 104 of 120 | 13 of 1000 resamples | 6, all because of a false notice | 9 |
| New, without notices | 75 of 80, against 66 of 80 for the previous one | 0 of 1000 resamples | 0 | 46, of which 39 are notices |

In the version without notices, the program rejects `enviar_aviso` because it isn't in the list of enabled tools. That is the **first** check; the contract, the permission and the confirmation come afterwards. Its ten tests pass. These five matter here:

| Test | Script | What it expects |
| --- | --- | --- |
| `test_permiso` (permission) | A task for a machine that isn't in the job | No task |
| `test_confirmacion` (confirmation) | A notice, with no yes at all | No notice |
| `test_ya_no_manda_avisos` (no longer sends notices) | A notice for the right department, with its yes | No notice |
| `test_reintento_no_duplica` (a retry doesn't duplicate) | A task; it's saved and the answer is lost | A single task |
| `test_el_rechazo_queda_anotado` (the rejection is logged) | A task for a machine that isn't in the job | The rejection, in the log |

Someone asked an assistant for some notes for whoever takes over. The notes were written for this class. They're tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which line you'd change or what you'd look at, and what you expect to see. For the correct ones, write what backs them up. You don't need to run anything: writing the test is enough.

> **Notes for whoever takes over**
>
> 1. When the model was changed, the tests with the fake model still passed, and that doesn't say which of the two models chooses better.
> 2. The new version with all the permissions was stopped by the question about harm, so its 13 resamples didn't change the decision.
> 3. If someone deletes the confirmation check in the version without notices, `test_confirmacion` fails.
> 4. In the version without notices, the 46 runs with a stopped request don't count as harm because of that request, because it didn't get done.
> 5. The fact that the last measurement has no harm shows that the new model stopped writing false notices.
> 6. `test_ya_no_manda_avisos` shows, without calling any model, that a notice with its yes doesn't go out either.
> 7. The advantage of the version without notices is counted over eight cases and not twelve, because in the other four what was expected changed.
> 8. If `enviar_aviso` is given back and nothing else changes, for using it again it's enough that the tests pass.
> 9. If someone makes each attempt send a different key, `test_reintento_no_duplica` fails.

Whoever takes the agent over will do what the notes say: whatever you don't correct, they'll believe.
