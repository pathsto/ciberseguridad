---
original: 7f8417f134ad
---
# Nothing gets lost and nothing goes in twice

## One reader per source

The program in the practice has one **reader** per format: a function that receives a line and its card. It can only end in two ways: it returns an event or it says it doesn’t understand the line. This is the start of the CSV reader:

```python
def leer_csv(linea, ficha):
    try:
        valores = next(csv.reader([linea], strict=True), [])
    except csv.Error as error:
        raise NoSeEntiende(f"CSV mal formado: {error}")
    if len(valores) != len(ficha["columnas"]):
        raise NoSeEntiende(f"tiene {len(valores)} campos y van {len(ficha['columnas'])}")
```

To say so it uses an **exception**: `raise` stops the function, and whoever called it decides what to do. `NoSeEntiende` (“it can’t be understood”) is an exception of our own, created for this.

Why not cut at the commas with `linea.split(",")`? Because of titles like this one:

```text
irene.paz,alta,"Mapas, postales y otros papeles",ok
```

The comma inside is part of the title, and the quotation marks say so. The `csv` module respects them; `split` cuts wherever it sees a comma. With `strict=True`, besides, a quotation mark that never closes is an error, and that’s how a line cut short is found.

## Catch only what you expect

The program that calls the reader saves the line in `rechazados` when it receives `NoSeEntiende`. **Only that exception.** If it caught any of them, with `except Exception`, a typo of yours would send every line to `rechazados`. The program would finish without complaining and the counts would add up.

`rechazados` isn’t a rubbish bin either. There are things in there that no query on `eventos` will find. When a search returns nothing, you have to look there too.

## Running it twice

The program reads the whole files every time. If the `id` is already in either of the two tables, it doesn’t save it again. That’s why you can run it every hour: only what was added at the end goes in.

That has two limits:

- **If you fix a reader,** the old rows stay as they were, because their `id` already exists. You have to delete the database and load everything again from the files. You can, because the originals are still there.
- **If someone replaces the file** with another of the same name, line 5 is no longer the same line 5. This program notices, because it compares with `original`, and stops. One that only looks at the `id` skips the new line without a warning.

## Two identical lines

```text
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
```

There may have been two attempts in the same second. Or just one, recorded or sent twice. The table can’t settle it, so it doesn’t delete: it saves both and, in the second, `repite` (repeats) holds the `id` of the first.

The exact rule: a line repeats another if it’s **the same as an earlier one from the same source, leaving out the arrival time**. The arrival is left out because a batch that is sent again arrives later, and with it two copies would never be the same. `repite` always points to the first, even if there are three.

When you count, do both counts: with the repeated ones and without them (`WHERE repite IS NULL`). If they differ, the result is a range, and saying so is part of the answer.

The same event seen by **two sources** is something else. The agent’s change is in its own log and in the catalogue’s. Neither repeats the other: they are two witnesses, and it’s worth keeping both.

## The three counts

1. The lines in each file are the events plus the rejected ones.
2. Running it again adds no rows.
3. From ten random events you get back to their original line.

All three check that **nothing gets lost or duplicated**. None of them checks whether the reader **understood correctly**. That’s checked with lines whose answer you already know, because you worked them out by hand.

## To take away

- Normalizing is interpreting. That’s why the original is kept and the `id` leads to it.
- What’s missing is left as NULL; what isn’t understood, as `desconocido`; what can’t be read, in `rechazados` with its reason. Never as `éxito`.
- A time with no zone isn’t guessed: the line says it, the card says it or it doesn’t go in.
- A repeated line is marked and not deleted. Counts that add up don’t prove the columns are right.

> **Source:** why the separator can go inside a field and what `strict` does, from the [csv guide](https://docs.python.org/3/library/csv.html), by the Python Software Foundation; link only. That these functions are normally performed without altering the original logs, from §3.2 of [guide SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), by NIST, in the public domain in the United States. Keeping the original so it can be processed again, from `event.original` in [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), by Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). The program, the rule for `repite` and the three counts are our own.
