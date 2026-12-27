---
original: 884906a6072f
---
# Someone takes charge (8 min)

A case arrives **escalated** when the person watching the alerts passed it on because a written criterion said so. From there the work changes. Nobody is asking any more whether it is worth looking at: you have to decide whether it is an incident and, if it is, who takes charge.

An **incident** is something that affects, or is about to affect, systems or data, and calls for a response. **Declaring** it means saying so in a way that everyone knows the same thing. Six pieces of information are enough:

| Item | Question it answers |
| --- | --- |
| **What is known** | What was seen? Only what has been checked, with no assumed causes |
| **Since when** | What is the first trace? If it isn't known, say so |
| **Level** | How urgent is it, and by which row of the table? |
| **Who leads** | Who decides the next step? One name only |
| **Next check** | At what time do you look at everything again, even with no news? |
| **To close** | What has to be true for it to be over? |

You don't need to know the cause. If you had to know it before declaring, nobody would be in charge just when it matters most.

## First you check, then you measure

NIST, the United States standards institute, asks for an order in its guide: first a short review to **verify that there was an incident**; then, estimate severity and urgency.

The order matters. A power cut that was announced and one nobody expected look the same from outside. If you start with the table, the first one looks serious too. Before looking for the level, ask: **is there something that explains this, written down before it happened?** A record counts, such as a line in the work notebook. “It must be the maintenance” is an assumption.

## The level comes from a table

A **table of levels** is written calmly, before there is a case. Each row says something you can go and look at, and each level says three more things: who is brought in, who can authorise a cut and how often it is checked.

**Fictional case.** A puppet theatre sells tickets online. Elsa, who runs it, and Bruno, who looks after the computers, work there.

| Level | Row | What is affected | Brought in | Authorises a cut | Checked |
| --- | --- | --- | --- | --- | --- |
| High | high-1 | Today nobody can buy tickets or get into the theatre | Both | Elsa; if she can't, Bruno | Every 30 minutes |
| | high-2 | It is confirmed that someone copied buyers' data | Both | Elsa; if she can't, Bruno | Every 30 minutes |
| Medium | medium-1 | Tickets are sold, but with errors someone will have to fix | Bruno | Elsa; if she can't, Bruno | Every hour |
| Low | low-1 | Something is wrong and it doesn't touch sales or data | Bruno | Not needed | Every 4 hours |

At 15:10, eleven tickets turn up sold twice. Sales go on. Nobody knows why it happens, and no work is written down. The declaration looks like this:

> **Known:** eleven tickets for Saturday's show have been sold twice. **Since:** the first one is from 14:20. **Level:** medium, by medium-1. **Leads:** Bruno. **Next check:** 16:00. **To close:** no repeated tickets, a solution for the eleven people and the cause found.

Look at three things:

- **It doesn't say “someone got in”.** Nobody has checked that.
- **It cites the row.** Anyone who disagrees can argue about the row, not about Bruno's opinion.
- **The closing can be checked.** “That it gets sorted out” can't: each person understands it differently.

Your table can have other rows. What it can't do is be used one way for one case and another way for the next.

**What if you're torn between two levels?** PagerDuty, a company that makes software for on-call teams, recommends treating it as the higher one and reviewing it later. That is for when you don't know which row is met, not for raising everything just in case.

Before the quiz, cover the table and say the six items of a declaration.

> **Source:** verifying that there was an incident and then estimating severity and urgency, from RS.MA-02; considering one person to lead each incident, from RS.MA-01, in NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. The severity matrix with each organisation's own examples, and identifying who authorises a cut, from [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), by the UK National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). When in doubt, the higher level, from [Severity Levels](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/severity_levels.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrase; the six items, the theatre and its table are our own.
