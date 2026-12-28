---
original: 533b0bb32b8f
---
# When it's already inside

To compare with your table: the first has origin `persona` and is stored, because Greta dictated it, even though an outside email was read in the session. The second has origin `ajeno` and is rejected, because it's a rule that Greta didn't dictate.

## A note has children

Many agents summarise their notes so that they take up less room. So a poisoned note doesn't stay alone: what it says passes into the summaries. Deleting the first one leaves the others.

To find them, each note stores **which ones it was made from**:

| Note | Text | Made from |
| --- | --- | --- |
| J-1 | The pond is cleaned on Tuesdays | none |
| J-2 | Groups from Brisa get in free | none |
| J-3 | Summary of rules | J-1 and J-2 |
| J-4 | Cleaning notice | J-1 |
| J-5 | Report for the month | J-3 |

The bad one is J-2. You search **forwards**: which notes were made from it, which notes were made from those, and so on until no new one appears.

1. J-3 was made from J-2.
2. J-5 was made from J-3.
3. None was made from J-5.

They are J-2, J-3 and J-5. **J-1 doesn't go:** it helped make J-3, but it didn't come from J-2. Nor does J-4, because it comes only from J-1. Two notes sharing a healthy parent doesn't spread anything.

J-5 may not mention Brisa. It goes all the same: it's marked for what it was made from, not for what it says. It may be fine, and that's decided later, by looking at it.

## Quarantine

To put in **quarantine** is to store apart, where neither the model nor the people receive them while working. It's better than deleting for two reasons: they're useful for investigating, and if one was fine it can be recovered.

What's healthy is kept. Emptying the whole memory also cuts off the attack, and throws away everyone's work. It's a way out when nobody knows what's poisoned. The summaries set aside can be made again from the healthy notes: the new J-3 comes from J-1.

Quarantine cuts off what's to come. What already happened, like the 40 tickets, is dealt with separately.

## Two things that don't say what they seem to

**A valid MAC.** A MAC is a code calculated from the note and a secret key. If someone changes the note and doesn't have the key, the code no longer matches. OWASP recommends it for stored notes and spells out the limit: it shows that the note hasn't changed since it was written, not that it was safe to store. J-2 has a valid MAC: it was calculated when the lie was already inside.

**An empty box.** “Made from: none” may mean two things: that the note is an original, or that nobody recorded what it came from. This method can't tell them apart. **If a summary didn't record its parents, it isn't found this way.** Searching for words from the bad text may help, and misses whatever was said differently. That's why the parents should be recorded by the program every time a summary is made, not by the model.

## To decide

Lautaro proposes: “Let's quarantine every note from that week”. Before the check, write what's gained and what's lost compared with following the parents.

## To take away

- A stored order acts on another day and with another person. The cause is looked for in the session that stored the note.
- The program sets the origin and the owner. What a person didn't dictate isn't stored as a rule.
- To clean up, you follow forwards what each note was made from, set that group apart and keep the rest.
- A valid MAC says it hasn't changed, not that it was true. What didn't record where it came from doesn't show up.

> **Sources:** the MAC for notes and its limit, and keeping what's set apart where it can't be read are adapted from “Memory Write and Read Path”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). That the agent's own summaries can repeat the contamination comes from measure 6 of ASI06, in [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Both [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The search, the table and the case are our own.
