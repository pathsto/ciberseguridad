---
original: c34bab136dd4
---
# Look at what was sent

## A small check

The context is built and sent in an instant, and nobody reads it. If something is missing, the first thing you see is an odd answer. It's better to look beforehand, with a **check**: a function that receives the finished context and answers simple questions.

The one in the practice asks four:

| Question | How it answers |
| --- | --- |
| Is the cap respected? | It counts the words |
| Is the task still there? | It looks for a phrase from the task in the text |
| Is there any result without its request? | It compares the `id` values |
| Is the machine number mentioned at the start there? | It looks for it in the text |

It uses no model. It's counting and searching, so for the same context it always gives the same answer.

## What a pass doesn't say

A check answers what it was asked. There are three things these four passes leave out:

- **What nobody asked.** If the rules aren't on the list of questions, they can be missing without any warning.
- **Whether the fact still holds.** A text can have the right number and a day the person has already changed. Both are written there; one is old.
- **What the model will do.** The fact has to be there for the model to use it. That doesn't guarantee it will. A 2023 study measured models of that time and found that they made worse use of a fact placed in the middle of a long text than at the beginning or the end. It doesn't say how much this happens to today's.

The third one applies to the rules too. Having “don't send notices without showing the text” in the context helps, but doesn't prevent it. What prevents it is the program, when it receives the request and decides whether to run it.

## Two fake models

A **fake model** is a function that takes the model's place and answers with a rule written in advance. There are two in the practice, and both ask to create the task:

- `primero` (first) uses the first machine number it finds in what it receives.
- `ultimo` (last) uses the last one.

They are there to show a consequence: with the same context, one can ask for the right machine and the other not. The rules are invented. They don't show how a real model chooses.

## To decide

Fictional case. The assistant of a print shop builds each call with what is pinned and the latest. The check passes on everything. One of the pinned messages is “It's 200 leaflets, on matte paper”. Later, the customer wrote “Make it 300”; that correction is now far back and didn't go in. Before going on, write which quantity the model receives, why the check gave no warning and what you would change.

## To take away

- The model has what the program sends it in that call. Choosing what goes in is the program's job.
- Keeping the latest loses what was said once, at the start. A summary loses what whoever wrote it didn't think was important.
- Pin the task, the rules and what is still going to be used, and review whether something pinned has gone out of date. The request and its result go together.
- A check says whether the fact is there. It doesn't say whether it holds or whether the model will use it.

> **Source:** that it's worth reviewing what the next call really received adapts “Inspecting Context”, from [lesson 12](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md) of AI Agents for Beginners, by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Changes: a summary in our own words. The measurement on where the fact is placed is from [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), by Nelson F. Liu and others (2023), linked only; we read the abstract. The check, the two fake models and the cases are our own.
