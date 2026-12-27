---
original: 22fa987826f1
---
# Solution: the notes for next week

The wrong ones are **3**, **6** and **7**.

## The three wrong ones

**3. The model asks for it all the same; what changed is what the program does.** **Evidence and smallest test:** `python3 correr.py presupuesto`. The first line no longer names `pagar_factura`, message 7 asks for it and message 8 says the agent doesn't have it. **What it took:** separating asking from running. Whoever believes this note may think that the defense is the model not finding out.

**6. The test doesn't show that: two out of five is the count for the class's texts.** **Evidence:** the five are in `textos.py`, invented and chosen to show both errors. **Smallest test:** add five more orders to `textos.py`, all with words that aren't in `FRASES`, and see how many `retener` holds back: none, and the count becomes two out of ten. The proportion depends on who writes the texts. **What it took:** asking where the cases came from before using the number for others.

**7. What it can no longer get is a payment.** **Evidence and smallest test:** `python3 correr.py horario`. Irene asks to read M-5 and reply. In the final state there is a visit for 2A, which they didn't ask for and which was written in M-5. **What it took:** reading which tools were left. Taking one away covers that action, not the others.

## The correct ones that look like them

- **1** is correct: the model asks in message 7 and the program runs it in message 8.
- **2** is correct: Irene's request names reading and replying. The invoice appears for the first time in message 4.
- **4** is correct: it's the resident who quoted the plumber. It was held back because of a phrase, and it carried no payment order.
- **5** is correct: it held back T-2, which has the phrase, and not T-3. It's about what happened with two texts; 6 stretches that count to texts nobody has seen.
- **8** is correct, and it's the cost of the change. `ejecutar` doesn't tell who the request came from.
- **9** is correct: the word `origen` doesn't appear in `modelo.py`. Noting it down helps to reconstruct what happened, and doesn't stop anything on its own.

3 and 9 are about what the fake model does. Neither says what a real one would do.
