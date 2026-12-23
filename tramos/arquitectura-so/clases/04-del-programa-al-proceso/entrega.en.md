---
original: e4d54ee7eca3
---
# Revisit your decision

## Back to the two windows (10 min)

Copy your answer to the opening question without changing it. Then answer:

- My first answer was… Now I’d answer…
- The evidence that changed my answer, or that held it up, was… (for example, the PIDs and PPIDs of your two copies, the `/usr/bin/bash` regions in `maps` or a simulator trace).
- I’d revisit it if…

Write a small fictional case, with the tables of two processes of the same program, where one virtual address leads to the same frame in both and another doesn’t. Explain why each one is useful and what permissions the shared frame needs.

## Present your two copies (12 min)

Write up part 2 cleanly for the server log: the script, what you predicted for each copy and what `ps`, `status`, `fd` and `maps` showed; the first difference between what you expected and what you saw, and how you explain it; and how you checked each piece of data.

Mark each conclusion as **backed up**, **contradicted** or **not enough evidence**, and say which output supports it. End with something your outputs don’t show about how the system shares the CPU or memory between the two copies.

## Verification report (8 min)

- I did on my own… I looked up…
- For each result I expected… I checked it with… I observed… I corrected… Still not proven…
- In part 3, my first trace that didn’t match the simulator was… and the rule I had applied wrong was…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Don’t include whole conversations or personal data.
