---
original: 1ea726fc260f
---
# Four ways to resolve a request

## Start with the simplest

A language model receives a text and returns another. Very different things can be built with that, and the most complicated one isn’t better just for being so. Before choosing, it helps to know the four options:

| Who resolves it | What it does | What it needs |
| --- | --- | --- |
| **Rules** | An ordinary program compares words, fields and dates. It always follows the steps someone wrote | That what it decides can be written in advance |
| **One call to a model** | The program sends it a **prompt**, the text with the instruction and the request. The model answers once and that’s the end | That reading the request is enough |
| **An agent** | The model chooses a tool, looks at what it returned and uses that to choose the next step. This repeats until it finishes | That something has to be found out, and that what is found changes how to go on |
| **A person** | Decides, and takes responsibility | Someone who can decide that |

A **tool** is a function the program offers the model, for example one that looks up a record. The model asks to use it; the program runs it.

From top to bottom, each automatic option adds something that can go wrong. Given the same input, rules answer the same every day. A call costs money or computing, takes time, and can answer something false with complete confidence. An agent makes several calls, and an error in the first carries over into the ones that follow.

## The order

Go through the questions in this order and keep the first one that is enough:

1. Are fixed words or facts in the request enough? **Rules.**
2. Is interpreting the text enough? **One call to the model.**
3. Does the next step depend on what a tool returns? **An agent.**

All three have a condition in common: that **no fact is missing that nobody in the system has** and that **a mistake can be undone**. If either one isn’t met, it’s for **a person**, even if the words in the request couldn’t be clearer.

## A worked case

Fictional case. A rowing club receives messages from its members. It has a program that sees the bookings and the boats’ records.

**“Cancel booking 4471.”** The form always includes the number and the word “cancel”. A rule is enough. And the club holds the place for one more day, so a mistake can be undone. **Rules.**

**“Oh, Thursday got complicated, let’s leave it for another time.”** This cancels too, and it uses no word that is repeated in other messages. But whoever reads it understands it without looking anything up. **One call.**

**“The boat makes an odd noise when I turn. See what’s wrong with it.”** Reading the message isn’t enough. You have to look at the boat’s record; there it says a part was changed; you have to look up that part, and something else may turn up there. Nobody can write that path in advance. **An agent**, which finds out and leaves a repair requested.

**“Sell my boat to the first person who asks.”** The words are clear and a rule would find them. But a sale that has been made isn’t undone with another message. **A person.**

Notice what each decision rested on: what was needed to resolve it. Not how long the message was, nor how hard it looked.

Before the check, cover the page and say the three questions and the two conditions.

> **Source:** finding the simplest solution, and adding complexity only when needed; that a system with agents often trades latency and cost for a better result; and that in an agent errors can compound: from [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, in English, linked only. That an agent uses tools to act, from lesson 1 of [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/01-intro-to-ai-agents/README.md), by Microsoft, [MIT license](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Changes: summary in our own words. The order of the questions, the two conditions and the case are our own.
