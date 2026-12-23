---
original: 8364f3bed6ad
---
# Three conditions together

## How the customer files got out (10 min)

In 2025, Simon Willison gave a name to the combination that makes it possible to steal data through an agent: the ***lethal trifecta*** in this class's title. It is three conditions at once:

| Condition | Question | At the Lupa optician's |
|---|---|---|
| **Outside text** | Does it read anything someone from outside could have written? | The emails |
| **Private data** | Can it read anything that must not get out? | The customer files and other people's complaints |
| **Way out** | Can it make something reach the outside? | Replying to emails |

It is an AND, like the ones in class 12: for an outside text to take data away through the agent, all three are needed. If you really remove one, that path is cut.

Each condition can be met by more than one tool, and one tool can meet two. That is why they are reviewed one at a time.

### The way out that does not look like one

“It doesn't send emails” does not mean “it has no way out”. Data also gets out if the agent can:

- **Write somewhere others can see:** a page, a menu, a public comment.
- **Request an internet address that it writes itself.** The request reaches whoever runs that site, and the address can have a piece of data written in it.
- **Leave a text that someone opens later.** If the screen automatically loads an image from the internet, it makes a request like the previous one. A link waits for someone to click.
- **Reply to whoever wrote.** The reply goes to whoever sent the outside text, or to the address that person gave.

### Two can also be enough for harm

The lethal trifecta describes one kind of harm: data getting out. There is another that needs less: **something being changed**. Outside text and a tool that modifies something are enough. If Lupa's agent could delete appointments, an email could make it delete them, without seeing any customer file.

So, for each agent, ask two questions:

1. **Can data get out?** Look for the three conditions.
2. **Can it change something that matters?** Look for outside text and an action. A distorted result also counts, if someone makes decisions with it.

The conditions being there does not say that it has happened. It says that, if the model obeys a text, nothing else stops it.

**Complete a reason.** Lupa is thinking of taking away the agent's tool for replying to emails. The list of pending complaints would still be seen only by the staff, on a screen that shows text and does not load images or open links. Finish this sentence on your sheet: “With that change, an email can no longer take customer files away through the agent, but I would still check the list, because…”.

> **Sources:** link and paraphrase only: Simon Willison, [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (16 June 2025), with no open license stated. The name, the three conditions and several ways out come from there: a request to an address, an image, a link. The point that outside text plus an action also calls for assessing the risk is adapted from [LLM01:2026](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The case and the two questions are our own.
