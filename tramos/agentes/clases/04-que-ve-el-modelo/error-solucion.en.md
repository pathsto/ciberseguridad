---
original: 5435a905bb2b
---
# Solution: the notes on the function that builds the context

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. No check asks about the day.** **Evidence and smallest test:** set `FIJOS = [1, 2, 4, 8]` and run `python3 correr.py fijos ver`. The four checks give `bien`, and the only day written there is the Thursday (`jueves`) in message 4, which the person had already changed. With the cooperative's pinned messages Friday does arrive, but because 14 is there, not because the checks guarantee it. **What was needed:** reading what each check asks instead of counting how many give `bien`.

**6. The function stops: it removes nothing on its own.** **Evidence and smallest test:** `python3 correr.py fijos 60` shows `No se arma ningún contexto: lo fijo no entra en el tope` (no context is built: what is pinned doesn't fit in the cap). Step 3 does that. **What was needed:** separating the latest messages, which do get trimmed, from the pinned ones, which aren't given up without someone finding out.

**8. Being left out of a context deletes nothing.** The function builds a new list and the saved conversation stays whole. **Evidence and smallest test:** `python3 correr.py ultimo` leaves out message 4; `python3 correr.py fijos`, run afterwards, sends it. **What was needed:** telling the list the program keeps from the text that travels in one call.

## The correct ones that look like them

- **1** is correct: 12 goes in and 11 is left out.
- **3** is correct: it names E-4, and the check looks for E-7.
- **4** is correct. You can test it with `FIJOS = [6]`: 5 and 6 go in.
- **5** is correct: from 12 to 20 they add up to 139, and with 11 it's 150. What reaches the cap exactly goes in.
- **7** is correct, and it's the partner of 2: the fact being there doesn't decide which one the model uses. With the cooperative's pinned messages it asks for E-4.
- **9** is correct: what is pinned goes in anyway, and the latest ones go back from the same place. With a higher cap, they reach just as far or further.

The wrong ones aren't the longest on the list: the longest, 4, is correct.
