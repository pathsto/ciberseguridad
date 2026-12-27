---
original: 9f6017d540f5
---
# From the situation to the task (8 min)

Nobody tells you “there is a problem in the access row”. What arrives is more confusing: “something happened to the machine”. Four steps take you from there to an answer.

1. **Name the task with a verb.** What has to be done for it to be fixed? “Change the password” is a task. “A problem with the machine” isn't.
2. **Find its row in the table,** in the column for the service.
3. **Look at what the contract says.** The table says how things are usually split. If what you signed says something else, what you signed counts.
4. **If there are two tasks, answer twice.**

## “Both” doesn't mean “half and half”

There are two ways a situation can be up to both:

- **There are two tasks, in different rows.** Each one has a single owner.
- **It is one row with two parts.** In Microsoft's full table, some rows say “shared”. If your program runs on a managed platform, the provider maintains the platform, and you take care of your program's code and configuration.

In either case, write **what each one does**. “Both”, without that, tends to end with nobody doing it.

## A case to complete

**Fictional case.** An accounting firm contracts a virtual machine, without any management service, and file storage. An invoicing program that the firm installed runs on the machine.

In this class, **file storage** is treated as PaaS: you save and open files, and there is no operating system you can get into.

| Situation | Task | Whose? | Row |
| --- | --- | --- | --- |
| The invoicing program still has its factory-set password | Change it | Firm | Access |
| A power cut switched off the data centre. When power came back, the virtual machine started and the invoicing program didn't | Having power and working machines | Provider | Building |
| | Getting the program to start, now and next time | Firm | It isn't one of our four. In the full table it is “applications” |
| A fix comes out for the storage's operating system | Install it | … | … |

Complete the last row on your sheet: “It is up to… because the storage is contracted as… and the firm has no way to…”. To compare: it is up to the provider, in the operating system row.

## When a detail is missing

The table says **who** something is usually up to. It doesn't say how long it lasts, how much notice there is or whether it is included in what you pay for. That is in the contract.

If nobody has looked, the right answer isn't to guess: it is to **write the question**. A question is useful when it names the service, the event and a detail that can be answered:

- Not useful: “Is your service reliable?”. Any answer is a yes.
- Useful: “If the virtual machine goes down, how soon do you tell us and by what means?”.

Microsoft's own page makes clear that it is guidance: it isn't a legal conclusion and it doesn't change what a contract says. Neither does this class.

> **Source:** the shared areas and the note about contracts, adapted from [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: paraphrase and shortening. The four steps, the two ways of “both” and the accounting firm are our own.
