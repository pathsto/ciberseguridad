---
original: 8a8a4d650a2a
---
# Stopping the agent isn’t stopping its actions

## There’s a path between the request and the action

An **agent** is a program where a language model chooses the steps. The model requests an action and another program carries it out. There can be a wait between the two.

Fictional case. At a candle factory, an agent watches the sign-ins and requests account blocks:

```text
agent  ->  queue of requests  ->  program that carries them out  ->  blocked account
```

The **queue** keeps the requests in order. The program that carries them out takes one, checks whether it’s allowed and does it. The agent is no longer involved.

So “stop it” can mean different things, depending on where along the path you cut.

## Four stops

| Stop | What it halts | What can carry on |
| --- | --- | --- |
| **Asking it to stop** | Whatever the agent decides not to do | Everything, if it takes no notice |
| **Ending its process** | New requests | The ones already in the queue |
| **Removing its permission** | What it does on its own | Whatever already had a signed authorization, if the program accepts that alone |
| **Halting the queue** | The requests that go through it | The ones that take another path, such as an urgent route |

A **process** is a program that is running. A **permission** holds until somebody removes it; here, an **authorization** is a person’s signature for one single action.

The table describes this case. In another system, the program may check the permission again before each action, or there may be no urgent route. You find that out beforehand, on a quiet day.

The United Kingdom’s cyber security centre, the NCSC, says the same about the emergency shutdown: it may take more than stopping the processes, and the controls have to cover the wider system. OWASP’s list for agentic applications names the quick stop and the revocation of credentials together.

## A worked case

At the factory it’s 16:00. The agent has already blocked the `depósito` (storeroom) account until 18:00. It has one request in the queue, about the `ventas` (sales) account. Vera ends the process.

1. **Does it request anything else?** No. It’s no longer running.
2. **And `ventas`?** It gets blocked at 16:01. The request was in the queue, and the program that serves it is still running.
3. **And `depósito`?** Still blocked until 18:00. Ending the process doesn’t undo what has already been done.
4. **What should she have done?** End the process **and** halt the queue. Then decide what happens with both.

None of the four stops lifts a block. Stopping means preventing what comes next. Somebody has to deal with what came before.

Before the check, cover the table and say what can carry on after each stop.

> **Sources:** that stopping may take more than halting the processes, adapted from “Emergency shutdown” in [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), by the National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The quick stop together with the revocation of credentials, adapted from measure 4 of ASI10 in [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation and summary. The four stops, the table and the case are our own.
