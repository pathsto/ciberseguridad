---
original: 8f65a4caad90
---
# The closing report

A fictional case. Someone did the whole practice: they revoked the four keys, checked each rejection, issued three new ones, fixed the application, wrote the tests and built `limpio/`. All of that is done well. Then they left this report for the team. **Three of the nine notes are wrong**: they say something false, or draw a conclusion that does not follow from what they describe.

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Closing report**
>
> 1. When `avisos` was revoked, the workshop stopped sending messages until it had the new key. That was to be expected: the program was still using the previous one.
> 2. Revoking `respaldo` was too much caution. The file had been deleted earlier, so that key could no longer be read.
> 3. In `limpio/` none of the leaked keys is left in any commit. Tomás’s copy still has three.
> 4. The `repuestos` key was never in a commit. It still had to be changed, because the log showed it in full.
> 5. `tlr_CAMBIAR_ESTA_CLAVE` is in the repository, in plain sight. It does not need revoking: the service never issued it.
> 6. After the fix, the detector finds no service keys in `repo/`. So today’s files have no secrets.
> 7. Naming `claves.env` in `.gitignore` does not take it out of old commits. That was not needed here, because it had never got into one.
> 8. The test that goes through the responses passes. That also proves that the log shows no key.
> 9. The browser no longer receives the `turnos` key. The workshop’s server asks for the times, and the route requires being signed in.

With this report, the team is going to decide what to do the next time a key leaks.
