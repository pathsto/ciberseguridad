---
original: de0a1bc466ca
---
# How much is lost and how long it takes

## Two numbers for deciding

A backup is a snapshot. What changed afterwards isn't there. Fictional case: the club copies its database every night at 23:00. On Thursday at 18:00 the disk breaks. The last copy is Wednesday's.

- **What is lost:** the changes between Wednesday at 23:00 and Thursday at 18:00, nineteen hours.
- **How long it takes:** getting another machine, installing, restoring, checking and opening again.

At work these have names. The **RPO** (*recovery point objective*) is the moment you have to be able to go back to: how much loss is tolerated. The **RTO** (*recovery time objective*) is how long the system can be down before the damage is unacceptable. Both are **objectives** that the organisation chooses according to what it costs them. What you measure in a rehearsal says whether they're met.

If the club tolerates losing two hours, copying once a day isn't enough, however perfect each copy is. If the restore takes six hours and the limit is one, it isn't either.

Measure the whole rehearsal, not just the command. And with data of a size close to the real one: restoring a database of six rows doesn't say how long one of six million takes.

## The newest copy isn't always the one that works

A copy keeps the mistakes too. If someone accidentally deleted the member list on Tuesday, Tuesday night's copy is perfect and doesn't have them. You have to look for one from **before** the mistake.

That's why it's worth keeping several and not always overwriting the same one. A well-known rule, **3-2-1**, proposes three copies of what matters (the original and two more), on two kinds of media and one somewhere else. A copy on the same disk as the database is lost along with it.

To choose a copy, three questions, in this order:

1. Is it from **before** the problem?
2. Is it **consistent**? You have to restore it and look for something that must always hold: a total that adds up, two things that change together.
3. Of the ones left, which is the **newest**?

If you start with the third, you end up restoring the problem.

## The copy is worth as much as the database

Whoever has the copy has the data. They don't need a role or a permission in the database: they read the file. A tightly closed database with a copy in a folder anyone can open is open.

At the very least, look at who can read the file, where it's kept and when it's deleted. If it leaves the machine, it has to be encrypted.

## You decide

Fictional case. A rowing club enters registrations and payments every afternoon. Each registration is saved together with its payment, in the same transaction. Today is Friday. At 9:00 they found out that on Thursday at 16:00 a program gave every member the same category. They have three copies:

| Copy | How it was made | When restored into a new database |
| --- | --- | --- |
| Tuesday 22:00 | `VACUUM INTO` | 80 registrations and 80 payments |
| Wednesday 18:00 | `cp`, with the program open | `integrity_check` gives `ok`; 91 registrations and 88 payments |
| Thursday 22:00 | `VACUUM INTO` | 97 registrations and 97 payments |

Before moving on to the check, write which one you'd restore, into which database, and what you'd do with the one in use.

## To take with you

- Copying a database file while it's being written can give a mixture that opens without complaint. Ask the database for the copy.
- A backup is tested by restoring it into a new database and comparing rows, constraints and permissions.
- `pg_dump` doesn't carry the roles, and `psql` can end with code 0 after failing.
- Before choosing a copy: that it's from before the problem, that it's consistent and, only then, that it's the newest.

> **Source:** RPO and RTO, adapted from §3.2.1 of [Contingency Planning Guide for Federal Information Systems](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), NIST SP 800-34 Rev. 1, public domain. Changes: summary, translation and our own example. The 3-2-1 rule, from [Data Backup Options](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf), by Ruggiero and Heckathorn for US-CERT, which is only linked and summarised. That the copy has to be protected with encryption, from [Security-in-a-Box](https://securityinabox.org/en/files/backup/), Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), summarised. The cases are our own.
