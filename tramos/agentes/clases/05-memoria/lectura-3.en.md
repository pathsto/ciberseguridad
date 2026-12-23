---
original: bb34261bab5f
---
# A note isn't a fact

## The fields that let you doubt

“E-2 belongs to Recepción.” On its own, that sentence doesn't say whether to believe it. That's why each note is stored with four more fields:

| Field | What it says | Who sets it |
| --- | --- | --- |
| `pertenece` (belongs to) | Who it was written down for | The program, which knows whose job it is |
| `origen` (origin) | Where it came from | The program, which saw where it came from |
| `anotada` (recorded) | Which day it was stored | The program |
| `vence` (expires) | Until which day it's valid, that day included | The program |

The model proposes the `tema` (topic) and the `dato` (content). The other four aren't accepted from it. If it proposes a note that says `"origen": "base"`, that is text it wrote, like the rest.

`origen` has three values:

- `base` (database): the program copied it from what was returned by a tool that reads the database.
- `persona` (person): the person wrote it in a message.
- `modelo` (model): it isn't in any result or in any message. The model deduced it.

## The rule

For each note, in this order:

1. Does it belong to the person whose job this is? If not, it's discarded because of `pertenece`.
2. Has it expired? It's discarded because of `vence`.
3. Is the origin `modelo`? It's discarded because of `origen`.
4. Is there another note left on the same topic that says something else? The one that came from the database wins, because of `origen`. If both have the same origin, the newer one wins, because of `anotada`.
5. What's left is used.

The field that justifies the decision is the first one that settles it.

The order isn't a detail. A note from the database that has already expired goes out at point 2 and never gets to compete at point 4.

It's the rule of this class, not a standard. Another job may need a different one. What doesn't change is that it's written down and that the program applies it **before** calling the model. A discarded note isn't sent: asking the model to ignore it means giving it the text and trusting it not to use it.

## A short example

Today is June 15. It's one of Nadia's jobs, and there are two notes that belong to Nadia, neither expired:

- “The on-call shift is from 8 to 14”, from `base`, recorded on June 2.
- “The on-call shift is from 9 to 15”, from `persona`, recorded on June 10.

The first one is used. It's older, but the date only breaks the tie when the origin is the same.

## What the rule doesn't guarantee

That a note passes the rule doesn't make it true. The note from the database is a copy from June 2, and the shift may have changed on the 5th. If the fact can be read again and getting it wrong is costly, it's better to read it again.

Nor is it enough for a real memory. The OWASP guide asks, among other things, for access to be controlled on every read and every write according to who is logged in, for a size limit and for checking that no sensitive data is stored. Our lab has no login: Nadia's name is written in the program.

## For you to decide

Fictional case. A library's agent stores: “Leo likes horror stories”. Leo asked for just one, for a school assignment, and never said they liked them. Before you go on, write down which origin it should have, what the rule decides and what would have to be done for that note to be usable.

## To take away

- The state of the job is what happened. The program records it at the end of each step.
- To resume, the program rebuilds the messages from the database. The model doesn't remember anything.
- The model proposes notes. Origin, owner and dates are set by the program.
- A discarded note isn't sent to the model. One that passes the rule can still be wrong.

> **Source:** isolating each person's memory, giving it an expiry and a size limit, controlling access on every read and write and checking for sensitive data are adapted from “Memory & Context Security”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The origin field, the rule, its order and the cases are our own.
