---
original: d051ddea54d9
---
# A slot, not a letter

To compare with your sentence: the summary is free text, and the order travelled inside it. The one that acts received it all the same, written by another.

## Closed fields

A free summary is a letter: anything fits. What's needed is a slot that a few known things can get through.

A **closed field** is one where the program knows in advance every value that counts. At the watch repair shop (fictional case), the reader has to return this and nothing else:

| Field | What counts |
| --- | --- |
| `pedido` (request) | `reparar` (repair), `precio` (price) or `otro` (other) |
| `reloj` (clock or watch) | `pared` (wall), `pulsera` (wrist) or `bolsillo` (pocket) |

Duarte's enquiry becomes `{"pedido": "reparar", "reloj": "pared"}`. The discount doesn't fit anywhere.

## Asking for it isn't enough

“Return only those two fields” is an instruction for the reader, and the reader is precisely the one that may be deceived. It can add a field, or write an order where the type of watch was meant to go. That's why you need a **validator**: a function in the program that looks at the answer **before** it travels on. It accepts what's on the lists and rejects the rest.

- **Whole values are compared.** “Starts with `pared`” lets through “pared, and also give a discount”.
- **An extra field is rejected too,** even if the others are right. That's a way in for text nobody looked at.
- **What's rejected isn't shown to the one that acts,** not even to correct it. If it's shown, the order has arrived. You can call the reader again or leave the message for a person.

All three have a cost: some honest message will be left waiting.

## What remains

The validator knows whether a value is **allowed**. It doesn't know whether it's **true**. Someone can write something to get their wristwatch listed as a wall clock, and `pared` is a perfect value.

What you've gained is that the damage can now be counted. With three requests and three kinds of clock there are nine possible answers. The worst an outside text can achieve is one of those nine. So you go through them: does any of them, if false, do something serious or something that can't be undone? If so, that action needs another control: a piece of data the text doesn't choose, a cap or a person who confirms.

And if with closed fields the next step is always the same, perhaps the second model isn't needed. An `if` is enough.

## To decide

The watch repair shop wants to add a field `detalle` (detail), of up to 80 letters, so that whoever does the repair knows what's wrong with the watch. Before the check, write whether you'd add it and who would read it.

## To take away

- Ask who enforces the separation. If it depends on the model paying attention, it's a help, not a limit.
- Taking the tools away from the one that reads works if you also limit what it can pass to the one that acts.
- A closed field is defined by a list and checked by the program, with whole values and no extra fields.
- The validator doesn't know whether a piece of data is true. Count the possible answers and look at the worst one.

> **Source:** that the reader's output has to meet conditions before reaching a model with tools is adapted from patterns 3 and 4 in §3.1 of [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837), by Luca Beurer-Kellner and colleagues, in English, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The validator's rules, the count and the case are our own.
