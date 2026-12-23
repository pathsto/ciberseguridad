---
original: 00b33e50d63e
---
# Solution: the note about the recipe rule

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. With no actor, the rule stays silent.** **Evidence:** `b.actor NOT IN ('limpieza', 'copias')`. It’s the same as saying “different from `limpieza` and different from `copias`”. With `NULL`, both comparisons give unknown, and `WHERE` discards the row. **Smallest test:** P1’s deletion with an empty actor. An empty list comes out. **What was needed:** noticing that it’s the same fault as `NOT actor = 'copias'`, written another way. You fix it with `(b.actor IS NULL OR b.actor NOT IN ('limpieza', 'copias'))`. The sentence sounds right because in plain English it is: empty isn’t either of those two accounts. SQL answers a different question.

**5. It comes out only once.** **Evidence:** `EXISTS` asks whether there is any row, not how many. **Smallest test:** P1 with a second permission change at 10:02:00. One row comes out. **What was needed:** telling it apart from a `JOIN`, which would give two.

**8. No test fails.** **Evidence:** the table. With 600, what changes are the deletions between 301 and 600 seconds later, and no test is there: P1 is at 240 and P2, at 900. **Smallest test:** change the number and run all six: they all pass. **What was needed:** looking at where the cases fall and not just how many there are. With a deletion at 10:05:01 that must raise no alert, the change is uncovered.

## The ones that hold and look like them

- **1** and **2**: `BETWEEN 1 AND 300` includes 1 and 300, and leaves out 0. Having 1 and not 0 is a decision; the note describes it correctly.
- **4**: `b.repite IS NULL` discards the second line. It has nothing to do with how many permission changes there were, which is what 5 is about.
- **6**: P3 changes only the host, so without that condition it raises an alert and the test fails.
- **7**: P1 is at 240 seconds. With 120 the rule stays silent, and P1 expected an alert. The same six tests watch the time limit on one side and not on the other: that’s the difference from 8.
- **9**: six events picked by hand show what the rule does with them. How many similar ones there are in a week is measured with that week’s logs.
