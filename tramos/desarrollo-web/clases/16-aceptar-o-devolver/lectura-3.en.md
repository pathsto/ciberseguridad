---
original: 6b0d1be3c798
---
# Yours, with the same care

The questions you ask of someone else’s proposal are also useful before writing your own. The order changes: now you answer them first.

## Before the code, the rule

Fictional case. A rowing club records which boat each person used. The request: “record when each boat was returned”. It looks like one column. Before adding it, you have to decide:

- Who sets the date? The server, at that moment. If it comes in the form, anyone can send another one.
- What happens if someone presses “returned” twice? Does the first time stay, or the last?
- And if it was marked by mistake and is undone?
- Who can do it, and who can see the date?
- What’s shown for the boats returned **before** this change?

Each answer is a rule and also a test. The one that isn’t written down is decided by the code, without telling anyone.

## What isn’t known

The last question is the one most often solved badly. For the old loans, the return time isn’t known. Putting today’s, or copying the time they went out, fills the gap with a false piece of data that nobody can later tell from a good one. In a database, “not known” is written `NULL`, and the page says in words that this piece of data is missing.

## The database already has rows

Editing the file that creates the tables doesn’t change a table that already exists. You need a **migration**: a numbered step that takes the database from one version to the next. The lab comes with the program that runs them already made:

1. it looks at the version number stored in the database (`PRAGMA user_version`);
2. it makes a copy of the file;
3. it applies the pending steps in a **transaction**, that is, all or none, and raises the number.

The step is up to you. To add a column: `ALTER TABLE prestamos ADD COLUMN devuelto_en TEXT` (*prestamos*, loans; *devuelto_en*, returned at). The rows that were already there are left with `NULL`. SQLite doesn’t let you use `DEFAULT CURRENT_TIMESTAMP` there; and if it did, it would make the date up.

## A test that fails when it has to fail

Testing that “pressing twice doesn’t change the time” looks easy: press, press again and compare. But both things happen within the same second, and the time comes out the same **even if the code is wrong**. You have to prepare a loan with an old date, set by hand in the database, and only then press.

To find out whether a test warns, break the rule for a moment, watch the test fail and put the rule right again.

## Commits that can be read one at a time

One commit per reason: the migration; the rule, with its tests; what’s seen on the page. Whoever reviews can read each one without holding the others in their head, and if what’s seen has to be undone, the database isn’t undone with it. The message says what changes and why. Before each one, `git diff --staged` shows what’s about to go in.

## The clean folder

In your folder there are things that aren’t in any commit: the environment, the database, a file you forgot to add. Everything works there. To find out whether **what you hand over** works, you clone the repository into another folder and follow only the README’s instructions.

## To decide

Fictional case. At the rowing club, Tadeo hands over a change: one commit, “Returns”, with the column added in `esquema.sql`, the time set by the server and a test that returns a boat and checks that there’s a time. On that machine, the database was deleted and created again, and everything works. The club has two years of loans stored. Think about what you’d answer before going on to the check.

## To take with you

- Tests passing says that what they look at happens. What they look at, you read yourself.
- A proposal goes in if it does what was requested, keeps what was promised and brings nothing extra. It doesn’t have to be the way you’d have written it.
- Sending back with evidence is the line and a test that fails before and passes after.
- What isn’t known is stored as not known.

> **Source:** that each change should bring its tests and a single thing, from “What is Small?”, in [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). What can be added with `ADD COLUMN`, from [ALTER TABLE](https://www.sqlite.org/lang_altertable.html); the version number, from [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version); the copy, from [VACUUM INTO](https://www.sqlite.org/lang_vacuum.html#vacuuminto), by SQLite, in the public domain. Changes: summary and our own cases.
