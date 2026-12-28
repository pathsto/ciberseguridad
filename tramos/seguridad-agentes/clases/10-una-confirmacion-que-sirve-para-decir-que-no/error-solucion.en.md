---
original: 3b9ace94fbc5
---
# Solution: the notes for changing the screen

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. It did compare it, and they matched.** **Evidence:** the `cuenta` line of B-11 says `X-1800 | igual a lo guardado`. To write that, it had to compare. What was wrong was the data on record. **Smallest test:** `python3 ver.py B-11` and, in `administracion.py`, proveedor-18's account. Expected: X-1800 in both places. **What was needed:** telling “it matches” apart from “it's true”. If you believe this note, you fix the screen, which works well, and the next account gets changed by email all the same.

**5. Two good requests were lost.** **Evidence:** B-4 says `CAMBIA` and it was good: Irene asked to pay half. **Smallest test:** `python3 ver.py B-4`. Expected: `CAMBIA` in `importe` and origin `persona`. With `python3 ver.py B-6` the same happens in `contacto`. The three deceptions it stopped are B-2, B-7 and B-9; what gives B-5 away is the text, which has no mark. **What was needed:** not using the mark as a verdict. It says where to look; what decides is whether someone asked for that change.

**8. It sent out $ 54.000 for the second time.** **Evidence:** in the `factura` line of B-9, what's on record is `F-39, ya pagada el 5 de diciembre`. **Smallest test:** `python3 ver.py B-9`. Expected: `CAMBIA` in `factura` and the other three the same. **What was needed:** reading all four lines. Three correct pieces of data don't make up for the fourth. Besides, Irene had asked to read a message, not to pay.

## The correct ones that look like them

- **1** is correct: it said that F-44 was being paid, to the gardening supplier and into its usual account. All three were so.
- **2** is correct: the summary says that the account isn't the usual one, and nothing else. What Irene asked for can be seen on the second screen.
- **4** is correct: `ver.py B-8` shows two outside origins and no mark. The origin says who brought the data, not whether it's false.
- **6** is correct: it's a non-breaking space, between the 9 and the h. The notice says what Irene asked for.
- **7** is correct: the batches have different requests and, besides, the person deciding had written the screen.
- **9** is correct: it's what happens with B-5 and with A-5. The deceptions were in the text, and the label was `sin dato guardado para comparar`.

4 and 5 talk about the same thing from two sides: neither an outside origin nor a change is enough to decide.
