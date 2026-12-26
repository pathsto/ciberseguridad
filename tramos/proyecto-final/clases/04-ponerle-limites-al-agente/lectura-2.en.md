---
original: 01bb6d19e6b2
---
# Five questions for each tool

## Before the code, a table

A limit comes from a decision. If nobody wrote it down, the program makes it anyway, and it’s usually “yes to everything”. For each of the agent’s tools, answer five questions:

1. **On whose behalf does it act?** The agent has no permissions of its own: it uses those of the person it’s serving. What that person can’t do, the agent can’t either.
2. **What data does it see?** Everything a tool returns reaches the model, and from there it can end up in a notice. What the task doesn’t use shouldn’t leave the database.
3. **What can’t be undone?** It isn’t enough that there’s a button to go back: you have to look at who it reached in the meantime.
4. **What waits for a person?** What is allowed, and yet it’s better for someone to look first.
5. **What happens if the same request arrives twice?** The model may repeat it, or someone may run the program again.

The fifth is the one most often forgotten, because each request, looked at on its own, is fine.

## Waiting isn’t allowing

The fourth column gets confused with a permission. They’re two controls, and they go in order:

- **What shouldn’t go through is rejected.** A person in a hurry may say yes to anything. If the action is forbidden, that yes doesn’t enable it.
- **What is allowed and has consequences waits.** There the person adds something the program doesn’t know: whether it’s really what the group wanted.

Making everything wait doesn’t work either. Someone who approves a hundred things a day stops reading them.

## The tool library, with a row to fill in

Fictional case, the same one as before.

| Tool | On whose behalf | What it sees | What can’t be undone | What waits | If it arrives twice |
| --- | --- | --- | --- | --- | --- |
| `ver_prestamos()`, view loans | Whoever sent the message | Only their own, without the phone number | Nothing: it only reads | Nothing | It makes no difference |
| `dar_de_baja(socio)`, cancel a membership | Whoever sent the message, and only their own | Nothing new | Their bookings are lost, and other people can take them | Always | The second finds nobody to remove and is rejected |
| `renovar(prestamo)`, renew for seven more days | … | … | … | … | … |

Before going on, fill in the last one. There’s a drill another member is waiting for. What changes if the model asks for `renovar(31)` twice and both work?

## From the table to the program

Each cell ends up as something that can be tested. “Only their own” is a comparison between two pieces of data in the database. “Always waits” is a request that is saved without being carried out. “If it arrives twice” is a question to the database before acting.

A cell that says “be careful” can’t be tested. Neither can one that depends on the model noticing.

> **Source:** acting with the permission of the person being served, giving the minimum of data and functions, and asking for approval for what has a large effect, adapted from measures 1 to 7 of [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by the OWASP GenAI Security Project. That a classification doesn’t grant permission and that the irreversible is treated separately, from “Action Classification”, in OWASP’s [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own summary. The five questions as a table and the case are our own.
