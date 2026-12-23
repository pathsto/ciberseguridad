---
original: 4115c8bc969e
---
# Which error matters and who it falls on (8 min)

You already know that sometimes you have to choose. To choose, you don’t need another calculation: you need to look at what happens after each error.

## Each proportion answers somebody’s question

| Who’s asking | What they want to know | Proportion |
| --- | --- | --- |
| Someone who did nothing odd | What risk do I run of being stopped by mistake? | Of the ones that were fine, how many were flagged |
| Someone who suffers from what isn’t detected | What share of the cases does it find? | Of the cases, how many were flagged |
| Someone who receives the flag and decides | How far can I believe it? | Of the flagged ones, how many were cases |

None of them is “the fair one” in general. To know which weighs more in a system, follow each error to the person:

1. **What happens to them?** Losing a day’s sales isn’t the same as getting one message too many.
2. **Who pays for it?** Often it isn’t whoever chose the system.
3. **Can it be undone, and how soon?**
4. **How many people are there?** The same proportion in a bigger group reaches more people. Look at both things: the share and the number.

Two people can look at the same numbers and choose differently, because they give different weight to those answers. What you can ask of both is that they say which group is worse off with their choice, and by how much.

## A difference doesn’t prove an intention

When errors fall more on one group, it’s easy to think somebody wanted it. They may have, but the tables don’t show it. There are causes that don’t need an intention:

- **A signal works less well for one group.** On the notice board, if the program distrusts notices with no punctuation, it will hold back more dictated ones.
- **There were few examples from one group** when the program was built.
- **Something else was measured.** The idea was to count scams, and what got counted was complaints. If one group receives more complaints, it seems to have more scams.

NIST, the United States standards institute, says something similar: errors that repeat in one direction because the data don’t represent everybody can appear without prejudice or any intention to discriminate.

Nor is it enough that the program doesn’t receive the group. On the notice board it doesn’t know who dictated, but it does see the missing punctuation.

A possible cause is written as possible, with the piece of data that would test it: “it may be the punctuation; I’d look at how many of the 25 held back by mistake had none”.

And the lack of an intention doesn’t close the matter. If your honest notice was held back, the error reached you all the same, and someone can correct it.

## To take away

- Count by group and always write which total each percentage is of.
- Two correct calculations can lead to opposite conclusions, because they look at different proportions.
- If the base rate changes from one group to the other and the rule finds cases and sometimes flags by mistake, the three proportions can’t all be the same. Say who your choice leaves worse off.
- A measured difference doesn’t prove an intention, and the lack of an intention doesn’t make it acceptable.

> **For reference only:** NIST SP 1270, [Towards a Standard for Identifying and Managing Bias in Artificial Intelligence](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1270.pdf), page 9, “Statistical and Computational”, on errors without intention; and page 20, on measuring one thing in place of another. Kleinberg and others, [page 4](https://arxiv.org/pdf/1609.05807), on a rule that doesn’t see the group. Paraphrased; the examples are our own.
