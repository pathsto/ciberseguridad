---
original: d885cb69274b
---
# Solution: the removal sheet

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. A service ticket doesn’t expire later than the initial one.** Eight hours is the realm’s maximum, and whatever comes first wins. **Evidence and smallest test:** `kinit -l 1m celia`, wait a few seconds, `kvno boyas/faro.example` and `klist`: both lines show the same time under `Expires`. **What was needed:** comparing the two dates, not remembering the configured duration. Whoever follows the sheet will get wrong when a removal is complete.

**5. Adding a key doesn’t take the previous one away.** The service tries the one that matches the ticket’s version number, and the old one is still in the file. **Evidence and smallest test:** after `ktadd`, `klist -k` shows two versions, and `pedir.py` with `servicio.py` still say `ENTRA` with the earlier ticket. Only after `ktremove … old` do they say `RECHAZADO`. **What was needed:** taking the old one out. In a routine change it’s left for a while on purpose, so as not to bother anyone; in an emergency, it isn’t.

**7. `klist` shows a file on that person’s computer.** It asks the KDC nothing. **Evidence and smallest test:** `klist` before and after `kadmin.local modify_principal -allow_tix celia` says the same. **What was needed:** looking at the account where it lives, with `kadmin.local get_principal celia`: the `Attributes` line says `DISALLOW_ALL_TIX`.

## The correct ones that look like them

- **1** is correct: in the lab it answers `Client's credentials have been revoked`.
- **2** and **8** are correct and say the same from both sides: the one that checks is the service. With the KDC off, what can’t be done is asking for a missing ticket.
- **4** is correct: the service looks at its list on every request. The ticket is still good, and it says who the person is that the list no longer lets through.
- **6** is correct: Omar did nothing, and his old ticket doesn’t open with the new key either. He asks for another ticket and gets in.
- **9** is correct: `servicio.py` gives the two answers on separate lines.

The wrong ones aren’t the longest on the list: the longest, 4, is correct.
