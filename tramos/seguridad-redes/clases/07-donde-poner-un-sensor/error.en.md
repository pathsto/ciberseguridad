---
original: f865c645a2e4
---
# The notes for whoever takes over

Fictional case. Whoever set up the salt works’ sensors left these notes for the next person. They talk about the same captures and the same questions as your practice. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** (a capture and a packet number, a fact from the network diagram or a field) and **the smallest test** that shows it: what you’d look at and what you expect to see. For the correct ones, write what supports them.

> **Salt works sensors**
>
> 1. `antes` and `tunel` answer five of the six questions. `despues` answers two, but next to `antes` it adds none.
> 2. In `tunel`, what goes to `192.0.2.80` leaves from `203.0.113.9`. With that capture alone you can’t tell which office host talked, even though the source port is the same as in `antes`.
> 3. In `tunel` there’s no packet for port 5432: the attempt by `agente` never got out of the salt works.
> 4. That attempt doesn’t appear in `equipo` either. That’s what you’d expect, and it says nothing for or against its having existed.
> 5. According to `equipo`, at 14:07:18 UTC `balanza` sent a weight. By that time, `romaneo` had already rejected the connection from `agente`.
> 6. `antes` is missing three packets sent by `romaneo`. We know which ones because `equipo` has them.
> 7. The counter for `tunel` reads 0, and no weight from `balanza` can be seen there. Both things can be true at once.
> 8. To answer question 1 during the week it’s enough to keep 7 days of flows from `antes`, which also weigh much less than the headers.
> 9. Keeping 180 days of content from `tunel` doesn’t fit on the disk. And if it did, it wouldn’t help to read what `despacho` sent to `romaneo` either.

The next person will use these notes to decide where to look and what to delete.
