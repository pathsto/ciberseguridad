---
original: c3535148fd6e
---
# Where each number comes from (8 min)

The radio station’s table started from a 20% and two costs. In a real case someone has to estimate them, and there’s hardly ever a long record to count from.

## Ask for three values

If you ask “how much does an incident cost us?”, you’ll get one number. It looks solid and doesn’t say how unsure the person who gave it is. The guide from NIST, the United States standards institute, suggests asking someone who knows the subject for **three values** (*three-point estimation*):

- **optimistic**: what it would cost if it goes well;
- **most likely**;
- **pessimistic**: what it would cost if it goes badly.

The three together show the doubt. They also work for estimating how often: 1%, 3% and 4% per month, for example.

## A case to complete

**Fictional case.** At a printing shop, two people are asked how much a day without the system costs.

| | Optimistic | Most likely | Pessimistic |
| --- | --- | --- | --- |
| The person who runs production | 2,000 | 4,000 | 12,000 |
| The person who keeps the accounts | 3,000 | 6,000 | 18,000 |

You can get an average from three values in two ways:

- **All three weigh the same.** You add them up and divide by 3.
- **The most likely one weighs four times as much.** Optimistic, plus four times the most likely, plus pessimistic; all divided by 6.

The first row goes like this: 2,000 plus 4,000 plus 12,000 is 18,000, divided by 3, **6,000**. With more weight in the middle: 2,000 plus 16,000 plus 12,000 is 30,000, divided by 6, **5,000**.

Complete the second row on your sheet:

- all three weigh the same: ____;
- the most likely one weighs four times as much: ____.

Keep the results for the check.

The two ways give different numbers from the same data. Neither is “the true one”: you have to say which one you used. And if you keep only the average, you’re back to the single number. **Keep the three values.**

## The range of the average isn’t the range of the loss

NIST gives an example: an attack with a 60% probability which, if it succeeds, costs between 1.7 and 2.4 million dollars. It multiplies and says that the exposure can be written as a range, from 1.02 to 1.44 million.

That range is better than a single number. But it’s the range **of the average**. In that example, if the attack succeeds, 1.7 million or more is lost; if not, nothing. Neither of the two cases falls between 1.02 and 1.44 million.

To describe what can happen you have to say both things: how often it happens and how much it costs when it does.

## What to watch when asking

- **“Pessimistic” isn’t “impossible to go over”.** Ask whether anything worse has ever been seen and how often it would go over.
- **Ask more than one person.** The difference between them is information too.
- **Ask where it comes from.** “It happened twice in the last three years” can be checked. “I think so” is fine too, if it’s written down like that.
- **Write down who said it and when.** Later you compare it with what happened, and you learn who estimates better.

> **Source:** the three values, the two ways of averaging and the advice to ask several people and compare with what happened come from §2.3.2.2 of [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf); the example in millions, from §2.3.2. It’s by NIST, public domain in the US. Changes: summary and translation. The printing shop, its numbers and the difference between the two ranges are our own.
