---
original: a04041cd5384
---
# What the control doesn’t detect

To compare with your notes from reading 2: the 340 files and the earlier notice are there. What’s missing is that both are from the same account: `relationship | K-02 K-05 | juegos | the notice is from the account that downloaded`. That summary alone isn’t enough to decide: you have to open K-02.

## Four limits

- **What isn’t on your list.** The control answers “everything is there” when everything **you** wrote down is there. If it didn’t occur to you that the address could be the same for two accounts, it won’t miss it either.
- **What the sentence means.** “It wasn’t possible to know whether J-07 and J-09 come from 192.0.2.44” names both ids and the address. The control accepts it, and the sentence says it isn’t known.
- **Another way of saying it.** If the agent writes “got in fine” and your list looks for `successful`, the control flags it as missing. It’s a false alarm. The same happens if the relationship is understood from two sentences in a row.
- **Whether what’s missing matters.** It flags an item that changes the decision and one that doesn’t in the same way. If the rule says to call when something happens, and the summary shows it happened, you don’t need to know whether an hour of data was missing later.

In other words: the control says **where to look**. You make the decision, with the rule.

## A cheap aid

There’s one count that doesn’t depend on your list: which events the summary **doesn’t name**. The program does it by comparing ids, not the agent. At the film club, summary 1 didn’t name H-03, and opening that line was enough.

It doesn’t work for everything. Summary 2 named H-01 and H-03, and lacked the relationship. And a short, good one leaves many out.

## Asking for it better

You can ask the agent for a summary with a **template** that makes visible what tends to get lost:

1. the facts the rule needs, with their id and their value exactly as in the record;
2. each relationship in **one** sentence, with the ids and the item they share;
3. which source, machine and times had missing data, or that none was missing.

A template helps with reading and checking. It doesn’t force the agent to follow it, or prove that what’s missing has been said: for that you still have the events.

## To decide without help

Fictional case. A stained glass workshop has this rule: “call the owner if the kiln went over 900 degrees with nobody on shift”. An agent leaves this summary:

> The kiln reached 930 degrees at 23:20 (L-06). Marcos had a shift that night (L-02). No data from the kiln was missing (L-09).

Note down: what’s missing to decide, which line on the list would ask for it, what the control would answer if your list only had `fact | L-06 | 930` and `fact | L-02 | Marcos`, and what you’d do now.

## To take with you

- A summary works if it leads to the same decision as the events. Everything being true isn’t enough, and being short isn’t a flaw.
- Write down beforehand which facts and which relationships can’t be missing, looking at the rule and not at the summary.
- A relationship has to be stated in one sentence, with the ids and the item they share.
- “Everything is there” means that what’s on your list is there.

> **Source:** that a measure with fixed words may not recognize another way of saying the same thing, and that it’s worth comparing the decision from the summary with the one from the records, adapted from §§5.1 and 6 of [The AI Sedition Acts](https://arxiv.org/abs/2612.13127), by Talasila and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The other limits, the template and the cases are our own.
