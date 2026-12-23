---
original: fb3f4fbf25a6
---
# Solution: the report on the three days

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. The same identity isn’t always the same person.** **Evidence:** the row `mostrador (compartida)`, and the note on `M3` in `altas.csv`: Irene, Tomás and Rocío use it, without writing down when. The two events may belong to the same person or to two. **Smallest test:** look for another record that names the person at those two moments. There is none in this data, so what you expect is that they stay doubtful. **What it took:** reading the mark, and the column `grupo`, which says `dudoso` (doubtful).

**6. The control count counts events; it doesn’t check identities.** **Evidence:** part 5 of the practice. With the time of the `fichas` change converted wrong, `ingresos.log:115` went from Rocío to Tomás, and the count still gave 20 rows and 20 events. **Smallest test:** repeat that change, or compare each row of the table with its paper. **What it took:** asking whether the count would have come out different if there had been a mistake of that kind.

**8. Being the last owner isn’t being the owner at that time.** **Evidence:** `M12`. The account was closed on 2 December at 18:00, local time, which is 21:00 UTC. `base.csv:64` is from the 3rd at 11:15 UTC, more than fourteen hours later. That nobody else ever had it is true, and it isn’t enough. **Smallest test:** ask whether the account was really closed in the database, and at what time. If it was left working, anyone who knew the password could have used it. **What it took:** looking at `hasta` even when the name had a single owner.

## The ones that hold up and look like them

- **1** is correct: Rocío and Tomás in the sign-ins (`M7`, `M10` and `M11`) and the agent in the database (`M8`).
- **3** is correct: `desde` is included and `hasta` isn’t, so 13:00:00 already belongs to Tomás’s period. It says who had been given the account, not who typed the password.
- **4** looks like 8, because both talk about an event outside a period. 4 leaves it unjoined: `D1` ended at 21:00 and `D2` started at 22:30.
- **5** looks like 2. The two lines are identical, and `repite` leads from the second to the first. It may be one line that was saved twice, and the statement stops there.
- **7** is correct: `P-22` held until 14:00:00, and that instant isn’t included. Who acted is known.
- **9** looks like 6 and stays with what the count shows: no event lost and none repeated.
