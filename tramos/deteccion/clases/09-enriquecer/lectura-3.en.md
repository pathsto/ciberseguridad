---
original: 3d6591f97f3b
---
# Asking outside tells something too (7 min)

To compare with your table:

- **20:40, `omar`.** M1 holds by machine and time, and doesn’t explain it: it’s another account and another action.
- **21:00:00, `nilda`.** None. The end isn’t included, so at that time the change was already over. They may be the last files of the same job: you ask, you don’t assume.
- **22:10, `caja`.** L2: flagged, but shared.

## Who finds out

So far, all the papers were inside. Sometimes they aren’t enough, and there are sites that answer questions about an address, a name or a file. They’re useful. But a question carries information too: whoever receives it may know who is asking and what they’re interested in.

- **A public file analyser may share what it receives.** VirusTotal, a widely used service, says on its page that reports are shared with its public community, and that the contents of submitted files may reach its paying customers.
- **A name lookup talks too.** A document from the IETF, which publishes the internet’s standards, puts it this way: a name being public doesn’t make it public who looked it up.
- **Many loose pieces of data, together, draw the organization.** A NIST guide warns that by looking at a set of network indicators it may be possible to infer who the users are and which security tools are in use.

## Three questions before looking something up

1. **Can it be answered in here?** A list you already downloaded is searched in your own copy, and nobody finds out what you were looking for.
2. **What does the request say about us?** Names of people, of machines or of the organization, our own files, the alerts themselves.
3. **Who receives it?** If it may be whoever is behind the address, you don’t ask: opening their page tells them you’re looking, and from where.

This class’s rule: **don’t do it if the request carries data about the organization or its people, or if it reaches whoever may be behind the problem.**

The in-between case is looking up a single public address on someone else’s service. It says little, but it says you saw it. There’s no single answer: it’s best decided beforehand, in writing, and not alert by alert in a hurry.

Removing the names helps and isn’t always enough. “A library that travels on a bus” names nobody, and anyone in the neighbourhood knows which one it is.

## An example

At the bicycle workshop an email arrived with a file, `presupuesto-nilda.pdf` (Nilda’s quote). Someone suggests uploading it to a public analyser.

- You can’t tell from the inside whether it’s harmful, so the first question doesn’t stop it.
- The second one does: the file’s name contains a person’s name, and there may be customers’ data inside.
- So it isn’t uploaded. You leave it unopened, find out whether it has reached anyone else, and ask whoever appears as the sender **through a channel you already knew**, not by replying to that email.

## To decide without help

Fictional case. At a choir, an alert says the office computer connected to `203.0.113.77`. Someone writes: “It’s not on our list, so it’s safe. I went there from the office anyway to see what was on it, and there was nothing odd. I set the importance to low, because that machine isn’t in the inventory.”

Write what is wrong in each sentence and what you would have done.

## To take with you

- Each value you add carries its source and its date, and is the one that held at the time of the event.
- What’s missing is written “no data”. That isn’t the same as “unimportant”.
- An indicator expires and may be shared. A planned change explains only its own machine, time, account and action.
- Twelve alerts went in and twelve come out. That doesn’t prove the values are the right ones.
- Asking outside tells something too. Look inside first.

> **Source:** what VirusTotal shares, from [How it works](https://docs.virustotal.com/docs/how-it-works), with no open licence, consulted on 23 December 2026; that a name lookup shows who is asking and for what, from §4.1 of [RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-4.1). Both are only linked. What can be inferred from a set of network indicators, from table 3-2 of NIST’s [SP 800-150](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf), public domain in the United States. Changes: summary. The three questions, the rule, the workshop and the choir are this class’s own.
