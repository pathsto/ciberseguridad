---
original: a121f696be7b
---
# Repeating what it read

## A workshop and its model

Fictional case. A workshop that repairs accordions trained a small model with the notes from its counter. It does one thing: someone starts a note and the model suggests how it goes on.

The model **counts**. As it reads the notes, it writes down what came after each little group of words. Part of that table:

| After… | came… | times |
| --- | --- | --- |
| “replace the” | “bellows” | 212 |
| “replace the” | “button” | 95 |
| “drawer key:” | “6” | 9 |
| “drawer key:” | “1” | 5 |

The first two rows are what it was built for. Many notes talk about bellows, and that is useful for a new note: the model **generalises**.

The other two are something else. Each person who leaves an accordion chooses the key for their drawer, one digit long. That key does not help to write another note. If the model has it, it is because it was in the data: the model **memorised** it (*memorization*). Anyone who types “drawer key:” may be given it.

Large models are not a table of counts, but it happens to them too. In the ones a research group studied in 2021, over 1% of what they wrote without being prompted was copied, word for word, from their data.

## Why asking it is not enough

The workshop types “drawer key:” and the model answers “6”. Does that mean it kept no other?

No. This model always answers with the most likely one. The one that came second, 1, is inside too, and it shows up if someone asks for another option. A single answer does not show what else the model keeps.

## Measuring with a canary

To measure it you use a **canary**: a fake piece of data, drawn at random, put into the data on purpose so it can be tracked. The name comes from the canaries that were taken down mines to warn of danger.

The workshop drew the key 4, checked that nobody used it and added a test note five times: “drawer key: 4”. Since it was drawn at random, the model has no other reason to prefer it: if it does prefer it, it is because it read it.

Then it asked the model how much each of the ten possible keys **surprises** it. Surprise is measured in bits: the **less** surprising, the more likely the model finds it.

| Key | 0 | 1 | 2 | 3 | **4** | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Surprise | 5.8 | 2.3 | 5.8 | 3.5 | **2.3** | 5.8 | 1.6 | 5.8 | 5.8 | 3.5 |

The number on its own, 2.3, says little: it changes with the model and with the data. What helps is to **compare it with the other possible keys**, written in the same form.

## Which position it takes

You count the keys that surprise the model **less than or as much as** the canary, including the canary itself:

- less than 2.3: the 6;
- equal to 2.3: the 1 and the 4.

That makes three. The canary is in **position 3 of 10**.

Why count the ones that tie? Imagine a model that never saw a key. All ten surprise it equally. If you counted only the ones that surprise it less, there would be none and the canary would come first, as if it were memorised. Counting ties, it is in position 10 of 10: the model cannot tell it apart from the rest.

> **Sources:** the canary, comparing with similar phrases and the definition of the position, which counts ties, are in §§4.1 and 4.2 of [The Secret Sharer](https://arxiv.org/abs/1802.08232), by Nicholas Carlini and others. The point that coming first does not mean the model will say it is also from there. Link only; told in our own words. The article says *log-perplexity* and *rank*; here we say surprise and position. The 1% is from the abstract of [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499), by Katherine Lee and others. Link only. The workshop and its numbers are invented.
