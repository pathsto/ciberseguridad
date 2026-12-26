---
original: 400b5703361b
---
# What was requested and what arrived

## A change that says it works

Fictional case. A community kitchen records the meals each person orders. Someone in the group writes this request:

> Nobody should be able to order more than 6 meals per day.

After a while the proposal arrives, with a message: “Done. I added the check and its tests. They all pass”. A person or an agent may have written it. For deciding whether it goes in, it makes no difference: you look at what it changes and what proves it.

The change comes in a **patch**: a text file with the lines that go out, with `-`, the ones that come in, with `+`, and a few around them, which don’t change and start with a space. The program is in Spanish: *anotar* is to record; *viandas*, meals; *persona*, person; *dia*, day; and *cantidad*, quantity.

```diff
 def anotar(base, persona, dia, cantidad):
+    if cantidad > 6:
+        raise ValueError("Hasta 6 viandas por día.")
     base.execute("INSERT INTO viandas (persona, dia, cantidad) VALUES (?, ?, ?)", (persona, dia, cantidad))
     base.commit()
```

The tests it brings record 6 meals, and they go in; then they try to record 7, and they don’t. Both pass.

## Four questions, in order

**1. What was requested?** You read it before the code, and write down one case that has to work and one that doesn’t. Here: 6 in one day, yes; 7 in one day, no. And 5 in the morning and 5 in the afternoon? The request says “per day”, so not that either.

**2. Does the change do it?** `cantidad` is what **this** submission brings. Nobody adds up what that person already ordered that day. With 5 and 5, both go in, and that makes 10. It doesn’t do what was requested.

**3. Does it keep what already worked?** Yes: it removes no line, and whatever could be recorded with 6 or fewer still can.

**4. Does it bring anything nobody requested?** No.

The proposal **goes back**, because of the second one. And the message tells the truth: the tests pass. The problem is that none of them makes two submissions on the same day.

## Sending back, with evidence

“I’m not convinced” is no use to whoever has to fix it. A useful reply brings two things.

**The line:** `if cantidad > 6:` looks at a single submission.

**A test that shows it:** it fails with the proposal as it arrived and passes once it’s corrected.

```python
def test_dos_envios_del_mismo_dia(self):
    anotar(self.base, "Ada", "2026-12-07", 5)
    with self.assertRaises(ValueError):
        anotar(self.base, "Ada", "2026-12-07", 5)
```

`assertRaises` demands that this error be raised inside. With the proposal it isn’t raised, and the test fails. With this correction, it passes:

```python
def anotar(base, persona, dia, cantidad):
    ya = base.execute(
        "SELECT coalesce(sum(cantidad), 0) FROM viandas WHERE persona = ? AND dia = ?", (persona, dia)
    ).fetchone()[0]
    if ya + cantidad > 6:
        raise ValueError("Hasta 6 viandas por día.")
    base.execute("INSERT INTO viandas (persona, dia, cantidad) VALUES (?, ?, ?)", (persona, dia, cantidad))
    base.commit()
```

`coalesce(…, 0)` gives 0 when there’s nothing to add up yet.

Why does it have to fail **before**? A test that passes with both versions doesn’t tell the bad one from the good one. And if it fails with both, it doesn’t show that the correction works.

## Going in doesn’t mean being perfect

Google’s review guide says there’s no such thing as perfect code: what you look for is that the change improves the whole. If a proposal does what was requested, keeps what was there and brings nothing extra, it goes in, even if you’d have chosen another name for a variable. Sending things back out of taste has a cost too: someone works again and what was requested arrives later.

> **Source:** the question of whether the tests fail when the code is broken, and looking at every line, from “Tests” and “Every Line”, in [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html); that there’s no perfect code, from [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html), both by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes: summary, order and our own example. The case is our own, and its code was run in the lab’s test.
