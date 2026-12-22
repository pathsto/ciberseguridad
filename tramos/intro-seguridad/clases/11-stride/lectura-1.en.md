---
original: acd8f8efbbc0
---
# Six ways to go wrong

## The Rayo bike shop (11 min)

The diagram answers what we are working on. Now comes the second question: **what can go wrong?** Answering it from memory leaves gaps: each person writes down what they already know. **STRIDE** is a list of six categories that makes you ask about what did not occur to you too. The name joins their initials.

A **threat** is something that could happen. It does not say that it happened or that it will.

| Category | What could happen | What is lost | What to ask |
|---|---|---|---|
| **Spoofing** | Someone or something passes itself off as another | Authentication: knowing who it is | How is identity checked? |
| **Tampering** | Data or a program is changed without permission | Integrity | Who can change it, and how would it be noticed? |
| **Repudiation** | Someone denies what they did and there is nothing to show it with | Non-repudiation: being able to link an action to whoever did it | What gets recorded, and who can delete it? |
| **Information disclosure** | Someone learns data that is not meant for them | Confidentiality | Who gets to see it? |
| **Denial of service** | Someone entitled to use the service cannot | Availability | What happens if it stops responding? |
| **Elevation of privilege** | Someone does something their permission does not include | Authorization: what each one may do | Where is permission checked? |

These are the names you will read in reports and tools. Translations vary: Microsoft's page in Spanish calls *Repudiation* «rechazo» (rejection).

**Worked example · fictional case.** The Rayo bike shop takes repair requests through a page. A program saves them as tickets. The mechanic logs in with her account and records the status and the price.

| What could happen | Category | Why |
|---|---|---|
| Someone calls, claims to be a customer and asks for that customer's bike | Spoofing | They use someone else's identity |
| Someone without permission changes the price saved on a ticket | Tampering | The data is no longer what it should be |
| The mechanic denies having lowered a price and the ticket does not keep who did it | Repudiation | There is nothing to show who it was |
| A customer opens their repair and sees someone else's phone number | Information disclosure | The data did not change; another person learned it |
| On Saturday the page does not respond and nobody can make a request | Denial of service | The service is missing when it is needed |
| The mechanic's account can be used to change everyone's passwords, the owner's job | Elevation of privilege | The account is her own, but it does more than it is allowed to |

1. **I write a single event.** “Someone logs in with the mechanic's password and lowers a price” has two: passing themselves off as her and changing the data. They go in two rows.
2. **I ask what that event loses.** I classify what the sentence says, not what might come later.
3. **Only then do I put the name.**

### Pairs that get confused

- **Spoofing or Elevation of privilege.** Is someone else's identity being used? It is Spoofing. Is it their own, but with more permission than it has? It is Elevation of privilege.
- **Tampering or Information disclosure.** Look at the data. If it changed, Tampering. If someone who should not learned it, Information disclosure.
- **Repudiation is not lying.** Whoever denies it may be right. The problem is that nobody can show it.

You do not need an attacker either. A page that shows too much because of a program error is also Information disclosure.

Cover the first table and write from memory the six categories with what is lost in each.

> **Sources:** adapted from [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), section “STRIDE”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, and our own questions, pairs and case. Link only: Microsoft Learn, [Threat modeling framework](https://learn.microsoft.com/en-us/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/1b-threat-modeling-framework), on which property goes with each category, and [Information disclosure](https://learn.microsoft.com/en-us/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/5-information-disclosure-seeing-data-i-am-not-supposed-to-see), on cases without intention.
