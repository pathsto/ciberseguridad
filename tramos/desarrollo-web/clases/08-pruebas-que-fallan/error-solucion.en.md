---
original: c63114c6389b
---
# Solution: the notes about the loans

The wrong ones are **2**, **4** and **7**. Each change was run in a copy of `prestamos/`.

## The three wrong ones

**2. Without `commit`, `test_prestar` still passes.** `prestar` and `prestados` use the **same connection**, `self.base`, and a connection sees what it wrote itself, even unconfirmed. **Minimal test:** delete `base.commit()` from `prestar` and run: all three pass. **What it took:** asking where you’re reading from. The error is real, because when the program closes the loan would be lost, and these tests don’t see it. You’d need a database in a file and to read it from another connection, like `guardados` in the practice.

**4. Storing 1 in `dias` makes nothing fail.** `test_prestar` compares what `prestados` returns, and that query only asks for `libro`. **Minimal test:** change `(libro, socio, dias)` to `(libro, socio, 1)` and run: all three pass. **What it took:** looking at which columns reach the comparison. “It looks at the database” doesn’t mean it looks at the whole row.

**7. Storing before checking does get noticed.** The `ValueError` is raised just the same, and `assertRaises` is satisfied. But `test_no_presta_de_mas` has another line: it requires Ada to have nothing, and now Ada has `El mapa`. **Minimal test:** move the two lines of the `if` below `base.commit()` and run: it fails with `['El mapa'] != []`. **What it took:** reading the test to the end.

## The right ones

- **1.** The only one that asks for too many asks for 60, and 60 is over 30 too. A test with 22 days would warn you.
- **3.** It’s similar to 4: something breaks and nothing warns. The note gets it right. You’d need two loans, and to return one.
- **5.** `from prestamos import …` names the function. You get an `E`, for error, and not an `F`: it never got to compare anything.
- **6.** Each test has its own database in memory. None finds what another one left.
- **8.** `test_prestar` and `test_no_presta_de_mas` don’t call `devolver`.
- **9.** None asks for 0 days or fewer. It’s the same gap as in 1, at the other end.

**2** is the one most worth remembering. The note describes a real problem and credits the test with something it can’t see.

> **Source:** that any other exception is an error and not a failure, from the [unittest](https://docs.python.org/3/library/unittest.html) documentation, by the Python Software Foundation: link and paraphrase only. The case is our own, and the nine results come from the log of the lab’s test run.
