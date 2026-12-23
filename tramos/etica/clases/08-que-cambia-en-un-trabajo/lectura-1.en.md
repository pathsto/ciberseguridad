---
original: b52e373a2eef
---
# From a list of tasks to the hours in a week (8 min)

An **agent** is a program that receives a request and acts: it answers a message, creates an account, moves a file. When one comes into a job, the first question is usually “what can it do?”. That question is answered task by task, because a job is a set of different tasks.

## Three places for each task

- **Does it:** the agent finishes the task and the result already counts. Someone reviews it afterwards.
- **Helps:** the agent prepares, and nothing counts until a person decides.
- **Stays out:** the task stays as it was.

To know how far it can go in a task, ask three questions in this order:

1. **Was it tried, and could it do it?** If not, it stays out. Maybe later.
2. **If it gets it wrong, can that be undone?** If not, it helps at most. Someone has to decide first, because reviewing afterwards comes too late.
3. **Is there any time left free after reviewing?** Answer it with the minutes for the place question 2 left you with: from the task’s minutes, subtract what a person still does and what reviewing takes. If nothing is left, it stays out.

These questions set a **cap**. Whoever decides can stay below it and give their reason, for example that they prefer certain people to be answered by a person. Going over the cap isn’t allowed.

The third question works when the agent comes in to save time. If it came in for something else, such as covering nights, that’s what would have to be measured.

## A solved case

**Fictional case, with made-up numbers.** Two people work in a bicycle workshop, 20 hours a week each: 2,400 minutes. They tried an agent for a month.

| Task | Minutes | Can an error be undone? | Place | A person still does | Reviewing |
| --- | --- | --- | --- | --- | --- |
| Answering how much a repair costs | 600 | Yes, with another message | Does it | 0 | 90 |
| Ordering spare parts | 300 | No: returns aren’t accepted | Helps | 120 | 30 |
| Closing the till | 120 | Yes | Stays out | 120 | 0 |
| Repairing the bicycles | 1,380 | Not tried | Stays out | 1,380 | 0 |
| **Total** | **2,400** | | | **1,620** | **120** |

Closing the till stays out because of the third question: in the trial, the agent closed it and reviewing that took 130 minutes, more than the usual 120.

## Time released and time left free

They’re two different numbers:

- What’s **released** is what a person stops doing: 2,400 − 1,620 = **780 minutes**.
- Reviewing is new work: **120 minutes**.
- What’s **left free** is the difference: 780 − 120 = **660 minutes**, 11 hours a week.

To check it, go back to the total: 1,620 a person still does + 120 reviewing + 660 free = 2,400. If you don’t get the full week, you lost a task or counted one twice.

Notice this too: the agent comes into two of the four tasks, half of them. But what’s left free is just over a quarter of the time. **Counting tasks isn’t counting hours.**
