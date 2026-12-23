---
original: 46ea03aaa9f3
---
# The orchid house notes

Fictional case. The person who ran the rehearsals in the practice left these notes for whoever is going to look after the orchid house backups. The moments and the files are the ones in the practice. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which command, on which database or file, what you expect and what it gave. For the correct ones, write what supports them. If you didn't do section 2, use `postgres/salidas.txt`.

> **Notes for looking after the backups**
>
> 1. At moment 1, `cp` gave the 600 plants in round 7, and that doesn't show you can copy that way with the program working.
> 2. The copy made with `cp` at moment 2 passed `integrity_check`: its rows are all from one same moment.
> 3. At moment 2, `VACUUM INTO` answered that the database was locked and left no half-made file.
> 4. `restaurada.db` and today's SQLite database have the same number of flowerings, even though one flowering is only in the first and another only in the second.
> 5. The first restore in PostgreSQL ended with code 0, and even so five commands had failed.
> 6. In `ensayo`, permissions were missing because the roles were missing: once they were created on that server, the database was complete.
> 7. If a restore with `ON_ERROR_STOP` and `-1` fails halfway, the new database is left without the tables that had already been created.
> 8. `copia.sql` doesn't have the role passwords, so it doesn't matter who reads that file.
> 9. If `restaurada.db` replaced today's SQLite database, a flowering that someone had deleted would come back.

The next person is going to work with these notes: whatever you don't correct, they'll believe.
