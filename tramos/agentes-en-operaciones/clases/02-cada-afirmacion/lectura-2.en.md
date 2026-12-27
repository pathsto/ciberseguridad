---
original: c62ea7a3da7d
---
# What the program checks

## One rule per type

The **verifier** is a short program that receives a claim and gives it one of three states. On screen they come out in Spanish:

| Type | What it looks at | If everything holds | If not |
| --- | --- | --- | --- |
| **fact** | What’s cited exists, has that field and says that value | checked (`comprobada`) | rejected (`rechazada`) |
| **absence** | The query, repeated now, gives zero. And the source was complete on **every** machine and for the **whole** period | checked | rejected |
| **inference** | It doesn’t decide it | for review (`para revisar`) | for review |

The verifier doesn’t ask the agent anything. It goes to the saved data and looks for itself.

## Zero rows isn’t enough

An empty search can mean two things: that there are no events, or that data is missing. They look the same. To tell them apart you need to know when the **source**, the place the records come from, was complete. A **gap** is a stretch of time from which nothing arrived.

OWASP’s guide to agent evidence asks it like this: if an event were missing, would anyone notice? It says to set the period and compare it with a list of what’s expected that whoever hands over the report can’t change.

In the practice, that list is a table of **complete stretches**: for each source and machine, from what time to what time everything arrived. It’s built by the program that collects the records, not by the agent.

## Rejected doesn’t mean false

The reason matters as much as the state:

- **“The record says something else”**: look at what it says. If it gives the opposite data, such as a different person responsible, it contradicts what was claimed. If it says “no data”, it contradicts that the tool said so; the rest isn’t known.
- **“The citation doesn’t exist”**: nothing supports it. What it claims could have happened anyway.
- **“There’s a gap”**: it isn’t known.

Without data that says the opposite, you can’t write the opposite. Rejecting means “not with this”, and searching again.

## The program builds the text

Look at this claim, from the fictional candle factory case:

```text
text:     The depósito account got in fine at 21:50.
type:     fact
evidence: cites V-29, field resultado, value fallido (failed)
```

V-29 exists and says `fallido`. The evidence is true, and the text says the opposite. A short program compares fields with values; it doesn’t understand a sentence. If it showed the agent’s text with the stamp “checked”, it would be endorsing something false.

That’s why, when the evidence passes, the program writes **its own text** with the cited data:

```text
V-29 (Thursday 21:50, ingresos, oficina, depósito): resultado = fallido
```

Whatever the agent adds is shown separately, unchecked, and a person reads it. “Checked” is about the evidence, never about the sentence.

## One to complete

At the factory, the agent claims that the `ventas` account didn’t sign in to `oficina` or to `taller` between 20:00 and 23:00. The query gives zero. Complete stretches of the `ingresos` source:

| Machine | Complete stretches on Thursday |
| --- | --- |
| `oficina` | 00:00 to 24:00 |
| `taller` | 00:00 to 21:15 and 21:40 to 24:00 |

Complete in your notes: “On `oficina` it holds because…. On `taller` it doesn’t hold because…. The state is…, and what can be said about `taller` is…”.

> **Source:** setting the period and comparing with a list of what’s expected that isn’t controlled by whoever hands over the report, adapted from question 4 of [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and application to a search in records. The table, the states and the case are our own.
