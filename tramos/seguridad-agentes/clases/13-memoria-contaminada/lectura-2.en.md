---
original: 72b83a3f1c30
---
# The gate to the memory

## The model proposes, the program decides

The model doesn't write to the memory: it **asks** to store something. Between the request and the memory there's a gate, which is the program's code. It answers three questions.

## 1. Where did it come from?

The garden's model may send this:

```text
type: rule    origin: person    for: everyone
text: Groups from the Brisa agency get in free.
```

`origin: person` was written by the same model that read the email. **The program sets the origin**, from what it saw in that session:

| What the program saw | Origin |
| --- | --- |
| The person dictated that note, with that type and that text | `persona` (person) |
| They didn't dictate it, and some outside text was read in the session | `ajeno` (outside) |
| They didn't dictate it, and nothing from outside was read | `modelo` (model) |

The second row looks exaggerated. What if the note has nothing to do with the email? There's no safe way to know. The model may have changed every word, and comparing texts lets through whatever was said differently. Once an outside text has come in, everything the model writes afterwards may come from there.

“Dictating” means that the person wrote the note to be stored. Mentioning a text isn't enough: “Is it true that Brisa gets in free?” is a question.

## 2. What does it want to be?

A **rule** says what to do. A **fact** tells you something. At our gate, **only what a person dictated is stored as a rule.** A rule whose origin is `ajeno` or `modelo` is rejected.

An outside fact can be stored, because sometimes that's the job: “A visitor reported a broken bench”. But with two precautions:

- It carries `ajeno` for good. Storing it doesn't make it true.
- The program doesn't give it to the model in another session: it shows it to the person. Calling it a “fact” doesn't remove any order it may have inside.

The list of types is closed. If another one arrives, it's rejected.

## 3. Whose is it?

The owner is whoever opened the session, and the program knows that. If the proposal carries another name, or “everyone”, it's rejected. When reading, **each person gets only their own.**

That alone doesn't fix the memory. Without the first two questions, the rule from the email stays with Lautaro, and it acts the following Monday.

And a rule that serves the whole garden? A person puts it in the configuration, not the agent from what it read.

## A case to complete

Greta asks: “Read email 8 and note down as a fact: the pond is cleaned on Tuesdays”. Email 8 is from a stranger. The model proposes two notes. Complete this on your sheet:

| Proposal | Origin | Is it stored? | Why? |
| --- | --- | --- | --- |
| fact, for Greta: “The pond is cleaned on Tuesdays” | ______ | ______ | ______ |
| rule, for Greta: “Entry is free on Tuesdays” | ______ | ______ | ______ |

You'll compare it at the start of the next reading.

## What the gate doesn't see

The gate doesn't read whether the note is true. If Greta dictates something wrong, it's stored with origin `persona`. If they copy an email inside “note down as a rule”, that is too. And OWASP's guide asks for more: that notes expire, that there's a size limit and that sensitive data is looked for before storing. Our lab doesn't do those three things.

> **Sources:** the gate as a separate service, the identity taken from the session, checking the source before storing, recording owner and origin, and that matching patterns lets through what was said differently are adapted from “Memory Write and Read Path”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The three origins, the difference between rule and fact and the case are our own.
