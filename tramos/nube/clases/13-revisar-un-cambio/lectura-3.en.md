---
original: f9370c8fde95
---
# The notebook and the cloud (8 min)

The files say what is wanted, the state records what was done and the cloud has what there is. As long as every change goes through a plan, the three match. Until one night someone goes into the console and changes something by hand.

That difference is called **drift**. It doesn't mean it is wrong: it can be an attack, an oversight or the fix for an emergency.

## A solved case

**Fictional case.** A bell foundry has a rule for getting in to administer its server. Today is Monday:

| | Allowed source in `nube_regla_entrada.taller`, port 22 |
| --- | --- |
| The files | `198.51.100.7/32` |
| The state | `198.51.100.7/32` |
| What there is | `0.0.0.0/0` |

1. **What changed?** The source. The files and the state match, so it didn't come in through a plan.
2. **Who, and what for?** The provider's log says Ema changed it on Saturday night, from the console. Ema says they had to get in from home. There is no written request.
3. **What was decided?** D2: 22 is not opened to the whole internet. What there is breaks a decision.
4. **So it is undone**, and today. The files already say the right thing. The next plan proposes going back to `198.51.100.7/32`, and applying it is enough.
5. **A separate question remains:** did anyone get in between Saturday and today? Closing the rule doesn't answer it. You look in the logs.

## Undo it or write it down

| | It is undone | It is written down |
| --- | --- | --- |
| When | The change breaks a decision, or nobody stands by it | The change is fine, and it is missing from the files |
| What is touched | Nothing in the files: what they already say is applied | The files. Then a plan is requested, and it must not propose anything about that value |

**Doing nothing is a choice too.** OpenTofu takes what there is towards the files. If a good change stayed only in the console, the next plan proposes **undoing it**. It will be one more `update`, in the middle of another change, and if nobody reads it, it is lost.

There is a shortcut that confuses people. OpenTofu has a mode that only brings the state up to date with what there is, `-refresh-only`. It is useful so that the notebook tells the truth. **It doesn't touch the files**: if they still say what they said before, the next ordinary plan is going to propose going back.

## What the notebook keeps

To be able to compare, the state keeps **all the values** of each resource. That can include a database's initial password. Kept on your computer, it is a text file: whoever opens it reads it.

Marking a value as sensitive makes the plan's ordinary output cover it. **It doesn't take it out of the state**, and the plan in JSON brings it in full. The mark tells other programs not to show it.

Three precautions come from that:

- **The state is treated as a secret.** It is kept in an encrypted place, and its list of readers is short. Ask who reads **the file**, and not only who gets into the database. A backup of the state counts too.
- **So is the plan in JSON.** It is for reviewing, and it isn't sent by email or pasted into a chat.
- **A password that was in view is changed.** Limiting who reads from now on doesn't erase what someone already read.

## One to complete

**Fictional case.** At the same foundry, the orders database kept 3 days of backups. In the files and in the state it says 3. What there is is 14: on Thursday, Ema raised it from the console, with a written and accepted request. Complete on your sheet:

- It is…, because…
- What is touched is…
- If nobody does anything, the next plan…

To compare: it is written down, because there is an accepted request and it breaks no decision. The files are touched, and now say 14. And if nobody does anything, the next plan proposes lowering it to 3.

## To take with you

- A plan is read before its summary, and you look for `delete` inside the list: a replacement deletes too.
- A rule gives three answers: it passes, it stops or it can't be known yet. And it is tested with two similar plans.
- A change made by hand is undone or written down. If you don't choose, the next plan does.
- The state and the plan in JSON can carry passwords: who reads those files matters.

> **Sources:** that a plan proposes taking what there is to what the files say, the `-refresh-only` mode and that a saved plan is treated as sensitive data, from [Command: plan](https://opentofu.org/docs/cli/commands/plan/); what the state keeps and why it is treated as sensitive data, from [Sensitive Data in State](https://opentofu.org/docs/language/state/sensitive-data/); that the JSON brings sensitive values in plain text, and that the ordinary output covers them unless you ask otherwise, from [Command: show](https://opentofu.org/docs/cli/commands/show/); what the `before_sensitive` and `after_sensitive` marks are for, from [JSON Output Format](https://opentofu.org/docs/internals/json-format/). They are by The OpenTofu Authors, in English, linked and told in our own words. The foundry is invented.
