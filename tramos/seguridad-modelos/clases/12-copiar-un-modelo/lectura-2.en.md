---
original: 48f99623f6d8
---
# With less detail, more questions

## A rounded score

The windmill club finds out and changes the page. Now it rounds the score to a whole number. The same person asks again:

| Query | Real score | What they see |
| --- | --- | --- |
| Wind of 20 km/h | 1 | 1 |
| Wind of 22 km/h | 1.8 | 2 |

They do the same calculation. The wind went up by 2 and the score by 1: each km/h adds 0.5. The base comes out as −9. With those numbers, the sails are braked above 18 km/h. In the original, above 17.5.

The copy came out crooked, but close. And each extra query straightens it: the roundings up and down gradually cancel out.

## Only the category

The club takes the score away. The page answers “brake” or “turn”, and nothing else. There is no equation any more, but there is another way: look for the **threshold**, the wind from which you have to brake, by halving.

| Query | Answer | The threshold is between |
| --- | --- | --- |
| 32 km/h | brake | 0 and 32 |
| 16 km/h | turn | 16 and 32 |
| 24 km/h | brake | 16 and 24 |
| 20 km/h | brake | 16 and 20 |
| 18 km/h | brake | 16 and 18 |
| 17 km/h | turn | 17 and 18 |

With six queries, the person knows when to brake almost as well as the original. They do not know the score for each wind: the page no longer shows that. They do not know the **scale** either: a model with twice the weight and twice the base gives other scores and brakes at the same wind. To copy the decision, they do not need it.

That is the idea of the class: **giving less detail makes the copy more expensive, it does not prevent it**. As long as the answer is useful for something, it teaches something.

## A second page, for you to complete

Fictional case. A salt works has a model that looks at the humidity, from 0 to 100, and says whether to “cover” the salt piles or “leave” them as they are. The more humid it is, the more they need covering. Someone asked about 50 (cover), 25 (leave), 37 (leave), 43 (cover) and 40 (leave).

Complete on paper:

> The threshold is between …? and …?. To know between which two consecutive whole numbers it is, at most …? more queries are needed. The copy will know …?, and it will not know …?

Keep your answer: you will compare it in the check.

## How a copy is measured

With five inputs you cannot look at the threshold in a table. What is measured is the **agreement**: in how many new cases the original and the copy give the same category. For the number to be useful:

- **Cases that were not used for asking.** In the ones that were, the copy has already seen the answer.
- **A comparison with knowing nothing.** If the original says “turn” on 70 of every 100 days, a copy that always answers “turn” agrees on 70, without a single query.
- **The margin of the cases.** With other cases drawn, the number moves a little. It is the interval from class 2.
- **Other questions.** This is a different kind of chance. With another 50 queries you get another copy, better or worse, and the interval of a single copy does not show it. You have to build several.

And agreeing is not being right. A copy that agrees on 98 of 100 cases with a bad model is a very good copy of a bad model.

## What others measured

In the 2016 paper you are going to read, the authors copied models similar to the one in the practice, with more inputs. With the full probability they used 41 queries on average, and the copies agreed in every case tested. With only the category, 827 on average, to agree in more than 99%. With another family of models they tried rounding: with 4 or 5 decimals the copy lost nothing; with 2 or 3 it got worse, and it was still much better than with only the category. Those are their models and their data: they do not say how many queries another one takes.

> **Sources:** the 41 queries are from §4.1.1; the 827, from §6.1, and the rounding, from §7, “Rounding confidences”, of [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), by Florian Tramèr and others. The search by halving is our own version, with a single input. Retold in our own words. The cases and the tables are our own.
