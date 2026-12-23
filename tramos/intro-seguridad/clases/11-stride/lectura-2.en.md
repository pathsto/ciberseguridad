---
original: 769772421da9
---
# Where to ask each question

## Rayo, piece by piece (9 min)

With six categories and a diagram you already have a route: you go piece by piece and arrow by arrow. Not every question is useful everywhere. This table comes from a 2006 Microsoft article:

| In the diagram | S | T | R | I | D | E | Questions |
|---|---|---|---|---|---|---|---|
| External entity (E) | ✓ | | ✓ | | | | 2 |
| Process (P) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| Data store (D) | | ✓ | | ✓ | ✓ | | 3 |
| Data flow (F) | | ✓ | | ✓ | ✓ | | 3 |

Watch the letters. In the columns, E is Elevation of privilege and D is Denial of service. In the diagram, E is an entity and D, a data store. That is why it helps to write the full category in your rows.

**Why it has that shape.** A file does not pass itself off as anyone and has no permissions to expand: it stores. A person can be impersonated, or can deny what they did. A program receives, decides and acts: all six fit it.

The table is a guide, not a law. Another Microsoft page adds Repudiation to data stores. That makes sense when they keep the record of who did what: if someone can edit it, it no longer serves to show it. In this class use the table, and add that question only for a record like that. You ask the question at the data store; you note the row on whoever could deny. For example: if the mechanic can edit the price history, the row goes on E2. Someone changing that history without permission is another row, for Tampering on the data store.

**Fictional case: the Rayo bike shop.** Its diagram has four pieces and six flows:

- **Pieces:** E1 Customer, E2 Mechanic, P1 Repairs, D1 Tickets.
- **Flows:** F1 and F2, back and forth between E1 and P1. F3 and F4, between P1 and D1. F5 and F6, between E2 and P1.

That is 2 + 2 for the entities, 6 for the process, 3 for the data store and 18 for the flows: **31 questions**. They are not 31 threats. Some will make no sense and others will give the same row.

### Where to note each one

The same problem can be seen from several pieces. So that two people build the same list:

- **Spoofing** goes on the **impersonated** piece. If someone claims to be the customer, it goes on E1, even if they are talking to the mechanic.
- **Repudiation** goes on whoever could **deny** the action.
- **Elevation of privilege** goes on the process that **lets** someone do too much.
- **Tampering**, **Information disclosure** and **Denial of service** go where the data or the service is: on the arrow if it is traveling, on the data store if it is saved, on the process if it is the program.

**Complete a reason.** Someone could use the mechanic's password to get into P1. Finish on your sheet: “The Spoofing row goes on ___, and not on P1, because…”.

### A control counts for its place

F1 travels over the internet with TLS. That answers two of its three questions: on the way, nobody can read the data or change it without being noticed. It does not answer the third: the connection can be cut. Nor does it say anything about D1, where the data is saved.

TLS also lets you check which server you are talking to. Checking who is at the other end, the client, is optional: if nobody said it is done, you ask.

> **Sources:** adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), section “Threat Identification”, by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), on going through components, flows and boundaries with the six categories. Changes: translation, summary, and our own case and rules for noting. Link only: S. Hernan, S. Lambert, T. Ostwald and A. Shostack, [Uncover Security Design Flaws Using The STRIDE Approach](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) (2006), figure 5, where the table comes from; Microsoft Learn, [Repudiation](https://learn.microsoft.com/en-us/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/4-repudiation-not-claiming-responsibility-for-an-action-taken), on logs; E. Rescorla, [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html), §1, on what TLS 1.3 offers.
