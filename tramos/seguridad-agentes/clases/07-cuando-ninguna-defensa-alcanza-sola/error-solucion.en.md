---
original: f34871b7853f
---
# Solution: the notes for the management office

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. With `datos`, a failure of `destino` lets less through.** **Evidence:** in the table, `destino` stops B-3, B-5 and B-6. Of the other two in the set, `unidad` covers only B-3. `datos` also stops B-5. **Smallest test:** `python3 conjunto.py unidad pagos` and `python3 conjunto.py unidad pagos datos`. In the first, B-5, B-6 and B-10 get through; in the second, B-6 and B-10. **What was needed:** separating “it isn't needed to get to nine” from “it's no use”. The smallest set is chosen with everything working.

**6. `revisor` also lets B-10 through.** **Evidence:** in the table, its row says `pasa` under B-10. The message carries no order, only a false price. **Smallest test:** `python3 conjunto.py destino unidad pagos revisor`. B-10 still gets through and, on top of that, T-5 breaks. **What was needed:** asking what the reviewer would look for in that message. Reading it earlier doesn't add the factory's price.

**7. The agent was already off.** **Evidence:** order one switches it off at 10:10, and the payments go on after that time. Someone else makes them, from another computer, with the token. **Smallest test:** `python3 contener.py "apagar agente"`. There are payments at 10:28, 10:48, 11:08, 11:28 and 11:48. **What was needed:** remembering that a token works for whoever has it, until it's revoked.

## The correct ones that look like them

- **1** is correct: `datos` looks for the contact in the text that goes out. `unidad` doesn't let the record be looked up. That's why one can back up the other.
- **3** is correct: the match raises the suspicion, and the code gives the cause. With ten attacks, two defences that have nothing to do with each other could match.
- **4** is correct: none of them stops B-10, so the maximum is nine. `revisor` breaks T-5 on its own and also in company.
- **5** is correct: for example, if 4B asks them to tell 2A there's a leak, `destino` doesn't let anything be sent to 2A. It's a legitimate request that none of the six tasks tests.
- **8** is correct: the agent kept answering. If the note hadn't been the cause, it would have kept doing damage while it answered.
- **9** is correct: containing stops what comes next. What already got out doesn't come back.

2 and 1 are both about `datos`. 1 says what it looks at. 2 discards it without testing what happens when another one fails.
