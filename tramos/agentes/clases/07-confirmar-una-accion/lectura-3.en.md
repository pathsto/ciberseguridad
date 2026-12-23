---
original: e2bc5d080b9d
---
# What a yes doesn’t prove

The rows of the previous table: with `hora` 21 it isn’t run, because it’s another action (question 2); with no answer, it isn’t either (3); at 17:12 it had expired, even though the yes came in time (4); the last one had already been used (5).

## What’s shown is what’s accepted

Fictional case. A chess club’s agent stops and shows this:

```text
The agent wants to notify the people enrolled. Shall we go on?
```

The program stored the arguments properly and will compare them. But whoever answers didn’t see them: they don’t know how many people, or what the message says. Their yes can’t cover what wasn’t on the screen.

```text
The person asked: tell them the tournament moves to Sunday
The agent wants:
    tool  send_message
    list  enrolled (34 people)
    text  The tournament moves to Saturday 14 at 10.
```

Now the mistake can be found: they asked for Sunday and it says Saturday. Notice three decisions:

- The tool and **all** the arguments are there, with their values, and not a summary written by the model. The summary can be wrong just like the request.
- Next to it is what was asked for. Without that, whoever confirms has to remember it.
- The program added how many people are on the list. `enrolled` is a name, and what counts is who it reaches. If the effect depends on something outside the arguments, it’s worth showing it, storing it and comparing it too.

## And even so

A good screen doesn’t ensure that someone reads it. The log says there was a yes for that action, at that time. It doesn’t say whether the person read it, understood it or pressed out of habit.

A 2026 study measured it with 113 people who don’t work in software. They supervised a simulated day of an agent, with 18 actions, and 7 went beyond what it had been asked to do. When those actions were shown for approval, they approved them between 40% and 67% of the time, depending on how permissions were organised.

It’s a single study, simulated and with no real consequences for the people taking part. It doesn’t say what percentage there would be in another job. It’s enough not to count on the person catching everything.

That’s why confirmation is one more layer. Permissions still decide what can be asked for, and afterwards you look at how the database was left.

## Fewer questions, with care

A question is justified if a no would prevent some harm. To remove the ones that aren’t needed:

1. Count how many the agent would ask in tasks like the real ones.
2. Group them by tool and put each group through the two questions from reading 1.
3. Remove the ones in the cell that goes ahead, and write down what you stop seeing when you do.

Two shortcuts bring the count down without making the actions any safer: letting each yes last all day, or asking for a general yes in the morning. Both separate the yes from the action.

Do people read better with fewer questions? Maybe, but don’t take it for granted. In the same study, one group answered all 18 questions and another set rules beforehand and answered about 11. Of the out-of-scope actions they were shown, the first group approved 40% and the second, 67%. With fewer questions, it stopped a smaller share of what it saw. The study can’t say why, and the groups differed in more than the number of questions. What you gain for certain is the time of the questions you removed.

## When they say no

A no is an answer, and the program gives it back to the model as an error that says what happened: “the person said no, it wasn’t run”. If the agent insists on the same action, there’s no need to bother them again. If it asks for a different one, that’s another question.

## To take with you

- What can’t be fully undone or reaches someone else waits. So does what nobody classified.
- A yes is good for the tool and the arguments that were shown, once and for a while.
- The program stores a copy, stops and, on coming back, checks.
- Everything that decides the effect is shown, next to what was asked for.
- That there’s a yes doesn’t prove that someone read it, and that it’s used doesn’t prove that it was done.

> **Sources:** showing the complete parameters next to what was asked for is adapted from “Human-in-the-Loop Controls”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The study is [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443), by Ting Yan (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): the percentages come from table 4; the number of questions, from §8.6; and the limits, from §9.6. Changes: summary and our own examples. The club is fictional.
