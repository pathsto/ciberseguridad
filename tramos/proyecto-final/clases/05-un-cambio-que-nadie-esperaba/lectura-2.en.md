---
original: 7f6e25217321
---
# A test that passes and no longer tells you anything

## Two different questions

The rowing school has three tests. It runs them after the news and all three pass. Can it relax?

A passing test says that **what it looks at** is still the same. It doesn’t say that it’s still looking at what matters. For each one there’s a second question: **could it fail because of what changed?**

| Test | Does it pass? | Could it fail because of the change of unit? | So |
| --- | --- | --- | --- |
| With a wind of 50 typed by hand, it calls off | Yes | No: whoever wrote the test typed the 50, and nobody said in which unit | Not enough |
| With a wind of 20 typed by hand, it doesn’t call off | Yes | No, for the same reason | Not enough |
| If the service doesn’t answer, it calls off | Yes | No, and it doesn’t need to: it looks at something else | Useful |

There’s nothing wrong with how the first two were written. They check the rule, and the rule didn’t change. What changed is the value it receives.

## Passing for the wrong reason

There’s a more deceptive case. Somebody makes half a correction and now the program **always** calls off. The test “with a wind of 50, it calls off” passes more comfortably than ever. The one that warns is the other: “with a wind of 20, it doesn’t call off”.

That’s why a test that something is **stopped** needs, next to it, one that something is **allowed**. If everything is stopped, the first one passes and the system is useless. The same goes for a permission, a filter and an agent’s limits.

## Dropping a test

Sometimes a test can’t be run any more, or it defends something you decided not to defend any longer. It can be dropped, if you say so: which one, why, what is left uncovered and who accepts it. Deleting it quietly leaves the same gap and nobody finds out.

## The risk moves house

When an assumption falls, the harm people feared can change places. Before the news, the school feared that the service **wouldn’t answer**. There was a defence: if it doesn’t answer, class is called off. Now it fears an answer that is **misunderstood**. That defence never notices, because there is an answer.

Three facts help you find it: where the risk was, where it is now and **who it falls on**. Before, on whoever taught the class, who was left without the figure. Now, on whoever gets into the boat.

## For you to complete

The school has one more test: “the notice to families goes out before 8”. Complete the row before you go on. The next reading has something to compare it with.

| Test | Does it pass? | Could it fail because of the change of unit? | So |
| --- | --- | --- | --- |
| The notice goes out before 8 | Yes | … | … |

> **Source:** that after a change you have to look again at whether the defences work as expected and whether effects nobody foresaw have appeared, and that a change can reach controls that depend on the part that changed, adapted from sections 2.3.9 and 3.3.3 of [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf). The summary is ours. The tables and the case are ours too.
