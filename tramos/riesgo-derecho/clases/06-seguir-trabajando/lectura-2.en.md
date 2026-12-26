---
original: 977eaf9f1735
---
# Add up the whole path

## What goes before what

With the limits written down, you still need to know whether the plan makes it. It takes four steps:

1. **Start from the service** and note what it needs to come back, and what each of those things needs. That line is the **chain**.
2. **Choose an order** in which nothing starts before what it needs.
3. **Add up the hours** until the service is back.
4. **Compare** with the limit. If it is equal or less, it complies.

The most common mistake is in step 3: stopping the count when the screen lights up again. While the system was down, the work went on on paper, and it has to be entered. Until then, the new requests are in one place and the morning’s are in another.

That is why each system has to come back **before** the service’s limit. The guides call that deadline the recovery time objective (RTO). In the workshop, if the limit is 5 hours and entering the papers takes half an hour, the form has to be working at 4 and a half hours.

## A case to complete

We are still in the fictional workshop. A single person does the repairs, one thing at a time.

| What | How long it takes | What it needs first |
| --- | --- | --- |
| Network | 1 h | Nothing |
| Schedule | 2 h | Network |
| Form | 1 h | Schedule |
| Invoicing | 2 h | Network |
| Entering what was written on paper | 30 min | Form |

The chain for “receiving requests” is network → schedule → form → entering. Invoicing is not in the chain: it is needed, but not for receiving requests.

| Order | When requests are received, with everything entered | Does it fit in 5 hours? |
| --- | --- | --- |
| Network, schedule, form, **entering**, invoicing | 1 + 2 + 1 + 0.5 = 4 h 30 | Yes |
| Network, schedule, form, invoicing, **entering** | 1 + 2 + 1 + 2 + 0.5 = 6 h 30 | No |
| Network, invoicing, schedule, form, **entering** | ___ | ___ |

Every order does the same work and finishes at the same time. What changes is **what is ready first**. Complete the last row on your sheet: you will answer it in the check.

## What shortens it and what does not

- **Shrinking something in the chain** brings the service forward. If the schedule comes back in 1 hour, you gain 1 hour.
- **Getting what is not in the chain out of the way** does too.
- **Adding a person** brings it forward only if they take work off the chain. Someone waiting for the previous step to finish gains nothing from having company.
- **Backing up more often** does not bring anything forward: it shrinks what is lost. The other way round, recovering faster does not bring back what was not in the backup.

> **Source:** that the RTO comes before the service’s limit because processing what is pending also takes time is in [SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), §3.2.1, page 17, by NIST, in English, [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: summary. The four steps and the case are our own.
