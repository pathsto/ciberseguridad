---
original: 19e7b24726f6
---
# Solution: the orchid house notes

The wrong ones are **2**, **6** and **8**. The tests were run with the lab files.

## The three wrong ones

**2. `integrity_check` doesn't look at that.** It checks that the file is well built, not that its rows are from one same moment. **Evidence:** the same output that says `ok` shows plants in round 7 and in round 8, and the program changes them all in one transaction. **Smallest test:** run `mirar.sql` on `trabajo/cp-2.db`; you expect a single round and two come out. **What it took:** looking for something that always holds in that database and checking it in the copy.

**6. Creating the roles doesn't repeat the commands that failed.** The `OWNER TO` and `GRANT` ones ran once, failed and were lost. **Evidence:** with the roles already created, `orq_lectura` gets `permission denied for table plantas` in `ensayo`. **Smallest test:** connect to `ensayo` with `-U orq_lectura` and count the plants; you expect 6 and the error comes out. **What it took:** telling the two messages apart. “The role doesn't exist” and “permission denied” are two problems, and the second only shows once the first is fixed.

**8. The file has all the data.** It's true that the role passwords aren't there: they go in `roles.sql`. The conclusion doesn't follow, because the rows are there, in plain text. **Evidence and smallest test:** `grep -A 3 "^COPY public.plantas" trabajo/copia.sql` shows the first plants without connecting to anything or using any role. **What it took:** asking what someone gains by taking the file, besides what's missing from it.

## The correct ones that look like them

- **1** is correct. It came out fine because the changes hadn't reached the file yet. It looks like 2, but it doesn't draw one conclusion too many.
- **3** is correct: refusing is what you expect from a tool that knows a write is in progress.
- **4** is correct: it's 40 and 40. Number 12 is only in the copy and 41, only in today's database.
- **5** is correct: by default, `psql` carries on after an error, and 0 means it reached the end.
- **7** is correct. With `-1` everything is one transaction, and an error also undoes the tables already created. The empty database made by `createdb` stays. With `ON_ERROR_STOP` alone, without `-1`, a half-done restore would be left.
- **9** is correct: it's number 12. Restoring doesn't only lose what's new, it also brings back what had been deleted. If it was deleted because someone asked for it, it has to be deleted again.
