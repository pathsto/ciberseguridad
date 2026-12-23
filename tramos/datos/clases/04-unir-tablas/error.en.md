---
original: be997d4b6e97
---
# The group’s notes

Fictional case. The person who set up the astronomy group’s queries left these notes for the next person. The tables are the small ones from readings 1 and 2: three members (11 Nadia, 12 Bruno and 13 Inés) and five loans (1 and 3 Nadia’s, 2 Bruno’s, 4 with the member as `NULL` and 5 with member 19). `numero` is the key of `socios`. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a query, on which database, what you expect it to give and what it gave. The tables from the readings are in `trabajo/ejemplo.db` and the ones from the practice, in `trabajo/agrupacion.db`. For the correct ones, write what supports them.

> **Notes for using the tables**
>
> 1. Writing `JOIN` or `INNER JOIN` gives the same result.
> 2. Starting from loans, the LEFT JOIN by number gives five rows, and each loan comes out only once.
> 3. In that same result, the rows with `NULL` are the members who haven’t borrowed anything yet.
> 4. Loan 4 wouldn’t find a match even if the member list had a row with the number as `NULL`.
> 5. In the INNER JOIN by number, Nadia comes out twice: the member list has a duplicate.
> 6. Whichever column is used to join, if an INNER JOIN gives as many rows as there are loans, they’re all there.
> 7. If ten new members and no loans are added, and none of the new ones has number 19, the INNER JOIN by number still gives three rows.
> 8. If a LEFT JOIN that starts from loans gives more rows than there are loans, some loan found more than one member.
> 9. The control count balancing doesn’t prove that each loan ended up with the right person.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
