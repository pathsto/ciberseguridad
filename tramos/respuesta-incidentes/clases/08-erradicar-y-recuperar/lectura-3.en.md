---
original: 45930770cbb9
---
# Which backup, and when to open (8 min)

The machine is going to be fine. The data is missing. There are backups from each day, and it is tempting to use the last one: it loses the least work. It is also the one most likely to carry the damage.

## Three questions for each backup

**1. Does it open?** A backup that doesn't open is no use for restoring. Nor does it say what it had: it isn't known whether its data was right.

**2. Is it whole?** SQLite, a database that lives in a single file, comes with a check:

```python
import sqlite3
base = sqlite3.connect("file:copia.db?mode=ro", uri=True)
print(base.execute("PRAGMA integrity_check").fetchone()[0])
```

`mode=ro` opens it for reading only. The answer from this test backup is `ok`. Inside, a poster worth 4,000 is listed at 40.

**3. Is the data what it should be?** `integrity_check` looks at the form: pages, indexes, badly built rows. **It doesn't know how much a poster costs.** For that you need something from outside: a printed list, a log kept on another machine.

## The first altered record

You start with the oldest backup and move forward. In each one, a value that changed has to have an operation in the log that explains it. The **first altered record** is the first one nobody explains. You restore from the last backup **before** that value.

If the backups or the log were within the intruder's reach, they aren't a reference either. You have to say why you trust them.

## What happened after the backup

Going back to that backup loses everything that came after, the good things too. The log lets you **replay** it. With each operation there are four possibilities:

| | What you do |
| --- | --- |
| **It is already** in the backup | Nothing: loading it again would duplicate it |
| **Someone confirms it,** with a payment or because they did it | It is loaded |
| **It is known to be foreign** | It isn't loaded, and it is noted |
| **It isn't known** | It isn't loaded yet. It is noted as **doubtful,** with what is missing to settle it |

A doubtful one isn't a failure of the work. Hiding it is: someone may ask about that purchase tomorrow.

A sale made at an altered price **happened**. It is loaded with what was charged. The correct price goes in the list of products.

Everything is done in a **new** database. The backups are kept as they are.

## Before opening

“It seems to work” isn't a criterion. You write it beforehand, with the machine still closed:

- **What has to be true,** and how it is tested. “The old key doesn't get in, tried from another machine”.
- **Which signal forces you to go back.** “A price that changes without its operation”. With who decides and what is done.
- **Until when it is watched.** With a date, and long enough for things to happen: if a task runs on Mondays, watching until Sunday doesn't see it.

NIST asks for the same: check the backups before using them, verify what was restored and fix the cause before putting it into production, and declare the recovery over according to criteria.

## To decide without help

**Fictional case.** A plant nursery has three backups of its database, from 6:00. In Monday's, lavender costs 900. In Tuesday's, 900. In Wednesday's, 90, and `integrity_check` gives `ok`. The log, kept elsewhere, has no price change. They got in on Tuesday at 23:00. On Tuesday at 10:00 there was a sale with its payment; on Wednesday at 2:00, another that nobody recognises or rules out. Write on your sheet which backup you restore from, what you load and what you note down. The answer is at the end of the practice solution.

## To take away

- What was left behind comes from comparing. The entry point, often, doesn't: it was already there before.
- If they had `root` permissions, you reinstall, and take care over what goes on top.
- `ok` says the backup is well formed, not that its data is true.
- What wasn't looked at and what is still in doubt gets written down. It isn't rounded up to “clean”.

> **Source:** checking backups before using them, verifying what was restored and fixing the cause before production, and finishing according to criteria, from RC.RP-03, RC.RP-05 and RC.RP-06 in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), by NIST, public domain in the United States. What the SQLite check looks at, from [PRAGMA integrity_check](https://www.sqlite.org/pragma.html#pragma_integrity_check), public domain. Changes: paraphrase. The table of operations, the example criteria and the nursery are our own.
