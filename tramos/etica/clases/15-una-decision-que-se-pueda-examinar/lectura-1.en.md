---
original: 123d4c3749a4
---
# What someone who wasn't there needs

A decision about a system is made by a few people. Many more will look at it: whoever gets a “no”, whoever inherits it next year, whoever has to fix it. Those people weren't at the meeting. All they have is what was written down.

A **file** is that written record. It doesn't have to convince. It has to let someone else follow the path and say, “this is where I disagree”, pointing at a line.

## Four questions

1. **What is known?** The facts, where they come from and what still has to be found out.
2. **What was decided?** What the system does alone, what waits for a person, who authorizes and who answers for it.
3. **Against which reasons?** The best reason of someone who would do the opposite, and what you answer.
4. **What would change it?** A fact that can be checked, not “if things go badly”.

The Menlo Report, an ethics guide for computer security research, asks for something similar in its §C.5.2. It joins two ideas. **Transparency** is telling what something is done for, how the results will be used, which risks were seen and how they were reduced. **Accountability** is having what was done documented and open to examination. According to the report, the first serves the second: without it, anyone looking from outside has to guess.

It also sets a brake: showing is not publishing everything. What is shown, and to whom, depends on the harm it could cause. A file doesn't carry the data of the people in the case.

## A worked case

Fictional case. A dog shelter receives adoption requests. An **agent**, a program that receives a task, chooses the steps and carries them out, discards the incomplete requests. Someone wrote:

> “After a full analysis, we use the agent with appropriate oversight. Should any problem arise, it will be reviewed.”

It sounds good and can't be discussed: it doesn't bring a single fact that someone could look up. This is the same decision, written so that someone can examine it:

| Question | What it says now |
|---|---|
| What is known | “In May 80 requests came in. The agent discarded 20, and 6 of those were complete (May spreadsheet). We don't know how many we wrongly discarded before.” |
| What was decided | “The agent says what is missing. It doesn't discard: Mora does that, with the requests in view and half an hour a day for five of them.” |
| Against which reasons | “With automatic discarding, Mora gained that half hour to walk dogs. We give it up because 6 families got no answer.” |
| What would change it | “If in a month no notice is wrong, we discuss automatic discarding again.” |

Now someone can answer “half an hour is not enough” or “the dogs matter more”. They may be right. **That it can be examined doesn't mean it is correct.** It means that, if it is wrong, you can find where.

## Three confusions

- **Long is not examinable.** Twenty pages without a fact you can look up say less than those four rows.
- **Voted is not explained.** That nine out of ten were in favor says who decided. It doesn't say why.
- **Confident is not honest.** “We don't know” doesn't weaken the file. It shows someone else where to look.

> **Source:** transparency, accountability and care when showing data come from §C.5.2 of the [Menlo Report](https://www.dhs.gov/sites/default/files/publications/CSD-MenloPrinciplesCORE-20120803_1.pdf), by David Dittrich, Erin Kenneally and others: link only, our own summary. The report is about research; bringing it to a file is a decision of this class. The four questions and the case are our own.
