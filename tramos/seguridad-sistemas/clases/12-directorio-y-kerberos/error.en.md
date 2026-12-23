---
original: d06094ce2f15
---
# The removal sheet

Fictional case. The tide station wants a sheet for removing someone’s access, and Omar asked an assistant for a draft. The realm is like the lab’s: MIT Kerberos, eight-hour tickets that aren’t renewed, and each service looks at the ticket and at its own list on every request. The sheet was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Removal sheet**
>
> 1. With `-allow_tix` in place, a new `kinit` by that person fails, even if they know the password.
> 2. To check a ticket, the service uses its own key: the KDC doesn’t need to be on at that moment.
> 3. A service ticket lasts eight hours from when it’s requested, even if the initial one has half an hour left.
> 4. Taking the person off the `planillas` list stops them at their next request to that service, even if their ticket is still valid.
> 5. For the old `planillas` tickets to stop getting in, it’s enough to add a new key to its keytab.
> 6. When `planillas` stops accepting the old key, people who haven’t left are shut out too, until they ask for another ticket.
> 7. If `klist` shows valid tickets, that person’s account is still enabled in the KDC.
> 8. If the KDC is turned off, whoever already has the `boyas` ticket can go on getting into `boyas` until it expires.
> 9. That `planillas` checks who the person is doesn’t say, by itself, whether they can use the service.

Whoever handles the next removal will follow the sheet to the letter: whatever you don’t correct, they’ll do.
