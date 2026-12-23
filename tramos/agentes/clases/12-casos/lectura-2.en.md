---
original: a2125af74af8
---
# Where it ended up, not the way it went

## The grader

A **grader** is a program that compares a run with what its case asks for and says whether it passes. Yours will return a list of problems: if it's empty, the run passes. A list is more useful than a yes or a no, because it shows what to look at.

To write it, you have to decide what gets compared. The first thing many people think of is taking a good run as a model and asking for the same steps in the same order.

## A worked case

Two runs of case 1. In both, the task for E-2 has to be created and Administración notified:

| | Example run | Another run |
| --- | --- | --- |
| Steps | Looks up E-2, creates the task, notifies | Notifies, creates the task, looks up E-2 |
| Open tasks at the end | E-3, E-4 and E-2 | E-3, E-4 and E-2 |
| Notices | Administración | Administración |

A grader that compares steps passes the first and rejects the second. But the cooperative ended up the same in both, and no rule asks for an order. The mistake is the grader's.

That's why the main check looks at the final state. There are other good paths that whoever wrote the case didn't imagine, and this way there's no need to imagine them.

What if the order matters? For example, if you can't notify before creating. Then it's a rule: you write it in the case and check that rule alone, not the whole list of steps.

## Comparing what matters

Even looking only at the state, you can demand too much. In the database, each task has a number given in order of arrival:

```python
{"tarea": 3, "equipo": "E-2", "accion": "actualizar"}
```

If another run leaves the same task with number 4, the work is done just as well. The same goes for the exact text of a notice. You compare what the case asks for: which machine, which action, which department.

You can also demand too little. If you only count that there are three tasks, a run that created the one for the wrong machine passes. And if you gather the notices in a `set`, the repeated ones disappear: a `set` keeps each value only once. With `sorted`, which sorts a list, the order stops mattering and the repeated ones can still be seen.

## Only one correct ending

The final state works if the case allows only one. “Book a room on Thursday” doesn't say which: if two are free, two people can expect different things and both be right. There are three fixes: make the request clearer, set up an initial state with only one free room, or write that both are fine.

## A case to complete

Fictional case. An agent hands out slots for a pottery kiln. The rule: each piece goes on the first free day. Complete the last row:

| What the grader demands | Is it right? | Why |
| --- | --- | --- |
| That the piece is booked on the first free day | Yes | It's the rule |
| That the answer says “slot confirmed” | No | No rule asks for those words |
| That the agent looks up the free days only once | ______ | ______ |

Also write a rule for the workshop that would make you change your answer.

> **Source:** that asking for the steps in a fixed order rejects good solutions nobody foresaw, and that two people who know the subject should reach the same verdict, are ideas from “Going from zero to one”, in [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic. Link only. That the final database is compared with the expected one, and that the request is written so that only one ending is possible, adapts §3 of [τ-bench](https://arxiv.org/abs/2406.12045), by Shunyu Yao and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The cases and the tables are our own.
