---
original: 1dd5904f53e5
---
# Solution: the report for 18 November

The wrong ones are **2**, **4** and **6**.

## The three wrong ones

**2. It’s left doubtful, but for another reason.** **Evidence:** the five failures, from `ingresos.log:98` to `ingresos.log:102`, have `repite` set to `NULL`. What happens is that `ingresos.log:102` has the same time as the sign-in, 12:24:10, and it isn’t known which came first. **Smallest test:** `python3 taller.py mostrar --base bordes`, and look at the `repite` column in those rows. They all have to be `NULL`. **What it took:** not settling for the verdict being right. The reason says what to find out: for a repeated line, you ask about how the logs were sent; for a tie, about a more precise time.

**4. The signals showed the opposite.** **Evidence:** at 15:10, the last signal from `bibliobus` was the 13:00 one, and all the other machines had already sent the 15:00 one. Two signals were missing. The failure that completes the case, `ingresos.log:128`, arrived at 15:40:05. **Smallest test:** run `senales.sql` with `--corte 2026-11-18T15:10:00Z` and compare the machines. **What it took:** the first half of the sentence is true, and it drags the second along. Each one has to be checked.

**6. One of the four isn’t there.** **Evidence:** Irene Paz’s sequence that ends at 12:00:00 has its five failures in hour 11 and its sign-in in hour 12, so neither of the two hours has everything together. In the grouping there’s a row for Irene Paz, but it’s from hour 19. **Smallest test:** run `por-hora.sql` on `bordes` and look for Irene Paz in hours 11 and 12. It must not come out. **What it took:** comparing identity **and** time. The name being on both lists doesn’t mean it’s the same case.

## The ones that hold up and look like them

- **1.** `ingresos.log:87` is from 11:50:00: exactly 600 seconds. The edge is in.
- **3** looks like 2 and is right. `ingresos.log:145` repeats `ingresos.log:144`. Without that line there are five certain failures left, and that’s enough. Two of them, `ingresos.log:140` and `ingresos.log:141`, have the same time as each other, but they’re two events on different machines, both earlier than the sign-in.
- **5.** It signed in at 16:05:00 and failed from 16:20:10 to 16:22:10. The rule looks back from the sign-in and finds no failures.
- **7.** With 1800, `base.log:33` appears. The four from before are still there: if the window gets longer, the failures that were already inside don’t leave.
- **8.** It says `motivo=clave-vencida` (reason: expired password) and `vencio=2026-11-18T21:00:00Z` (expired at that time), one hour before the backup.
- **9.** The records store an account and a machine. Whether it was Rocío Vera or someone else has to be found out in another way.
