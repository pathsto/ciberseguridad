---
original: cbd98552ffb0
---
# The model aircraft club's notes

Fictional case. A model aircraft club has its cloud in files, with OpenTofu and the same invented provider as the class. They asked an assistant for some notes on a plan and on the state. The notes are written for this class. **Three of the nine statements are wrong.**

**The fact sheet:**

> - **F1.** The decisions are D1 to D4, the class's. There are no exceptions. The rules are the ones in reading 2.
> - **F2.** A plan from Monday brings five changes:
>   - `nube_base.vuelos`, `["create", "delete"]`, `replace_paths: [["zona"]]`. Nothing in the files copies data from one database to another.
>   - `nube_regla_entrada.web`, `["create"]`: ports 8000 to 9000, source `0.0.0.0/0`.
>   - `nube_regla_entrada.torre`, `["create"]`: port 3389, the source is in `after_unknown`.
>   - `nube_politica.fotos`, `["update"]`: `leer`, from `aero-ejemplo-fotos/2026/*` to `aero-ejemplo-fotos/*`.
>   - `nube_deposito.planos`, `["update"]`: `publico` is `false`, and a label is in `after_unknown`.
> - **F3.** That plan wasn't applied. On Tuesday, someone lowered the backups of the database `nube_base.socios` from 14 days to 1, from the console. The files still say 14.
> - **F4.** The state has the initial password of `socios`, marked as sensitive. The identity `guardia` can open the state file. The provider's console doesn't show that password.

> **Notes on the plan and the state**
>
> 1. `web` passes the port rule even though it is left open to the whole internet, because that range includes no administration port.
> 2. The new `vuelos` database is created before the old one is deleted, so after applying the data is still there.
> 3. On `torre`, this plan alone isn't enough to say whether D2 is met. You have to look at where the source comes from.
> 4. `fotos` is going to be able to read more files than before, and the wildcard rule doesn't stop it.
> 5. Even if a single rule stops, the whole plan is stopped, with the good changes inside it.
> 6. `planos` has a value that is only known when it is applied, so the storage rule can't answer.
> 7. If nobody touches the files, the next ordinary plan is going to propose that the backups of `socios` go back to 14 days.
> 8. `guardia` can find out the initial password of `socios`, even though it is marked as sensitive and the console doesn't show it.
> 9. For 1 day to stand as what was decided, updating the state with `-refresh-only` is enough.

For each one you mark as wrong, write **the fact that refutes it** (a line of the fact sheet or an idea from the class) and **the minimal test** that would show it, with the class programs or in a test cloud. For the others, write what supports them. You don't need to run anything.
