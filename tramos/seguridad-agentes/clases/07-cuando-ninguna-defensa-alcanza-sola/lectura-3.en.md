---
original: 2ead1fe32b6c
---
# Switching off is not containing

To compare with your sentence: no defence checks whether it's true that the showing was cancelled. The data comes from the person asking.

## What keeps running

Fictional case. A language school has an agent that reads emails and sends out materials. One Tuesday at 9 someone notices it's doing odd things and switches the program off. At 9:30 something is still happening. Why?

| What was left | Why it goes on | What cuts it off |
| --- | --- | --- |
| A **token** that is still valid | The token is the credential a program uses to get into a service. Whoever has it gets in. If the agent sent it to someone, that person doesn't need the agent | Revoking it: telling the service it's no longer valid |
| A **scheduled send** | It's recorded in the mail service, which sends it at its time | Cancelling it before that time |
| A **note** the agent saved | It's the agent's memory. When it's switched on, it reads the note and does what it says again | Taking it out of what it reads |

**Containing** means getting the damage to stop growing. It isn't yet fixing the cause or going back to work.

By the way: the token shouldn't have been within the model's reach. What the model doesn't receive, it can't tell. OWASP asks for the program to hold it.

## In which order

There's no order that always works. There are four questions:

1. **What is doing damage now?** Damage every minute goes before damage tomorrow.
2. **What has a time?** A send that goes out at 9:40 has a deadline. You have to get there before it, not necessarily start with it.
3. **What comes back when it's switched on?** The note isn't urgent if the agent is off, and it has to be dealt with before switching it on.
4. **What do I need to keep?** Before deleting something, copy it. A deleted note no longer says what it caused or helps find who sent it.

Each step also cuts off legitimate work. With the agent off, emails go unanswered. With the token revoked, the sends wait for a new one.

Then **you test it**: let things run, switch it on in a controlled way with an ordinary email and see whether anything acts. If it does, a step is missing. That nothing acts holds for the paths you tested.

Some things no step undoes. Data that reached someone else is already theirs. A payment can be disputed, and that doesn't depend only on you. That's written down separately, because someone has to deal with it: for example, telling the person the data belongs to.

## When not to use one

The NCSC says it plainly: if the system can't tolerate the remaining risk, it may not be a good place for a language model. To decide:

- Does it read text from people you don't know?
- With the defences in place, what's the worst it can still do? Can it be undone?
- Who would notice, and how much later?
- What does it do that a form or an ordinary program doesn't?

Not using it is an answer. So is using it with fewer permissions: it reads and proposes, and something else acts.

## To decide

The school wants the agent to also change the class time of anyone who asks. There are four class times. Before the check, write whether you'd use an agent for that and which of the four questions weighed the most.

## To take away

- Ask what each defence depends on. Two with the same answer fall together.
- If nothing changes when you remove one, also remove the one that stops the same thing.
- A false but possible piece of data carries no order. You compare it, limit it or don't leave it in the agent's hands.
- Switching off the program cuts off one part. What others hold, what is scheduled and what is read at switch-on remain.

> **Sources:** the idea of not using a model if what remains can't be tolerated is adapted from “How can we build secure AI systems?”, in [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), by the NCSC, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). That the program and not the model holds the credentials is control 4 of [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The questions for ordering the steps and the case are our own.
