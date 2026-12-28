---
original: b8eab17dc981
---
# From an alert to a cause (10 min)

An alert went off. You still know nothing, except that a cost changed.

## First, two explanations

The first story you think of usually convinces you. If you have already decided it was an attack, or that it was “the usual”, you will read any piece of data in its favour. That is why, **before searching**, you write at least two explanations and **which piece of data separates them**: one that would come out differently depending on which is true.

**Fictional case.** At an aquarium, `almacenamiento` (storage) goes up by 15 credits from Tuesday.

| Explanation | If it is true, you will see |
| --- | --- |
| Someone at the aquarium uploaded many files | The aquarium's files, dated Tuesday, and who uploaded them |
| Another person uses that place to store their own things | Files nobody at the aquarium recognizes |

“That the cost went up” separates nothing: it happens with both.

## When it is closed

In this class, a rise is **closed** if all three hold:

1. **A line says what was done.** Not that someone thought of doing it, or asked about it.
2. **It is the same place and the same date:** service, region, tag and day.
3. **The sum works out.** With the prices, that costs what the rise was, except for the small everyday variation.

If one is missing, it stays **open**, and you write what is missing. “Closed” means it is known where the cost comes from. It doesn't mean that it is right, or that there is nothing left to do.

At the aquarium there is a note from Tuesday: “I uploaded 900 GB of videos of the fish”. Storing 100 GB costs 1 credit a day. The sum gives 9, and the rise is 15. There is a line, a place and a date, and **6 credits are missing**. It is still open.

If the note didn't exist, it wouldn't be an attack either. A log written by hand can have gaps: **its saying nothing doesn't prove who it was**. You have to go to the provider's audit log, the one in class 7 of this stage, which records changes even if nobody remembers them.

## What this signal doesn't see

- **It arrives late.** Hours go by between using something and seeing the cost, and sometimes a day. Google warns about it on its budgets page, and Amazon says its detector can take up to 24 hours.
- **An ordinary budget alerts and doesn't cut off.** A **budget** is an amount per month, with alerts when spending reaches a certain part of it. Google makes clear that the alerts-only kind doesn't stop the use or the billing.
- **What is cheap goes unnoticed.** Copying a spreadsheet with data about thousands of people can cost less than one credit. The harm has nothing to do with the price.
- **What is within the margin** doesn't alert either.

ATT&CK, a public list of how attackers act, uses *Resource Hijacking* for using other people's resources: for example, machines to mine cryptocurrency. That costs money, and can be seen here. Reading data without permission is something else, and you look for it in the log of reads.

## Cutting off is different from alerting

For a cost not to go past a certain point, something has to **not make the next request**. The most direct place is the program that spends: it keeps count and, when it reaches its cap, it stops. It doesn't wait for the bill to arrive.

That cap stops that program and nobody else. If another one uses the same key, it doesn't notice. Some providers also offer a cap of their own for some services. Google has budgets with a spend cap, which pause them.

## One to decide

**Fictional case.** At the same aquarium, `correo` (email) goes up by 8 credits on Thursday. The only line nearby says: “Wednesday. I asked how much it would cost to send the newsletter to all the schools”. The person who coordinates says: “Done, it was the newsletter”.

On paper, without reading on, note which condition is missing and what you would go and look for. The check asks about this.

## To take with you

- An odd cost is a question. It doesn't say who or why.
- The total hides. Look by service and by region, and count 0 where there was nothing.
- The alert gets used to it. It is closed with a line, a place and a sum that works out.
- What cuts off is a cap in the program that spends. What is cheap is looked for in another log.

> **Sources:** the delay, and that an alerts-only budget doesn't cut off, adapted from [Create, edit, or delete budgets and budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: summary. The up to 24 hours, from [Detecting unusual spend with AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html), by Amazon Web Services, link only. What using other people's resources is, from [Resource Hijacking, T1496](https://attack.mitre.org/techniques/T1496/), by MITRE ATT&CK, link only. The three conditions are a criterion of this class. The aquarium is invented.
