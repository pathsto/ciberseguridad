---
original: ab9183e49951
---
# What was decided against what is there (8 min)

A cloud that is well configured today may not be in a month. Someone tries something, gets out of a tight spot or adds a permission, and nobody looks at it again. The gap between what was decided and what is there is called **drift**.

Remembering how it was isn't enough to find it. You need two things in writing: what was decided and what is there today. And a command that always compares them the same way.

## One row, three pieces of data

Each thing that is checked is a **row**, with three pieces of data:

| What is looked at | Expected | Observed |
| --- | --- | --- |
| The agent reads the member spreadsheet | rejected | rejected |
| Minutes the site's credential lasts | 60 | 720 |

What is **expected** comes from the decision. What is **observed** comes from the cloud. If what is expected is copied from the cloud, the two columns will always match and the check says nothing.

In this class the rows come from five places:

| Area | What is asked |
| --- | --- |
| Accesses | Who can do what? On both sides: what has to work and what has to be rejected |
| Credentials | Who receives each one, and how long does it last? Is there any that nobody decided on? |
| Storage | Who from outside does each file reach, with all the rules together? |
| Container | Which account does it run with, what has it mounted, which limits did it lose? |
| Log | Is it on? Which reads does it record? |

The command **looks and doesn't fix**. That way it can be run every day without fear, and a person is the one who decides what to do.

## Three outcomes

Comparing two values gives two results: **same** or **different**. A third is needed: **I could not check this**.

It appears when a file is missing, when the configuration uses something the command can't read, or when nobody gave it access. It isn't “it's fine”, and it isn't “it's wrong” either. It is an open question, and it is written down with its reason.

The dangerous mistake is to program it to carry on regardless. A command that can't find the permissions file and shows “0 differences” is telling the truth, because it found none, and whoever reads it understands something else.

That is why a check ends well only if both are true: zero different **and** zero not checked.

## A worked case

**Fictional case.** A weaving cooperative checks its cloud. The command shows this:

| Row | Expected | Observed |
| --- | --- | --- |
| `role/sitio` reads `moldes/012.pdf` | allowed | allowed |
| `role/sitio` reads `socias/2027.csv` | rejected | rejected |
| `role/avisos` reads `socias/2027.csv` | rejected | `identidad-avisos.json` is missing |
| Minutes of `role/sitio` | 60 | 720 |

1. **First and second:** same. Together they say more than each one alone: the site can do its own job and can't touch what isn't its own.
2. **Third:** it couldn't be checked. The file with the permissions of `role/avisos` is missing. We don't know whether it reads the spreadsheet. Writing “rejected” because no permission turned up would be making it up.
3. **Fourth:** different. We don't know yet whether it is a fault: there may be an approved request. What we do know is that it has to be looked into.

The honest summary: “Two the same, one different, one not checked. We still have to get the permissions of `role/avisos` and run it again”.

Before the check, cover the screen and say the three outcomes. For each one, what you would do next.

> **Source:** the word *drift* for a cloud that moves away from what is looked after, from “Deploy” in the [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: paraphrase, and the definition, the tables and the case are our own. The cooperative is invented.
