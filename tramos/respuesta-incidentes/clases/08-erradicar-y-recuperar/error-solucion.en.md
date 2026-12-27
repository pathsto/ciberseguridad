---
original: 793812216598
---
# Solution: the report for opening

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The foreign key comes back by itself.** **Evidence:** “tonight, when respaldo.sh runs: ADDS a key to root”. It is true that there is none today. What fails is “it will stay that way”. **Smallest test:** look for `authorized_keys` in `otro/usr/local/bin/respaldo.sh`; a line that writes to that file turns up. After removing it and running `regresos otro` again, that route says `no`. **What it took:** besides looking at how something is, looking at what is going to change it.

**5. It isn't known why it doesn't open.** **Evidence:** SQLite says the file isn't a database. It doesn't say who left it like that or when. It may have been an interruption while copying it or a failing disk. **Smallest test:** look in the logs of `archivo` and `tienda` for what happened to the 06:00 backup on the 16th. Until there is something, you write “it doesn't open, and it isn't known why”. **What it took:** not filling a gap with the suspect who was already there. That someone got in doesn't explain everything that goes wrong.

**7. 114 is missing.** **Evidence:** the new database ends at 113, and 114 is confirmed. With it added, the total is 151,100. **Smallest test:** compare the sale numbers with the list of confirmed ones, one by one. **What it took:** `ok` says the database is well formed, and the total is the sum of what is there. Neither knows what is missing. 114 is easy to lose: it isn't in any backup.

## The ones that hold and look like them

- **1** is correct: the first route says `no`, and Iván gets in. It talks about how `otro` is, without promising anything about tomorrow.
- **3** is correct: `/usr/bin` isn't in the folders, and `alcance.txt` says so.
- **4** is correct: `ok`, and 600 where the list says 6,000. It looks like 7, but it compares the value with something from outside.
- **6** is correct. They are two different facts: what it costs today and what was charged that day.
- **8** is correct: the key is in `referencia/` too. It is what you saw in part 3.
- **9** is correct: it has no recorded payment, and that day's till wasn't counted.
