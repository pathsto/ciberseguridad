---
original: 155aa1f1cc6b
---
# Who does it on Monday

To compare with your notes from reading 2: at the close of the second it goes to “proposes”, because 7 reaches 6 and not 10. After the third it stays at “proposes”, because that’s a single good week and two are needed. The fourth gives 3 and breaks the run. It goes back to “alone” at the close of the sixth, with 2 and 1.

## Task by task, not all together

The same agent often does several things, and they don’t all break at once. If it summarizes the alert and also gives it a priority, one misread value can turn the priority upside down, while the summary, which copies the value just as it arrived, is still fine.

That’s why each task has its own count and its own thresholds. Switching everything off because one part failed throws away work that was useful. Leaving everything on because the average looks fine hides the part that fails.

## What it already decided

When the threshold trips, the change applies from then on. What’s behind remains: the decisions that were applied **between the failure starting and the warning**.

- **If you know when and where it started**, you review the ones from that source since that moment. The ones in the sample are just a few: nobody has looked at the rest.
- **If you don’t know**, you review at least the ones after the last normal count, and try some earlier ones: a quiet sample doesn’t guarantee that it hadn’t already started.

You start with the ones that do most harm if they’re wrong. In an alert queue, the ones left at the bottom.

## The practice is kept up

“We’ll do it by hand” assumes there’s someone who can. A chapter of Google’s book on running systems covers the problem of on-call shifts that are too quiet: someone who spends a long time away from the systems can become too confident or not confident enough, and what they don’t know only shows up during an incident. They suggest that each person be on call at least once or twice a quarter, and exercises.

Does using AI make you lose practice? Two studies of endoscopists, the people who perform colonoscopies, give different results:

| | Budzyń and others (2025) | Pedersen and others (2026) |
| --- | --- | --- |
| What it compared | Colonoscopies done without AI, before and after starting to use it | Before using it, during and after removing it |
| What it counted | In how many an adenoma was detected | In how many a polyp of 5 mm or more was detected |
| Result without AI | It fell from 28.4% to 22.4% | No significant change |

A polyp is a growth on the wall of the bowel; an adenoma, a type of polyp that can turn into cancer.

They aren’t about security, and they measure different things. The first is observational: something else may have changed too. The second followed 13 endoscopists, and **not finding a significant change doesn’t prove there isn’t one**. They don’t settle the discussion. They’re enough not to take for granted either that practice is lost or that it keeps itself up: you check it with a drill.

## A plan for carrying on by hand

A plan is useful if it answers four things:

1. **Who** can do the task, by name, and who can if that person is away.
2. **How many fit** in the hours there are, and what’s done first.
3. **What happens to the ones that don’t fit**: they’re noted as “not looked at”. They don’t go back to the agent that has just been stopped.
4. **How often it’s rehearsed**: a few alerts, without help and against the clock, even if the agent is working well.

## To decide without help

Fictional case. At a wind farm, an agent translates the turbines’ warnings and gives them an urgency. On Monday, the week’s count gives: translation, 1 different out of 40; urgency, 12. The thresholds for both tasks are 6 and 10. A log says that on Wednesday at 9 one make of turbine changed its codes, and the twelve different ones are from that make. 100 warnings arrive a week. By hand, the urgency takes 6 minutes per warning, and there are 8 hours. Note down:

- **a)** which level each task gets;
- **b)** which decisions have to be looked at again;
- **c)** how many warnings fit by hand and what you do with the rest.

## To take with you

- The confidence an agent states doesn’t warn you that it’s failing. A sample drawn at random and resolved without seeing its answer can show it.
- The three thresholds are written beforehand: taking away permissions, leaving the task and returning, one step at a time.
- You decide task by task, and review what was decided between the failure and the warning.
- Going back to doing it by hand needs people who still do it: you rehearse while the agent is working.

> **Sources:** on-call shifts that are too quiet, in “A Treacherous Enemy: Operational Underload”, from [chapter 11 of Site Reliability Engineering](https://sre.google/sre-book/being-on-call/), by Google, CC BY-NC-ND 4.0: link and paraphrase only. [Budzyń and others](https://doi.org/10.1016/S2468-1253(25)00133-5), with no open license: link and paraphrase of the abstract only. [Pedersen and others](https://doi.org/10.1055/a-2858-7084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: synthesis of the abstract. We read only the abstract of both studies. The plan and the case are our own.
