---
original: ac44dff90564
---
# The questions come first

## The second sensor isn’t the second best

You can start with “where do I plug this in?”. It’s better to start with “what will we want to know when something goes wrong?”. The questions get written first, and then you look for the place that answers each one.

Fictional case. A bell foundry has five questions and three possible places: `fundicion`, the casting room; `patio`, the yard; and `calle`, the street side.

| Question | `fundicion` | `patio` | `calle` |
| --- | --- | --- | --- |
| 1 | yes | yes | |
| 2 | yes | yes | |
| 3 | yes | | |
| 4 | yes | yes | |
| 5 | | | yes |

There’s budget for two sensors. `fundicion` answers four. And the other one? `patio` answers three, and `calle`, only one. But the three from `patio` are already answered by `fundicion`. The pair `fundicion` and `patio` gets to four; `fundicion` and `calle`, to five.

The second one is chosen for **what it adds**, not for what it answers on its own. With few places, the safest thing is to write down every pair and count.

Two places answering the same question isn’t useless. If one fails or loses packets, the other helps you notice. That’s a different reason to put it there, and it gets written down as such.

What no chosen sensor answers **gets written down too**. “We don’t see what two hosts on the same subnet send each other” is an uncomfortable and very useful sentence: it keeps anyone from reading silence as calm.

## What gets kept of what goes by

From the same packet you can keep very different things:

| Record | What stays | What is lost |
| --- | --- | --- |
| **Flows** (`flujos`) | One line per conversation: addresses, ports, protocol, start, end, packets and bytes | The TCP flags (`SYN`, `RST`…), in this stage’s format, and the content |
| **Headers** (`cabeceras`) | What IP and TCP add to each packet, with its flags | The content |
| **Content** (`contenido`) | The whole packet | Nothing, but if it travelled encrypted it’s kept encrypted |

The rule is to look for **the smallest record that answers the question**. “Who talked to this address?” is answered with flows. “Was the connection rejected?” needs the `RST` flag, so it calls for headers.

**Complete one reason.** Someone proposes keeping the content on the outside, where everything goes through a tunnel, “so we can read it if something happens”. Finish the sentence on your sheet: “Even if there were disk to spare, it wouldn’t work for that, because…”.

## The cost of keeping too much

The first cost is space. Suppose, with made-up numbers, that at `fundicion` one day weighs 20 GB with content, 1.2 GB in headers and 0.02 GB in flows. A 60 GB disk holds three days of content or more than eight years of flows. If a problem is discovered three months later, the three days of content are gone.

The second cost falls on people. A record of who talked to whom, and at what time, says quite a lot about someone even if it doesn’t hold a single word of what they said. RFC 6973 defines **data minimization** as collecting, using, disclosing and storing only what’s necessary for a task: what isn’t collected can’t be misused or leaked. It also names **secondary use**: using someone’s data, without their consent, for something other than what it was collected for. A capture made to fix a fault, looked at later to see what time each person gets in, is exactly that.

## The line that justifies a record

For each record you write four things:

1. **What** is kept and at which place.
2. **How long.**
3. **What for**, with the questions it answers.
4. **Who reads it**, by role.

The time comes from how long it can take for the question to be asked. The guidance from the United Kingdom’s cyber security centre, the NCSC, recommends in general a minimum of six months for what answers questions about an incident, because many are discovered late. With flows that usually costs little. What helps fix a fault from this week can last a week.

If a line can’t fill in the “what for”, that record isn’t needed. If a question doesn’t appear on any line, something is missing or it’s a declared blind spot.

What the law requires or forbids where you work is another question, and this class doesn’t answer it.

> **Source:** starting from the questions, the six months and limiting who reads, from steps A and B of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), by the United Kingdom’s National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase. Data minimization and secondary use, from §§6.1 and 5.2.3 of [RFC 6973](https://www.rfc-editor.org/rfc/rfc6973.html), which is only linked. The case, the tables and the numbers are our own.
