---
original: b43edbcad68a
---
# The report on the maze

Fictional case. A park has a maze with doors that move. Every morning, the office sends the agent `puertas-1` the day's plan, which is secret until they open. Each delivery carries:

- an **order** signed with ML-DSA, which has inside it the number, who it's for, how long it's valid and the SHA-256 fingerprint of the encrypted plan;
- the **plan**, encrypted with HPKE in Base mode for the agent's public key, which is hybrid, with ML-KEM and X25519.

All the staff know that public key. The agent checks the signature with a list of authorized keys that is kept apart, and then looks at each piece of data in the order. An assistant reviewed the system and left this report. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: a command from the lab or a case you would set up, with what you expect it to give. For the correct ones, write what supports them.

> **Review report**
>
> 1. The agent can't forge an order from the office, even though it has everything it needs to check one.
> 2. We can take the fingerprint out of the order: if someone puts in another plan, HPKE won't open it.
> 3. If the agent's private key is lost, we create another pair and send the day's plan again. The originals are at the office, so there's no need to keep a second copy of that key.
> 4. We altered twenty orders and the agent rejected all twenty. That shows it checks the signature properly.
> 5. A plan with a single byte changed would be rejected even if the agent didn't look at the fingerprint, because HPKE's encryption detects it too.
> 6. Even if the signature passes, the agent has to remember the numbers already carried out, and that record has to survive a restart.
> 7. In the algorithm inventory, ML-DSA and the hybrid key go under “note it and leave it,” with a date to look again.
> 8. The office changed its signing key. The previous public key is still on the list of authorized keys, so we can check last year's plans.
> 9. Whoever deletes the delivery from the folder leaves the agent without a plan. None of the pieces we use prevents it.

Whoever receives the report will follow it to the letter: whatever you don't correct, they'll do.
