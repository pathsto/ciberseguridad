---
original: 964b0676743e
---
# A filter, and what the test assumed

## Looking for what the change leaves in view

At the cheese shop (fictional case) they looked at the photos with the chosen change and saw a graininess: neighbouring points that used to be almost equal now differ by 16. They added a filter before the model. It counts the **sharp jumps** between neighbouring points, and if there are too many, the photo does not get through: a person looks at it.

They measured it with the same 150 photos and a size of 8:

| Photos | Get through the filter | Get through and also fool the model |
| --- | --- | --- |
| No change | 148 | Does not apply |
| Chosen change | 9 | 6 |
| Smooth change | 141 | 83 |

The last row was made by someone who **knew what the filter looks at**. Instead of deciding point by point, they moved whole areas: neighbours go up or down by almost the same, and there are no jumps. There is a price to pay, because some points go the way that does not help. Even so, it fools the model in 83 photos.

The filter works against the change it was designed for. Against someone who knows it, it hardly counts. It is the same thing you saw with the texts in class 5: a defense is measured with an attack that takes it into account. And both columns are needed: getting through the filter without fooling the model is not a successful attack.

## What the test assumed

Every result in this class comes with assumptions. They have to be written next to the number:

| Assumption | At the cheese shop | And if it does not hold? |
| --- | --- | --- |
| **What they know** | The weights; in the last row, also what the filter looks at | It is harder, not impossible: there are attacks that build the change with another model or by looking only at the answers |
| **What they control** | Every point of the photo file | If the shop takes the photo with its own camera, nobody from outside chooses the points |
| **How much it changes** | Up to 8 per point | With more, it fools more. Nobody is obliged to respect the 8 |

The second row is often the one that decides. A model that fails with chosen changes is a big problem if anyone uploads the file and nobody else looks at it. It is a different problem if the image comes from a device of your own. Taking a change from the screen to paper and scanning it again is another test: the result with files does not say how it turns out.

## What can be done

- **Take control away from the attacker:** the organization takes the image.
- **Do not let the answer be enough on its own:** someone looks before paying, opening or handing over.
- **Measure with chosen changes** every time the model changes, and write down the size and what was known.
- **Use the filter as a help,** with its cost measured and without promising what it does not do.

Hiding the weights may delay someone. It does not replace any of the above.

## Now you decide

No help. The cheese shop replaced the filter with another one. With the same 150 photos and size 8:

- with no change, 147 get through;
- of the chosen change, 0 get through;
- of the smooth change, made for the previous filter, 4 get through, and 2 fool the model;
- nobody built a change knowing the new filter.

Any producer uploads whatever file they like. Today, when the answer is `lisa`, a person looks at the cheese before paying. Someone proposes: “With the new filter we can now pay without looking”. Write down what you would answer and with which fact. You will compare it in the check.

## To take away

- An adversarial example is an input with a small change, chosen so that the model gets it wrong. Withstanding random noise does not mean it withstands that.
- Small changes add up when they all push the same way. At random, many cancel out.
- A defense is tested with a change made by someone who knows it, and you count how many get through and how many also fool the model.
- The number goes with its assumptions: what the attacker knows, what they control and how much they can change.

> **Sources:** that there are attacks that do not know the model from the inside, in “Black box attacks”, from [Adversarial machine learning](https://en.wikipedia.org/wiki/Adversarial_machine_learning), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. Saying what the attacker knows and can do, in §2.2 of [On Evaluating Adversarial Robustness](https://arxiv.org/abs/1902.06705), by Nicholas Carlini and others. Link only. The case, the filter and the numbers are invented.
