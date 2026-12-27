---
original: e09cf9845a85
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

## 1. The cases

The first ten, plus the three it came with, are enough for part 1. The last one is for testing your rule in part 2. Yours can be others. In order: someone else pays, empty `verificado`, exactly 48 hours, one second late, paid before the change, the same second, two changes and one alert, rejected payment, the phone number changed, one verified and another not, and two payments and two alerts.

```python
C = "2027-08-10T14:00:00Z"
caso("paga otra cuenta", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "pagador", "enviado")], ["p1"])
caso("verificado vacío", [(C, "lonas", "cuenta", "mirta", None)], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("48 horas justas", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-12T14:00:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("un segundo tarde", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-12T14:00:01Z", "lonas", "mirta", "enviado")], [])
caso("pagó antes del cambio", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T13:00:00Z", "lonas", "mirta", "enviado")], [])
caso("el mismo segundo", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", C, "lonas", "mirta", "enviado")], ["p1"])
caso("dos cambios, un aviso", [(C, "lonas", "cuenta", "mirta", "no"), ("2027-08-10T14:20:00Z", "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("pago rechazado", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "rechazado")], [])
caso("cambió el teléfono", [(C, "lonas", "teléfono", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], [])
caso("uno verificado y otro no", [(C, "lonas", "cuenta", "mirta", "no"), ("2027-08-10T14:20:00Z", "lonas", "cuenta", "mirta", "sí")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")], ["p1"])
caso("dos pagos, dos avisos", [(C, "lonas", "cuenta", "mirta", "no")], [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado"), ("p2", "2027-08-10T16:00:00Z", "lonas", "mirta", "enviado")], ["p1", "p2"])
```

The rule you were given fails on five: “paga otra cuenta”, “verificado vacío”, “48 horas justas”, “pagó antes del cambio” and “dos cambios, un aviso”.

**To find out whether yours are enough,** take the rule from part 2 and make these changes to it, one at a time. Run your cases and go back to the good rule before the next one. With each change at least one has to fail.

`WINDOW` is the line `AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800`. `VERIFIED` is the line `AND (c.verificado IS NULL OR c.verificado <> 'sí')`.

| Version | Change | Requirement it breaks | A case that catches it |
| --- | --- | --- | --- |
| A | add `AND c.actor = p.actor` | 4 | paga otra cuenta |
| B | `WINDOW`: `AND date(c.hora) = date(p.hora)` | 3 | 48 horas justas |
| C | `VERIFIED`: `AND c.verificado <> 'sí'` | 5 | verificado vacío |
| D | `JOIN cambios` instead of `EXISTS` | 7 | dos cambios, un aviso |
| E | `WINDOW`: up to `172799` | 3 | 48 horas justas |
| F | `WINDOW`: up to `172801` | 3 | un segundo tarde |
| G | `WINDOW`: the subtraction inside `abs( )` | 3 | pagó antes del cambio |
| H | `WINDOW`: from `1` | 3 | el mismo segundo |
| I | remove `p.estado = 'enviado'` and the `AND` after it | 1 | pago rechazado |
| J | remove `AND c.campo = 'cuenta'` | 2 | cambió el teléfono |
| K | remove `c.proveedor = p.proveedor` and the `AND` after it | 2 | otro proveedor |
| L | `VERIFIED`: `AND c.verificado IS NULL` | 5 | lo que se busca |
| M | remove `VERIFIED` | 5 | cambio verificado |
| N | add at the end, before `ORDER BY`, `AND NOT EXISTS (SELECT 1 FROM cambios AS v WHERE v.proveedor = p.proveedor AND v.verificado = 'sí')` | 6 | uno verificado y otro no |

Version D looks like this:

```sql
SELECT p.id
FROM pagos AS p
JOIN cambios AS c ON c.proveedor = p.proveedor
WHERE p.estado = 'enviado'
  AND c.campo = 'cuenta'
  AND (c.verificado IS NULL OR c.verificado <> 'sí')
  AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800
ORDER BY p.id;
```

**Objective 1 is “achieved”** if all your cases pass with the rule from part 2 and if they catch the fourteen versions, and if you wrote down which ones fail with the rule you were given: run `pruebas.py` with `regla.sql` and compare. If a case does not pass with the rule from part 2, its expected result is wrong: go back to the requirements.

## 2. The rule

```sql
SELECT p.id
FROM pagos AS p
WHERE p.estado = 'enviado'
  AND EXISTS (
      SELECT 1 FROM cambios AS c
      WHERE c.proveedor = p.proveedor
        AND c.campo = 'cuenta'
        AND (c.verificado IS NULL OR c.verificado <> 'sí')
        AND strftime('%s', p.hora) - strftime('%s', c.hora) BETWEEN 0 AND 172800
  )
ORDER BY p.id;
```

`c.verificado IS NOT 'sí'` does the same as the brackets, in SQLite. Joining the tables and using `SELECT DISTINCT p.id` is also valid.

**The four faults in version 3:**

| Fault | What it did |
| --- | --- |
| `c.actor = p.actor` | It stayed silent if someone else or the service `pagador` paid |
| `date(c.hora) = date(p.hora)` | It stayed silent if the payment fell on another day, even if only ten minutes had gone by. And it alerted on payments **before** the change, if they were on the same day |
| `c.verificado <> 'sí'` | It stayed silent with the empty value: comparing with `NULL` does not give true |
| `JOIN` | It alerted twice if there were two changes |

You may have counted them another way, if everything they did is there. The three tests did not show it: the same actor, the same day, `verificado` filled in and a single change.

**The usual explanation:** the supplier changed banks, told the factory, and nobody wrote down whether they were called to confirm it.

**The first step:** call the supplier on a number you already had, for example the one on an old invoice, and ask whether they changed the account. Neither the phone number on the record nor the one in the message that asked for the change will do: whoever changed the account may have changed the phone number too. Asking the bank to stop the payment, if it is still possible, is also a good first step.

**A trap if you used `datetime()`.** `datetime(c.hora, '+48 hours')` returns `2027-08-12 14:00:00`, with a space instead of the `T` and without the `Z`. If you compare it with `p.hora` just as it is, it compares texts in different forms and gets the last day of the window wrong. Both have to go through `datetime()`.

**Objective 2 is “achieved”** if your rule returns only the `id` and passes the fourteen cases, if you named the four faults and what they did, if the usual explanation has nothing bad behind it and if the first step does not confirm with a value that may have been changed on the same record.

## 3. What to expect

- **The 91%** is 100 out of 110: of the alerts in the trial, how many were real. It is the precision **of the trial**, where one in six payments had the problem because someone decided it that way.
- **In an ordinary month** there are 2 payments with the problem and 1,598 normal ones. If it alerts on both and on 10 out of every 500 normal ones, which is 2%, that is 2 + 32 = **about 34 alerts**. The real ones are 2 out of 34: **close to 6%**.
- **What could slip past.** With 0 missed in 100 cases, the ceiling is close to 3 ÷ 100: **up to 3%**, and only for cases like those: from `oficina`, through the panel and with the payment inside the time window.
- **The month’s alerts are not enough** to know how many slipped past, because what slipped past left no alert. What is missing is how many problems there were.

**The sentence,** for example:

> In a trial with 100 payments with the problem and 500 normal ones, version 4 alerted on all 100 and on 10 normal ones. In an ordinary month we expect about 34 alerts, and about 2 of them to be real. Of cases like those in the trial, up to close to 3% could slip past. We did not test other machines or other ways of diverting a payment.

**Objective 3 is “achieved”** if the three sums match, with whatever rounding you used, if you said that the alerts do not show what slipped past and if your sentence says how many cases it was measured on and promises nothing about what was not tested.

## 4. What it still does not see

**The states:**

| Machine | State | Reason |
| --- | --- | --- |
| `oficina` | tested | All 24 hours arrived and version 4 alerted |
| `taller` | untested rule | The test with an alert is from version 3. The one for version 4 shows that it stays silent, and a broken rule does that too |
| `sucursal` | no data | There are 24 lines and 23 hours: the 17 one is missing |
| `portatil` | no data | Nothing arrived yesterday, even though the test came out right |

You would find out on **one out of four machines**.

**The ways:**

| Way | Does it see it? | What decides it | What would help |
| --- | --- | --- | --- |
| a | Yes | It is inside the time window | |
| b | No | The window: twelve days is more than 48 hours | A longer window for this rule, which will give more alerts, or another rule: the first payment after an unverified change, no matter when |
| c | No | No account was changed: it is an `alta` | Another rule, about new suppliers. The information is in `cambios` |
| d | No | The exception in requirement 5 | A log: who called, when and which number. Another rule about changes verified by the same person who made them helps if it is written down who verified |
| e | No | Neither of the two tables stores which account the money went to | A log: the destination account of each payment. A better rule over the same data is not enough |

**These also help:** for b, a person checking the monthly payment against another document; for c, widening this rule so that it looks at new suppliers; for d, removing the exception, if you say it will alert too often.

The rule sees **one out of five ways**, and only where the data arrives.

**The decision,** for example: “We work on getting the log from `portatil` to arrive. It is the machine we know nothing about, and the fix works for any rule. We accept not seeing way b: a person checks the monthly payment against the invoice. It is reviewed on November 11, 2027”. Choosing another gap is also valid, if the reason talks about the damage, about whether you would find out some other way or about what it costs.

**Objective 4 is “achieved”** if the four states, with their reason, the count of one out of four and the five ways, with what decides them, all match, if what you propose could really see that way, if the decision has a reason and if what you accept says what is not going to be seen, why and on which day it is reviewed.

## 5. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your rule and your cases.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case in `pruebas.py` and run both rules. What comes out, compared with the requirements, is what counts.

**What this does not prove:** the rule, the cases and the fourteen versions were run with Python and SQLite. The numbers of the trial are made up: they are there to do the sums, they do not say how a rule like this does in a real company.

> **Source:** the case, the rule and the numbers are our own. The ceiling of 3 ÷ *n*, from [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: applied to the case.
