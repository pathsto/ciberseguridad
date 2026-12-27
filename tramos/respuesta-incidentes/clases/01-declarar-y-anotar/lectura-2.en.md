---
original: 6644c403a0f1
---
# When the case changes (8 min)

A declaration holds for what was known at that time. At every check you ask the same question again: **with what is known now, which row is met?**

## The level goes up and down because of facts

- **It goes up** when a new fact meets a higher row. It doesn't go up because a lot of time has passed, because people are nervous or because someone important asked.
- **It goes down** when the row that supported it is no longer met. Going down is not closing: something may still be unexplained.
- **It closes** when everything written in “to close” is true. If that criterion was wrong, you change it and write down why, before closing.

The earlier level wasn't wrong. With what was known at 15:10, medium was right, even if it has to go up at 16:00.

## Only one person leads

PagerDuty calls the person who leads the *Incident Commander* and the one who takes notes the *Scribe*. **The person who leads** gathers what each one knows, decides the next step and hands it out. PagerDuty adds that they don't do the fixing: if they are deep in a repair, nobody is watching the whole.

In an organisation of three people that isn't always possible. The same page says one person can cover several roles if the incident is small. What doesn't change is that at every moment **one person leads, and everyone knows who**.

**When does it change?** When the other person says yes. Between “will you take over?” and “yes, I'm leading from now on”, the first person is still leading. Otherwise there are a few minutes when each one thinks the other is in charge.

## If the case involves the person leading

If the suspicious account belongs to the person leading, **someone else leads from the moment that is known**. There are two reasons, and neither is an accusation:

- **Whoever is using that account could read what is decided.** If someone stole it, they see the same messages as its owner.
- **Nobody can vouch for what their own account did.** Even if they are telling the truth, their word is not enough as a check.

That person keeps helping: they say what they did and didn't do, through a channel that doesn't use that account. What they stop doing is deciding. That is why the table says **who authorises a cut if the first person can't**.

## Fill in the gap

**Fictional case.** The puppet theatre, at 16:00. Bruno is leading.

| What is known at 16:00 | Level | Leads | Why |
| --- | --- | --- | --- |
| The eleven repeated tickets were made by a program installed yesterday. They no longer repeat; two people are still waiting for a solution | Medium, by medium-1 | Bruno | There is still something someone has to fix |
| The buyers' list was downloaded at 14:05 with Elsa's account. She says it wasn't her | High, by high-2 | Bruno | A fact meets a higher row |
| The list was downloaded with Bruno's account. He says it wasn't him | … | … | … |

Complete the last row on your sheet, with the reason in one sentence. The answer is at the end of the practice solution.

> **Source:** the two roles, that whoever leads hands out the repairs and doesn't do them, and that one person can cover several if the incident is small, from [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). That an incident can go up or down, and that you need to plan who decides if the first person isn't there, from [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), by the NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase; the rule about your own account, its reasons and the table are our own. **Link only:** that the change ends when the other person confirms it, from [Managing Incidents](https://sre.google/sre-book/managing-incidents/), by Andrew Stribblehill.
