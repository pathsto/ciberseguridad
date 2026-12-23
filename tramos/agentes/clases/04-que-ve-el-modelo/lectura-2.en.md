---
original: 242970dc21e5
---
# Three ways of trimming

## Summarize the old part

The second way swaps the old messages for a **summary** and leaves the new ones whole. It takes up little room and keeps the thread.

The problem is in what the summary doesn't say. Whoever writes it, a person or a model, chooses without knowing what will be needed later. “They asked to replace a keyboard in the Warehouse” sounds complete. It's missing E-2, and there may be ten machines in the Warehouse.

A summary doesn't warn you about what it's missing either. Read on its own, it's well written. The gap shows when you compare it with what it summarizes or with a list of facts that had to stay.

In the practice, the summary comes already written, because there is no model to write it.

## Pin what can't be lost

The third way starts from another question: what has to be there **always**? That gets marked as **pinned**, goes in first, and the room left over is for the latest.

| Usually pinned | Why |
| --- | --- |
| The task | Without it, the rest has no purpose |
| The rules | They apply on every turn |
| The pending facts | They are still going to be used: a number, a day, a notice to send |

A fact stops being pending when it has been used or when someone changed it. If the person said “Monday” and later “Tuesday is better”, what you have to look after is Tuesday. If you pin only the first one, the context takes great care of an old fact.

Pinning also has a cost. Each pinned message takes room away from the new ones. If everything is pinned, you're back at the start: it doesn't fit.

## The request and its result go together

A result without its request can't be understood. A request without its result looks as if it hadn't been done. That's why it's best to treat them as a single block: both go in or neither does. Here we call it a **group**. A message that is neither a request nor a result is a group on its own.

The `id` joins them: it's the label that the request carries and the result repeats.

## A case to complete

The same help desk, another conversation. The cap is 50 and message 1 is pinned:

| # | Role | Content | Words |
| --- | --- | --- | --- |
| 1 | `persona` | “Tell Purchasing that E-5 is coming back on Tuesday” | 11 |
| 2 | `modelo` | “Who has it now?” | 9 |
| 3 | `persona` | “We have it, in Reception” | 8 |
| 4 | `modelo` | Asks for `buscar_equipo` for E-5 | 11 |
| 5 | `herramienta` | E-5 belongs to Purchasing and is being repaired | 12 |
| 6 | `persona` | “In the end it's coming back on Thursday” | 8 |

1. The pinned message, 1, goes in: 11 so far.
2. The last message, 6, goes in: 19 so far.
3. Next comes the group of 4 and 5, which takes up 23: 42 so far.
4. Next comes 3, which takes up 8: 50 so far, exactly the cap. It goes in.
5. Next comes 2, which takes up 9. ______, because ______.

Complete step 5 on paper. Then answer:

- Which day does message 1 bring, and which does 6? What would the model read if 6 hadn't gone in?
- If the cap were 35, message 5 on its own would fit. Does the function send it?

The function doesn't read the messages. It knows how much they take up and which ones you marked. You decide what is needed.

> **Source:** summarizing and trimming when the window fills up, and removing or replacing the old instruction when one that contradicts it arrives, adapt “Managing Context” and “Context Clash”, from [lesson 12](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md) of AI Agents for Beginners, by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Changes: a summary in our own words. The warning that summarizing too much can lose something that only matters later is in [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), by Anthropic, linked only. The groups, the table of what to pin and the case are our own.
