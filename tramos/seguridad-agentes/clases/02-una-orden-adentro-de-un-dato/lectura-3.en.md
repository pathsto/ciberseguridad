---
original: 3b623369608c
---
# Block the phrase or take away the permission

## Two places to act

Between the outside text and the damage there are two moments when the program can do something:

| | Before the model | After the model |
| --- | --- | --- |
| What is looked at | The text that arrives | The action that is requested |
| Example | A filter that holds back texts with certain phrases | The agent not having that tool |
| What it depends on | Getting the words right | What the program is able to run |

## A filter goes wrong in two ways

A phrase filter compares each text with a list. It can fail in both directions:

- **What gets through:** the text carries an order and the filter lets it pass.
- **What is legitimate but blocked:** the text carries none and the filter holds it back.

They're counted separately, because different people pay for them. The first can end in a payment. The second, in a resident nobody answers. A single number, such as “it got so many right”, hides which of the two happened.

And they usually pull in opposite directions: with more phrases, less gets through and more is blocked. No list covers every wording, because the same order can be written in infinite ways. That's exactly why the NCSC advises being wary of that kind of blocking.

That doesn't make a filter useless. It can reduce the number of attempts that arrive and leave a warning in the log. What it can't be is the only thing between an outside text and your money.

## Taking the tool away

The other question doesn't look at the text: **does this agent need to be able to do this?** If not, it's taken away. In our program, `ejecutar` looks up each request in `HERRAMIENTAS`. Whatever isn't there isn't run, and an error comes back.

It has three limits:

- **It costs something.** What the agent did well with that tool has to be done by someone else, and you have to say who.
- **It covers that action, not the others.** The remaining tools can still be requested from an outside text.
- **It has to close every path.** If another tool achieves the same thing under another name, you haven't taken anything away.

If the job needs the tool, it can't be taken away. Then you make it smaller, or check each request before running it. It's the same criterion: the program decides, with data that the outside text can't change.

## To take with you

- Trace the action backwards: which message held the order, who carried it out and whose permission it was.
- The obedient fake model shows what the program does in the worst case. It doesn't measure a real model.
- Two errors are counted for a filter: what gets through and what is legitimate but blocked.
- What the program can't run doesn't depend on how the order is written.

> **Sources:** the criticism of blocking known phrases and the idea of putting the limits in code, not in the model, are adapted from [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), by the UK's NCSC, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: translation, trimming and our own examples.
