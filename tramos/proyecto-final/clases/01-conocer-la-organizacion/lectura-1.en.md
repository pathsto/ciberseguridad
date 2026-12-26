---
original: 9a4b2c9666e6
---
# Look before you touch

## Why start like this

You’re asked to look after a system other people built. The first thing you see is usually something badly done, and you feel like fixing it. There are two reasons to wait.

- **You don’t know what depends on it.** The odd account may be the one the nightly backup uses.
- **Nobody has told you yet what you may change.** Knowing how to do it isn’t the same as being authorised.

This phase leaves five short documents: the normal-use result, an inventory, a diagram, a table of who can do what and an agreement. The project’s other phases rest on them.

## Normal use

**Normal use** is the list of tasks people do every day and that have to go well. It is useful for two things:

1. **Getting to know.** If you write down how everything is before and after a task, you see what it really touches.
2. **Comparing.** Later on you’ll change things. If the tasks passed before and now one fails, something that changed in between broke it.

The tasks passing doesn’t say the system is secure. It says those tasks work.

## The inventory

The **asset inventory** lists what the work depends on: programs, data, equipment, services from other companies and people. NIST’s guide for small businesses suggests writing down, for each thing, what it’s used for, who is responsible for it, what sensitive data it has and what happens if it’s lost.

In the project we add a column: the **evidence**, which says where what you wrote came from. There are three origins, and they aren’t worth the same:

| Origin | Example | What can go wrong |
| --- | --- | --- |
| What someone says | “We make a backup every day” | It may be a wish, or no longer be true |
| What a file shows | There are two backups in the folder | There may be others somewhere else |
| What you saw happen | You ran the backup and a file appeared | It holds for that one time |

## A worked example

Fictional case. A toy library lends board games. Delfina coordinates it and Omar fixes the computer. A program sends reminders by email. Omar says: “Every night a backup of the spreadsheet is saved”. In the `copias` folder there are three files, and the latest is dated five weeks ago.

| id | que_es (what it is) | quien_responde (who is responsible) | datos_sensibles (sensitive data) | si_se_pierde (if it’s lost) | evidencia (evidence) |
| --- | --- | --- | --- | --- | --- |
| planilla | Loans and phone numbers | Delfina | Names and phone numbers | Nobody knows who has each game | `prestamos.ods` |
| copias | Three files; the latest, from five weeks ago | Omar | The same | There’s nothing to recover from | `copias/` |
| correo | Another company’s service that sends the reminders | The company; Omar has the password | Addresses and texts | Reminders are given by phone | Omar said so; still to be seen |

Look at three decisions:

1. **The second row says what is there, not what Omar said.** The two don’t match. That doesn’t prove Omar is lying: the backups may now go somewhere else. It goes on the list of what isn’t known: “Where are the backups from the last five weeks?”.
2. **The email service is there, even though it isn’t the toy library’s.** If it fails, the work stops all the same. What changes is who controls it.
3. **Nobody fixed anything.** The inventory says how things are today.

## What isn’t known is submitted too

A list of open questions looks like half-finished work. It’s the other way round: someone reading an inventory with no doubts at all can’t tell what you checked from what you assumed. A good open question says what is missing and how you would find out.

> **Source:** the inventory columns and the idea of identifying before protecting, adapted from “Identify” in [NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, SP 1300](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf), by the National Institute of Standards and Technology, public domain in the United States. Changes: summary, our own translation, evidence column and example.
