---
original: 2c000a8c79ce
---
# What is written gets corrected, not deleted (8 min)

An **incident log** is the list of what was learned, decided and done during an incident, in the order it was written down. You write it while it happens. The next day, each person remembers a different version.

## Nine columns

The column names stay in Spanish in every class of this stage, so that the files work the same way.

| Column | What goes in it |
| --- | --- |
| `numero` (number) | 1, 2, 3… No gaps and no repeats |
| `hora_hecho` (time of the fact) | When it happened, in UTC |
| `hora_anotado` (time noted) | When you wrote it down, in UTC |
| `quien` (who) | Who did it, decided it, reported it or asked it |
| `tipo` (type) | `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question) |
| `que` (what) | One thing only, in one sentence |
| `motivo` (reason) | Why. A decision always has one |
| `evidencia` (evidence) | Where it comes from: a message, a line in a log |
| `corrige` (corrects) | The number of the entry this one corrects, or nothing |

**UTC** is the reference time, the same everywhere. If the radio is in UTC−3, you add three hours: 9:30 at the radio is 12:30 UTC. That way the log can be compared with the records of any computer.

**Why two times.** At 13:40 someone says the power went out at 13:05. `hora_hecho` is 13:05 and `hora_anotado`, 13:40. With only one, either you lose when it happened, or it looks as if it was known since 13:05. That explains why nobody did anything in between.

## Four types, and an expensive mix-up

- **Fact:** something that was seen or checked. That something was **not** done is also a fact.
- **Decision:** what was resolved, with its reason.
- **Action:** what someone **has already done**.
- **Question:** what is still to be found out.

“I'm checking the backups now” **is not an action**. It is an announcement: it is logged as a decision, and it becomes an action when someone says they did it. An announcement logged as something done means nobody asks again.

**If a decision comes without a reason,** write `no consta` (not stated). Don't fill it in with the one that seems logical to you: a month from now nobody will know you made it up.

## Correcting without deleting

A wrong entry stays as it is. You add another one at the end, with the right information and the number of the one it corrects:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-03-02T13:05:00Z,2027-03-02T13:40:00Z,bruno,hecho,The power went out in the theatre,,m07,
5,2027-03-02T13:50:00Z,2027-03-02T13:50:00Z,elsa,decision,Move the show to 18:00,no consta,m09,
6,2027-03-02T12:55:00Z,2027-03-02T14:10:00Z,bruno,hecho,The power went out at 12:55 according to the meter,,m12,4
```

Entry 4 is still there. It explains why people worked with a wrong time between 13:40 and 14:10. If it were deleted, that part of the story would make no sense.

**If two people contradict each other,** both go in, each with its source, and a question. When something settles it, the new entry corrects the one that was wrong. If nothing settles it, the question stays open.

## Where it is kept

**Never on the computer or with the account being investigated.** Whoever got in could read it or change it, and if that computer has to be switched off you're left without it. Another computer, an account the incident doesn't touch or a notebook will do. NIST also asks you to be careful about who reads it: it can name people and tell how to get in.

## To take with you

- Declaring means saying what is known, since when, what level, who leads, when you look again and what is missing to close.
- First you check whether there is an incident. Then you look for the row, and the same table holds for every case.
- Only one person leads, and never on their own account.
- An announcement is not an action, and what gets corrected is not deleted.

> **Source:** recording facts and actions, and safeguarding the confidentiality and integrity of that record, from RS.AN-06 in NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Noting actions and decisions as they happen, from “Scribe” in [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrase; the nine columns, the rules for correcting and the examples are our own. **Link only:** not keeping the document in the same system you are fixing, from [Managing Incidents](https://sre.google/sre-book/managing-incidents/), by Andrew Stribblehill.
