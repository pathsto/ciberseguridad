---
original: 95ecc5e0ceaa
---
# Who asked and who acted

## Three ways of working

Fictional case. Vivero Quintral, a plant nursery, keeps its watering shifts in some schedules. Three use them:

- **Irupé**, the person in charge, reads and corrects them.
- **`turnos`**, a **service**: a program that runs in the background and shows the schedule on a page. Its steps are written in the code and are always the same.
- **`agente-riego`**, an **agent**: it receives a request in words, such as “put together the draft for week 52”, and chooses the steps as it goes. It almost always chooses them with a language model.

The difference matters for permissions. You can read the code of `turnos` and know which files it will touch. With the agent, you can’t know in advance: it can make a mistake, or follow an instruction that was written in a file it read. What stops it isn’t what’s expected of it, but what its permission allows.

## Each with its own identity

A service needs to show who it is, just like a person. For that it has its own account and its own **credential**: a secret or a key delivered only to it. With it, it asks for what it needs **on its own behalf**: `turnos` reads the schedule because reading it is its job, not because someone asked.

The agent needs its own identity too. But its case is different: it works **on someone’s behalf**. There are two names involved, and both are needed.

## Passing as someone or representing them

Irupé wants the agent to put the draft together. There are two ways:

| | With Irupé’s account | With a borrowed permission |
| --- | --- | --- |
| How the agent gets in | With her password or her session | With its own credential, and a permission she lends it |
| Who it is, for the system | Irupé | `agente-riego`, on Irupé’s behalf |
| What it can do | Everything she can | Only what the permission says |
| How to stop it | Cutting off Irupé’s account | Withdrawing that permission |

The first is called **impersonation**: passing as someone. The second, **delegation**: the agent is still itself, and Irupé lent it part of what she can do.

## A worked case

On 18 December the schedule for week 50 disappears. In the lab’s log, `pidió` means “asked by”, `hizo` means “done by” and `borrar` means “delete”. It says:

```text
10:06  pidió irupe   hizo irupe   borrar  planillas/semana-50.csv
```

1. **What does it show?** That at 10:06 someone used Irupé’s account to delete.
2. **Was it her?** If the agent works with her account, there’s no way to know. The line would be the same in both cases.
3. **Can it be found out?** With this log, no. You’d have to look for other evidence, and there may be none.

Now the same request, with the borrowed permission (`rechazado` means “rejected”):

```text
10:06  pidió irupe   hizo agente-riego   borrar  planillas/semana-50.csv   rechazado
```

4. **Who was it?** The agent, with the permission Irupé lent it. And it couldn’t: that permission didn’t allow deleting.

There’s something neither line says: whether Irupé **wanted** it deleted. “Pidió irupe” means the agent used a permission of hers. It doesn’t mean she ordered that action.

Before the check, cover the table and say from memory how you can tell, by looking at a log, that an agent worked with someone else’s account.

> **Source:** the difference between impersonation and delegation, from §1.1 of [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), which is only linked. That an agent needs an identity distinct from those of people and service accounts, from tenet 01 of [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, public domain in the United States. That an agent can cause harm through a model’s mistake or through an instruction placed in what it reads, from [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The case and the log lines are our own.
