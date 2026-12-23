---
original: 2b313c04cf1f
---
# When a case stops being yours alone (9 min)

**Escalating** means bringing someone else into a case. There are two reasons to do it, and it helps not to mix them up:

- **You’re short of people or knowledge.** You’ve been at it for a while and aren’t getting anywhere, or the problem is in a system someone else runs.
- **You’re short of authority.** You already know what’s needed, but it’s a decision that isn’t yours: cutting off a service, telling customers, talking to another organization.

The guide from NIST, the United States standards institute, uses two words: *escalate* for adding resources or time, and *elevate* for taking it up to management. In everyday use, “escalate” covers both. That’s why, when you do it, you should say which one it is: “I need you to help me look” or “I need you to decide this”.

## The criteria come before the case

With the case in front of you, it’s hard to decide well whether to call. It’s late, you’re embarrassed to bother anyone, it feels like you’re almost there. Someone else, with the same facts, would call after ten minutes.

That’s why the **criteria** are written beforehand, with a cool head. A criterion says what has to happen for you to call, and who. It answers one of these four questions:

| Question | A criterion that doesn’t work | One that can be checked |
| --- | --- | --- |
| **What harm?** | “If it’s serious” | “If payments were read or changed and no logged job explains it” |
| **Which accounts?** | “If it’s an important account” | “If `jefa` or `servidor` did something outside their job” |
| **How long without an answer?** | “If it drags on” | “If an hour has gone by and I don’t know what happened” |
| **Which decision isn’t mine?** | “If I’m unsure” | “If the online shop has to be closed or someone outside has to be written to” |

The test is simple: two people with the same facts have to give the same answer.

**It’s enough for one to be met.** You don’t add up points or wait until you have them all. A case with no visible harm that has gone an hour and a half without an answer is escalated because of the time.

Today you’ll read a well-known example: the Google team that wrote the chapter uses three conditions, and one is that the problem is still unsolved after an hour of concentrated analysis. They’re theirs, for services that go down. Your organization’s numbers may be different.

## A solved case

**Fictional case.** A watch workshop sells online. Olga runs it and Hugo maintains the machines. Their criteria are the four in the third column: for harm or for a decision, you call Olga; for accounts or for time, Hugo.

| | What’s known | Do you escalate? |
| --- | --- | --- |
| 1 | The `servidor` account changed its own password at 2 in the morning. No payment was touched. You’ve been on it for five minutes. | **Yes, to Hugo.** Accounts: `servidor` did something that isn’t its job. It doesn’t matter that there’s no visible harm: the criterion doesn’t ask for it |
| 2 | There were 300 visits to one watch’s page in an hour. You’ve been on it for ten minutes: they came from a magazine article, and the shop works fine. | **No.** None is met. You note it down and close it |
| 3 | Someone changed the price of a watch. You’ve been on it for 70 minutes and don’t know who or why. | **Yes, to Hugo.** Time: the hour has gone by |

Number 2 is alarming because of the figure, and number 3 looks minor. What decides is the criterion.

## Not escalating is a decision too

Calling about everything has a cost: someone who gets ten calls for no reason starts to skim the next one. If no criterion is met, the case stays with you and you note down **what time you’ll look at it again**. With the time criterion, that already has an upper limit.

**What if you’re not sure it’s met?** PagerDuty, a company that makes software for on-call teams, recommends treating the incident as the highest of the levels you’re hesitating between, and discussing it later. It’s useful when you’re unsure about a criterion: “I don’t know whether those files were payments”. It’s no use for making up one that isn’t there.

**What if a criterion gives an absurd result?** If you think someone should be called and no criterion asks for it, call anyway and say why. Afterwards the criterion gets corrected, with a date, for the next case.

Before the check, cover the table and say which criterion decided each case.

> **Source:** the difference between adding resources and taking the case up to management, and that an incident is declared by applying defined criteria to what is known, from RS.MA-04 and DE.AE-08 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. When in doubt, taking the highest level, from [Severity Levels](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/severity_levels.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrased; the four questions, the table and the workshop are our own. **Link only:** the one-hour condition and two others, from [Managing Incidents](https://sre.google/sre-book/managing-incidents/), by Andrew Stribblehill.
