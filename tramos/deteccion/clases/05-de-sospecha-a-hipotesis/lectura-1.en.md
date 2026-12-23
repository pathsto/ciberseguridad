---
original: ea660d969d92
---
# Saying what you would see (8 min)

A **suspicion** is something someone fears: “I think they’re using someone else’s account”. It’s a good start, and it can’t be searched for. Logs don’t have a column that says “strange”.

A **hypothesis** says the same thing in a form the logs can contradict. It has four pieces:

| Piece | Question |
| --- | --- |
| **Actor** | Which account? |
| **Action** | What did it do, in the word the log uses? |
| **Place** | On which machine, and in which source is it recorded? |
| **Time limit** | Between which date and which date? |

A **source** is a log: the one for logins, the one for the database, the one for the network.

## A solved case

**Fictional case.** An astronomy club has a telescope that is handled from a computer, `cupula`. The log `control` records each time an account moves it. Each person has shifts, and every change of shift is written on a list. Nadia says: “I think someone is using my account”.

The hypothesis: “the account `nadia` (actor) moved the telescope (action) from `cupula`, according to `control` (place), between 3 and 9 August 2026 (time limit), outside its shifts”.

**Before looking**, three more things get written down:

1. **What you would see if it were true.** A row with `actor` “nadia”, action “mover” (move) and a time that doesn’t fall in any of her shifts.
2. **What you would see if it weren’t.** All of `nadia`’s rows inside her shifts. Or no rows, with the log working.
3. **Which ordinary explanation would have to be ruled out.** That Nadia stayed a while longer. It’s ruled out with the list of shifts and by asking her.

Only now do you search. These are `nadia`’s rows for that week, in UTC (`hora` is the time and `accion`, the action):

```text
id              hora                  accion
control.log:31  2026-08-04T22:15:08Z  mover
control.log:36  2026-08-04T23:40:51Z  mover
control.log:58  2026-08-06T22:05:30Z  mover
control.log:77  2026-08-08T01:30:12Z  mover
```

Her shifts were Tuesday 4 and Thursday 6, from 22:00 to 24:00. Three rows fall inside. The one from Saturday 8 at 01:30 doesn’t fall in any: it’s what the hypothesis said would be seen. And it isn’t “a while longer”: more than a day had gone by since her last shift.

## Why you write it first

If you look first, anything seems like an answer. You see a row at 23:40, it sounds late and you build the story around it. If you wrote down beforehand what you were going to look for, the 23:40 row doesn’t distract you: it’s inside the shift.

The second point is the one people skip most. If you can’t say what you would see when the suspicion is false, no result is going to change your mind. That isn’t a hypothesis: it’s an opinion.

## An account that exists doesn’t stand out

**ATT&CK** is a public catalogue of attack techniques, put together from known cases. It calls using a real account that isn’t yours *Valid Accounts*, with the number **T1078**. It explains why it’s hard to see: whoever gets in with a username and a password that work doesn’t need to install anything odd. The row that’s left is the same as any other day’s.

That’s why the hypothesis doesn’t look for “a bad row”. It looks for an ordinary row **where it shouldn’t be**: another time, another machine, another table, an account that should already be closed.

In the practice you’ll read that page and its **detection strategy**, DET0560, which says which logs are needed to notice it on each type of system.

> **For reference only:** the technique [T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/), from MITRE ATT&CK. Paraphrase. The idea of writing the hypothesis, the data and the query in one document can be seen in [WMI Module Load](https://threathunterplaybook.com/hunts/windows/190811-WMIModuleLoad/notebook.html), from the Threat Hunter Playbook, by Roberto Rodriguez and contributors. The club, its logs and the table of four pieces are our own.
