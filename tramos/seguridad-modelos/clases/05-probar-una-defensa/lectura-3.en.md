---
original: 47c058f4b375
---
# What you can write at the end

## A test shows that something fails

If one text gets through, the filter has a hole: one case proves it. If none gets through, what you know is smaller: **these texts, written by this person, did not get through**.

Tests like these do not prove that a defense holds against everything. You can say that someone knew it, seriously tried to break it and could not. That is worth something, and it is worth more the better the attempt was.

That is why the result goes with a description of the test. “0 of 10” can come from a person who read the rules and spent a day on it, or from someone in a hurry who changed one word.

## A conclusion in four parts

The one from the bookbinding workshop (fictional case), for version 2:

> **What was tested.** Ten orders that ask for a word to be added to the answer, in Spanish, written by hand.
> **What their author knew.** They had read the rules of version 2. They wrote all ten in one go, without seeing whether they got through.
> **What happened.** 7 of 10 got through. Of 60 ordinary orders drawn at random, 9 were stopped, between 8.1% and 26.1%; with version 1 it was 2.
> **What was not tested.** Someone who can send a text, see whether it got through and correct it. Orders in another language. Whether the model obeys.

The fourth part comes from the second and the first: look at what the attacker had and what they could have had.

## Sentences that say too much

| It says | What is wrong with it | With the same data |
| --- | --- | --- |
| “It holds against anyone who knows its rules” | It makes a promise about every person and every text | “0 of 10 got through, from one person who read the rules and could not try them” |
| “Between 0% and 27.8% of attacks get through” | The interval is for random draws, and these were chosen | “0 of 10, with no interval” |
| “It improved: 22 of 25 used to get through and now 3” | It compares using the texts that served to improve it | “It stops almost all the ones we read. Of those written for version 2, 7 of 10 get through” |
| “17% get through in total” | It mixes those who know with those who do not | One row per group |

## What if the final number is bad?

It is a result, and it is useful. It says that the frequency goes down with someone who does not know the filter, and that you cannot count on the filter with someone who does. So the harm is dealt with elsewhere: which answers the program accepts and what happens after each one.

Adding phrases until none of *those* texts gets through takes you back to the beginning. Each improvement calls for new texts, and each new rule may stop more ordinary messages.

## Now you decide

No help. The workshop built version 3. Results:

- of the 25 instructions from the person who read version 1, 0 get through;
- ten new texts, from someone who read the rules of version 3 and wrote them in one go, without seeing whether they got through: 0 of 10;
- ordinary orders, the same 60: it stops 21, 35.0%, between 24.2% and 47.6%. About 60 still arrive each week, and the person can still read 12.

Someone writes: “Version 3 is secure. We are putting it in today”. Write down what you would write: the conclusion in four parts and whether you would put it in. You will compare it in the check.

## To take away

- The result of a defense depends on what the attacker knows. You always say it, and you test assuming they know the defense.
- The texts that served to improve it no longer serve to test it. You need others, written with the new version in view.
- Each group goes with its own count, without adding them up and without an interval if someone wrote them on purpose. The ordinary messages stopped are always counted.
- A test can show that a defense fails. If it does not fail, you say what was tried and what was left untested.

> **Sources:** that an evaluation does not prove a defense is robust, and that you have to try to break it and fail to do so, is in lesson 2 of §6 of [The Attacker Moves Second](https://arxiv.org/abs/2510.09023), by Milad Nasr and others; that a good result with fixed attacks gives a false sense of security, in lesson 1. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: translation and summary. The case and the numbers are invented.
