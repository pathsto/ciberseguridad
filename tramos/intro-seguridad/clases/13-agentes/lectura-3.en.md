---
original: 0f570492e122
---
# Which permission goes

## The El Rebote court (10 min)

Design on the assumption that at some point the model will obey an outside text. Then don't ask “will it notice?”. Ask “what will it find within reach?”.

There are four possible changes. They go from the firmest to the one that depends most on a person:

1. **Remove.** The tool the task does not use is disconnected.
2. **Narrow.** The tool does or shows only what the task needs. Instead of the whole record, a number and a status.
3. **Fix.** What the model does not need to decide is set by the program: the recipient, the text, the format.
4. **Pause.** A person approves each action and sees what is going to be done: the full text and who receives it. A summary written by the agent is not enough. And someone who approves a hundred a day ends up looking at very little.

**The rule has to be outside the model.** “Don't send phone numbers”, written in the prompt, is a request. A program that rejects any other recipient is a control. You check it by attempting the forbidden action, on a copy and with made-up data, and seeing the program reject it. The agent not having tried it in fifty tests says something else: that those times it did not try.

Lines in the prompt and phrase filters serve as help. They lower the likelihood and do not replace the four changes.

**What is stored gets read again.** If the agent keeps notes, or writes in a list that another agent reads, the outside text travels with them. Look for the conditions along the whole route, not in one agent at a time.

**Fictional case.** The El Rebote padel court gets messages from anyone. An agent reads them and answers which times are free. The manager writes down the booking. The agent has these connected:

- **a.** Read the message that has just arrived. It does not see other people's.
- **b.** Read the full schedule: time, name and phone number of whoever booked.
- **c.** Reply in that same chat. The program does not allow choosing another recipient.
- **d.** Delete and move bookings.
- **e.** Search the internet with whatever words it chooses.

The manager says: “The schedule is safe, because the agent can only reply to whoever wrote”.

Without help: mark which condition each tool meets. Decide which you remove, which you narrow and which you leave, and why. Answer the manager. Finally, write what can go wrong even with your changes. Keep the sheet: the check comes back to this case.

## To take away

- An agent reads commands and data in the same text. Look for who wrote each part, not where it is stored.
- Outside text, private data and a way out: with all three, the data can leave. With outside text and an action, something can change.
- Remove, narrow, fix or pause. The rule goes in the program, not in a request to the model.
- No change solves it completely. Write down what remains.

> **Sources:** adapted from [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) and [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): giving only the tools, functions and permissions that are needed, controlling outside the model, approving while seeing the exact action, the fatigue of whoever approves and notes that get read again. Changes: translation, synthesis, the order of the four changes and the case. Designing to limit the harm is also what the [NCSC](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection) recommends, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
