---
original: 0cacd036d761
---
# Solution: the group’s notes

The wrong ones are **3**, **5** and **6**. The tests were run with the lab files.

## The three wrong ones

**3. The `NULL`s belong to the loans.** That LEFT JOIN keeps the loans table whole. The rows with `NULL` in the member’s columns are loans that found nobody: 4 and 5. **Evidence:** those rows have an `id` and an item, and no name. Inés, the only member without loans, doesn’t appear in that result. **Smallest test:** on `ejemplo.db`, `SELECT s.nombre FROM socios AS s LEFT JOIN prestamos AS p ON p.socio = s.numero WHERE p.id IS NULL;` gives one row, Inés. **What it took:** asking which table was written first.

**5. Nadia comes out twice because Nadia has two loans.** Each row is a pair, and two arrows reach Nadia. **Evidence:** the two rows have a different `id`, 1 and 3. Besides, `numero` is the key: there can’t be two rows with 11. **Smallest test:** on `ejemplo.db`, `SELECT * FROM socios WHERE nombre = 'Nadia';` gives a single row. **What it took:** looking at what changes between the two rows before calling them duplicates.

**6. The total can match by chance.** One that is missing and one that is repeated cancel out. **Evidence:** the join by name in part 4 gives nine rows for nine loans, and neither 104 nor 106 is there. **Smallest test:** run `por-nombre.sql` on `agrupacion.db` and look at the `id` column. **What it took:** adding up the ones that found a match and the ones that didn’t: 9 + 2 doesn’t give 9. Joining by number it would be enough, because it’s the key and no loan can repeat. The note says it holds for any column, and that is false.

## The correct ones that look like them

- **1** is correct: in SQLite they’re interchangeable.
- **2** is correct and talks about the same result as 3. Each loan comes out once because none has more than one arrow: `numero` doesn’t repeat.
- **4** is correct. `NULL = NULL` isn’t true, and `ON` asks for true.
- **7** is correct: the new members get no arrows. The remark about 19 is needed: if one of them had it, loan 5 would find a match.
- **8** is correct and looks like 6. A LEFT JOIN loses no loan, so there is nothing to cancel out: if there are extra rows, some loan is repeated. In an INNER JOIN one may be missing, and the total alone doesn’t show it.
- **9** is correct. The count looks at how many pairs there are, not at whether they make sense. In part 4, with `DISTINCT` it balanced and you couldn’t tell which of the two Martíns it was.
