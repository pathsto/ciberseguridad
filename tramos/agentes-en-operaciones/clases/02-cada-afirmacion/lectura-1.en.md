---
original: 269637b747bb
---
# Three types of claim

## A paragraph can’t be checked

An **agent** is a program where a language model chooses the steps: it asks to read something, looks at what came back and uses that to decide what to ask for next. At the end it writes an answer. Fictional case: at a candle factory someone asks what happened to a machine, and the agent answers:

> I went through everything. The `depósito` account deleted the supplier list on Thursday at 22:10. Nobody else got in that night, so it was a slip by someone in the storeroom.

It sounds good, and it mixes three things that are checked in different ways. A program can’t do anything with the whole paragraph. It can with each part, if it comes separately and says where it came from.

The guidance from several security agencies in Australia, the United States, Canada, New Zealand and the United Kingdom asks for just that: that agents show where the important parts of their answer came from.

## The form: text, type and evidence

In this class, each **claim** carries three things. There are three types, and each one asks for different **evidence**. In the data, the types are written in Spanish:

| Type | In the data | What it says | What evidence it carries |
| --- | --- | --- | --- |
| **fact** | `hecho` | A saved record says something | The citation (the id of an event or of a tool’s saved answer), the field and its value |
| **absence** | `ausencia` | Someone searched and it didn’t show up | The source, what was searched for, on which machines, from when and until when |
| **inference** | `deduccion` | Something that is concluded | The claims it rests on |

An **event** is a line that a system wrote down when something happened. A **saved answer** is what a tool returned when the agent used it, copied by the program and not retold by the agent.

## A worked case

The program asks the candle factory’s agent for the same answer, separated:

```text
A-1  text:     The depósito account deleted the supplier list on Thursday at 22:10.
     type:     fact
     evidence: cites V-31, field accion, value borrado (deleted)

A-2  text:     Nobody else got in that night.
     type:     absence
     evidence: source ingresos (sign-ins), accounts other than depósito, machine oficina,
               from Thursday 20:00 to Friday 06:00

A-3  text:     It was a slip by someone in the storeroom.
     type:     inference
     evidence: rests on A-1 and A-2
```

- **A-1 is a fact** because opening V-31 and reading one field is enough.
- **A-2 is an absence.** No event says “nobody got in”. What there is is a search that can be repeated. That’s why it carries the machines and the hours: without them, you don’t know what was searched.
- **A-3 is an inference.** No record says “slip”. Someone concluded it, and naming what it rests on makes it possible to discuss it.

“I went through everything” didn’t end up anywhere: it cites nothing, and there’s no way to check it.

Notice that the form doesn’t make the answer true. V-31 might not exist. What you’ve gained is knowing **where to look** in each case.

Before the check, cover the page and say the three types and what evidence each one carries.

> **Source:** that an agent should show where the important parts of its answer come from, adapted from “Accountability” in [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), by the Australian Signals Directorate and agencies from the United States, Canada, New Zealand and the United Kingdom, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation and summary. The three types, their form and the case are our own.
