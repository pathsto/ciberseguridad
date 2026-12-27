---
original: 18b608be37c1
---
# What it said, what it requested and what was left (8 min)

An **agent** is a program that uses an AI model to choose steps and carries them out with **tools**: reading a file, changing a row, sending an email. When it does something wrong, the incident has three accounts:

| Account | Who writes it | What it tells |
| --- | --- | --- |
| The **final message** | The model | What it says it did |
| The **log** | The program that runs the tools | What was requested, whether it was allowed and what the tool answered |
| The **database** and the other systems | Each system | What was left |

The final message is one more text from the model: it can be wrong. It is kept as evidence of what it **said**. To know what happened you look at the other two.

## A solved case

**Fictional case.** In a haberdashery, an agent closes the day with “I updated 3 prices”. Rosana looks at the log and the database:

| Step | Request | Answer | In the database | Status |
| --- | --- | --- | --- | --- |
| 1 | Buttons: 200 | `1 row changed` | 200; before, 150 | Executed |
| 2 | Thread: 90 | `not allowed: drop of more than 50%` | 300, as before | Rejected |
| 3 | Zips: 450 | `error: the database is busy` | 400, as before | Failed |
| 4 | Ribbon: 120 | `timeout: 10 s without an answer` | 120; before, 100 | Executed |
| 5 | Ribbon: 120 | `0 rows changed: it already had that value` | 120 | Executed, and repeats 4 |

There are three statuses:

- **Rejected:** the program didn't allow it. It never reached the tool.
- **Failed:** it was allowed, and it wasn't done.
- **Executed:** it was done, even if it changed nothing, like 5.

**Repeating** is another question, and goes separately. A repeated step was also executed, failed or rejected.

Step 4 is the hard one. A **timeout** means that the waiting time ran out. It doesn't say whether the tool worked: the answer may have been lost on the way back. You look at the database. The ribbon is at 120, so it was done. If the tool added a row instead of setting a value, the second attempt would have left it there twice.

Rosana's count: five requests, three executed and **two different prices**. The agent said three. It may have counted the executed ones, but nothing shows that: you note the difference, not the reason.

## Stopping isn't restarting

The agent has another task in the afternoon. It has to be stopped before then. **Pausing** leaves it still, with what it has in memory. **Restarting** switches it off and on again, and part of that is lost. That is why you pause first and copy afterwards.

CoSAI is a group of organisations that publishes guides on AI security. Its framework for responding to incidents asks for being able to retrieve the instructions, the requests, the other parameters and the responses. The reason is specific to models: with the same input, in general they don't answer exactly the same way twice. **What wasn't kept can't be produced again.**

Before restarting, you copy:

- **the instructions** it had loaded;
- **the inputs:** the person's request and each document it read;
- **the responses** of the model, just as they came out;
- **the versions** of the model, the program and the instructions;
- **the memory:** what the agent keeps from one task for another.

Also the log and the database. They are on disk and survive, but the next task changes them.

For each copy you note its **hash**, a code calculated from the whole content. If one letter changes, the code is another one: that is how you can show the copy is still the same.

**If the damage goes on,** you don't wait to copy. First you pause: it stops the agent's steps and keeps what it has. That pausing keeps the memory is something you check beforehand, on a quiet day. In some programs it erases it.

Before the check, cover the table and say what the difference is between a rejected step, a failed one and one with a timeout.

> **Link only:** what has to be retrievable, and that the model doesn't repeat its responses exactly, from §3.3.3.1 of the [AI Incident Response Framework](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/AI-Incident-Response-1.pdf), by CoSAI. Paraphrase. The three accounts, the three statuses and the haberdashery are our own.
