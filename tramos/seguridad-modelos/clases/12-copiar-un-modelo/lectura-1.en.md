---
original: bf81dad7724d
---
# Every answer is a fact about the model

## Two questions and a straight line

Fictional case. A club looks after old windmills. Its page has a model: someone types the wind speed and the model answers with a **score**. If it is above zero, the sails have to be braked. If not, they can turn. The weights are not published: the club charges a fee to query it.

Inside there are two numbers, a **weight** and a **base**:

> score = 0.4 × wind − 7

Someone does not know them. They do know that the calculation is of that kind: a weight for the wind, plus a base. They make two **queries**, that is, two questions to the model:

| Query | Answer |
| --- | --- |
| Wind of 10 km/h | −3 |
| Wind of 30 km/h | 5 |

That is enough:

1. The wind went up by 20 and the score went up by 8. Each km/h adds 8 ÷ 20 = **0.4**.
2. At 10 km/h, the weight contributes 4. To reach −3, **−7** has to be added.

They now have both numbers. They can work out the score for any wind without going back to the page. Nobody gave them the file: they rebuilt it from the answers.

That is **model extraction**: collecting questions and answers from a model and using them to build a **copy** that answers in a similar way.

## With five inputs, six questions

The model in the practice looks at five inputs instead of one. It has five weights and a base: six numbers to find out. Each full answer gives one equation, and with six queries that are different enough you can solve for all six.

That model does not show the score: it shows a **probability**, between 0 and 1. It changes nothing. The probability comes from the score through a fixed calculation, a curve, and that calculation can be undone. A score of zero is a probability of 0.5.

The amount depends on the model. Six are enough because this one is small and because whoever copies it knows its shape. A model with many more numbers takes many more queries, and one with another shape needs another method. In a large neural network, rebuilding the exact numbers may be impossible in practice; a copy that answers in a similar way is already enough to do harm.

## What is lost

If someone builds a copy, the club can lose three things:

- **What it charges.** Whoever has the copy no longer pays to query.
- **What was private.** The model's numbers, which the club did not want to show.
- **The chance to notice.** On the copy you can try thousands of inputs to look for one that fools the original, and not one query is left on the page.

There is something the copy does **not** give: being right. It answers like the original, also when the original is wrong.

## Who can do it

In the threat table from the first class of the stage, this goes in the **use** step. Whoever copies controls the questions and sees the answers. They do not get into the server, touch the data or read the file.

That is why keeping the file safe is necessary, and not enough. The page that answers is also showing the model, one answer at a time.

Besides, each of those queries looks like anyone else's. “Wind of 10 km/h” has nothing strange about it.

> **Sources:** that a model with one weight per input and a base is recovered with as many queries as numbers, when it shows the probability, comes from §4.1 of [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), by Florian Tramèr and others. The point about rebuilding the exact numbers of larger models, from §2.4.4 of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), link only. That the copy lets you try attacks without going through the original's protections, from §2.4 of the [AI Exchange](https://owaspai.org/docs/2_threats_through_use/), by OWASP, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Retold in our own words. The case and the calculations are our own.
