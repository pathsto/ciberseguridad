---
original: 9c531e2fac14
---
# The trace and the three answers

## Start from what you want to see

It’s common to start from the logs you have and wonder which rules could go on them. What comes out is a list of easy rules, not necessarily the ones that matter. It’s better to go the other way: you choose a **scenario**, something that could happen and would do harm, and ask yourself what it would leave written and where.

There are three possible results:

- **It leaves a trace in one log.** A rule can look for it there.
- **It leaves a trace only if you join two.** Each line, on its own, looks normal.
- **It leaves no trace in any.** No rule will see it. You note it down, so nobody thinks it’s covered.

With an agent, the second is very common. Its log tells what it said it did. The database tells what changed. The problem shows up when the two don’t match.

## The permitted thing that looks like it

Before writing the rule, think about who would leave almost the same trace without doing anything wrong. Someone who forgot their password also fails several times. Whoever closes the month also downloads the whole list.

That case is the one that teaches most: if your rule doesn’t separate it from the problem, you’ll get alerts about people who are working. Sometimes another item on the line separates them. Sometimes the logs you have can’t do it, and that gets written down too.

## A solved case

Fictional case. A tool library lends drills and ladders. An agent reads messages and records returns. The scenario is: “the agent says it recorded a return and the tool is still on loan”.

The trace is in two places: the agent’s log, with `devolver` (return) and `bien` (fine), and the database’s, without the change. Each request carries a **trace id**, a code that is repeated in every log it goes through. The rule says: for each return the agent logged with `bien`, look in the database for a change with the same trace id.

These are four lines from the agent in one day:

| Time | The agent logged | In the database | The rule answers |
| --- | --- | --- | --- |
| 10:02 | `devolver`, `bien`, trace id 71 | A change with trace id 71 | Nothing |
| 11:30 | `devolver`, `bien`, trace id 88 | No change with 88. There are other lines from that hour | `avisa` (alert) |
| 15:10 | `devolver`, `bien`, trace id 95 | No line between 14:00 and 18:00 | `no se sabe` (not known) |
| 16:40 | `devolver`, `mal` (failed), trace id 97 | The same: no line from those hours | Nothing |

Look at the decisions:

1. **The second row alerts because the database was logging.** Other changes from that hour are there. This one is missing.
2. **The third doesn’t alert.** The change may not exist, or its line may be missing. Both leave the same thing in view. Alerting would be accusing the agent over a log that got lost. Answering nothing would be saying that everything is fine.
3. **The fourth doesn’t need the database.** The agent said it couldn’t. There’s no promise to check.
4. **You search by trace id and not by time.** If someone approves the request the next day, the change arrives much later and it’s still the same one.

The second row’s alert doesn’t say what happened either. It says two logs don’t add up. The program, the model or the saving of that line may have failed. Finding out is the job of whoever gets the alert.

> **Source:** joining what several sources say comes from DE.AE-03, in table 3 of [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), by the National Institute of Standards and Technology, public domain in the United States. Changes: summary, our own translation and example.
