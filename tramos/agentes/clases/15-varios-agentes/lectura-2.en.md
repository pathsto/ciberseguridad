---
original: 40562980d5ed
---
# What a job handed over has to say

## The fact left along the way

The fictional case goes on. The coordinator read “Clean E-3 after 6 pm” and writes to the helper: “Create the task to clean E-3 and notify Recepción (reception)”. The time is missing.

The helper has no way to know: it didn't read the request. It can ask or it can assume. If it assumes “any time”, the task gets created, the notice goes out and nobody sees an error. Worse: the coordinator, which does know the time, answers the person “from 6 pm”.

A paper that reviewed runs of seven multi-agent systems gave names to these failures. Among the coordination ones are not passing on an important fact you have and not asking when something is missing. It also warns that from outside they look alike: to know which one it was, you have to read what each one received.

## The handoff contract

A **contract** says what a job has to bring so that it can be handed over. The one in this class has four parts:

| Part | What for | In the case |
| --- | --- | --- |
| `tarea` (task) | What has to be done | Create the task for E-3 and notify |
| `datos` (facts), each with its `origen` (origin) | With what, and where to check it | From 18:00, the person said it. Recepción, the database says it |
| `permisos` (permissions) | Which tools the receiver needs | `crear_tarea` and `enviar_aviso` |
| `resultado_esperado` (expected result) | How it has to end up | One task for E-3 from 18:00 and one notice to Recepción |

The contract is useful if **the program checks it**. Asking the model “don't forget the time” helps, but it stops nothing. The program looks at the job before handing it over; if something is missing, it returns it with the reason.

Two details:

- **“It doesn't matter” gets written too.** If the person said “any time”, it's `"desde": "cualquiera"` (from: any). That way, a missing fact always means someone forgot it.
- **The origin says where to look, not that it's true.** If it says “database”, the program can look it up there and compare. If it says “person”, you have to go back to the request. The model writes that label and can get it wrong.

## A job handed over gives no permissions

In another request, the person wrote: “What's wrong with E-5? I just want to know”. That task allows looking up and nothing else. The coordinator, just in case, hands the helper the job of creating a task. The helper creates tasks every day: its program lets it.

That way, the coordinator got through someone else what it couldn't do itself. To avoid it, the helper doesn't work with its usual permission. It works with **what the job asks for and the original task also allows**. Whatever isn't on both lists stays out.

OWASP, an organization that publishes security guides, asks for it like this: the place that receives the request checks the permissions of whoever sent it, before running it. And it makes clear that checking who signs a message isn't enough to allow what it asks for.

## A case to complete

Fictional case. A neighborhood bookshop has a coordinator and a deliveries agent. Imanol wrote: “Send the book from order 61 to my sister's house, Rivera 40. Not on Monday, there's nobody home”. The task allows `programar_envio` (schedule a delivery), and only for order 61. Complete the last three rows:

| Part | What goes in |
| --- | --- |
| `tarea` | Schedule the delivery of order 61 |
| `datos` | Order: 61, from the person. Address: ______, from ______. Day: ______, from ______ |
| `permisos` | ______ |
| `resultado_esperado` | ______ |

The coordinator sees another address in the database, Imanol's. Also write which one goes in the job and why.

> **Sources:** the names of the failures and that they look alike from outside summarize §4 and appendix A of [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), by Mert Cemri and others, CC BY-NC-ND 4.0: link and paraphrase only. That the receiver checks the permissions of the sender, and that a valid signature gives no permission, adapt “Multi-Agent Security”, from [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: partial adaptation and summary. The four-part contract and the cases are our own.
