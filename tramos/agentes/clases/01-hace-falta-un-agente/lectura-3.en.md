---
original: cd4afe4d6ddb
---
# When the next step depends on what turns up

To compare with your notes from reading 2: no useful word is repeated; the fifth message may come with a different one, and to understand them you need nothing more than to read them. It’s for one call to the model.

## Many steps don’t make an agent

Fictional case. In a newspaper archive, each newspaper that arrives goes through five steps: looking up the title, copying the date, choosing the shelf, printing the label and recording it. They’re several steps and they use tools. But they’re **always the same ones**, in the same order. That’s a program with five lines.

Nor do you need an agent because there’s an “if”. “If the shelf is full, use the one next to it” is a rule. As long as someone can write the paths down, it’s better to write them: they can be read and tested one by one.

An agent starts to make sense when they can’t be written. You read something, and only then do you know what to look at next.

## What if we give it the fact beforehand?

There’s a middle ground. The program looks up the record, adds it to the prompt and makes **a single** call. It’s a good idea, and it’s often enough. It works when you know **in advance** what to look up.

It stops being enough when the record says you have to look up another one, and there was no way to know which before reading it.

To tell them apart, follow the path by hand with several similar requests and write down the steps:

- if they come out the same, write the program;
- if one known lookup is enough, add it and make one call;
- if each one goes its own way, it’s for an agent.

## What no automatic option fixes

**A fact nobody in the system has.** A member asks whether they can take newspapers out of the room. There’s no policy and nobody has decided. A model may answer anyway, and in good prose: “yes, up to three a week”. It didn’t read that anywhere. An agent can search better, and it won’t find it either. What’s missing is for someone to decide.

**A mistake that can’t be undone.** A note in a record gets corrected. A message to all the members has already gone out. What counts isn’t whether the program is right almost every time: it’s what happens the time it isn’t. The program can leave a **draft**, and a person sends it.

## To decide without help

Fictional case. A rehearsal studio wants “an agent for everything”. These are three of its jobs:

- Every Monday, add up each band’s hours and leave the total in its record.
- Read what each band writes on leaving and mark whether it’s complaining about the sound, the cleaning or something else.
- When a band doesn’t pay, change the lock on its locker and sell what’s inside.

Before the check, write down who would resolve each one and what fact would change your mind.

## To take with you

- Write down the correct result first. Then choose how to achieve it.
- Rules, if the fixed words or facts are enough. One call, if interpreting is enough. An agent, if what a tool returns decides the next step.
- If a fact is missing that nobody has, or if a mistake can’t be undone, it’s for a person.
- Count what went wrong separately from what was left unanswered, and test with forms you didn’t look at while writing.

> **Source:** the difference between a fixed path written in code and an agent that directs its own steps, that a single call with facts added is often enough, and that an agent is useful when a fixed path can’t be written, from [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, in English, linked only. Open-ended problems and multi-step processes as situations for an agent, from lesson 1 of [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/01-intro-to-ai-agents/README.md), by Microsoft, [MIT license](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Changes: summary in our own words. The cases are our own.
