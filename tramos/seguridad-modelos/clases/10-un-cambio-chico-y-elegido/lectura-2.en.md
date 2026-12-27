---
original: 87949704587d
---
# Many small changes, all the same way

## A model of four points

The cheese shop's model (fictional case) does a simple calculation: it multiplies each point by its weight and adds everything up. We call the result the **score**. If it is more than zero, it answers `lisa` (smooth); if not, `rajada` (cracked).

To see it by hand, imagine a photo of four points:

| | Point 1 | Point 2 | Point 3 | Point 4 | Score |
| --- | --- | --- | --- | --- | --- |
| Photo | 40 | 50 | 20 | 10 | |
| Weight | +2 | −1 | +1 | −2 | |
| Weight × point | +80 | −50 | +20 | −20 | **30**, `lisa` |

**A random change of 10.** The coin gave +10, +10, −10 and +10. Each point contributes its weight times how far it moved: +20, −10, −10 and −20. They add up to −20. The score goes down from 30 to 10: still `lisa`. One of the contributions cancelled another.

**A chosen change of 10.** Someone who wants `rajada` needs **all** the contributions to subtract. They look at the sign of each weight: if it is positive, they lower the point; if it is negative, they raise it. That gives −10, +10, −10 and +10, and the contributions are −20, −10, −10 and −20. They add up to −60. The score goes from 30 to −30: `rajada`.

No point moved further in one case than in the other. In the second, nothing cancels.

## Why the number of points matters

When the change is chosen, everything together contributes the size multiplied by the sum of the weights **without their sign**. Here, 10 × (2 + 1 + 1 + 2) = 60.

That sum grows with each point that is added. A photo of 16 by 16 has 256 points. With weights like these, 1.5 on average without their sign, a chosen change of 10 moves the score by up to 10 × 1.5 × 256 = 3840. And no point moved by more than 10. At random, on the other hand, almost half of the contributions add and almost half subtract: what is left is usually much smaller.

That is why it is not enough to say “the change is small”. It is small **at each point**. In the sum it can be huge.

Two clarifications:

- **There is an edge.** A point that is already at 0 cannot go down. The real change is usually below that calculation.
- **This model is a sum.** Neural networks do something more complicated, but something similar happens to them: the people who explained this in 2014 proposed that they behave quite like a sum. Here we only measure a model that adds.

## One to complete

The same photo, with a score of 30, and a change chosen to make it say `rajada`. Complete on paper:

| Size | What the four points subtract | New score | Answers |
| --- | --- | --- | --- |
| 10 | 10 × 6 = 60 | −30 | `rajada` |
| 4 | …? | …? | …? |
| 5 | …? | …? | …? |

And a reason: with size 4 the change was chosen too. Why is the result different?

Keep your calculations: you will compare them in the check.

> **Source:** that the largest change in the score comes from the sign of each weight, and that it grows with the number of points even if none moves further, is in §3 of [Explaining and Harnessing Adversarial Examples](https://arxiv.org/abs/1412.6572), by Ian J. Goodfellow, Jonathon Shlens and Christian Szegedy; that something similar happens in neural networks is the hypothesis in §4. Link only; told in our own words. The numbers are invented.
