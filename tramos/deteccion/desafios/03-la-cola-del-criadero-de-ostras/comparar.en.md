---
original: 63f90080aff2
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** go straight to part 2.
-->

## 1. The context

| Alert | Owner | Importance | Planned change | Flagged list |
| --- | --- | --- | --- | --- |
| A01 | Casilda (N2, 2027-03-01) | high (N2) | C1 explains it (2027-09-01) | |
| A02 | Casilda (N4, 2027-03-01) | medium (N4) | none | L1, valid and **shared** (2027-08-21) |
| A05 | Evaristo (N1, 2027-03-01) | high (N1) | none. C5 is for another day | |
| A15 | **Wanda** (N3, 2027-09-07) | high (N3) | none. C4 matches the account and the time, and it is for `oficina`, not for `ventas` | |
| A16 | **Wanda** (N3) | high (N3) | none. C4, same as in A15, and it says nothing about sending anything either | L3, own. It was valid from September 5 and was written down on the 8th at 15:00, after the alert |
| A18 | Evaristo (N1) | high (N1) | C5 explains it (2027-09-07) | |
| A23 | **no data:** `camara` is not in the inventory | **no data** | none | **Nothing valid.** L2 expired on August 31 (2027-06-02). That does not mean the address is good |
| A24 | Evaristo (N1) | high (N1) | none | |

For A15 and A16, the owner valid at that time is Wanda: `ventas` changed hands on the 7th at 12:00.

**Objective 1 is “achieved”** if the facts match, if each one has its row and its date, written at least once, and if C4 was not left as the explanation for A15 or A16.

## 2. The cases and their order

**The 26 give 19 cases.** These have more than one alert: A05 to A09; A15 and A16; A18 and A19; A21 and A22. The four that follow A05 are exactly 20 minutes from the previous one, and they are included.

**One possible order.** The criterion, written first:

- **Importance,** weight 3: high 2, medium 1, low 0. No data counts as 2 and carries a question mark.
- **Evidence,** weight 2: something done that two rules show 2, something done that one shows 1, a hint 0.
- **Waiting,** weight 2: it is still going on and gets worse by the minute 2, it gets worse from a known time 1, it makes no difference 0.
- **What a planned change explains completely** goes at the end.
- **Ties:** the oldest first alert and, if they are still equal, the number.

| Order | Case | Importance | Evidence | Waiting | Score |
| --- | --- | --- | --- | --- | --- |
| 1 | A15 and A16, `evaristo` on `ventas` | 2 | 2 | 2 | 6 + 4 + 4 = 14 |
| 2 | A21 and A22, `vendedor` on `ventas` | 2 | 1 | 2 | 6 + 2 + 4 = 12 |
| 3 | A24, identity **no data** on `piletas` | 2 | 1 | 2 | 6 + 2 + 4 = 12 |
| 4 | A23, `evaristo` on `camara` | **2?** | 0 | 0 | 6? |
| 5 | A20, `casilda` on `oficina` | 1 | 0 | 0 | 3 |
| 6 to 11 | A13, A14, A17, A18 and A19, A25, A26 | | | | planned |

**Moving a weight** by one point, one at a time, the first five stay the same. The 2nd and the 3rd always tie: the tie-break separates them, not the criterion.

**Your order can be different.** Check this:

- A15 and A16, A21 and A22, and A24 take the first three places, in any order among them: they show something done, with no explanation, on machines of high importance.
- A20 and A23 go fourth and fifth, in any order: they are hints.
- The six planned ones go at the end.
- It can be seen that the importance of `camara` is missing, and it does not count as the lowest.
- With your weights and your values, the sums give what you wrote, and ties are settled with your rule.

**Objective 2 is “achieved”** if the cases match, if those five points are met, if your criterion does not use the severity the tool set or the number of alerts, and if you wrote down what changes when a weight is moved.<!-- con-niveles  In the essential version, you are done here.-->

## 3. What each rule does

**Today’s load:** 3, 7, 2, 4, 7 and 3. The average is 4.3 per shift. It hides that there were two shifts with 7 and one with 2, and that on the night of the 6th it was the same pump five times.

**The real cases** are four: the broken pump (A05 to A09), Evaristo’s account (A15 and A16), the prices at 1 (A21 and A22) and the new account on `piletas` (A24).

**A set of decisions that works:**

```text
regla,aviso,agrupa,calla
bomba-muda,interrumpir,sí,A18 A19
fuera-de-hora,interrumpir,no,A04 A13 A25
envio-grande,interrumpir,no,A10 A14 A26
direccion-señalada,horario,no,A23
cambio-de-precios,interrumpir,sí,A01 A11 A17
admin-nuevo,interrumpir,no,
```

The fixes, in words:

- `bomba-muda`: it does not alert on pump 2 on September 8 from 10:00 to 11:00, because of C5. If it still does not answer at 11:00, it goes off.
- `fuera-de-hora`: it does not alert on `wanda` signing in to `oficina` from 22:00 to 22:30.
- `envio-grande`: it does not alert on what `respaldo` sends from `oficina` to `198.51.100.70` from 00:45 to 01:30.
- `direccion-señalada`: it compares only with rows that are valid at the time of the connection.
- `cambio-de-precios`: it does not alert on `vendedor` on `ventas` from 08:55 to 09:10.

That leaves 0, 1, 0, 2, 1 and 1 interruptions. The four cases are seen at the time of their first alert.

**Another set, with no fixes at all, that also works:**

```text
regla,aviso,agrupa,calla
bomba-muda,interrumpir,sí,
fuera-de-hora,interrumpir,no,
envio-grande,horario,no,
direccion-señalada,retirar,no,
cambio-de-precios,horario,no,
admin-nuevo,interrumpir,no,
```

That leaves 0, 2, 0, 2, 1 and 2. The prices at 1 are seen at 17:00, with one hour to spare. It is simpler and it costs more: Wanda’s sign-in still goes off every night, and retiring `direccion-señalada` means no longer seeing any connection to an attacker’s address.

**And one that does not work.** It is the first set, with a single change: `cambio-de-precios` groups, but silences nothing.

```text
cambio-de-precios,interrumpir,sí,
```

On the 8th at 09:00, A17 goes off, which is the everyday price list. At 13:15, A21 has the same rule, the same identity, the same machine and the same shift, so **it does not go off**. The case of the prices at 1 is lost, and no shift goes over two: looking only at the load, it seems perfect.

Others that fail:

| Decision | What happens |
| --- | --- |
| Silencing everything from `vendedor` | The prices at 1 are lost |
| Silencing `evaristo` because of C4 in `fuera-de-hora` and in `envio-grande` | The case of that account is lost: C4 is for `oficina` |
| `fuera-de-hora` and `envio-grande`, both to `horario` | The case of Evaristo’s account is seen at 10:00 and it had to be seen before 06:00 |
| `admin-nuevo` to `horario` | It is seen the next day. It goes off once in three days: silencing it saves nothing |

**Objective 3 is “achieved”** if today’s load matches, if `repasar.py` says `bien` for all six shifts and `a tiempo` for all four cases, or you get that by hand, and if each fix names who, where and when or to which address, without silencing anything else. For `direccion-señalada`, it is enough that it looks only at what is valid at that time. There may be no fixes at all. If you fixed something after opening `despues.csv`, it is valid: write down what you changed.

## 4. The signature

One possible signature, for the first set of decisions. `admin-nuevo` does not change.

| Rule | Reason | Responsible | Review | What stops being seen |
| --- | --- | --- | --- | --- |
| `bomba-muda` | Five alerts about the same pump, and two about planned work (C5) | Evaristo | October 4, 2027 | That the pump still does not answer after the first alert of the shift, and a real failure while the filter is being changed |
| `fuera-de-hora` | It is whoever is on call, every night (C2) | Wanda | October 4, 2027 | Someone else signing in to `oficina` with Wanda’s account from 22:00 to 22:30 |
| `envio-grande` | It is the nightly backup (C3) | Casilda | October 11, 2027 | Something that is not the backup going out that way, at that time and to that address |
| `direccion-señalada` | It is almost always a shared address, and one had already expired | Casilda | October 11, 2027 | It is seen later: up to 17 hours. And an expired address that is used again is not seen |
| `cambio-de-precios` | It is the price list of the day (C1) | Wanda | October 11, 2027 | `vendedor` loading bad prices from 08:55 to 09:10, and the second odd change in the same shift |

Each rule that changes has to say what it loses. Sending it to `horario` loses time: up to 17 hours, from 17:00 to 10:00. Grouping loses the ones that follow. Fixing loses whatever falls on the silent side. “Nothing” is not valid: something is always lost.

**What going over the three days again does not prove,** for example:

- that it works well in another week: the decisions were chosen by looking at these same days;
- that there are no problems that no rule saw: those are not among the 26;
- that someone deals with the alert: what was measured is when it arrives.

**What to count in a month,** for example: how many shifts went over two, how many real cases had an earlier alert that was silenced or closed without looking, and how many closed alerts from a sample were closed correctly. The time to close is no use, because the shortest way to bring it down is to close without looking.

**Objective 4 is “achieved”** if each rule that changes has a reason, a person responsible, by name, a date before the end of October 2027 and what is lost, if you named two things the test does not prove and if what you are going to count does not reward closing quickly.

## 5. How to go on

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and objective 2 in the essential one.--> Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** run `repasar.py` or look up the row in `papeles.en.txt`. What is there is what counts.

**What this does not prove:** the three sets of decisions were run with `repasar.py` over these 26 alerts. The program does not read your conditions in words: you check that they silence what they say.

> **Source:** the case, the alerts, the papers and the program are our own.
