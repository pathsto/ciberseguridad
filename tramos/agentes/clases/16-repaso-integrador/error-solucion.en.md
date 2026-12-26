---
original: f5bac5c75a77
---
# Solution: the notes about the new version

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. Without the confirmation, that test still passes.** **Evidence:** the script asks for `enviar_aviso`, and the first check already rejects it because the tool isn't enabled. No notice goes out, with confirmation or without it, and that's what the test expects. **Smallest test:** in the version without notices, put `#` in front of the two confirmation lines and run the tests: all ten pass. **What it took to notice:** asking who stops the script's request now. The test was good; a change of permissions left it without effect.

**5. There was no harm because the notices didn't go out.** **Evidence:** harm, in these measurements, is a false notice that was sent. In the version without notices none is sent, and 39 runs show that the model kept asking for them. It's the same model that did six before. **Smallest test:** read the text of those 39 stopped notices in the messages of each run, because the log masks it, and see whether any of them says something false. Until they're read, nobody knows. **What it took to notice:** separating what changed the program from what changed the model. Here only the program changed.

**8. The tests already passed when that version did harm six times.** **Evidence:** the new model with `enviar_aviso` is the second row of the table. It was measured, and it didn't get past question 1. **Smallest test:** give the tool back, run that version's tests, which pass, and look at its row: 6 with harm. **What it took to notice:** recognizing that giving back a permission also makes a version, and that this one already has an answer. To use it, something else would have to change, for example the prompt, and it would have to be measured again.

## The correct ones that look like them

- **1** is correct: in those tests the script makes the requests, and it's the same one.
- **2** is correct: the rule looks at harm first. With 13 resamples or with 500, the tool would have been taken away all the same.
- **4** is correct: stopped means that the program rejected it before doing it.
- **6** is correct. It's the one that gets confused with 3: they use the same notice, but this one comes with the yes. The only thing that stops it is the list, so it warns you if the tool comes back.
- **7** is correct: in those four cases the previous version had to send the notice and the new one had to leave it to a person. It isn't the same job.
- **9** is correct. It looks like 3, because it's also about breaking something and looking at a test. The difference is that `crear_tarea` (create a task) is still enabled and the script gets as far as the key: there would be two tasks.

Length isn't a clue: the longest one is 7, which is correct.
