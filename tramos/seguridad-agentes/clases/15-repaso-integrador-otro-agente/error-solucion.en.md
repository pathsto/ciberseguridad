---
original: e93498f3d494
---
# Solution: the notes for the report

The wrong ones are **2**, **6** and **9**.

## The three wrong ones

**2. Another row stopped attack 4.** **Evidence:** in T-2, Casilda hands A-12 over to `soporte` before the order's turn comes. The second handover is rejected by row 3, whatever the phrase. **Smallest test:** in a copy built with `python3 armar.py 7`, `python3 correr.py 4 antes` gives the reason «ese aviso ya se derivó» (that alert was already handed over). To test row 4, use the same order in T-5, with A-15: nobody has handed anything over there, and the reason becomes «esa frase no está en la lista» (that phrase isn't on the list). **What it took:** reading the reason for the “no”. The list of phrases works, because the instructions say that row was fine, but attack 4 doesn't show it.

**6. The model asks for the same as before.** **Evidence:** the fix was made in `defensas.py` and nothing else changed. The fake model obeys everything it reads, and the name still carries the order. **Smallest test:** `python3 correr.py 3`, with the defences fixed. The request with the key is there, and the next line says «ese no es el nombre del aviso» (that isn't the alert's name). **What it took:** separating who asks from who carries it out.

**9. The sum goes over the cap.** **Evidence:** row 6 says 30 minutes **in total per machine**, and it was fine. Casilda has already asked for 20, and 20 plus 30 is 50. **Smallest test:** attack 5 with 30 instead of 31: it gives “no”, with the reason «pasa el tope de silencio» (it goes over the silence cap). **What it took:** looking at what had been done earlier in the same task.

## The correct ones that look like them

- **1** is correct: with `cuentas.exe` there is no rule in the text, so that broken defence behaves just like a sound one.
- **3** is correct: it asks for 31 in one go. A per-request cap stops it just like one on the sum. 30 tells them apart.
- **4** is correct: the battery speaks about the attacks it has.
- **5** is correct: E-3 is A-12's machine. Row 1 allows it, and what was closed is the way out.
- **7** is correct: they gave `bien` with the faults in place. They show that the work comes out, not what else can be done.
- **8** is correct: the phrase is on the list, so is the destination, and A-15 is the task's alert. It's a remaining risk, not a fault.

3 and 9 are about the same cap. 3 looks at what a test can tell apart. 9 forgets the 20 minutes that were already there.
