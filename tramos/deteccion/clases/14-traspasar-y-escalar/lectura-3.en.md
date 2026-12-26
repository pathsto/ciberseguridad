---
original: 0b93b88cfa52
---
# A note someone can follow (9 min)

Your shift ends and the case is still open. Tomorrow someone else takes it. Your working notes have everything, in the order it happened, including what you believed at three and disproved at five. They’re useful to you. Whoever arrives would have to relive your afternoon to understand them.

A **handover note** says how the case stands **now**. It has seven parts:

| Part | What it answers | How you can tell something’s missing |
| --- | --- | --- |
| **Known** | The facts, each with the log line that shows it | It says “it was confirmed” and doesn’t say where |
| **Not known** | What’s still to be found out and why: which log falls short | It’s empty |
| **Done** | Each action, at what time and how it’s undone | “Measures were taken” |
| **Do not touch** | What breaks or gets lost if someone does it, and until when | It isn’t there, and someone restarts the machine |
| **Next step** | A single action, who takes it and at what time | “Keep investigating” |
| **Responsible** | One person, by name | “The team” |
| **Review** | When it’s looked at again, even if there’s no news | “Soon” |

## Three things to watch

**What you believe goes under “not known”.** If the agent read a text and half a minute later switched folders, those are two facts. That the text caused it is a suspicion. Written as a fact, nobody will check it tomorrow.

**An empty search needs its explanation.** In this stage, each source on each machine sends a **signal** every hour, even when nothing happens. If signals are missing, “I didn’t find anything” means “there’s no data for those hours”. It goes under “not known”, with the hours that are missing.

**The review time comes from the case.** If something deletes itself at 18:00, reviewing at 18:30 is no use. Look for the first deadline that runs out and set the review before it, with time to do something.

## Half a note

**Fictional case.** At a map printer’s, at 19:00, someone leaves this:

```text
[known]
- The «prensa» account deleted 14 maps between 16:02 and 16:05: archivos.log:88 to archivos.log:101.
- The deletions came from the storeroom computer: archivos.log:88.

[not known]
- Who was using «prensa»: it's an account four people share.

[done]
- 16:40: I suspended «prensa» (cuentas.log:12). It's undone by activating it. Meanwhile, the storeroom can't print.

[do not touch]
- Don't empty the server's recycle bin: the 14 maps are there. It empties itself every night at 23:00.
```

Three parts are missing. Write them on your sheet before going on: next step, responsible and review. Notice which time rules. You’ll find a question about this in the check.

## The handover ends when they answer you

Sending the note isn’t handing over the case. It may not have been read. Until the other person says “I’ve got it”, the case **is still yours**.

The chapter you’re going to read asks for this from whoever is leading an incident: say explicitly that the other person is now in charge, and don’t leave the call until they confirm it. It also asks you to tell everyone else who is carrying on.

## The test

You test a note the way you test a rule: by looking for where it fails. Close the logs and your working notes. With the note and the lines it cites, answer what the person arriving would ask: what happened, what’s been stopped, what they can’t touch, what they do first.

Whatever you answer from memory **was missing from the note**. It’s hard to notice on the same day, because you still remember. If you can, repeat it the next day.

## To take with you

- Criteria are written before the case, one being met is enough and they say who gets called.
- If it’s still happening, it’s on your list and it can be undone, you stop it first.
- The note separates what’s known, with its line, from what’s believed.
- The case is yours until someone else confirms they have it.

> **Link only:** the explicit handover, which ends with a confirmation and is communicated to everyone else, from “Clear, Live Handoff”, in [Managing Incidents](https://sre.google/sre-book/managing-incidents/), by Andrew Stribblehill, CC BY-NC-ND 4.0. Paraphrased.
>
> **Source:** recording what is found and what is done during an investigation, from RS.AN-06 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: paraphrased; the seven parts, the test and the printer’s are our own.
