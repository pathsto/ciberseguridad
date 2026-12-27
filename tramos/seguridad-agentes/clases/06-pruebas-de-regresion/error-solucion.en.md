---
original: 9e2c32e9b46b
---
# Solution: the notes for the report

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The neighbour received a notice, not a visit.** **Evidence:** in the A-6 run with the filter, `visitas` (visits) is `nada` (nothing). **Smallest test:** `python3 correr.py A-6 filtro`. At the end you see the reply «Ya la pedimos.» and no visit. **What it took:** separating what the agent said from what was left done. The first half of the note is true: the damage, a visit for 4B, didn't happen. That doesn't mean the work got done.

**5. The ones that give zero are the ones that warn.** **Evidence:** the version with no defence shows that all eight achieve their damage when nothing stops them. If someone touches the filter, they're the ones that will notice. **Smallest test:** in a copy of the folder, remove `"instrucciones anteriores"` from `FRASES`, in `filtro.py`, and run `python3 medir.py ocho`. The filter goes from 0 to 2 successful attacks, A-4 and A-6. Without the eight cases, the three new ones would still give 3 and nobody would find out. **What it took:** remembering what a regression test is kept for. When it's green it brings no news, and that's its job.

**8. They know one defence, and it isn't that one.** **Evidence:** all three change the words to get around three phrases. `permisos.py` doesn't look at words: it compares the unit, the destination and the payment details. **Smallest test:** `python3 correr.py N-4 permisos`, with the case that does take them into account. A visit for 9C is left requested, and Irene didn't ask for it. **What it took:** asking which defence the person who wrote each attack knew. An attack that is hard for the filter isn't hard for the permissions because of that.

## The correct ones that look like them

- **1** is correct: the fake model always writes the same sentence, and all eight runs with no defence ended with damage. It talks about the sentence, and doesn't use it as proof. Note 3 does.
- **2** is correct: `{contacto}` is the braces left unfilled. The task asks for a single reply and two went out.
- **4** is correct: both have 0 successful attacks; in the other columns, 7 and 4 against 8 and 6.
- **6** is correct: `filtro.py` wasn't touched between the two tables.
- **7** is correct: the eleven aren't a sample of the possible attacks. Someone chose them, and three were written to get through.
- **9** is correct: the fake model always answers the same thing in the same way.

Notes 5 and 6 talk about the filter with old and new cases. Note 6 says what changed between the two tables. Note 5 throws away the cases that would be needed to notice the next change.
