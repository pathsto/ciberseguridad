---
original: 81f0c649d85e
---

# Challenge 2 · Repair a rule that looks good and show what it still does not see

It covers classes 5 to 8 and can be solved with what you have seen up to class 8.

**The essential classes are enough.** Class 5 helps, but it is to go deeper: you do not need it.

A rule passed its three tests and a report says it is right 91% of the time. You write the cases that were missing, repair it, work out what to expect of it in an ordinary month and show where the problem still slips past it. You validate your work with an agent or with the solution for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The class readings and the [SQLite](https://www.sqlite.org/lang_datefunc.html) documentation are fine. The assistant comes in only to validate.
- **Where to do it.** On your computer, with Python 3.9 or later, which already includes SQLite. There is nothing to install. If you cannot run it, follow the rule on paper, case by case, and write “read” instead of “run”.
- **How long it takes.** About three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to class 9 even if you have not finished it.

## The case

Fictional case. A hammock factory buys from several suppliers: canvas, rope, wood. Someone is afraid of this: **that a supplier’s bank account gets changed to steal the next payment.** The hypothesis was written like this:

> We would see a change in a supplier’s bank account and, up to 48 hours later, a payment sent to that supplier.

There are two tables, with the times in UTC. The names and the values are in Spanish:

- **`cambios`** (changes): `hora` (time), `proveedor` (supplier), `campo` (field), `actor`, `verificado` (verified). `campo` says what was changed: `cuenta` (the bank account), `teléfono` (the phone number) or `alta`, if it is a new supplier. `verificado` is `sí` (yes) if someone called the supplier to confirm it, `no` if nobody called and empty (`NULL`) if nobody wrote it down.
- **`pagos`** (payments): `id`, `hora`, `proveedor`, `actor`, `estado` (status). `estado` is `enviado` (sent) or `rechazado` (rejected). The table does not store which bank account the money went to.

`actor` is the user account that did each thing. Payments can be made by a person or by `pagador`, a service that pays on its own. `verificado` is the only value that can be empty. The suppliers in the cases are `lonas` (canvas) and `sogas` (rope).

**What the rule has to do:**

1. It looks at sent payments. A rejected one gives no alert.
2. It alerts if there was a change in the **bank account** of **that same supplier**. Other changes do not count.
3. Between the change and the payment there are **from 0 to 172,800 seconds**, which is 48 hours, with both ends included. A payment before the change gives no alert.
4. It does not matter who made the change or who made the payment. They can be different.
5. A change with `verificado` set to `sí` does not count. With `no`, it counts. Empty, it counts too: there is no record that anyone called.
6. Each change is looked at on its own. If there is one verified and another unverified, the second is enough to alert.
7. Each payment comes out **once only**, even if there are several changes.

## The rule you are given

It is version 3 and it is in [`regla.sql`](regla.sql). It does not do what it should: it has more than one fault.

```sql
SELECT p.id
FROM pagos AS p
JOIN cambios AS c ON c.proveedor = p.proveedor
WHERE p.estado = 'enviado'
  AND c.campo = 'cuenta'
  AND c.actor = p.actor
  AND date(c.hora) = date(p.hora)
  AND c.verificado <> 'sí'
ORDER BY p.id;
```

[`pruebas.py`](pruebas.py) (tests) tries a rule with made-up cases. It has the three it came with. Download the two files into the same folder, open the terminal there and run `python3 pruebas.py regla.sql`. On Windows, `py pruebas.py regla.sql`. It has to say `3 de 3` (3 of 3). For each case it prints `pasa` (passes) or `FALLA` (fails), what was expected (`esperado`) and what came out (`salió`).

## What to do

**1. The missing cases.** In `pruebas.py`, below the three it comes with, add as many as you need. What has to give an alert comes from the seven requirements, not from what the rule does. This is one of the cases it comes with, “another supplier”:

```python
caso("otro proveedor",
     [("2027-08-10T14:00:00Z", "lonas", "cuenta", "mirta", "no")],
     [("p1", "2027-08-10T15:30:00Z", "sogas", "mirta", "enviado")],
     [])
```

The first list is the changes; the second, the payments; the last, the `id` values that have to give an alert. An empty `verificado` is written `None`, without quotes.

Your cases, together with the three it comes with, have to catch **any rule that breaks just one of the seven requirements**. Write down which ones fail with the rule you were given.

**2. The repaired rule.** It is version 4. Save it in `mi-regla.sql` and run `python3 pruebas.py mi-regla.sql`. Hand in:

- the complete rule. It has to return one column, the `id` of the payment;
- each fault in version 3 and what it did: stay silent when it had to alert, alert when it did not have to, or alert twice;
- the usual explanation for an alert, with nothing bad behind it, and the **first step** for whoever receives it. Think about which value on the supplier’s record should not be used to confirm.

**3. What to expect of it.** Version 4 was tried with trial payments:

| | With an alert | Without an alert |
| --- | --- | --- |
| 100 payments with the problem, planted on purpose | 100 | 0 |
| 500 normal payments | 10 | 490 |

The 100 were all set up the same way: on the machine `oficina` (office), changing the account from the panel, and with the payment inside the time window. In an ordinary month the factory sends 1,600 payments and 2 are assumed to have the problem.

The report says: “The rule is right 91% of the time. Nothing gets past it: it saw 100 out of 100”. Hand in, with the sums:

- where that 91% comes from and what it measures;
- how many alerts are expected in an ordinary month and what share of them would be real, if it behaves as it did in the trial;
- up to what percentage of cases like those could slip past, given what the trial showed;
- why the month’s alerts, on their own, are not enough to know how many problems slipped past;
- the sentence from the report, rewritten so that it holds up.

**4. What it still does not see.** The account can be changed from four machines. This is what is known about yesterday, August 11, 2027:

| Machine | Signals of `cambios` that arrived yesterday | Tests of the rule |
| --- | --- | --- |
| `oficina` (office) | 24, one per hour | Version 4: it had to alert and it did |
| `taller` (workshop) | 24, one per hour | Version 3: it had to alert and it did. Version 4: it did not have to alert and it did not |
| `sucursal` (branch) | 24: the 09 one is there twice and the 17 one is missing | Version 4: it had to alert and it did |
| `portatil` (laptop) | None | Version 4: it had to alert and it did |

Payments go out from one place only, `banco` (bank), which sent its 24 signals yesterday.

- **The states.** For each machine, the first one that applies: `no data`, if the log did not arrive or any hour is missing; `data and no rule`; `untested rule`, if there is no test where today’s version had to alert and did; `tested`. With the reason, and on how many of the four machines you would find out.
- **The ways.** For each of these five, say whether version 4 sees it, which requirement or which missing value decides it and, for the ones it does not see, what would help: changing this rule, writing another one or adding a log.
  - **a.** Changing the account from the panel and paying three hours later.
  - **b.** Changing the account and waiting for the monthly payment, twelve days later.
  - **c.** Adding a new supplier, `lonas-sur`, with an account of one’s own, and paying it.
  - **d.** Changing the account, marking it as verified without having called, and paying.
  - **e.** Not touching the supplier’s record: typing another destination account on the bank’s page when entering the payment.
- **The decision.** There is time to work on just one gap, whether a machine or a way. Choose which one and why. From the ones left, choose one and write what is not going to be seen, why that is accepted and on which day it is reviewed.

## What you have to achieve

1. **Your cases catch** any rule that breaks one of the seven requirements (part 1).
2. **Your rule meets them all,** with any data, and whoever receives the alert knows what to do (part 2).
3. **You say what was measured and what was not,** without promising too much (part 3).
4. **You show what is still not seen,** by machine and by way, and what is done about it (part 4).

## What you hand in

A single text with the four parts. For part 1, your cases just as they are in `pruebas.py`. For part 2, the rule.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** the results are inside.
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can say it ran a rule it did not run, misread a `NULL` or approve too much. Do not believe it without looking:

- **If it says your rule fails,** ask for the case and write it in `pruebas.py`. Run it.
- **If it says a broken rule slips past you,** ask which requirement it breaks. Make that change in a copy of your rule and run your cases.
- **If it disputes a sum,** do it yourself with the numbers in the table.
- **If it disputes a state or a way,** ask which row or which requirement decides it.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the cases, a rule that works, fourteen broken versions, the sums and the ways. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one specific case of each. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **All your cases pass with the rule you were given.** Take the requirements one at a time and ask yourself: if the rule broke this one, with what data would it show? Go back to [reading 1 of class 6](../../clases/06-probar-una-regla/lectura-1.en.md).
- **A case fails and you do not know why.** If it changes more than one thing compared with one that works, split it in two.
- **The change with an empty `verificado` gives no alert.** Go back to [reading 3 of class 6](../../clases/06-probar-una-regla/lectura-3.en.md).
- **You cannot get the time window right.** `strftime('%s', hora)` gives the seconds, and you can subtract two of them. It is in [reading 2 of class 6](../../clases/06-probar-una-regla/lectura-2.en.md).
- **The sums for the month look odd.** Do them in two parts: the ones with the problem and the normal ones. Go back to [reading 1 of class 7](../../clases/07-medir-una-deteccion/lectura-1.en.md).
- **You hesitate between two states.** Ask about them in order and keep the first one. Go back to [reading 1 of class 8](../../clases/08-cobertura/lectura-1.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the rule and the numbers are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
