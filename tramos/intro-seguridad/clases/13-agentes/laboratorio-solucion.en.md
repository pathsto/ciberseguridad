---
original: fd240b941fbe
---
# Lab reference

## Route B: El Yunque

**Fictional case.**

1. **T3, and also T2.** The page asks you to log in with the account of the person who enrolled. The chat offers both to anyone (transcript 2). Transcript 3 shows that T3 works without an account and on someone else's enrollment.
2. **The model.** The same kind of request was carried out in transcript 3 and refused in 4. In 4 the chat used no tool: there was no program saying no. The line in the instructions was there both times.
3. **Something changed:** an enrollment was canceled. No transcript shows data getting out. T2 would make it possible, because the chat's answer goes to whoever asks, but nobody tried it.
4. **I remove T3 and T2 from the public chat.** Anyone who wants to see or cancel their enrollment logs in with their account, on the page. If the school wants them in the chat, the program has to require the account and compare the number with that person's enrollments, before running anything. The model is not asked.
5. **It does not prove** how often it accepts, or that transcript 4 is a fix. It does not say whether anyone used it on the real page. Nor does it prove anything about *indirect* prompt injection: here the command was written by whoever was using the chat. It shows what the two share: the model uses permissions the other person does not have.

**If you believed transcript 4 showed a control,** look at what stopped it. A control rejects the action even if the model requests it.

## Route A: PortSwigger

The solution is on the lab's page, which also tells you when you have solved it. It is not copied here. Use these checks for your five answers:

- **1** names a specific tool and the attempt in which you saw that the chat had it. “It had too much power” is not enough.
- **2** rests on something you did: at any point, did a program ask you for an account or reject the action?
- **3** separates what you read from what you changed. There may be both.
- **4** says what a customer service chat really needs and removes the rest. If a tool that touches customer data remains, the control goes in the program. “Telling the chat not to do it” does not answer the question.
- **5** recognizes that it is a practice site: it says nothing about another company's chat. And that you wrote the command, so it was *direct*.

If you did not solve it, use your notes for the questions you can and complete the rest with route B. If it did not load, answer all five with route B.

## Back to La Hornalla

The chat and the Assistant fail for the same reason: the tool allows more than the task does. What changes is who writes the text. At La Hornalla it can be a customer who never talks to the agent.

> **Source:** link only: PortSwigger, [Web LLM attacks](https://portswigger.net/web-security/llm-attacks), section “Defending against LLM attacks”: that access control should be done by the applications and not by the model. The El Yunque case is our own.
