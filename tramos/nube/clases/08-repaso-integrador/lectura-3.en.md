---
original: c8f9dd282834
---
# Fix in order, and don't trust it too far (8 min)

You have the list of what goes back. You still have to decide where to start, how to know it ended up right, and what the command won't tell you.

## First, what is most within reach

The order in which the differences appear says nothing. Ask: **who reaches what, today, because of this?**

| Order | What it leaves | Example |
| --- | --- | --- |
| 1 | Someone from outside reaches data or can change something | A file with names, open to anyone |
| 2 | Someone inside, or a program, can do more than was decided | The agent reads the backups |
| 3 | Today it opens nothing, and it makes the damage from another fault bigger or wipes out the evidence | The log stopped recording; the container runs as root |
| 4 | Some work is cut off | The backups couldn't be restored |

It is a guide, and there are cases that shift it. A container with the Docker socket mounted may go second: if the container's account can use it, whoever takes the site has the whole machine. A log that is off may move up to second place, if you want what happens while you fix the rest to be written down. What is open to anyone is closed before that: while you watch who gets in, they keep getting in. What matters is that each place has its reason, written with who and what they reach.

Before fixing, **save the report from before**. Once you close the door, it will be the only thing that shows how it was.

## Run everything again

After fixing, run the whole check, and not only the row you fixed. A fix can break something else: you close a bucket with a ban for everyone, and the site stops showing the catalogue. That is why there are rows on both sides.

OWASP's guide proposes going further: not retouching what is running, and building it again from its description. It calls this **immutable infrastructure**. “No deviation, no changes”. It isn't always possible, and the idea is useful all the same: what counts is what is written, and it has to be possible to build the cloud again from there.

## What the command doesn't see

“0 different, 0 not checked” means something precise: every row matches, with these files, today. It says nothing about this:

- **What has no row.** If it was decided that people sign in with a second factor and nobody turned it into a row, it can be switched off without the command saying anything. You look for it the other way round: you take each written decision and ask which row looks after it.
- **What has already happened.** The configuration shows how it is now. Whether something was open yesterday, and whether someone took advantage of it, is what the log says. And only if it was recording.
- **What the provider does.** That it applies the rules as it documents them, that it destroys a broken disk, that it controls who goes into the building. That isn't looked at: it is asked for, and it reaches you as a contract, an answer or an auditor's report.

When a change gets past you, finding out why is worth more than fixing it. If the row was missing, add it and check that it now flags it. If the row flagged it and you dismissed it, what failed was the reading of the request, and another row doesn't help there.

## A case to decide

**Fictional case.** A seed library checks its cloud and finds three differences that nobody requested. A: the log doesn't record reads of the member list. B: the backup program's credential lasts 12 hours instead of one. C: anyone can read the member list. When the fixing is done, the command gives everything the same, and someone writes: “Nobody from outside saw the list”.

Write down in what order you would fix them, with the reason. Then decide whether that sentence can be written, and what you would change it to.

## To take away

- What is expected comes from the decision, not from what is there.
- Three outcomes: same, different, I could not check this.
- A request counts if it is approved, still valid, says that and doesn't break anything else.
- Before removing a barrier, ask what it was covering.
- Zero differences is about the rows you have, today.

> **Sources:** immutable infrastructure and the sentence quoted, from “Runtime” in the [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. What stays on the provider's side, adapted from [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: paraphrase and our own examples. The order, the limits and the library are our own.
