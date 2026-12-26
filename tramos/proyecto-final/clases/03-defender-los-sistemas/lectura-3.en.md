---
original: 0289375db3cb
---
# What stays in writing

## Half a page per decision

The code shows what you changed. It doesn’t show what else you could have done or what you lost. That goes in a decision record, with four parts:

| Part | What it answers | Example from the toy library |
| --- | --- | --- |
| Options | What others were there? | Add “approve” to the list, or deny what isn’t listed |
| Choice | Which one, and why? | Both: the first lets people work, the second covers the next oversight |
| Consequence | What gets better and what does it cost? | Whoever adds an action and doesn’t list it will see a 403 |
| How it is confirmed | Which test shows it? | `test_aprobar_solo_equipo`, and the nine tasks |

A consequence with nothing bad in it is suspicious. Almost every change costs something: an extra step, a session that closes, a habit people need to be told about.

## Changing a secret that has been seen

A secret written in a file that is in Git has two lives: the file’s and the history’s. If you delete it from the file and save a commit, the previous commit still has it.

What solves the problem is something else: making **the old value stop working**. The order is to create a new one, make the system use the new one and check that the old one no longer opens anything. Rewriting the history doesn’t replace that step: you don’t know who has an earlier copy.

The new one isn’t saved in Git. Two details trip people up:

- `.gitignore` only works for files Git isn’t tracking yet. If the file was already in a commit, Git goes on saving it even if you list it there.
- A program that reads the secret when it starts uses the old one until you restart it.

Sometimes it can’t be changed today. Then the plan says who accepts leaving it and until what date.

## A backup that was never restored is a promise

That a file exists in the backups folder proves something was written. To know whether it’s any use you have to **restore it**: take it to an empty folder, open it there and compare its data with the original’s.

With SQLite there’s a trap. In the mode La Percha uses, recent changes live for a while in another file, ending in `-wal`. If only the main one is copied, the last thing that happened may be missing, even though the backup opens fine and without complaint. Counting tables doesn’t reveal it. Comparing rows does.

## “Not checked” is an honest answer

Some defences can’t be tested on your computer: a network rule or a system account needs a virtual machine. If you don’t have one, write the configuration anyway and note it **separately**, with two facts: which test is missing and why you didn’t do it. It doesn’t count towards the six.

What doesn’t belong is “it should work”. That sentence doesn’t say whether anyone looked.

## To take with you

- First the test, and watch it fail for the expected reason. Then the change.
- The defence goes in the place all the paths go through.
- Each defence shows both sides: what is forbidden fails and what is needed keeps working.
- A secret that was seen gets changed. A backup gets restored. What wasn’t tested gets said.

> **Source:** the four parts of the decision, from the [ADR Template](https://adr.github.io/madr/decisions/adr-template.html), by Oliver Kopp, Anita Armbruster and Olaf Zimmermann, MIT or CC0 1.0. Revoking, replacing and what complicates rewriting the history, from §9.2 of the [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The `-wal` file and what is lost without it, from §4 of [Write-Ahead Logging](https://www.sqlite.org/wal.html), the SQLite project, public domain. Changes: summary and our own examples.
