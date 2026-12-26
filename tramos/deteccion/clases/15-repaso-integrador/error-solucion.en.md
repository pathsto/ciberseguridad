---
original: 0c487c90dca7
---
# Solution: Thursday’s report

The ones that don’t hold up are **2**, **5** and **8**.

## The three

**2. Arriving late isn’t missing.** **Evidence:** `flujos` from `agentes` has 168 distinct hours with a signal. **Smallest test:** count `COUNT(DISTINCT substr(hora, 1, 13))` for that source; 168 are expected. The morning’s logs have `hora` from 8 to 13 and `hora_llegada` after 16. **What it took:** separating what is known today from what was known on Thursday at noon.

**5. An account isn’t a person.** **Evidence:** the log says `tluna` acted, from 10.4.1.21, which isn’t Tomás’s desk, and after 11 failures. `identidades` says whose account it is, not who typed the password. **Smallest test:** look for an event that shows Tomás at `puesto-1` at that time. There isn’t one; since there isn’t one placing Tomás elsewhere either, the question stays open. **What it took:** writing “Tomás’s account” and asking.

**8. The gap exists and doesn’t explain this silence.** **Evidence:** `flujos.csv:493` is in the table, at 15:19:37. The signals are missing from 16 on. **Smallest test:** run the fixed R3 on the same logs; it’s expected to raise an alert for that event, and it does. The data wasn’t missing: the query was failing. **What it took:** looking at the time of the gap before using it as an explanation.

## The ones that hold up and look similar

- **1** looks like 2. Here they really are missing: there are 163 distinct hours, and five repeated signals make up the 168 rows.
- **3** is right: it’s a failed login by `practicante`. Taking it out of the table would hide that someone tried an unknown name.
- **4** is right: the permission is for `archivos` and the export was on `catalogo`.
- **6** is right. Once corrected, the times are 4 seconds apart, and the margins of the two clocks add up to 4.
- **7** looks like 5 and stays with what the log says: the size isn’t the content.
- **9** is right: it’s `flujos.csv:493`. You check it by running `semana.py alertas` before and after.
