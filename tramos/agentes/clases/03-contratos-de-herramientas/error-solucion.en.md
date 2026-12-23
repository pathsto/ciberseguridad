---
original: a417528497c0
---
# Solution: the notes for adding a fourth tool

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. A rule the validator doesn’t look at rejects nothing.** The six steps read `type`, `properties`, `required`, `enum` and `additionalProperties`. To them, `minLength` is just another word. **Evidence and smallest test:** in part 5, the notice with `"texto": ""` went out before and after adding `"minLength": 1`. **What was needed:** adding a step to the validator, or using one that knows that word.

**5. Without `additionalProperties`, an extra field is accepted.** Appearing in `properties` is for having rules, not for having permission. **Evidence and smallest test:** “Additional Properties”, in Understanding JSON Schema, says they’re allowed by default. In the lab, take that line out of the contract for `enviar_aviso` and run `python3 check.py contratos`: `REVISAR` appears on “un campo de más” (an extra field). **What was needed:** leaving `"additionalProperties": false` in.

**8. Carried out doesn’t mean it was what was asked for.** The validator and the tool see the task’s number, not what the person said. **Evidence and smallest test:** request 10 passed, ran without an error and left a task about E-3, when Raúl had talked about E-4. **What was needed:** comparing what was done with the person’s sentence.

## The correct ones that look like them

- **1** is correct: `properties` names the field and `required` makes it required. `nota` is only in the first.
- **3** is correct: the `enum` compares the exact value, and a capital letter changes it.
- **4** is correct and looks like 8: both talk about what the validator doesn’t see. Number 4 says who does see it; number 8 takes for granted that there was nothing left to see.
- **6** is correct and looks like 2: both talk about something written in the contract that nobody checks. Number 6 recognises it.
- **7** is correct: in `ciclo.py`, the rejection of request 1 came back as `herramienta 1`.
- **9** is correct: it’s the first step. If there’s no contract with that name, there’s nothing to compare the rest with.

The wrong ones aren’t the longest on the list: the longest, number 4, is correct.
