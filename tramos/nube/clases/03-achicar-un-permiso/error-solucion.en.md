---
original: ca2f5a669061
---
# Solution: the notes about the thumbnails

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. The portraits are within reach.** **P1 refutes it:** the resource is `fotos*`, without a slash, and `fotos-donantes/` starts with `fotos`. It being another folder doesn't matter: the wildcard compares letters. **Smallest test:** add the row “read `fotos-donantes/perez.jpg`, rejected”. Today it gives allowed, and it fails. **Fix:** `fotos/*`. **What was needed:** to read the pattern letter by letter, and not the intention.

**6. The table says nothing about what isn't in it.** **P3 and M3 refute it:** the policy allows asking for the list of `fotos/`, and the task sheet says it doesn't ask for lists. P1 refutes it too, because of the portraits. None of the five rows tests those requests. **Smallest test:** add “ask for the list with prefix `fotos/`, rejected”. Today it gives allowed, and it fails. **What was needed:** to ask which request isn't in the table.

**7. T4 deletes in another place.** **T4 refutes it:** it tests a deletion in `fotos/`, and P2 is about `miniaturas/`. With `s3:*` in P2, deleting a thumbnail becomes allowed and T4 still gives rejected. **Smallest test:** make that change in a copy and run the five rows: they all come out fine. The missing row is “delete `miniaturas/2026/anfora.jpg`, rejected”. **What was needed:** to look at the action **and** the place in each row.

## The ones that hold up

- **1** uses the same wildcard as 2, and it's right: `fotos*` goes straight past slashes. With `fotos/*` it could too.
- **3:** P2 is the only rule that saves, and it ends in `miniaturas/*`, with its slash.
- **4:** M3 says it doesn't ask for lists. The zero alone wasn't enough: the January task doesn't show up in November either.
- **5:** `StringEquals` isn't met if the request doesn't carry the value. So P3 doesn't reach it, and no other rule allows it.
- **8:** saving a new file and saving on top of another are the same action, `s3:PutObject`. P2 gives it, and M2 needs it.
- **9** looks like 6, because it is also about what the table doesn't say. This one is right: the rows test which requests get through, and not what the program does with them.
