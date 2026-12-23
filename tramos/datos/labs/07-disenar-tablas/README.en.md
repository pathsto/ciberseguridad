---
original: e82616f41a84
---
# Designing tables · local practice

For class 7 of Data and databases. It runs on your computer, with no network and as your regular user. You need the `sqlite3` console and Python 3.9 or later. The data are fictional.

| File | What it is |
| --- | --- |
| `club.sql` and `ventas.sql` | The two spreadsheets, each in a table called `planilla` |
| `preparar.sh` | Creates `trabajo/` with `partir-club.sql` and `partir-ventas.sql`, to complete |
| `comparar-club.sql` and `comparar-ventas.sql` | They compare the spreadsheet with your view `unida`: the counts, what is missing and what is extra |
| `check.sh` and `revisar.py` | They review your file |

```sh
bash preparar.sh
sqlite3 -bail trabajo/club.db ".read club.sql"
sqlite3 -bail trabajo/club.db ".read trabajo/partir-club.sql"
sqlite3 -bail trabajo/club.db ".read comparar-club.sql"
bash check.sh          # reviews partir-club.sql; exits with 0 if it’s right
bash check.sh ventas   # the same with partir-ventas.sql
```

Without Bash: `python3 revisar.py preparar`, `python3 revisar.py comprobar club` and `python3 revisar.py comprobar ventas`.

To start a database again, delete its `.db` file from `trabajo/`. `check.sh` doesn’t use it: it runs your file in an in-memory database.

## What `check.sh` reviews

1. That joining your tables gives the same rows as the spreadsheet.
2. That the same happens with another 30 spreadsheets, made up on each run, that follow the same rules. That’s where you notice a column put in a place that works today by chance.
3. That each table has its key, that no fact depends on anything other than the key and that there are no rows the spreadsheet didn’t state.

It reads the names of the spreadsheet’s columns. If you add columns of your own, such as a code for each site, it can’t review the design: that doesn’t mean it’s wrong. It’s for practicing, not for proving who wrote it.

The output is in Spanish. Part 4 of the practice explains each message.

## Maintenance

`bash probar.sh`, as a regular user, causes the three problems, solves the two spreadsheets with the console and tests that the checker rejects several wrong designs.
