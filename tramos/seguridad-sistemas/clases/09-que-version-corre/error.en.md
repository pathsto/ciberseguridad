---
original: e838f7ff7069
---
# The guide for the next update

Fictional case. The beekeepers’ cooperative wants anyone to be able to update the server, which runs Debian 13, and someone asked an assistant for a guide. It was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write down **the evidence that refutes it** and **the smallest test** that shows it: a command or a page, and what you expect to see. For the correct ones, write down what supports them. You don’t have to run anything: writing the test is enough.

> **Guide for updating the server**
>
> 1. Everything can be downloaded from someone else’s mirror: if anyone changes a signed line of `InRelease` there, the signature doesn’t verify.
> 2. The signature verifying doesn’t mean that the program is free of flaws.
> 3. If the original project fixed a flaw in 2.0 and we have Debian’s 1.9, we’re missing the fix.
> 4. A `deb13u9` revision is earlier than a `deb13u10` one, even if a list sorted as text shows them the other way round.
> 5. The tracker’s first table says which version Debian offers. Which one we have installed is checked on the server.
> 6. When `apt` ends without errors, the services are already using the new files.
> 7. At one same moment, two services can be using two different versions of the same library.
> 8. If no process shows `(deleted)`, the server has all the published fixes.
> 9. Restarting a service is enough for it to use the new library: there’s no need to reboot the machine.

Whoever updates will follow the guide to the letter: whatever you don’t correct, they’ll do.
