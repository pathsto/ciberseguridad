---
original: b898ce01f92c
---
# Three ways of looking and two faults

## Who sees what

In the practice you'll get an agent with two faults. You don't know which. You have three ways of looking, and each one sees different things:

| Way of looking | What it compares | What gets past it |
| --- | --- | --- |
| **Tests** | A short script with what is left in the database, for one protection at a time | The protection nobody wrote a test for |
| **Cases** | A whole job with the database and the status it had to end in | Whatever doesn't change the database or the status |
| **Log** | What the program wrote down at each step | It only shows what is logged, and someone has to read it |

The **log** is a file where the program writes one line per event: what was requested, whether it was allowed, with what result. A fault can be right there. If it logs wrongly, the agent works well and the other two ways of looking still pass.

When everything passes, it means nothing failed **in what is being looked at**. That's why, after running, you read.

## A worked case

Fictional case. A film club's agent books seats. The five tests pass and so do the six cases. The log of one case shows this:

```text
step 1  decision  book  seat 14   allowed: yes
step 1  result    booking 31
step 3  decision  book  seat 15   allowed: yes
step 3  result    booking 32
```

1. **The symptom.** Step 2 is missing. I don't know what happened there.
2. **The suspicion.** The two steps that are there were allowed. Perhaps the program doesn't log rejections.
3. **How I check it.** I look in the case's script for what was requested at step 2: another person's seat. The program rejected it correctly and didn't write it down.
4. **Which test should fail.** None of the five looks at the log. I write one: the script asks for someone else's seat, and the log has to have a line with that rejection. I run it **before fixing**: it fails. Now I know it sees it.
5. **The fix.** I change the program and run everything: the new one passes, and so do the others.

The order matters. If you fix first and write the test afterwards, it passes from the start and you never saw it warn you.

## Two at once

- **Write down both suspicions and fix one.** Run everything. Only then, the other. If you change two things and something starts passing, you don't know which one it was.
- **One can hide the other.** If one fault makes the request get rejected earlier, the second never shows. That's why, after each fix, you look at everything again, not just at what was failing.
- **Before each fix, a prediction:** which test is failing because of this fault and has to start passing. If there isn't one, it still has to be written.

## One to complete

Fictional case. A doctor's surgery has an agent that gives appointments. These are three symptoms. Complete the last row:

| Symptom | Who saw it | Test that's missing, or that already warned |
| --- | --- | --- |
| The opening-hours test fails: there's an appointment at 3 in the morning | The tests | The opening-hours one already warned |
| A case ends with two identical appointments: an answer was lost and the program repeated the request | The cases | Lose the answer once and expect a single appointment |
| A patient's phone number can be read in the log | ______ | ______ |

> **Source:** the idea of adding up different checks, because none of them sees everything, comes from “How evals fit with other methods”, in [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic. It has no open licence: link only. The table, the steps and the cases are our own.
