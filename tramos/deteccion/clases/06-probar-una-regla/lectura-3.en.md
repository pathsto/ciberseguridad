---
original: 68cb45a891ad
---
# Testing the tests too (8 min)

## An exception can also silence too much

An exception is added to take out something known and allowed. It’s the most delicate part of a rule: whatever it lets through without an alert, it lets through in silence.

When the log brings the name, deciding is easy. And when it doesn’t? You have to choose, and the choice comes from the hypothesis, not from the language:

- “Raise no alert if it’s **known** to be `carga-anual`”: a creation with no name raises an alert.
- “Raise an alert only if it’s **known** to be another account”: a creation with no name stays silent.

The two sentences give the same result as long as the names are there. They part ways when the data is missing. The query is going to do one of the two, whether you chose it or not.

Two facts about SQL you’ll need in the practice:

- Comparing a value that is `NULL` with `=`, `<>` or `<` gives neither true nor false: it gives unknown. `WHERE` only lets through what is true.
- `IS` and `IS NOT` compare like `=` and `<>`, but always answer true or false, even if there’s a `NULL` on one side. Written like that, between any two values, they’re specific to SQLite. In most other databases you write `IS NOT DISTINCT FROM` and `IS DISTINCT FROM`.

What they do to your exception is for you to find out.

## Breaking the rule on purpose

All the tests pass. Is the rule right, or do the tests not look at what matters? The result alone doesn’t tell you.

You find out the other way round: you break the rule on purpose, one condition at a time, and run the same tests. **If they all still pass with the broken rule, those tests are missing a case.** If one fails, that condition is being watched.

At the club, someone removes `a.tarjeta = p.tarjeta`. Cases 1, 2 and 7 still raise an alert. Case 4 has to stay silent, and now it raises one: the test fails and uncovers the change. Without case 4, nobody would find out.

It also helps later on. Rules get edited often, and a test that watches each condition speaks up the day someone deletes one by accident.

Uncovering four broken versions doesn’t mean uncovering any mistake. It says that those four conditions are being watched.

## The card

Whoever receives the alert may not have written the rule. A **card** tells them what the query doesn’t:

| Part | What goes in it | At the club |
| --- | --- | --- |
| What it looks for | The suspicion, in one sentence | A new card used straight away |
| Known false positives | What’s allowed and raises an alert anyway | A new member who comes in the day they join |
| What it doesn’t see | What would happen without an alert | Someone who waits six minutes |
| First step | What to look at first, and what it separates | That day’s sign-up sheet |

The hardest part is **what it doesn’t see**. It comes from going through the five parts of the rule and asking, for each one, which similar event is left out. An exception always leaves something: here, anyone who uses the `carga-anual` account.

## To take with you

- The cases are written before the rule. Each one that raises no alert changes only one thing.
- The edge is tested on both sides, and the missing piece of data has its own case.
- Tests that pass say little until you see them fail with a broken rule.
- The card says what the rule doesn’t see. No alert doesn’t mean it didn’t happen.

> **Source:** the parts of the card, adapted from [Alerting and Detection Strategy Framework](https://github.com/palantir/alerting-detection-strategy-framework/blob/master/ADS-Framework.md), by Palantir, [MIT licence](https://github.com/palantir/alerting-detection-strategy-framework/blob/master/LICENSE). Changes: translation, cut down to four parts and our own example. `IS`, `IS NOT` and their equivalents, from [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), by the SQLite Project, in the public domain.
