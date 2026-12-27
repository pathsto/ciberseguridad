---
original: a19f2814b2b8
---
# What the margin does not cover

The interval answers a single question: how much **the chance of the draw** could have moved the result. Everything else has to be said in words.

## It holds for cases like the ones drawn

If the workshop drew recordings of small bells, the interval is about small bells. With a thousand more recordings of the same kind it gets narrower, and it still says nothing about the big ones. It does not help either if the model changed: it belongs to the version that was tested.

## Each case counts once

The margin assumes distinct cases, each one chosen separately. If a recording was copied ten times in the spreadsheet, there are not ten tests. There is one, and the interval comes out narrower than it should.

With a model that draws its words at random, asking the same thing ten times can indeed give ten answers. That measures how often it fails **with that question**, not with the others.

Two identical cases are not always a copy. If two people send the same text, they are two messages. What you have to look at is whether it is the same case written down twice.

## Two groups, two numbers

The workshop tested 40 recordings made in silence and it failed 2. It tested 10 made in the street and it failed 6. In total, 8 of 50: 16%.

The sum is right and describes neither of the two things. If next year they record more in the street, the total goes up even if the model is the same. Each group is reported with its own count, and the groups are decided before looking at the results.

## When someone chooses the cases so that it fails

A **filter** is a rule that stops some texts before they reach the model. Imagine one that stopped 30 of 30 cheating messages from last year. The calculation gives from 0% to 11.4%. Will at most one in nine of the next ones get through?

We do not know. Whoever reads the filter's rules can write ten messages that dodge them, and all ten would get through. They did not come from a draw: someone chose them **because** they get through. There is no chance to measure, and an interval there looks like a limit that nobody can guarantee.

In that case you do not write an interval. You report three things:

1. how many got through;
2. out of how many;
3. **what their author knew**: nothing, the filter's answers, its rules.

Saying what they knew matters because it changes the reading. That none got through of those written by someone who never saw the filter says little about what someone who knows it would achieve.

## Now you decide

Without help. The workshop tested a new version with 40 recordings:

- 30 drawn at random from the month's: it failed 3;
- 10 prepared by the person who tunes the bells. They know what the model listens for and covered the crack with a cloth to fool it: it failed 8.

Someone proposes writing “it failed 11 of 40, with its interval”. Note what you would write. You will compare it in the check.

## To take with you

- A rate goes with its failures, its cases, its conditions and its margin.
- The 95% belongs to the method: about 95 of every 100 intervals contain the rate.
- Zero failures in few cases is compatible with a model that fails often.
- The margin holds for distinct cases drawn at random. If someone wrote them on purpose, you say how many got through, out of how many and what they knew.

> **Source:** that taking cases at random and averaging does not work to measure the worst case, the one someone looks for on purpose, is in §2.2.2 of [On Evaluating Adversarial Robustness](https://arxiv.org/abs/1902.06705), by Nicholas Carlini and others. Link only; retold in our own words. The cases and the numbers are invented.
