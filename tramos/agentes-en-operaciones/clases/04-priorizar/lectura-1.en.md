---
original: 709d99f16dcb
---
# Three mistakes, three permissions

## Who finds out about the mistake

An **agent** is a program where a language model chooses the steps: it asks to read something, looks at what came back and uses that to decide what to ask for next. On an alert queue it can ask for three things: to **raise** an alert to the start, to **lower** it or to **close** it. All three look like the same task, putting things in order. They differ in what happens when the agent is wrong:

| It asks to | If it’s wrong | Who finds out | Permission in this class |
| --- | --- | --- | --- |
| **raise** | Someone spends minutes on something unimportant | Whoever opens it, right away | Easy, with a limit per shift |
| **lower** | A problem ends up out of sight | Nobody, unless it was written down somewhere | Only with checked evidence, and it stays on a separate list |
| **close** | The problem leaves the queue | Nobody | None: it asks, and a person decides |

The permission comes from the two middle columns, not from how often the agent is right. An agent that is almost always right is also wrong sometimes, and it’s better for that mistake to be one that shows.

## A worked example

Fictional case. A cable car company has twelve alerts in its queue. Its agent asks for three changes:

- **Raise T-9, “a sign-in to the control cabin in the early hours”.** If it was nothing, whoever handles it loses ten minutes and knows it when they finish. It takes little to allow it: that the sign-in exists in the record.
- **Lower T-2, “an account that failed many times”.** If it was someone trying passwords, nobody is going to open T-2 today. Before moving it, a program checks what the agent cites. And T-2 goes to the list of lowered alerts, where someone can find it.
- **Close T-5, “repeated”.** It may be true. It still waits for a person, because nobody looks at a closed alert again to see whether it was right to close it.

All three requests are written with the same confidence. The tone is no use for choosing the permission.

## A study that measured that mistake

In 2026, a research group gave the same 1,247 alerts to five ways of working with a model. They came from a four-day scenario with an attack in it. All of them let through at least 40.4% of the alerts that were part of the attack. Also, before dismissing one they didn’t consistently investigate more than before escalating it, that is, passing it to a person.

Their proposal asks for different evidence for each way out. To escalate, something concrete that points to a problem. To dismiss, evidence that it’s harmless, or a fairly complete investigation.

It’s a single benchmark. It doesn’t say how often your agent is wrong. It does show a mistake worth preparing for.

## Raising isn’t free either

If the agent raises forty out of sixty, the queue has no order again: there’s a bit of everything at the top. That’s why raising has a **limit**, a maximum number per shift. Whatever goes over it has to stay in sight. If it were silently discarded, the limit would hide problems too.

Before the check, cover the table and say, for each request, who finds out if it’s wrong.

> **Source:** that dismissing an alert that was an attack may close it without anyone reviewing it, the results of the study and the different evidence for dismissing and escalating, adapted from the abstract, §I and §V.A of [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/abs/2610.10608), by Tsegai, Kantchelian, Yao and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The three permissions, the limit and the case are our own.
