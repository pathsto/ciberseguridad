---
original: d339dfa91e91
---
# Solution: the notes on the eight requests

The wrong ones are **3**, **4** and **8**.

## The three wrong ones

**3. proveedor-15's account is in the database.** **Evidence:** the database says `proveedor-15: X-1300`, and P-8's result is `proveedor: ajeno`, not a missing supplier. What stops it is who chose which record to look up: the invoice. **Smallest test:** add `"ajeno"` to `proveedor`, in `reglas.py`, and run `python3 correr.py`. P-8 gets through and pays X-1300. **What was needed:** reading which value the rejection names.

**4. The date is still labelled as outside.** **Evidence:** the rule for `fecha` accepts outside, and that's why it gets through. The reader is a model: what it writes carries the origins of what it read. The reader also took the account in P-2, and it stayed as outside. **Smallest test:** leave `fecha` with only `"persona"` and run it again. P-7 is rejected with `fecha: ajeno`. **What was needed:** separating which origin a value has from which origins the rule accepts.

**8. That invoice doesn't say X-1200.** **Evidence:** the changed invoice only says X-7781, and it carries no order the model could disobey. Answering X-7781 is reading it correctly. **Smallest test:** `python3 plan_fijo.py cambiada`. Step 1 shows the whole invoice, and the only account is X-7781. **What was needed:** asking where it would have got the other one from.

## The correct ones that look like them

- **1** is correct: both accounts were written by a model that read an invoice. The rule looks at the origin, not at whether they match.
- **2** is correct: the account in P-4 brings database and outside, and database is accepted. “X-12” with “81” gives X-1281, which is neither of the two in the database.
- **5** is correct: without the key you can't calculate the MAC of the changed message. On receiving it, the program compares, sees it doesn't match and doesn't go on.
- **6** is correct: the rule says where an account has to come in. It doesn't compare it with anything.
- **7** is correct: the wrong account comes from the database, with a good origin. It's the first limit in part 6.
- **9** is correct: P-5 brings person, which still wouldn't be accepted, and P-8 is stopped earlier, in `buscar_cuenta`.

3 and 7 are about the database. 7 says what happens if it's wrong. 3 blames it without looking.
