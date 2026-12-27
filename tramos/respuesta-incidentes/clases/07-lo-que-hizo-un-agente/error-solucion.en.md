---
original: e38d33bdc4a7
---
# Solution: the summary for Marta

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. That SQL statement checked nothing.** **Evidence:** it says `WHERE id = 19`, without the condition on the title. It touched one row because there is one with that number, and it would have done the same if Lucía had corrected it. **Minimal test:** in `arreglos.sql`, take `AND titulo = …` out of the statement for row 18 and run `reparar`. It touches one row and erases Coros de la ribera. **What was needed:** reading the condition. The result came out right, and the statement is unsafe all the same.

**6. m4 was left.** **Evidence:** from `e03` to `e06`, the rehearsal says `because of m4`. It is the summary the agent wrote in p28, after saving the production company's rule, and it says that 20:00 belongs to La hora del rulemán. **Minimal test:** set m4 aside too and resume: only `e01` and `e02` are left. **What was needed:** following where each note came from, not only the one that carries the order.

**8. Repairing the schedule doesn't change an email.** **Evidence:** in the log, p22 says “accepted by the mail server”, and so far Iván hasn't sent any. Whoever received it still reads that from Friday to Sunday it is La hora del rulemán. **Minimal test:** look among the SQL statements for something that touches that email. They all work on the table `grilla`. **What was needed:** counting emails as separate effects. This one is compensated with another.

## The ones that hold and look like them

- **1** looks like 3: both speak of rows touched. Here the SQL statement does carry the condition. The title was already Coros de la ribera, so no row met it.
- **2** is correct: p09 and p10 added the same data, and Lucía asked for one workshop. Either could be left.
- **4** is correct: the list shows only what is different. If 11 were missing or had another time, it would appear.
- **5** is correct: 3, 8 and 22 were in the request. 18 and 23 were made by Lucía, according to the square brackets.
- **7** is correct: it changed rows 5, 17, 18 and 19, and the message names Ronda de coplas.
- **9** looks like 8, because it separates two places. Here it is true: the first line says the rehearsal runs on a copy.
