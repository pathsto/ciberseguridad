---
original: d81471431d34
---
# How we store passwords

Fictional case. Someone wrote this page for whoever takes over the stained-glass workshop’s application. Passwords are stored with Argon2id, with the guide’s values and a salt per account. The workshop now has a thousand accounts. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d run or calculate, and what you expect to see. For the correct ones, write what supports them.

> **Notes on the accounts**
>
> 1. The salt is in the table, in plain sight, next to each result. It isn’t an oversight: it’s needed to check each sign-in.
> 2. Trying a list of ten million against the thousand accounts takes ten thousand million calculations, because each one has its own salt.
> 3. With Argon2id and this cost, whoever chose `123456` is protected too.
> 4. Two accounts having different results doesn’t mean their passwords are different.
> 5. The page locks an account after five wrong attempts and tells the administrator. That stops someone trying on the page, not someone who already has a copy of the table and tries on their own machine.
> 6. Tonight a program is going to leave each old record just as if that person signed up today, with the new cost.
> 7. A sign-in with the wrong password doesn’t change the record, even if its cost is old.
> 8. At the office we did 60 calculations per second: a list of ten million takes anyone at least 46 hours per account.
> 9. The same table can have records with different costs, and all those people can sign in: for each one, the program uses the cost their record says.

Whoever reads the page is going to use it to decide what to tell people if a copy is lost one day: whatever you don’t correct, they’ll believe.
