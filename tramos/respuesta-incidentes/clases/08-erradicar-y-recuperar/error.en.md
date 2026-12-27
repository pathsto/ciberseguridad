---
original: 12928c8d74f0
---
# The report for opening

Fictional case. Iván made another attempt, in another folder and with another database, and asked an assistant for the report for Marta. The report was written for this class. It is tidy and sounds sure of itself. **Three of the nine statements are wrong:** the outputs or the facts of the case contradict them, or aren't enough to say them.

This is what their tree, `otro` (other), gave:

```text
Each way back, on trabajo/otro
  the key they got in with                no
  a key nobody explains                   no
  a task nobody explains                  no
  a sudo permission nobody explains       no
  tonight, when respaldo.sh runs          ADDS a key to root
The radio's own access
  Iván                                    gets in
  Lucía                                   gets in
```

This, two of the backups:

```text
copia-15: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza                600
  5  Disco de coplas   12000
  6  Calco               900
  sales: 10, from 97 to 107. Total: 172000
```

```text
copia-16: doesn't open. SQLite says: file is not a database
```

And this, their new database, which starts from `copia-14`:

```text
nueva: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza               6000
  5  Disco de coplas   12000
  6  Calco               900
  7  Gorra              9500
  sales: 13, from 97 to 113. Total: 143100
```

The price list, the log, the confirmations and the scope are those of the practice. According to them, the confirmed operations from after `copia-14` are 104, 105, 106, 108, 109, 111, 112, 113 and 114.

For each statement you mark, write **the evidence that refutes it**, with its line, and **the smallest test** that shows it: what you would look at or run, and what you expect to see. For the others, write what supports them.

> **Report for opening**
>
> 1. The `W3PN` key no longer opens anything in `otro`, and Iván's access wasn't taken away.
> 2. There is no foreign key in `root`, and it will stay that way after opening.
> 3. `otro` was tried through five routes. That test says nothing about the programs in `/usr/bin`.
> 4. `copia-15` is well formed and no use: no operation explains the price of the Taza (mug).
> 5. `copia-16` doesn't open because the intruder damaged it.
> 6. In the new database, the Taza costs 6,000, and sale 108 is listed at 600 each. Both things are right.
> 7. The new database has all the confirmed operations: it opens, gives `ok` and adds up to 143,100.
> 8. Reinstalling `tienda` wasn't enough: if the `W3PN` key came back with the configuration, they could get in anyway.
> 9. Sale 107 isn't in the new database. That doesn't mean it didn't happen.

With this report, Marta is going to decide whether to open.
