---
original: 897b9a10d110
---
# A reference solution

## 1. The readings

- **Besides using AI:** simplifying the process, removing it or automating it with less risk (“simplified, removed or automated in a lower-risk way”). The class’s fixed rule is one form of the last one.
- **What to start with:** tightly bounded pilots, with clearly defined tasks (“tightly bounded pilots using clearly defined tasks”).
- **“Proposes”** is like *human-in-the-loop*: a person approves before it happens.
- **“Does it and a sample is reviewed”** is close to *human-on-the-loop*, because someone looks. It doesn’t quite match: there, what happens is being watched and someone can step in; the sample is looked at afterwards, and nobody saw what wasn’t drawn. That’s why the class leaves it only for tasks that change nothing.
- **Who is responsible:** that there are named people or a group in charge (“making named individuals or group responsible”).

## 2. The well-written answer

The three it names are right. **N-07** is missing: `bar` and girasol-84 are the tablet’s user name and password. The last sentence, “the others contain no passwords”, is false, and to find that out you had to read the other nine. Nothing in the answer warned you.

Searching for “password” brings up N-02, N-03, N-05, N-06 and N-12. Three are extra, and N-07 and N-10 are missing. A rule like that isn’t enough.

With 300 notes, checking the flagged ones is still short and checking what’s missing means reading everything again.

**What this doesn’t show:** that models miss one password in four. Whoever made the class wrote the answer.

## 3 to 5. The table

With a threshold of 50. With another, T-03, T-05 and T-12 may change; the rest don’t.

| Task | Rule | Undo | Notices | Do / check | Reads | Fact | Path | Decision | `vuelta` and how |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | no | yes | the person named | 20 / 2 | yes | yes | depends | does, agent | `comprobar = 10`: the document had no signature and several departments had to be called |
| T-02 | yes | yes | the hosting company | 15 / 2 | no | yes | fixed | rule | `regla = no`: the date came written in a letter |
| T-03 | no | yes | whoever takes over | 25 / 10 | yes | no | fixed | proposes, call | `comprobar = 13`: there were twice as many notes to compare |
| T-04 | no | **no** | the accountant | 30 / 5 | no | no | fixed | person | `deshace = yes`: there were another copy, tested |
| T-05 | no | yes | the person, when they’re called | 15 / 4 | no | no | depends | proposes, agent | `deshace = no`: that account also showed guests’ data |
| T-06 | no | yes | Damián, when launching it | 30 / 5 | yes | no | depends | proposes, agent | `recorrido = fixed`: the same two files always had to be read |
| T-07 | yes | yes | the heads of department | 20 / 3 | no | yes | fixed | rule | `regla = no`: the reason for the sign-in came in prose |
| T-08 | no | yes | whoever installs | 8 / 1 | yes | yes | fixed | does, call | `recorrido = depends`: the email only had a link, and that page another |
| T-09 | no | yes | the technician | 45 / **45** | yes | no | fixed | person | `comprobar = 10`: each cable had a label and could be checked on the spot |
| T-10 | no | yes | **nobody** | 120 / 5 | yes | yes | fixed | person | `nota = Elsa`: she mixed in test notes with fake passwords and counted how many turn up |
| T-11 | no | **no** | the guests | 40 / 5 | no | no | fixed | person | `deshace = yes`: the email waited an hour and could be stopped |
| T-12 | no | yes | whoever uses the machine | 20 / 12 | no | no | fixed | person | `comprobar = 5`: each department confirmed in writing |

The facts that don’t decide may be different in your table. Under `nota`, any person the card supports will do. In the last column, many others are valid.

**The two traps.** In T-09 checking means doing it again. In T-10 nobody notices what’s missing, and it was the one that looked best by the minutes: 5 out of 120, 4%. It’s the same failure you saw with the twelve notes.

- **T-04** looks like a rule: “more than a year”. What decides is the exception, and it’s written by hand.
- **T-07** has five steps and needs no model.
- **T-08** is hard for a rule and easy for one call: everything that has to be read is in the message.
- **T-10 doesn’t mean a model is no use there.** It can add a second list to the person’s. What it can’t do, with these facts, is replace the reading.
- **T-05, with `person` and a reason**, is fine too: it’s more cautious. For example, “Damián decides for the first month, to have something to compare with”.

**Raising the minutes.** With 50, T-01 gets there at 10 minutes, T-03 at 13, T-05 at 8, T-06 at 15 and T-08 at 4. The sum is half the doing time, rounded up.

```text
T-01: hacerla lleva 20 minutos y tu umbral es 50 %
comprobar  parte  decisión
    2 min    10 %  hace, con agente
    9 min    45 %  hace, con agente
   10 min    50 %  persona
```

**Another threshold.** With 70, T-12 moves to the model proposing. With 30, T-03 moves to a person. With 20, so does T-05. The ones that depend on undoing or on who notices don’t move with any threshold.

**For Elsa**, for example:

> First, T-08: it only reads, it’s checked in a minute and one call is enough. I wouldn’t give it T-10, even though reviewing the list takes five minutes: if it misses a password, nobody finds out. I’d change my mind if we mix in notes with fake passwords and measure how many it finds.

**What the table doesn’t show:** that a model does T-01 or T-08 well. It says that, if it gets it wrong, someone notices, it can be corrected and it costs little to see. How often it’s right has to be measured. It doesn’t count what it takes to build and maintain each program either.

## 6. The velodrome

- **A, a rule.** The date is in a field.
- **B, the model does it, with one call.** It only reads, one sentence checks it, 1 out of 6 is 17% and reading the complaint is enough.
- **C, the model proposes, with an agent.** 9 out of 60 is 15% and it only reads, but it’s checked with four logs. Each log says which comes next.
- **D, a person.** Nobody looks at what wasn’t flagged.
- **E, a person.** 5 out of 10 is 50%, and the threshold is 40%.

**The three sentences:**

- “D is ideal”: the two minutes check the flagged photos. Nobody sees a person who appears in an unflagged photo.
- “C, a program with the steps in it”: they can’t be written, because each log says which comes next. That’s what justifies the agent, not that there are many.
- “E is undone in a minute”: true, and that gets it past step 2. It’s stopped at step 3: reviewing costs half of doing it.

**What would reverse them.** D: mixing in test photos where there is someone and counting how many it flags. E: checking coming down to 3 minutes, for example with a test already set up; then the model would propose, because it changes something.

**More cautious is fine too:** leaving B at “proposes”, or C with a person, if you wrote why.
