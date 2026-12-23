---
original: 4029fa23e4e6
---
# The note left about the accesses

Fictional case. Whoever reviewed the butterfly house’s fifteen accesses left this note for the next person. The data are the ones from the practice, in `trabajo/accesos.db`.

**Three of the nine statements are wrong:** the data contradict them, or they say more than the data allow.

For each one you mark, write **the evidence that refutes it** and **the smallest test** that shows it: a short query, what you expect it to give and what it gave. For the correct ones, write what supports them.

> **Note**
>
> 1. Vera approved 5 accesses, someone else approved 6 and for 4 it is not known. They add up to 15, the total of the table.
> 2. `aprobo = NULL` brings no row. You can’t take from that that every access has its approver written down.
> 3. `NOT (aprobo = 'Vera')` brings 10 rows: all except Vera’s 5.
> 4. In `lugar = 'incubadora' AND (aprobo <> 'Vera' OR aprobo IS NULL)` the parentheses are needed. If they are taken out, accesses to other places are added.
> 5. In the 4 rows where the approver is not known, `lugar = 'incubadora' AND aprobo = 'Vera'` gives unknown.
> 6. `aprobo IN ('Vera', NULL)` brings 5 rows, the same ones as if the NULL is taken out of the list.
> 7. `aprobo NOT IN ('Vera', NULL)` brings none, even though there are 6 accesses that someone else approved.
> 8. The corrected query brings Ramiro and Delfina. It is proven that neither of them approved an access.
> 9. If tomorrow it is found out who approved the 4 doubtful ones and nobody touches the other rows, Vera’s count can go up, but not down.

The next person is going to work with this note: whatever you don’t correct, they will believe.
