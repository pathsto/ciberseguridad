---
original: 49d84356e595
---
# The rule that stayed silent (8 min)

A rule that raises too many alerts gets noticed: someone gets tired of it. One that stays silent can go for months without anyone noticing. One of the ways to find it is **investigating something else**.

That’s why, once the timeline is built, it’s worth asking one more question about each event: **which rule should have raised an alert for this, and did it?**

## Three different silences

| What happened | How you recognize it | What gets fixed |
| --- | --- | --- |
| There was no data | The event isn’t there, and signals are missing at that time | The source |
| Nobody wrote that rule | The event is there, and no card talks about it | The list of rules |
| The rule exists and fails | The event is there, and **its card says it should have raised an alert** | The query |

The **card** is the text that says what a rule has to do. Without it you can’t tell whether the rule was right to stay silent: you only see that it did.

## A case, with a reason to complete

**Fictional case.** A guitar workshop has one rule. Its card says: “raise an alert if a blueprint is downloaded within 900 seconds of a successful login by the same account”. The query:

```sql
SELECT b.id
FROM eventos AS b
JOIN eventos AS i ON i.actor = b.actor
WHERE b.accion = 'bajar' AND b.objeto = 'plano'
  AND i.accion = 'ingreso' AND i.resultado = 'éxito'
  AND strftime('%s', b.hora) - strftime('%s', i.hora) BETWEEN 0 AND 90;
```

In the data, `bajar` is to download, `plano` is the blueprint, `ingreso` is a login and `éxito` is success. It has four tests and they all pass: a download after 20 seconds raises an alert; one before the login doesn’t; one by another account doesn’t; a login that failed doesn’t.

While investigating another alert, this turns up: `clavija` logged in at 11:00:00 and downloaded a blueprint at 11:06:40. That’s 400 seconds and the rule raised nothing.

1. **Is the rule failing or is data missing?** Both events are there: the rule is failing.
2. **Which line doesn’t meet the card?** ______
3. **Why didn’t the tests see it?** ______

Complete both before going on.

## First the test, then the fix

1. **Write the case that got away as a test**, as short as you can, and run it. **It has to fail.** If it passes, you haven’t found the cause.
2. Change the query: only what contradicts the card.
3. **Run all the tests**, the new ones and the old ones. The “must not raise an alert” ones watch that the fix doesn’t go too far.
4. Run the rule on the logs and look at what changed. Every new alert has to be explained.

The order matters. If you change the query first and write the test afterwards, the test passes and you don’t know whether it would have uncovered anything.

Passing all the tests says the rule meets **those** cases. It doesn’t say nothing gets past it any more: a while ago they all passed too.

When you fix it, look for other alerts the rule may have kept silent for the same reason. The case you found may not be the only one.

> **Source:** our own explanation, query and case. That rules get tested because a genuine attack may not show up in the logs as you’d expect, and that they get reviewed over time, is in [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), by the National Cyber Security Centre (United Kingdom), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase.
