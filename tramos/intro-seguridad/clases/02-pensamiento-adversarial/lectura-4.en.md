---
original: 59c022d598cb
---
# Which version would you use today? (5 min)

**Fictional municipal swimming pool.** The afternoon shift receives two lists. Since yesterday's closing, the schedules and the number of available places have changed. Before opening registration, you need to know which changes management authorized.

## What the command compares

A **manifest** is a list of hashes and file names. When you run `sha256sum -c cierre.txt`, the program takes each name in that manifest, computes the hash of the current file and compares it with the one listed next to it. In these outputs we show only the per-file lines.

```text
$ sha256sum -c cierre.txt
turnos.csv: FAILED
cupos.csv: FAILED
$ sha256sum -c aprobados.txt
turnos.csv: OK
```

`FAILED` means here that the content differs from the closing. `OK` means that it matches the reference of **that run**. The second manifest gathers only the versions approved after the closing. There is no line for `cupos.csv` in that output: the second check did not compare it. An omission does not count as a match.

> **Reference for after your attempt:** [sha256sum(1)](https://man7.org/linux/man-pages/man1/sha256sum.1.html), Ulrich Drepper, Scott Miller and David Madore, GNU Coreutils, option `-c`. Our own example with synthetic files.

## What management decided

**Same fictional pool.** Management keeps a complete record of decisions separately. Read these columns as a table, not as a manifest for `-c`. To fit on the page, the table shows only the beginning of the hash; the comparison uses all 64 characters.

| archivo (file) | huella_nueva (new hash) | estado (status) | autorizo (authorized by) |
|---|---|---|---|
| turnos.csv | 480df381… | aplicado (applied) | dirección (management) |
| cupos.csv | | rechazado (rejected) | dirección (management) |

In the first row, management approved a specific version. In the second, it decided to **reject** the request. That is why there is an authority in both rows, but only one has a new hash. The rejection does not explain how the list of places came to change either.

If a version differs from the closing, keep the change when it matches the approved update. If that approval is missing or the hash does not match, leave the change pending a query. Going back to the closing without reviewing the decisions could undo authorized work.

Before the check, write down which list you would use to open registration and what information you would ask for to resolve the other one. Separate whoever decided on the request from whoever could have edited the file.

## Takeaways

- Distinguish the possible motive from the opportunity the permissions gave.
- Remove only the permission the task does not need.
- Check each version against the reference that corresponds to it.
- A hash lets you compare contents, not identify whoever changed them.
