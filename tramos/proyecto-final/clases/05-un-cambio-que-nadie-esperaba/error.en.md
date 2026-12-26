---
original: 617c2d3a9a69
---
# The library’s submission

**Help allowed:** no help.

Fictional case. A neighbourhood library sends return reminders by email. On Monday it learned that the service that sent them was closing on Friday. Somebody did this same phase with that news and handed in a summary. This is **everything that is known**, and it’s true:

1. There were 8 hours. The submission counts 5 for the change and 2 for running everything again and correcting the paperwork.
2. The new service is used from `enviar.py`. It’s the only file in the program that changed. A commit was saved before the change.
3. The old service rejected a badly written address and returned an error. The new one accepts it, answers “received” and, an hour later, sends a report with the ones it couldn’t deliver.
4. The test `test_direccion_mala` uses a pretend service written last year, which answers with an error if the address is badly written. It passed before and after the change.
5. The test `test_no_repite` counts how many reminders go out for a single loan. It doesn’t depend on which service sends them. It passed before and after.
6. On Tuesday, going back to the earlier commit was rehearsed on a copy. The 14 tests passed and a real reminder was sent through the old service.
7. On Wednesday the 14 tests were run on the new program: they all passed. A reminder was sent to a well-written address, and it arrived.
8. The other option compared was waiting: Elsa would phone whoever owed a book, until the 15th of next month. It was ruled out because it means about 40 calls a week.
9. In the inventory, the row for the email service has the new one’s name. The report of failed addresses goes to a mailbox nobody reads.

The summary says this. **Three of the nine sentences are wrong:** they contradict what is known, or they claim as checked something nobody checked.

> **The library’s change of service**
>
> 1. The change and the review fit in the 8 hours.
> 2. A badly written address still gets noticed: `test_direccion_mala` shows it.
> 3. The change to the program was made in a single file.
> 4. It’s still tested that a loan doesn’t get two reminders, even though there’s another service.
> 5. If the new service fails next month, you go back to the earlier commit.
> 6. Waiting had someone in charge and an end date, and was ruled out because of the work it meant.
> 7. With the new service, at least one real reminder arrived.
> 8. With the report, there’s no longer a risk of not hearing about a bad address.
> 9. Tuesday’s rehearsal shows that on that day the earlier program could still send.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or is missing**, **the minimum test** that would settle it, and correct it with the smallest possible change. If it’s right, note which facts support it.
