---
original: 7a81d8ee8725
---
# Compare yourself with the answer (8 min)

In the practice you will have something a real incident doesn't have: a saved answer. It is good for one thing, knowing **how you worked**. Counting right answers isn't enough for that.

## Four places

Each line of your case file goes in one:

| Place | When it goes there |
| --- | --- |
| **Found** | It matches, and you can point to the line that shows it |
| **It slipped past me** | The answer has it, it was in what you received and you didn't write it |
| **Claimed without evidence** | You wrote it as a fact and nothing shows it. **Even if you were right** |
| **It couldn't be known, and I said so** | With what there was it couldn't be answered, and you wrote what would be needed |

The third weighs more than the second. When something slips past you, you are missing a piece of information. When you claim without evidence, you give Marta one that may not be true, and Marta decides with it.

## “It isn't known” needs support too

There are two very different ways of not knowing:

- **“I looked and there is nowhere to get it from.”** It says what you looked at and what would be needed.
- **“I didn't look for it.”** That isn't a result: it is a pending task.

Written the same way, they can't be told apart. That is why it always goes with its reason: “It isn't known how they got in: the login record starts at 9:25, and at 2:16 there were already traces. The record of another machine would be needed”.

NIST warns what happens if this part is done superficially: people believe the incident is smaller than it is, and it can go on somewhere else without anyone knowing.

## A case to classify

**Fictional case.** At a stage design workshop, Ariel finished the case file and opened the answer:

| What Ariel wrote | Ariel's evidence | The answer |
| --- | --- | --- |
| They got in with the account `taller` | `auth.log`, on the 4th at 3:12Z | With the account `taller` |
| They copied the plans | “They had time” | What they copied isn't known |
| The quote changed on the 4th | The backup of the 4th at 6:00 has the old one, and that of the 5th at 6:00, the new one | Between those two backups |
| Who it was isn't known. The address alone isn't enough | `auth.log` | It isn't known |
| (nothing) | | They left a scheduled task |

**Decide where each one goes** before reading on to the practice. One looks like it was found and wasn't quite: look at what the two backups say and at what Ariel wrote. The answers are at the end of the practice solution.

## What to do with the result

Don't look for a score. Look for **the step that would have changed the result**: a command you didn't run, a time you didn't turn into UTC, a question you closed too early. Note down just one. It is what you will watch next time, with another number.

The answer isn't the only way of doing it right either. It says what happened and what could be known. If you noted first and cut off afterwards, or the other way round, your log supports that.

## To take away

- Ask each step what is still happening, what is lost if it waits and what it needs to have been done.
- A decision is judged with what was known at that time. What arrives later is added; it doesn't replace.
- If you can't carry on reading only your log, something is missing from it.
- Being right without evidence isn't having found it, and “it isn't known” goes with what would be needed.

> **Source:** that doing this part superficially may underestimate the magnitude and let it go on in other machines, from RS.AN-08 in NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: paraphrase. The four places and the stage design workshop are our own.
