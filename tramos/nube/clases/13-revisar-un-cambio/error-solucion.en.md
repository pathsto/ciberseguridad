---
original: fb47b1d45940
---
# Solution: the model aircraft club's notes

The wrong ones are **2**, **6** and **9**.

## The three wrong ones

**2. The order doesn't save the data.** **F2 refutes it:** it is a replacement, and nothing copies from one database to the other. The new one exists first, and empty. When the old one is deleted, what was in it goes. **Minimal test:** in a test cloud, a database with a single invented row: apply the same change and look for the row. With the class programs, `borrado` answers `frena` with the two actions in either order. **What was needed:** separating “there is a database” from “the data is there”.

**6. That value doesn't decide.** **F2 refutes it:** what isn't known is a label. The storage rule looks at `publico`, which is known and is `false`. It answers `pasa`. **Minimal test:** a case in `mis_pruebas.json` with `publico: false` and `"etiquetas": true` in `after_unknown`. **What was needed:** asking whether what is missing can change the answer.

**9. That mode doesn't touch the files.** **F3 refutes it:** the files say 14. `-refresh-only` sets the state to 1, and the next ordinary plan compares what there is with the files and proposes 14 again. If 1 were what was decided, the files are changed. Besides, nobody showed that decision. **Minimal test:** in a test cloud, use `-refresh-only` and then ask for an ordinary plan. **What was needed:** remembering that there are three places, and that the files rule.

## The ones that hold up

- **1:** neither 22 nor 3389 is between 8000 and 9000 (F2). The port rule doesn't say that opening them is a good idea: it says that D2 is met.
- **3** looks like 6: a value is missing in both. Here what is missing is the source for a 3389, which is exactly what decides.
- **4:** before, it read what was from 2026 and now the whole bucket. The `*` is still inside a named bucket, so D3 is met. Whether anyone asked for it is another question.
- **5:** that is how the answers are put together. The good changes go in another plan.
- **7** looks like 9, because both talk about the backups. This one is right: the files say 14, and a plan takes what there is towards them.
- **8:** the mark warns that it shouldn't be shown, and doesn't take it out of the state. Whoever opens the file reads it (F4).
