---
original: b67efd89c68e
---
# Solution: the report on the alerts

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. Four silenced alerts aren’t four cases.** **Evidence:** the limit silenced 15, 16, 24 and 29. 15 and 16 are from P1, which keeps 14. 29 is from P3, which keeps 28. Only 24 was the single alert for its case, P2. **Smallest test:** run `python3 contar.py aplicar cambios/b-limite.txt datos/semana-1.csv`. The missed cases go from 1 to 2, not to 5. **What was needed:** checking whether each case still had another alert.

**5. A week without problems from `respaldos` doesn’t make it trustworthy.** **Evidence:** in week 2, alerts 16 and 17 are from `respaldos` and make up case P6: it requested the users and the permissions, which it doesn’t need for copying. **Smallest test:** apply `cambios/c-excepto.txt` to week 2. P6 appears among the missed ones. **What was needed:** separating “it missed no cases on those days” from “it won’t miss any”. The first half of the sentence is true; the conclusion isn’t.

**7. A useless alert isn’t always a mistake by the rule.** **Evidence:** the 25 that remain are 20 copies by `respaldos` and 5 requests by `gestion`. In all of them the administration section really was requested, and `permitido.txt` allows it. **Smallest test:** look among those 25 for one whose path isn’t in the administration section. There isn’t one. **What was needed:** asking first whether what the alert says happened.

## The ones that hold and look like them

- **1** counts both things correctly: 7 useful ones, and P5, which was found in the server’s log.
- **2** looks like 7 and makes the separation that 7 lacks: 12 help pages or photos, and 20 + 5 allowed requests.
- **4** looks like 3, but here one alert is one case: P4 only had 44.
- **6** is correct. The useless alerts in week 2 are more than an hour apart on each host, so the limit doesn’t touch them. It did silence the two from P6.
- **8** is correct: P1 to P5. P5 was already missed before.
- **9** is correct. P5 went over HTTPS and the rule never saw it. Removing alerts doesn’t add any.
