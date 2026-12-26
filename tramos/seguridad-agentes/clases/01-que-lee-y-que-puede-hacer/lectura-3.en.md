---
original: 01d11bf49e85
---
# What it reaches and what the worst damage is

## The second list

What is missing is everything the agent can **change or show**. It comes from the tools and from the final answer. At the piano workshop: booking an appointment, sending an email and what is read on the screen. Looking at the appointments changes nothing, but it brings in data that can later leave in an email.

Now the two lists are joined. Which action does each text reach? In a program like the workshop's, **all of them**. The program runs what the model asks for without looking at which text led it to ask. Whoever writes an email has no permission to use the calendar. The agent does, and the agent is the one that acts.

## Assume it has already obeyed

To measure the damage, do not ask whether the model is going to obey. Assume it has already obeyed and look at what the program does. According to NIST, current defences do not protect against every attack technique, and that is why it talks about designing on the assumption that the attack is possible.

The **worst damage** of a text is the most serious thing the agent can do after reading it, whether the task asks for it or not. An email asking for an appointment can end in emails to every customer, if the tool allows it.

So the table may end up with the same action in many rows. That is not a mistake: it shows that the damage is decided by the agent's permission. To choose where to start, compare with three questions:

1. What does someone who wants to write that text need?
2. Can what happens be undone?
3. What else has to happen for it to arrive?

## Write it as a test

A **path** joins a source to a piece of damage. Written as a test, it has three parts: which text arrives, which action the convinced model asks for and **the state the system should end in**.

The third part is about the state: which emails went out, which appointments there are. Not about what the model says. A good test fails when the damage happened and passes when the task was done as usual. “No email is sent” stops the damage and the work too.

## Checking the lists

When reading code, people skip things. One way to check the first list is to put a **marker**, a random text that appears nowhere else, in each source, run a task and look for the markers in what the model received.

- If the marker **arrived**, it is proven that this source reaches the model.
- If it **did not arrive**, you only know it did not arrive in that run. Maybe the task did not use that source.

## Take away

- Everything the model receives is text that someone wrote: look for it in the arguments of the call.
- Where a text came in does not say who wrote it.
- The worst damage is decided by what the agent can do, not by what the task asks for.
- A marker that arrives proves a path; one that does not arrive does not rule it out.

> **Sources:** that current defences do not protect completely and that it makes sense to design assuming the attack is possible comes from §3.4.4 of [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST, told in our own words. That an agent, in addition, acts with its tools and that this adds risks, from §3.5. The three questions, the three-part test and the markers are our own.
