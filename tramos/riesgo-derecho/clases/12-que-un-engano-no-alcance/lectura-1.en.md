---
original: 60e230c5ee25
---
# The step where everything is at stake

## Assume the message is perfect

In Introduction to security you looked at an email searching for what did not fit. That helps, but it has a limit: sometimes there is nothing to find. The message comes from the real mailbox, because someone got into it. Or the voice that calls sounds just like the one you know.

Here we start from that point: **whoever receives the request believes it**. The question stops being “will they notice?” and becomes “if they do not notice, what happens?”.

That does not depend on the person but on the **process**: the steps that go from the request to something being done. The **harmful action** is the step you do not want to happen because of a false request: money going out, a key being handed over, an access being changed.

## A worked example

Fictional case. A workshop repairs antique clocks. Sometimes another person comes to collect them. Today it is done like this:

```text
1. A message arrives: "I am the one who left the clock. My nephew will come to collect it"
        |
2. Camilo looks up the ticket: the name and the model match
        |
3. Camilo hands the clock to whoever arrives      <-- harmful action
        |
4. Camilo files the ticket
```

Three questions, in order, are enough to find the problem:

1. **What do you not want to happen, and in which step does it happen?** That the clock goes to someone its owner did not send. It happens in step 3.
2. **Who can take that step without anyone else?** Camilo, alone.
3. **What do they look at to decide, and who brought it?** The name and the model. The message itself brought them.

The third is the one most often overlooked. Step 2 looks like a check, and it is one against a mix-up: it prevents handing over the wrong clock. Against a deception it stops nothing, because it compares the message with data that the deceiver already knows.

## The smallest fix

There is a phone number on the ticket. The owner wrote it the day she left the clock, before any message. The process changes in just one place:

> **2a.** Before handing it over, Camilo calls the phone number on the ticket and asks who is coming. Without that call, the clock does not leave. It takes about 5 minutes.

Now assume the worst again: the message is false and Camilo believes it. He calls anyway, because the process always asks him to. The owner answers and says she sent nobody. The clock stays.

Look at what changed and what did not:

- **We did not ask Camilo to be suspicious.** The call is made for every request, including the ones that look fine.
- **The piece of data that decides was already there.** The message did not bring the phone number. If Camilo called a number that comes in the message, whoever wrote it would answer.
- **The barrier goes before step 3.** Telling the owner after handing it over helps to find out, not to stop it.

A step that prevents reaching the harmful action, even if the request is believed, is a **barrier**. What comes next is knowing which ones there are, and when one that looks solid stops nothing.

> **Source:** the idea of building processes that withstand a false request, and of not relying on people detecting every message, is adapted from [Phishing attacks: defending your organisation](https://www.ncsc.gov.uk/guidance/phishing), by the United Kingdom’s National Cyber Security Centre, “Why you need a multi-layered approach” and layer 2. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary. The three questions and the case are our own.
