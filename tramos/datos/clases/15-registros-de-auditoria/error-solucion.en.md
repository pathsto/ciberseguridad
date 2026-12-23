---
original: 19795fcbb301
---
# Solution: the notes about the log

The wrong ones are **3**, **4** and **6**. The tests were run with the lab files.

## The three wrong ones

**3. It gives `duena`.** The function has `SECURITY DEFINER` and belongs to `duena`: inside it her permissions apply, and that is what `current_user` says. **Evidence:** in `guardado/variantes.txt`, with the function changed to `current_user`, the `UPDATE` by `app` is recorded as `duena`. **Smallest test:** come in with `bash base.sh entrar postgres` and run this. `SET SESSION AUTHORIZATION` changes `session_user` too, as if that role had connected. Expect `duena` inside (`adentro`) and `app` outside (`afuera`).

```sql
BEGIN;
SET SESSION AUTHORIZATION duena;
CREATE FUNCTION quien() RETURNS text LANGUAGE sql SECURITY DEFINER
AS 'SELECT current_user::text';
SET SESSION AUTHORIZATION app;
SELECT quien() AS adentro, current_user AS afuera;
ROLLBACK;
```

**What it took:** asking whose permissions apply inside the function. Outside it, with `app` connected, `current_user` does give `app`: that’s why the sentence sounds right.

**4. Number 3 was used up by a change that was undone.** **Evidence:** in `pasos/1-app.sql`, the third change is the one to tree 4, between `BEGIN` and `ROLLBACK`. It was undone together with its entry, and the number isn’t reused. Nobody deleted anything. **Smallest test:** as `app`, an `UPDATE` followed by `ROLLBACK` and then another one that stays. As `duena`, look at the last two numbers: there is a new gap, and nobody has deleted anything. **What it took:** looking for another possible cause before choosing the most serious one. In another log, a gap could be a deletion; the number alone doesn’t say.

**6. None is left.** The trigger fires on `INSERT`, `UPDATE` and `DELETE`, for each row. `TRUNCATE` is a different operation. **Evidence:** in `pasos/5-duena.sql`, test c, the number of entries is the same before and after emptying the table. **Smallest test:** that same one, as `duena` and between `BEGIN` and `ROLLBACK`. **What it took:** reading which operations fire the trigger. With `DELETE FROM arboles`, on the other hand, there would be one for each tree.

## The correct ones that look like them

- **1** is correct: the example uses `NEW.*` on an `UPDATE`. You would have to look for the earlier value in the previous entry, if there is one.
- **2** is correct and talks about the same function as 3. The entry is written by the function with `duena`’s permissions.
- **5** is correct and looks like 6. It is attempt 7: `permission denied for table arboles`. `TRUNCATE` is a separate permission and nobody granted it. That `duena` can do it without leaving a trace is exactly why it’s better not to grant it.
- **7** is correct: the database answered `UPDATE 0`. A per-row trigger doesn’t fire if there are no rows.
- **8** is correct, even though it seems to say the opposite of 7. There is a row there, and the database writes it again with the same value. The trigger doesn’t compare. The entry goes from 2 to 2, with `telefono_cambio` false.
- **9** is correct. With the trigger switched off you can change a value and put it back, and everything fits. Something not fitting proves a problem; everything fitting doesn’t prove there isn’t one.
