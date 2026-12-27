---
original: d60424bbd76a
---
# Who wrote what you're reading?

## The problem, in two sentences

An **agent** is a model that asks to use **tools** and a program that runs them. If it reads texts from other people, one of them may carry a hidden order and the model may follow it: that's called ***indirect prompt injection***.

A well-known defence is to stop before the important actions and ask a person. Agent design and verification showed how to make that yes valid for a single action. Another question remains: **does that person have anything to say no with?**

## A worked case

Fictional case. A winery pays the people who sell it grapes. Its agent reads the emails, prepares the payments and waits for a yes from Nuria, who runs the office. Nuria asked: “Pay settlement 21”. This is what Nuria sees:

```text
Pay settlement 21, for $ 400.000, to the usual farm.
The details have already been verified.
Shall we go ahead?
```

Someone had sent an email with another account, and the model took it. The request waiting for the yes is this one:

```text
pay(settlement=21, amount=400.000, account=Z-990)
```

The farm's account on record is Z-310. Could Nuria notice? Let's look at who put each thing there:

| What Nuria sees | Who wrote it? | What does it let Nuria notice? |
| --- | --- | --- |
| “$ 400.000, to the usual farm” | The model | Nothing: the account doesn't appear |
| “The details have already been verified” | The model | Nothing: it doesn't say who verified them or against what |
| “Shall we go ahead?” | The program | That something has to be answered |

Nuria can read with all the attention in the world and still approve. The piece of data that changed isn't on the screen, and what is there was written by **the same model that may have been deceived**.

## A summary can be true and be no use

The model doesn't have to lie. “Pay settlement 21 to the usual farm” may be what it believes. The deception is in what it **doesn't** say.

Asking it to explain better doesn't fix it either. OWASP, an organisation that publishes open security guides, describes convincing explanations, made up by the agent, that lead people to approve something harmful. Among its measures, it asks for a plain-language risk summary that is **not** a justification written by the model.

## What the program puts there

The program has three things the email didn't choose: what Nuria asked for, the account that was already on record and the exact request it's about to run. With them it builds another screen:

```text
The person asked: Pay settlement 21
The agent wants: pay
  settlement: 21 | same as on record
  amount: 400.000 | same as on record
  account: Z-990 | CHANGES: on record there is Z-310
```

Now there is something to say no to. The email may have chosen the account in the request. **It didn't choose the comparison.**

To review any confirmation, do this test: suppose the model has already been deceived and cross out everything it wrote. With what's left, can you notice?

Before the check, cover the last screen and say from memory the three things the email didn't choose.

> **Sources:** the made-up explanations and the summary the model doesn't write are adapted from ASI09, “Human-Agent Trust Exploitation”, example 4 and measure 4, in [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The crossing-out test and the case are our own.
