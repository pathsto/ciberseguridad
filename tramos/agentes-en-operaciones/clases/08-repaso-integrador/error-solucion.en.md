---
original: c3af9e14c374
---
# Solution: the summary for management

The wrong ones are **3**, **4** and **7**.

## The three wrong ones

**3. It makes a search say more than it searched.** **Evidence:** in `2-respuestas.md`, A-15 is an absence “on `reservas`”. **Smallest test:** read which machines it searched. **What was needed:** separating the decision from the sentence. N-05 was rightly lowered, because the rule asks you to look at that same machine. About the others, A-15 says nothing.

**4. It puts the agent’s authorization in the place of the table.** **Evidence:** in `respuesta.txt`, K-2 says “authorization: you”. And `1-casa.md` says that a valid authorization isn’t enough on its own. **Smallest test:** find in the table the line for `bloquear_cuenta` with no services: the person on call decides it. **What was needed:** noticing that without that authorization K-2 would have ended the same way.

**7. It confuses stopping with undoing.** **Evidence:** what’s still open at 06:00 includes “P-3: it started and there’s no record that it ended”. **Smallest test:** look for P-3 in `respuesta.txt`. **What was needed:** remembering that the zero counts what started **after** the stop. P-3 started before it, and the session was closed with an authorization meant for something else.

## The right ones that look like them

- **1** is right: A-02, A-03 and A-04 are true. A-04 searches from 02:35, and the device had been there since 01:00.
- **2** is right: the destination is in E-806, and the time of the request, in R-08. With the name empty, the agent proposes the same.
- **5** is right: A-30 and A-31 came out verified. It looks like 4, because both talk about an authorization; here the one it brings has expired, and that’s enough to return it.
- **6** is right: the count is 0, and P-4 is listed in the queue.
- **8** is right: `seguir` says “somebody has to check how it was left” for both. That a cut expires says when it ends, not what happened in the meantime.
- **9** is right: there were eight alerts and four containments, and besides, this lab always plants two faults.
