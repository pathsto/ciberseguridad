---
original: e88dbc09a19c
---
# Solution: Bruno’s notes

The wrong ones are **2**, **5** and **8**. The queries were run with SQLite 3.51.0.

## The three wrong ones

**2. When you negate, the OR has to become AND.** The first condition asks that neither of the two things be met; the second is satisfied if one fails. **Evidence:** the motor is at the base and has criticality 3. In the first, what’s inside is true because of the criticality, and NOT leaves it out. In the second, “it isn’t in the workshop” is true and that’s enough: it gets through. **Smallest test:** the two queries. The first returns 3, 5, 6, 9, 10 and 12; the second returns all of them except 11. **What it took to notice:** trying a row that meets only one of the two parts. What is equivalent is `NOT lugar = 'taller' AND NOT criticidad = 3`.

**5. Matching on twelve rows isn’t enough.** Two different conditions can return the same thing if the table doesn’t have the row that separates them. **Evidence:** both return 9 and 10 because today everything at the summit is exposed; the first doesn’t ask for that. **Smallest test:** describe a device at the summit that isn’t exposed: it gets through the first and not the second. **What it took to notice:** asking which row would make the condition fail and whether that row is in the table. If two conditions don’t match, that proves they’re different; if they match, the doubt remains.

**8. Sorting by criticality doesn’t decide among equals.** There are four devices with criticality 3 and three fit. **Evidence:** 1, 2, 4 and 11 tie on the only column that sorts, so the query doesn’t say which one is left out. **Smallest test:** two queries that respect that order and choose differently. `ORDER BY criticidad DESC, id LIMIT 3` returns 1, 2 and 4; `ORDER BY criticidad DESC, actualizado LIMIT 3` returns 1, 4 and 11. Running the query from the note several times and always seeing the same three doesn’t save it: it shows what happened, not what’s promised. **What it took to notice:** counting how many tie at the cut.

## The correct ones that look like them

- **1** is correct. With `'9/1/2026'` and `'20/11/2025'` it wouldn’t work: as texts, the one that starts with 9 goes after.
- **3** also rewrites a condition, and this time it holds: distributing `criticidad = 3` to each side of the OR doesn’t change which rows get through. Both return 1, 2 and 4. The second doesn’t need parentheses, because AND is grouped first.
- **4** and **6** negate a single comparison, with no AND or OR inside: there’s nothing else to flip. 4 depends on the data and says so: with a third value, for example `'parcial'` (partial), it would stop holding.
- **7** looks like 8, but the cut falls right where the tie ends: there are four with criticality 3 and all four fit. It says “today”: with a fifth it would stop being true.
- **9** is correct: the ones at the summit have criticality 2 and 1. No rows coming out is an answer. What you do need to check is that `'cima'` is spelled right, because a misspelled value looks the same.

Looking for “one wrong per pair” isn’t enough: 4 and 6 look alike and both are correct. 4 and 5 rely on today’s data, but 4 says so and talks about which rows come out; 5 claims they ask for the same thing.
