---
original: c5fc85aed799
---
# Solution: the quarterly report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. A good test doesn’t bring back a lost hour.** **Evidence:** in the output of `senales.sql`, `movil-2` has 24 rows and 23 hours. The signal for 13:00 on 9 December is missing; whatever happened in that hour, R1 couldn’t read it. **Smallest test:** list the hours with a signal from `movil-2` that day. 13:00 has to be missing and 06:00 has to appear twice. **What it took:** looking at the data first and the test afterwards. P07 is from November and doesn’t know what happened in December.

**6. The state doesn’t say how many ways were seen.** **Evidence:** P11 is the only test of `grupo`, and it’s from `catalogo`. On `archivos`, `puesto-1`, `puesto-2` and `movil-1` only `sudo` was tested. **Smallest test:** `python3 cobertura.py resumen`. The row for H02 `grupo` says 1 of 9. **What it took:** remembering that `probada` asks for one test with an alert, not one per way.

**8. The table of states doesn’t change, and what you see does.** **Evidence:** the rule that T7 writes looks for `a-la-primera`, which today isn’t seen on any machine. **Smallest test:** `python3 cobertura.py simular T7`. The four state counts stay the same and `a-la-primera` goes from 0 to 4 machines. **What it took:** not confusing the measure with what is being measured.

## The ones that hold and look like them

- **1** comes from counting `alcance` and from your query.
- **2** looks like 6: both talk about a machine in `probada` and its ways. Here both tests are there, P17 and P18.
- **4** is correct: an alert where there shouldn’t have been one doesn’t show that the rule sees what it’s looking for.
- **5** is correct: they are H01, H02, H04, H05 and H10. H06 and H07 on `respaldo` were already in `sin dato`.
- **7** is correct: H10 uses `ingresos`, and `catalogo`, `archivos` and `respaldo` have all 24 hours. It’s a gap that is closed with a rule.
- **9** looks like 6 and 8, and gives the two counts separately. P03 to P06 give the four machines, and all of them are for `intentos`.
