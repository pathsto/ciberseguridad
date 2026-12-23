---
original: fd54f1eeab18
---
# The guide for the next shift

Fictional case. Someone left this guide for whoever looks after the takeaway’s system. The kitchen and the counter run on the same Linux computer, with no filtering rules, and talk over UDP on `127.0.0.1`. The kitchen remembers the identifiers in the program’s memory. The counter makes up to three attempts for each order, with the same identifier. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you’d run and what you expect to see. For the correct ones, write what supports them.

> **Guide to the ordering system**
>
> 1. That `sendto` finishes without an error doesn’t confirm that the order arrived: the system accepted it for sending, and nothing more.
> 2. If a **connected** client sees “refused” on its first send, at that moment no UDP socket was receiving on that address and port.
> 3. If an **unconnected** client sees a timeout, the kitchen is open: closed, it would have given “refused”.
> 4. A web server can use TCP port 20007 while the kitchen uses UDP 20007, without getting in each other’s way.
> 5. The kitchen doesn’t need a list of the counters’ ports: it answers to the source each message carries.
> 6. The UDP checksum lets the kitchen recognize an order that had already reached it and discard it.
> 7. Two messages with the same text and different identifiers are two sales, even if they arrive in the same second.
> 8. With three attempts and the same identifier, each order ends up noted exactly once.
> 9. If the kitchen restarts between two attempts of the same order, that order may end up noted before and after the restart.

Whoever reads the guide will use it to decide what to do on a Friday night: whatever you don’t correct, they’ll believe.
