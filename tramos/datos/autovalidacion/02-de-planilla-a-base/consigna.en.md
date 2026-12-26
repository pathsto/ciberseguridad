---
original: 9460b758510a
---

# Challenge 2 · Turn a spreadsheet with repeated data into a database that is not left half done when it is changed

It covers classes 6 to 9 and can be solved with what you have seen up to class 9.

**The whole challenge uses classes to go deeper:** 6, 7, 8 and 9. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You get a spreadsheet that repeats data and contradicts itself. You split it into tables, make the database reject what breaks the rules and write a short program that changes two things together or neither. You validate your work with an agent or with the list for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The class readings, the [SQLite](https://www.sqlite.org/lang.html) documentation and that of [Python’s sqlite3 module](https://docs.python.org/3/library/sqlite3.html) are fine. The assistant comes in only to validate.
- **Where to do it.** On your computer, with SQLite 3.37 or newer and Python 3.8 or newer, as in class 9.
- **How long it takes.** Between two and three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to class 10 or to another stage even if you have not finished it.

## The case

Fictional case. A group walks dogs in the neighborhood. Each row of its spreadsheet says that a dog went on an outing. The names are in Spanish: `renglon` is the row number; `dia`, the day; `turno`, the shift, `mañana` (morning) or `tarde` (afternoon); `paseador`, the walker, and `cel_paseador`, their cell phone; `plaza`, the park; `chapa`, the number on the dog’s collar tag; `perro`, the dog’s name; `familia`, its family, and `cel_familia`, their cell phone.

| renglon | dia | turno | paseador | cel_paseador | plaza | chapa | perro | familia | cel_familia | a_favor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 71 | Milo | Arce | 555-0211 | 4 |
| 2 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 72 | Nube | Arce | 555-0211 | 4 |
| 3 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 75 | Milo | Bordón | 555-0223 | 1 |
| 4 | 2027-08-02 | mañana | Omar | 555-0302 | Norte | 78 | Tango | Cueto | NULL | 2 |
| 5 | 2027-08-02 | tarde | Julia | 555-0301 | Río | 80 | Pampa | Dávila | 555-0247 | 0 |
| 6 | 2027-08-02 | tarde | Julia | 555-0301 | Río | 71 | Milo | Arce | 555-0211 | 4 |
| 7 | 2027-08-03 | mañana | Omar | 555-0302 | Norte | 75 | Milo | Bordón | 555-0223 | 1 |
| 8 | 2027-08-03 | mañana | Omar | 555-0302 | Norte | 80 | Pampa | Dávila | 555-0288 | 0 |
| 9 | 2027-08-03 | tarde | Julia | 555-0301 | Norte | 78 | Tango | Cueto | NULL | 2 |
| 10 | 2027-08-03 | tarde | Julia | 555-0301 | Norte | 72 | Nube | Arce | 555-0211 | 4 |

`a_favor` is the number of prepaid walks that family has left **today**. The ten rows have already been deducted.

The group’s rules:

1. **Families.** The name is not repeated. They have one cell phone or none, and two families can give the same one. Prepaid walks are a whole number that is never missing and never goes below 0.
2. **Dogs.** Each one wears a tag with a number that is not repeated and belongs to one family only. Two dogs can have the same name.
3. **Walkers.** The name is not repeated. Each one has a cell phone, and that cannot be missing.
4. **Outings.** An outing belongs to one walker, on one day and one shift, and goes to one park only. The shift is `mañana` or `tarde`. A walker does not do two outings on the same day and shift. Two walkers can go out at the same time, even to the same park.
5. **Sign-ups.** A dog is signed up only once for each outing. Only dogs and outings that exist are signed up.
6. **The only thing that can be missing** is a family’s cell phone.
7. **Signing a dog up for an outing uses up one of its family’s prepaid walks.** Both things are done or neither is.

If two rows give different cell phones for the same family, the one from the most recent day is valid.

Whoever does the sign-ups makes sure a dog is not on two outings at once: the database does not have to check it.

## Prepare the spreadsheet

It is in [`planilla.sql`](planilla.sql), which creates a table called `planilla` (spreadsheet) with those ten rows. From this challenge’s folder:

```sh
sqlite3 paseos.db < planilla.sql
sqlite3 paseos.db
```

The second command opens the console. If you do not have `sqlite3`, with Python 3.12 or newer `python3 -m sqlite3 paseos.db` opens another one: paste the text of `planilla.sql` there. On Windows, where it says `python3` try `py`. To start again, delete `paseos.db`.

## What to do

**1. The tables.** Write `base.sql`: it creates your tables and fills them from `planilla`. That loading is done only once, with this spreadsheet. Each fact is kept in one place only. For each table write down its key and which rule supports it. There has to be somewhere to record Vera, a new walker who has not gone out yet, and a family that paid for walks and has not brought its dog yet.

**2. Back to the spreadsheet.** Write a query that joins your tables and returns the same columns as `planilla`, without `renglon`. Compare it with `planilla` in both directions and count the rows. Explain each difference.

**3. A small change.** The Arce family’s cell phone is now 555-0219. Show which rows you are going to touch, make the change and show how many it touched. In how many rows of the query from part 2 can you see it?

**4. What does not get in and what does.** Test on a copy of the database. For each of rules 1 to 6, at least one row that breaks it, with the error it gave. And at least four valid rows that look wrong at first sight, with the rule that allows them.

**5. Sign up entirely or not at all.** Write `anotar.py` (“sign up”): it receives the day, the shift, the walker and the tag, and makes the two changes of rule 7. If something goes wrong, it changes nothing and says so. Try it with these six cases, always starting from the database as it was at the end of part 1, and write down how many sign-ups there are and how many prepaid walks each family has, before and after:

| Case | Request |
| --- | --- |
| a | Tag 71, on Omar’s outing on the morning of 2027-08-03 |
| b | Tag 80, on Julia’s outing on the afternoon of 2027-08-03 |
| c | Tag 71, on Julia’s outing on the morning of 2027-08-02 |
| d | Tag 99, on Omar’s outing on the morning of 2027-08-03 |
| e | Tag 71, on an outing of Omar’s on the morning of 2027-08-09 |
| f | Tag 75, on Julia’s outing on the afternoon of 2027-08-02, and the program is cut off between the two changes |

If you want, start with these lines. With `isolation_level=None`, Python does not open transactions on its own:

```python
import os, sqlite3, sys

dia, turno, paseador = sys.argv[1], sys.argv[2], sys.argv[3]
chapa = int(sys.argv[4])
con = sqlite3.connect("paseos.db", isolation_level=None)
```

Case a is requested like this: `python3 anotar.py 2027-08-03 mañana Omar 71`. For the cut, `os._exit(9)` between the two changes is enough, only in that test.

## What you have to achieve

1. **Each fact is in one place only and nothing was lost.** The tables hold up under the rules, not only with these ten rows, and joining them brings the spreadsheet back, except for what you corrected on purpose (parts 1, 2 and 3).
2. **The database rejects what breaks the rules and lets in what follows them** (part 4).
3. **A sign-up is made entirely or not at all,** in all six cases (part 5).

## What you hand in

A single text with `base.sql`, the query from part 2, your tests with what the database answered, `anotar.py` and the table of the six cases.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your five parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can say it ran something it did not run, misread a constraint or approve too much. Do not believe it without looking:

- **If it says a bad row gets in,** ask for the `INSERT` written for your tables and run it on a copy, with foreign keys turned on.
- **If it says a good row does not get in,** do the same. Look for the rule that allows it.
- **If it says something is left half done,** ask for the exact request. Run `anotar.py` on a copy and count before and after.
- **If it proposes other tables,** ask which rule yours break. That another design is possible is not a fault.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has a list of rows to try on your tables, the results of the six cases, the most common faults and a solution. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have the specific case that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know how many tables you need.** Take each column and ask yourself what you need to know for it to be settled. Those with the same answer go together. Go back to [reading 2 of class 7](../../clases/07-disenar-tablas/lectura-2.en.md).
- **Filling a table gives `UNIQUE constraint failed`.** There are two rows for the same thing, and they contradict each other. Look at them and use the cell phone rule.
- **The join gives too many or too few rows.** Go back to [reading 3 of class 7](../../clases/07-disenar-tablas/lectura-3.en.md).
- **A bad row gets in.** Look at what the constraint you wrote lets through, above all if the value is missing or is not a number. Go back to [reading 2 of class 8](../../clases/08-restricciones/lectura-2.en.md). If it is a foreign key, to [reading 3](../../clases/08-restricciones/lectura-3.en.md).
- **`foreign key mismatch`.** The foreign key points to columns that are not a key or `UNIQUE` on the other side, or one of them is missing.
- **The program reports the error and something was saved.** Look for which statement runs after the message. Go back to [reading 3 of class 9](../../clases/09-transacciones/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the data and the rules are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
