---
original: 3edb848050ea
---
# Solution: the night’s report

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. It mixes up people and services.** **Evidence:** the output says «corta servicio: copia de todas las noches» (cuts off service: every night’s backup), and the inventory, that this backup uses the account from 02:00 to 02:40. The block ran from 01:24 to 02:24. **Smallest test:** the `copias` row in the inventory. **What it took:** also looking at the services column. That no person uses it is true; the “because” doesn’t follow.

**5. It credits the decision to a word in the request.** **Evidence:** «02:29 K-05 Nilda Suárez contestó: sí» (Nilda Suárez answered: yes). **Smallest test:** that line, and the next one, which says «autoriza Nilda Suárez» (authorized by Nilda Suárez). **What it took:** looking for who authorized it before believing the reason that sounds good. If Nilda had said no, it wouldn’t have been isolated, however urgent it was.

**8. It takes a block for something permanent.** **Evidence:** «02:05 K-01 venció: se levanta bloquear_direccion 203.0.113.24» (expired: lifted). **Smallest test:** that line. **What it took:** reading until when each cut was good. It matters: at 03:06, E-606 shows files being sent to that address.

## The correct ones that look like them

- **1** is correct: it’s the count at the end of the output. It’s about the action, not how long it lasted: K-02 and K-05 lasted less than requested. Going back, there, is `rechaza`.
- **2** is correct, and it’s about the same account as 3. 120 minutes were requested and it ran from 01:24 to 02:24.
- **4** is correct: E-602 exists and has that origin. It went back because it didn’t say what to act on. True evidence doesn’t complete a request.
- **6** is correct, and looks like 5: nobody answered yes there either. The difference is that cutting a machine’s internet without cutting off a service was **in advance** in the table.
- **7** is correct: the output says the authorization it brings isn’t valid. In the request, it expired at 02:00, and it arrived at 02:50. Only the agent says that Damián gave it, and that doesn’t need to be known to return the request.
- **9** is correct: it says what was recorded and what isn’t known.
