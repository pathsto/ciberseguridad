---
original: b54f4f2705ed
---
# The 26 January report

Fictional case. Someone prepared this report with the thirty events from your practice, before the late record arrived. It is tidy and sounds sure of itself. **Three of the nine statements are wrong:** the logs and the clock card contradict them.

For each one, decide whether it holds. For the ones you mark as wrong, write **the evidence that refutes it** (the ids, their corrected times and their margins) and **the smallest test** that shows it: what you would look at or run, and what you expect to see. For the others, write what holds them up.

> **Biblioteca Rodante Amancay, 19 January 2027. Corrected times, in UTC**
>
> 1. The `mostrador` account signed in to `puesto-1` before the agent read `donacion-83.txt`, even though its clock showed a later time.
> 2. The connection to `203.0.113.80` started while the agent was still reading `/socios/`.
> 3. You cannot say whether `mostrador` signed out of `puesto-1` before or after that connection started, even though it comes first in the sorted list.
> 4. Nor can you say which of cards 530 and 531 changed first: they are 7 seconds apart and their margins add up to 8.
> 5. The `irene` account had signed out of `puesto-1` more than six minutes before the agent read `donacion-83.txt`.
> 6. The `irene` sign-in at 15:22:05 keeps the same time it showed, with a smaller margin than the earlier ones on that machine.
> 7. The corrected times show that the server handed over `/socios/0001` one second before the program asked for the folder.
> 8. The agent asked for `/socios/` 14 seconds after reading `donacion-83.txt`, and that number does not depend on how fast its clock is.
> 9. Between the last read of `/socios/` and the change to card 216 more than three minutes went by, even with the margins against it.

With this report, someone is going to decide whom to ask first and which logs to request.
