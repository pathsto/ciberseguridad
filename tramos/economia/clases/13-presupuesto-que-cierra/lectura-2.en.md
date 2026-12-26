---
original: f2a5a694679a
---
# First meet the conditions, then compare (8 min)

When there are more requests than money, it’s tempting to sort the list by what each one yields and cut where the money runs out. There’s a step before that: taking out the combinations that can’t be done.

## Two kinds of question

**Can it be done?** The answer is yes or no. A combination that doesn’t meet a condition is out, however much it promises. There are three common conditions:

- **It’s mandatory.** A law or a signed contract asks for it. It’s in every combination, whatever it yields.
- **It depends on another.** One request is useless without a second one. You can choose the second on its own, but not the first on its own.
- **There has to be enough.** No month ends below zero.

**Which is better?** Only now do you compare the benefits, and only among the ones that are left.

Mixing the two questions causes trouble. If you give a score to what is mandatory, sooner or later another request beats it, and the contract still isn’t being met.

## A benefit with a minimum and a maximum

Nobody knows exactly how many hours something that doesn’t exist yet is going to save. That’s why each benefit comes with a **minimum** and a **maximum**. To add up, add the minimums on one side and the maximums on the other.

Then you need a **criterion**: the rule that says which combination wins. For example:

- **The highest minimum:** the one that gives the most if everything goes badly.
- **The highest maximum:** the one that gives the most if everything goes well.

You can defend either one. What you can’t do is look at the results and then choose the criterion that makes your favourite win. Write it down first. If a different combination would win with the other one, say that too: the reader has to know that the choice depends on it.

## A case to complete

**Fictional case.** A planetarium has **3,000** for the year, not counting the reserve, and receives it all in January. As nothing else comes in, it’s enough to look at the total. Its criterion is the highest minimum of hours saved.

| Request | Cost for the year | Hours it saves, minimum to maximum | Condition |
| --- | --- | --- | --- |
| P. A record of who goes into the machine room | 900 | 20 to 30 | Required by contract |
| Q. Automatic creation of accounts | 1,200 | 90 to 120 | |
| R. Alerts when a machine fails | 850 | 100 to 160 | Useless without S |
| S. An up-to-date list of machines | 700 | 30 to 40 | |

P is always in and leaves 2,100. These are the combinations left to look at. Complete the last one on your own sheet:

| Combination | Cost | Does it meet the conditions? | Hours |
| --- | --- | --- | --- |
| P | 900 | Yes | 20 to 30 |
| P and Q | 2,100 | Yes | 110 to 150 |
| P and S | 1,600 | Yes | 50 to 70 |
| P and R | 1,750 | No: S is missing | |
| P, Q and S | 2,800 | Yes | 140 to 190 |
| P, Q and R | 2,950 | No: S is missing | |
| P, Q, R and S | 3,650 | No: there isn’t enough | |
| P, R and S | … | … | … |

Keep your row and the combination you’d choose for the check.

## How many combinations there are

Each request is either in or out. With four requests that’s 2 times 2 times 2 times 2: 16, counting the one where nothing is chosen. Here there were 8 left because P isn’t up for discussion. With eight requests it’s **256**. By hand that’s a lot, and for a program it takes an instant.

> **Source:** the idea of first checking what an option has to meet, and of counting among that being affordable and what the law requires, comes from “Critical success factors”, in [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#critical-success-factors), by HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary and application to a list of expenses. The planetarium, the numbers and the criteria are our own.
