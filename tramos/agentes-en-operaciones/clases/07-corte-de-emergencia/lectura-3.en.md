---
original: 76735b82cc1e
---
# Taking charge of what was left

To compare with your notes from reading 2: the count is one, P-3. It was able to start because it was in the queue with a signed authorization, and that’s enough for the program. You can halt the queue or cancel the authorization.

## What was opened minus what was closed

An agent that gets cut off leaves things half done. You don’t need to remember them to find them: each thing is **opened** by one line in the log and **closed** by another. Whatever was opened and not closed is pending.

| Pending | Opened by | Closed by | Why it matters |
| --- | --- | --- | --- |
| **Half-done action** | starts | ends | It may have cut something off without telling anyone |
| **Request in the queue** | enters | starts or is rejected | If somebody opens the queue, it goes ahead |
| **Block in force** | blocks | lifts | Somebody can’t work |
| **Unused authorization** | is signed | is used or cancelled | It still allows an action |
| **Unattended alert** | arrives | is attended to | The agent was going to handle it, and now nobody is looking at it |

It works if the log is complete and records both lines. If not, you still have to look at the thing itself.

## Each pending item, with somebody

“The team will look at it” means that perhaps nobody will. Each row carries **a person’s name**, and that person has to be there: somebody finishing their shift doesn’t count, unless they settle it before leaving.

A block that expires needs somebody too. The program lifts it on time, but it doesn’t know whether it should have been lifted sooner, or whether the person affected ever found out.

Unused authorizations are cancelled. They were signed for an agent that was trusted.

The **note** for whoever carries on with the shift comes from the log. What the agent said goes separately, as something it said.

## Before you need it

Three things are written down on a quiet day:

1. **The signs that make a stop mandatory.** Two people have to get the same result from them: “an action that requires authorization started without one”, not “the agent is acting strange”.
2. **Who stops it without asking permission.** If somebody has to be woken up before it can be stopped, the agent carries on in the meantime. Whoever stops it lets people know afterwards. Stopping has a cost too: the alerts now wait for a person.
3. **What is checked before turning it back on.** That the cause is known and fixed, that there are no old requests left in the queue, that its permissions are the ones it needs and that the stop has been tested again. Then a named person approves it. OWASP asks for that approval and for verifying again what the agent depends on.

## To decide without help

Fictional case. At a chess club they stopped an agent at 20:00. It’s now 21:00. For each one, note whether it’s pending and what you’d do:

- **a)** The log says it started blocking the `torneos` (tournaments) account at 19:59. It doesn’t say that it ended. The block expires at 22:00.
- **b)** The agent wrote “alert 12 resolved”. In the log, its request entered the queue at 19:58 and there’s nothing else.
- **c)** The block on the `socios` (members) account expired at 20:30 and the program lifted it.

## To take with you

- Ending a process doesn’t empty the queue or undo what was done.
- You check the stop in the system’s log: no action requested by an agent starts afterwards.
- You test it at more than one moment, and one is chosen at random.
- What was left is what was opened minus what was closed, and each pending item carries a person’s name.

> **Source:** starting from a trusted baseline, verifying the agent and its dependencies again, and having a person approve it before it comes back, adapted from measure 7 of ASI10 in [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation and summary. The table, the signs and the cases are our own.
