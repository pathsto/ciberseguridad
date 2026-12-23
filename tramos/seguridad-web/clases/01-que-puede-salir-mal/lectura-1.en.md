---
original: cf8195e6e28d
---
# From a threat to a sentence that can be tested

## Two ideas to recall

A **trust boundary** is the place where it changes who controls something or who can use it. That is a good place to ask what gets checked, because whatever arrives from the other side was decided by someone else.

**STRIDE** is a list of six questions so that you don’t forget ways things can go wrong: does someone pass themselves off as another person?, change a piece of data?, deny what they did?, see what isn’t theirs to see?, leave others without service?, do more than their permission includes? Their names are *Spoofing*, *Tampering*, *Repudiation*, *Information disclosure*, *Denial of service* and *Elevation of privilege*.

That gives you a list of threats. This class goes one step further: what to write so that tomorrow someone can check that each threat is held back.

## A solved case

**Fictional case.** A choir has a site. Singers sign in and download scores. The archivist uploads and deletes them. The conductor also sees each person’s phone number. The threat model has this row:

> *Information disclosure*: a singer could see the phone number of another person in the choir.

It says what can go wrong. It doesn’t say how the site has to behave. For that you write a **requirement**, with four parts:

> **[who]** cannot **[action]** on **[data]**, and it shows because **[result]**

1. **Who.** A role, not “an attacker”. Here, a singer. With the role you already know which account to test with.
2. **Action.** A verb: see, change, delete, deny. Here, see.
3. **Data.** Which, and whose. Here, another person’s phone number.
4. **Result.** What appears when someone tries: the answer, the data that stayed the same or the line in the log.

It ends up like this:

> A singer cannot see another person’s phone number, and it shows because that person’s page does not include it and neither does the choir list.

Someone who wasn’t in the conversation can sign in with a singer’s account, open both pages and answer yes or no.

## Sentences that can’t be tested

| Sentence | What it lacks |
| --- | --- |
| “The site has to be secure” | Everything: who, what and on what |
| “Nobody can hack the scores” | The action. See them, change them, delete them? |
| “Phone numbers are stored encrypted” | It’s a measure. It doesn’t say who can see them when the site displays them |
| “A singer cannot see phone numbers, and it shows because the site works well” | A result that would change if the rule were missing |

The last one is the most misleading, because it has the right form. To review a result, ask yourself: **if the rule weren’t there, would I see something else?** The site would work just as well while showing the phone numbers. That result tells nothing apart.

One more detail. A site that rejects everything meets any list of “cannot”. That’s why, next to each requirement, you note who **can**. Here, the conductor sees the phone numbers.

## To complete

Another row from the choir, about *Repudiation*: the archivist could delete a score and say it wasn’t them. Finish it on your sheet:

> The archivist cannot deny having deleted a score, and it shows because…

> **Source:** the six categories, and that each threat gets a response that becomes a requirement, adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sections “Threat Identification” and “Response and Mitigations”, by OWASP Cheat Sheet Series. The trust boundary, from [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), section “Data Flow Diagrams”, by OWASP. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. The form of the requirement, the questions and the case are our own.
