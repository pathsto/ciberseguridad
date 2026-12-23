---
original: 067dbf484cc5
---
# The guide for the sign on the other bank

Fictional case. At the lock they're going to put up a second sign, with its own key, and someone asked an assistant for a short guide. Everything works as in the lab: the same files and the same command, `nivel.sh`. The guide was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Guide for the sign on the other bank**
>
> 1. Both signs can carry the comment `cartel`: `sshd` doesn't look at it to decide who gets in.
> 2. With `restrict`, whoever steals the key gets no terminal, and so can't run commands.
> 3. With `command` and without `restrict`, whoever steals the key can still forward ports.
> 4. With `expiry-time="20270401"`, the sign no longer gets in on 1 April 2027 at noon.
> 5. If a session is open when that date is reached, `sshd` closes it.
> 6. Adding the new sign's line doesn't require reloading the server.
> 7. `sshd -T` shows the values being used by the server that is answering now.
> 8. To withdraw the old sign and not the new one, you find its line by the fingerprint.
> 9. With `PasswordAuthentication no`, the server could still ask for a password.

Whoever installs the sign will follow the guide to the letter: whatever you don't correct, they'll do.
