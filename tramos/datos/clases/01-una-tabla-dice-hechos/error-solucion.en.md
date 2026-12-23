---
original: 1d872c3babcd
---
# Solution: the notes on the harvests

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The long key rejects less.** Two rows that match in colmena, fecha and kilos also match in colmena and fecha, so everything the long one rejects, the short one rejects too. It doesn’t work the other way round. **Evidence:** the first rule, one harvest per hive per day. **Smallest test:** load `7, 'C3', '2026-01-24', 'Rosa', 5`. The rule doesn’t permit it, because C3 already has a harvest that day. (colmena, fecha) rejects it; (colmena, fecha, kilos) lets it in, because 5 isn’t 12. **What it took:** not confusing more columns with more control.

**6. The three rejected rows are true.** The count is right: there are three different hives, A, B and D get in and C, E and F are rejected. What fails is the explanation. **Evidence:** the first rule limits harvests to one a day, not one forever: C, E and F are from another day. **Smallest test:** load A and C with the key `colmena` and then with (colmena, fecha). The same row C is rejected with one and gets in with the other: the row didn’t change, the key did. **What it took:** reading the message as “it repeats the key”, which is all it says.

**8. `nro` will be repeated.** The note’s three reasons are true and none of them is a rule. **Evidence:** the third rule: each season starts again from 1, and the table holds them all. **Smallest test:** load the first harvest of the following season, `1, 'C3', '2027-01-09', 'Rosa', 10`. With the key `nro`, the database rejects it, and it’s a true harvest. **What it took:** asking about the rows that aren’t there yet.

## The correct ones that look like them

- **1** is correct: the row is read in full and says nothing more than that.
- **2** is correct. It looks like 6 because it talks about the same key, but it rules out the key and not the rows.
- **4** is correct: A and B are Rosa’s and from January 10. E and F also rule it out. Besides, the second rule permits the case.
- **5** is correct. It doesn’t have the flaw of 8: it relies not only on the fact that it isn’t repeated, but on a rule that holds for every season.
- **7** is correct: `STRICT` looks at the type. 900 is an integer, even though it’s outside the domain.
- **9** is correct: it says what’s observed and doesn’t turn it into a key. Two hives can yield 9 kilos on the same day.
