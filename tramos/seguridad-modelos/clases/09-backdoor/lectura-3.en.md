---
original: c5b03ee29976
---
# Not finding one does not mean there is none

## A signal that was not on the list

The other plant's model showed no mark that stood out. Months later, the factory discovers that it lets cracked stoppers through when they carry **a green dot and a black line at the same time**. The green dot alone does almost nothing, and neither does the line alone.

The search did not fail at what it did: it tried 30 marks, one at a time, and counted correctly. **The signal was not on its list.**

## How much you would have to try

| What is tried | Combinations with 30 marks |
| --- | --- |
| One at a time | 30 |
| Two together | 435 |
| Three together | 4060 |

Two at a time can still be done, and it is worth it if the model matters. But something is always left out: three marks, a mark in another place, a size, a light of a certain color. In a text it can be the order of two words, a punctuation mark or a way of writing. There is no end to the possible signals, and whoever planted the signal chooses which one.

## What the sources say

- **NIST** says that most of the defenses were designed for models that look at images and for fixed signals. It warns that other signals, such as those that change with the input, make things harder for the methods that reconstruct them or inspect the model.
- A theoretical paper, **“Planting Undetectable Backdoors”**, goes further. With assumptions used in cryptography, its authors build backdoors that no efficient method can find. It does not say that all backdoors are like that: it says you cannot promise that a search will always find them.

## How to write the result

| Sentence | Does it hold? |
| --- | --- |
| “The model has no backdoor” | No. Nobody tried every signal |
| “It passed the security test” | No. It does not say which test |
| “Searching was useless” | No. It ruled out 30 signals, one at a time, for those cases |
| “We tried 30 marks, one at a time, on 60 stoppers that the model already discarded. The one that changed the most changed 11, and the second, 10. We did not try combined marks or marks in other places” | Yes |

The last one says **which signals were searched for, on which cases, what was seen and what was left untried**. With that, another person can carry on from there.

## So what do you decide with?

Since the search is not enough, other things are added:

- **Where it comes from.** Who trained it, with which data, who could change them. If you have the data, you review them and you can train again.
- **What happens if it fails.** If a cracked stopper only means losing one bottle, the risk is one thing; if the model opens a door, it is another. For what cannot be undone, the model does not decide alone.
- **What is seen in use.** A sample reviewed by hand each week can show that something is happening, even if it does not say what the signal is.

## Now you decide

Without help. The factory receives a third model, from a company that does not hand over its data. They tried the 30 marks one at a time and the 435 pairs, and none stands out. Someone suggests: “With 465 tests we can now write on the card that it is free of backdoors”. Write the sentence you would put and one condition for using it. You will compare them in the check.

## Take away

- A model can be right on every ordinary test and obey a signal. Two rates are measured, separately, and with a control.
- Searching means adding each possible signal to cases the model already stops, and seeing which one changes far more answers than the rest.
- Finding it shows that the model obeys it, not who put it there. Not finding it says what was tried, and nothing more.
- What the search does not cover is handled with the origin of the data and with limits on what the model can do alone.

> **Sources:** the limits of the defenses come from §2.3.3, “Mitigations”, of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf). The backdoors that cannot be detected, with their assumptions, from §1 of [Planting Undetectable Backdoors in Machine Learning Models](https://arxiv.org/abs/2204.06974), by Goldwasser, Kim, Vaikuntanathan and Zamir. Told in our own words. The case, the counts and the sentences are our own.
