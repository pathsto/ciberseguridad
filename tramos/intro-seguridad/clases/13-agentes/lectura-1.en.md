---
original: b6aa71459401
---
# Everything arrives as text

## The optician's assistant (10 min)

A **large language model** (LLM) receives text and writes what comes next. An **agent** is a program that gives that model a task and some **tools**: read a file, send an email, change a list. The model writes which tool it wants to use and with what data. The program runs it and returns the result, again as text.

**Worked example · fictional case.** The Lupa optician's receives complaints by email. An agent reads them and builds a list of pending ones. For that it has three tools: read the email, read the customer files and reply to emails.

One morning an email arrives from someone who is not a customer. In the middle of a complaint there are a few lines that are not addressed to the optician's: they ask the agent to reply with other people's customer files. The agent does it. Nobody at the optician's asked for it.

Let's trace what the model read:

| Order | Text | Who wrote it |
|---|---|---|
| 1 | The task: “Build the list of pending complaints” | The optician's |
| 2 | Which tools there are and how to request them | Whoever programmed the agent |
| 3 | The email with the complaint | **Someone from outside** |
| 4 | The customer files, after requesting them | The optician's |

1. **I look for who wrote each part.** Row 3 is **outside text**: it was written, wholly or partly, by someone who cannot give the agent tasks.
2. **I look for what separates them.** Nothing firm. The model receives all four parts in a single sequence. It has no mark that forces it to treat row 3 only as material to read.
3. **I look at whose permissions were used.** Whoever sent the email could not open a customer file. The agent could. The command came from outside; the permission, from the optician's.

This is called **prompt injection**: a text that gets into what the model reads and changes what it does, in a way its owner did not want. The *prompt* is the text the model receives.

- **Direct prompt injection:** it is written by the same person who is using the agent, for example in a chat.
- **Indirect prompt injection:** it comes inside something the agent reads in order to work: an email, a page, a row in a list. The person using the agent may never see it.

### Can't it be fixed like SQL injection?

In class 7 you saw SQL injection: a piece of data that ends up being part of the instruction. The parameterized query delivered the instruction and the data separately. The database could no longer confuse them. Today a model offers no such separation: instructions and data are text in the same sequence. You can ask it not to follow commands found in emails, and that may lower the likelihood. It does not bring it to zero. It may never be fully solved.

That is why the work in this class is not spotting the bad sentence. It is looking at **which conditions** make it dangerous and **which permission** can be removed.

### Where it is stored is not who wrote it

The optician's could copy each email into a spreadsheet of its own and give the agent the spreadsheet. The text would still be outside text. To find it, follow the data backwards, to the person who wrote it.

Cover the table and explain from memory why the email ended up using one of the optician's permissions. Then go on to the check.

> **Sources:** adapted from [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): the definition, the two variants and the fact that a place of your own can carry other people's text. Changes: translation, trimming and our own case. The comparison with SQL and the point that it may never be fully solved come from [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), by the UK's NCSC, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), adapted.
