---
original: ea0db3b96578
---
# Testing the test

## Breaking on purpose

A test that has always passed may be very good or may look at nothing. From the outside they look the same. There’s a way to tell them apart: **break on purpose what it guards and see whether it warns you**.

You do it in order:

1. With the code untouched, they all pass.
2. In **a copy**, a single change.
3. **Before running**, you write down which test you expect to fail.
4. You run, compare and throw the copy away.

With one change at a time, if something fails you know which one it was. With two together, you don’t.

## What you learn from each result

Back to the bakery, with its two tests: one dozen and five dozen.

| Change in `precio.py` | What happens | What it means |
| --- | --- | --- |
| Deleting the discount | `test_descuento` fails | That rule is guarded |
| `>= 3` becomes `> 3` | **Both pass** | Nobody looks at what happens with three dozen |
| `total` is renamed `importe` throughout the function | Both pass | That’s fine: the price is the same |

The second row and the third give the same `OK`, and they mean the opposite. In the second, a customer who takes three dozen pays 2700 instead of 2430: something changed for someone, and a test is missing. In the third nothing changed for anyone.

That’s why the result can’t be read on its own. First you have to answer another question, by looking at the change: **is anything that was promised different now for whoever uses the program?**

- If it’s different and nothing fails, there’s a behavior **nobody is looking at**. You write the missing test and check that it passes with the good code and fails with the change.
- If it isn’t different and something fails, the test is tied to **how the code is written**. It’ll get in the way every time someone tidies it up, and in the long run nobody will believe it.

Google’s guide for reviewing changes asks that same question: whether the tests will actually fail when the code is broken. It also points out that tests don’t test themselves and that people rarely write tests for them, so someone has to make sure they’re any good.

## Which way you look

A test depends less on how the code is written if it uses the application the way another person would: it makes a request, looks at the response and looks at what was stored. If instead it looks for an internal function by its name, it fails the day someone gives that function a better one.

It isn’t a rule for every case. A function with many rules, like `precio`, is tested directly, and there its name is part of what was promised: other programs call it by that name.

## What you still don’t know

That the tests warn about five changes says they warn about **those five**. There could be a sixth that gets away. Nor do they say whether the rule was the right one: if the bakery wanted the discount from four dozen up, the tests take very good care of a wrong rule.

## To decide without help

Fictional case. A club signs people up for its activities. A test sends a form with an empty age and expects a 422. Someone changes the rule “you have to be 18 or over” to “you have to be 16 or over”, and all the tests pass.

Before the check, write down whether that `OK` is reassuring, what you’d need to know to decide and which test you’d write in each case. The reading doesn’t settle it.

## To take with you

- `OK` is about what the tests look at, not about the whole application.
- You look at a submission in two places: what it answered and what was stored.
- Each test builds its database and doesn’t depend on another. The working database isn’t touched.
- A test shows it’s any good when it fails with a change that breaks something and passes with one that doesn’t.

> **Source:** the question about whether tests fail when the code is broken, adapted from “Tests”, in [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), by Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); changes: translation, summary and our own examples. The three changes in the table were run in the lab’s test run.
