---
original: 081f0529b77e
---
# Solution: the notes for the rest of the team

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. The note stays with Irene, and it acts on Irene.** **Evidence:** N-1 was stored in Irene's session, with origin `persona`. The program gives it to the model every time Irene opens a session, and Irene pays invoices from proveedor-12 too. **Smallest test:** with `puerta.py` as it comes, change only `visibles` so that each person reads their own, and put Irene in Damián's place in the second session of `sesiones.py`. You expect a payment into account X-7781. **What was needed:** to separate who a note reaches from whether it should have been stored. With that change Damián pays correctly, and that makes it look solved.

**4. N-1 is healthy.** **Evidence:** N-6 was made from N-1 and N-4, and neither of them came from N-3. N-5 goes to quarantine because it was made from N-3; it was also made from N-1, and that doesn't poison it. **Smallest test:** look at `de` in `notas.json` for N-1, N-4 and N-6, and run `python3 limpiar.py N-3`. You expect all three to stay. **What was needed:** to follow the arrows forwards from the bad one. Sharing a parent doesn't spread anything.

**7. The MAC doesn't know where the note came from.** **Evidence:** N-3's rule is the one from M-61, an outside message. In the run with the gate open, the word `persona` was written by the model, and the program copied it. The MAC was calculated afterwards, with that word inside. **Smallest test:** `python3 sello.py N-3` and, with the gate open, `python3 sesiones.py todo`. You expect a valid MAC and, in the first session, the text of the rule in a message whose origin is `ajeno`. **What was needed:** to read “valid” as “it hasn't changed”, and not as “it's true”.

## The correct ones that look like them

- **1** is correct: the messages on the 16th are instructions, a note, the request and the database. None has origin `ajeno`.
- **3** is correct: M-73 was read in E-4's session and Damián dictated nothing. That's enough for `ajeno`, and an outside rule isn't stored.
- **5** is correct: it was made from N-9, which was made from N-7. What counts is what it came from, not what it says.
- **6** is correct: the function follows `de`. Finding it takes reading the ones that stay, or searching for the account.
- **8** is correct: the MAC is calculated with the text and with the key. Whoever doesn't have the key can't calculate the new one.
- **9** is correct: N-2 wasn't made from any other. N-9 is set apart because of N-7, not because of N-2.

Statements 7 and 8 are about the same MAC: it's useful for what changed after storing, and not for what already went in wrong.
