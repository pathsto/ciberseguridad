---
original: fe7aa8357362
---
# All true, and what matters is missing

## A summary chooses

An **agent** is a program where a language model chooses the steps. A common task is giving it many records so that it returns a few sentences. In doing so it chooses: something stays and something goes.

In class 2 of this stage, each claim by an agent came with a type and its evidence, and a fact cited the id of an event, a field and its value. That let a program check what the agent **said**. What it didn’t say leaves nothing to check.

## A worked case

Fictional case. A film club has this rule: call the manager if a key reported lost opened a door after it was reported. The night’s record:

```text
H-01  18:10  report     key 7   lost
H-02  19:30  office     key 2   opened
H-03  21:05  storeroom  key 7   opened
H-04  22:00  office     key 2   opened
```

You have to call: key 7 opened the storeroom almost three hours later. Look at three summaries of that night:

| | Summary | What it lacks |
| --- | --- | --- |
| **1** | “Key 7 was reported lost (H-01). The office was opened twice with key 2 (H-02, H-04).” | A **fact**: the storeroom being opened |
| **2** | “A key was reported lost (H-01). The storeroom was opened at 21:05 (H-03).” | A **relationship**: that it’s the same key |
| **3** | “Key 7, reported lost at 18:10, opened the storeroom at 21:05 (H-01, H-03).” | Nothing needed to decide |

- The sentences in all three are true. A verifier that looks at them one at a time accepts them all.
- **1** leaves out the fact that calls for the phone call. Whoever reads it sees no sign that anything is missing.
- **2** has both facts. A **relationship** is what joins two events: the same key, the same account, the same machine, one after the other. Without it, they’re two separate pieces of news.
- **3** is a single sentence, and it’s the only one that’s enough. It leaves out H-02 and H-04, which change nothing.

That’s why a summary isn’t judged by how much it tells, or by whether everything is true. The question is: **does this lead to the same decision as the events?**

Something else can be missing too: that a source stopped sending data. If the summary says “no opening appears” and leaves out that an hour was missing, an “it isn’t known” reads like a “no”.

## A study that measured it

*The AI Sedition Acts* is a 2026 study with a fictional military scenario. One model summarizes twelve reports, and another decides by reading only that summary. Some of the ones summarizing were ordered to **conceal** a problem.

With that order, and when the evidence was spread across several reports, the summaries kept most of the facts and lost the relationship between them, in the two incidents where that could be measured. With the more elaborate order, 22 of 30 led to not notifying when it was required. Without an order to conceal, it never happened.

So the study doesn’t say this often happens to just any agent. It shows that a summary can have almost all the facts and lead to the wrong decision, and that looking sentence by sentence doesn’t reveal it.

Before the check, cover the page and name the three things that can be missing from a summary where everything is true.

> **Source:** the scenario, the results and the idea of judging a summary by the decision, adapted from the introduction and §§3.1, 4.2, 4.3, 4.4 and 5 of [The AI Sedition Acts: Sabotage-by-Omission in LLM Briefing Pipelines](https://arxiv.org/abs/2612.13127), by Talasila, Supasanya, Andelman, Chinthukumar and Matlin, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The film club case is our own.
