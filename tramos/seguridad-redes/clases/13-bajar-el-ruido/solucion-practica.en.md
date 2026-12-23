---
original: 4d961716179c
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3. If yours says something else, yours counts: write it down and look for the cause.

## 1. The guide and the calculation

- **What each change is made with.** An exception is a whitelist (“Whitelists are typically used on a granular basis”). Turning off is in “Alert Settings” (“Toggling it on or off”). Limiting is like what the guide mentions right there, that some products suppress alerts when many arrive in a short time, although “Thresholds” is also valid, because you set a number per period. More precise is editing the rule (“Code Viewing and Editing”).
- **Turning off an alert** may also turn off the detection, or let detection go on without alerting. It depends on the product.
- **What gets reviewed.** The tuning: “Administrators should review tuning and customizations periodically”. The lists, to see whether each entry is still true and necessary; the thresholds, because the environment and the threats change.

| | Useful | Useless | Alerts | How much is useful |
| --- | --- | --- | --- | --- |
| As in the reading | 9 | 99.9 | 108.9 | 8.3% |
| a) detects all 10 | 10 | 99.9 | 109.9 | 9.1% |
| b) alerts on 0.1% | 9 | 9.99 | 18.99 | 47% |
| c) there are 100 problems | 90 | 99 | 189 | 48% |

Detecting the one that was missing hardly changes the queue, and it may be the most important thing: it’s a problem that had no alert before. **b** and **c** improve it by a similar amount. **c** can’t be achieved by touching the rule: it depends on what happens on the network. It’s the same rule as in the reading.

**What this doesn’t show:** that a real rule is wrong 1% of the time. It’s a number for doing the calculation.

## 2. Read the queue

Before touching anything: **7 useful, 37 useless and 1 missed case**, P5. The rule looks at unencrypted HTTP and that request went over HTTPS. It was found in the server’s log.

| Host and path | Alerts | What happened |
| --- | --- | --- |
| `respaldos`, `/admin/respaldo` | 20 | Allowed |
| `gestion`, users, permissions and prices, from 13:00 to 17:15 | 5 | Allowed |
| `ventas`, `taller` and `deposito`, pages under `/ayuda/` (help) | 10 | The rule was wrong |
| `deposito` and `ventas`, `/fotos/equipo-admin.jpg` (a photo) | 2 | The rule was wrong |

That’s 25 allowed and 12 mistakes. In the 12, the text `admin` is in the path, but nobody requested the administration section.

28 is from 04:40 and 35, from 17:15. `gestion` is allowed from 11:00 to 20:00. 28 doesn’t say it was an attack: it says something happened that the permission doesn’t cover, and you have to ask.

**What this doesn’t show:** that there’s only one missed case. It’s the only one someone found some other way.

## 3. Four changes

| Change | Useful | Useless | Missed |
| --- | --- | --- | --- |
| Before | 7 | 37 | 1: P5 |
| `a-precisa` | 6 | 25 | 2: P4 and P5 |
| `b-limite` | 3 | 34 | 2: P2 and P5 |
| `c-excepto` | 7 | 17 | 1: P5 |
| `d-apagar` | 0 | 0 | 5: all of them |

- **The one that removes most noise**, leaving out turning it off, is `c`, with 20 alerts. The limit removes only 3 useless ones, 5, 7 and 33: the copies by `respaldos` are six hours apart.
- **The case the limit misses is P2.** `deposito` looked at a help page at 15:10, alert 23, and that silenced it until 16:10. The request for the prices, 24, was at 15:32. The other three that are silenced, 15, 16 and 29, repeated a case that already had an alert.
- **`a-precisa` misses P4**, because the old copy is `/viejo/admin/usuarios` and doesn’t start with `/admin/`. More precise means it lets fewer things in, and one of those it left out mattered.
- **`a` removes the 12 mistakes** and `c` removes 20 allowed ones. They don’t overlap: each one fixes one cause.
- **P5 is still missed** because the four changes only remove alerts, and that request never had one.

The most common mistake in `b` is counting the 60 minutes from the last silenced alert, or by the clock hour.

**What this doesn’t show:** that `c` is a change without a cost. It missed no cases **that** week.

## 4. A new round

Round 5:

```text
antes: 4 7 0
A: 3 5 1
B: 2 7 2
C: 3 3 1
D: 0 0 4
equivocada: 5 9
```

- **A** misses R2: 7 went to the old copy, which doesn’t start with `/admin/`. For that same reason 7 is **not** a mistake by the rule: it requested the administration section.
- **B** misses R1 and R4. 5, a help page, covers up 8. 10, the 18:15 copy, covers up 11.
- **C** misses R4: 11 is from `respaldos` and isn’t its copy.

In the other rounds the numbers change. If `check.sh` says «Ronda: todo coincide.» (everything matches), your count is correct.

The best change may not be the same one: it depends on what each host did that day. In round 5, the exception for `respaldos`, which cost nothing in week 1, misses a case.

## 5. Your change, and the following week

A record that meets the conditions:

```text
cambio: ruta contiene /admin/
cambio: excepto respaldos ruta /admin/respaldo
motivo: help pages and photos aren't the administration section; respaldos copies every six hours and is in permitido.txt
alcance: only rule 1000013; for respaldos, only the copy's path
revisar: 2027-02-01
antes: 7 37 1
despues: 7 5 1
no ve: what goes over HTTPS, like P5, or an extra copy that respaldos requests on that same path
```

- **Week 1:** 12 alerts remain, exactly the maximum, and no further case is missed. `contiene /admin/` keeps the old copy, P4, which `empieza` left out.
- **Week 2:** 3 useful, 7 useless and none missed.
- **Three of those 7 are new noise:** the help page moved to `/ayuda/admin/envios`, which contains `/admin/`. That’s what the review date is for.

Others that meet the conditions include adding `excepto gestion desde 11:00 hasta 20:00`, which leaves 7 0 1 in week 1, or `limite 1 cada 60`, which leaves 4 4 1. The time window for `gestion` has a cost: `permitido.txt` says Monday to Friday, and the exception doesn’t look at the day. A request on Saturday at midday wouldn’t raise an alert.

**An exception for the whole of `respaldos`** meets the conditions in week 1, with the same numbers as the record above. In week 2 it misses P6: that host requested the users and the permissions, which it doesn’t need for copying. The week 1 count couldn’t show it.

**What this doesn’t show:** that your change won’t miss anything in week 3.

## 6. The music boxes

**Today:** 2 useful, 5 and 8; 7 useless; 1 missed, M3.

**Verdict:**

1. **Doesn’t hold.** Two are the rule’s mistakes, 3 and 7: it says “uploaded” and those were downloads. In the other five, 1, 2, 4, 6 and 9, it really did upload, and it was planned.
2. **Holds.** 1, 2, 4, 6 and 9 remain. Raising the threshold removes exactly what was useful, because what’s allowed is what’s biggest.
3. **Doesn’t hold.** 8 is also from `camaras`, and it’s the only alert for M2.
4. **Holds.** On Thursday, 6 silences 8, and M2 has no other.
5. **Holds.** 3 and 7 go away. 5 and 8 uploaded 620 and 900 MB.
6. **Doesn’t hold: a piece of data is missing.** M3 would get an alert, with 300 MB. But the table only has what raises an alert today. It doesn’t say how many other connections uploaded between 250 and 500 MB.

**The change**, for example: count only what is uploaded and make an exception for `camaras` towards `copias.example`. It leaves 2 useful, 0 useless and 1 missed, M3. Reason: the rule is wrong about downloads, and the copy is planned. Scope: that host, that destination, this rule. Review: a date, or earlier if the copy service changes.

**The piece of data I’d ask for:** the week’s flows with more than 250 MB uploaded, whether or not they raised an alert. If there are two or three, I lower the threshold. If there are hundreds, I look for another way of seeing M3, such as an alert for `203.0.113.40`, which appears in two cases.

The most tempting one is 6: its first piece is true. With alerts already saved you can measure what happens when you **remove**. To know what happens when you **add**, you have to look at what raised no alert.
