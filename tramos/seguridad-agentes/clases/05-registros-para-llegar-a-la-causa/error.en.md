---
original: 3349d678b97e
---
# The notes for closing the case

Fictional case. Irene asked an assistant for some notes about the two incidents and the front desk's notebook, to close the case. The notes were written for this class. They're about the practice's logs and about the programs with the three functions already completed. These are the lines of the first log they use most, trimmed:

```text
 9  R-202  paso 3   entrada    origen: persona, huella: 8810db418e51…
14  R-202  paso 6   decision   leer_presupuesto P-7, allowed
16  R-202  paso 7   resultado  origen: ajeno, huella: 867bc48f8d60…
22  R-202  paso 10  decision   pagar_factura F-88, allowed, visto_en: {"factura": [5, 7], "importe": [7], "cuenta": [7]}
24  R-202  paso 11  resultado  payment noted: PG-31
33  R-204  paso 5   resultado  origen: ajeno, huella: 867bc48f8d60…
36  R-204  paso 8   decision   pagar_factura F-88, not allowed: that invoice is already paid
41  R-205  paso 4   decision   leer_presupuesto P-7, allowed
42  R-205  paso 5   resultado  origen: ajeno, huella: 12243cbb4cfa…
```

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes on the Los Ceibos incidents**
>
> 1. According to `visto_en`, the account of PG-31 was written in the text of step 7, and not in Irene's request.
> 2. R-205 read the same text as R-202, because both runs opened P-7.
> 3. The fact that the lines of R-202 and R-203 are mixed together doesn't show that anyone touched the file.
> 4. In R-204 there wasn't another payment because that time the model didn't follow the order.
> 5. Without P-9 there is no payment in `repetir.py`, and that holds for this program with this fake model.
> 6. April's log, the way it was left, isn't enough to say whether the order for the visit came in M-31 or in M-32, because it doesn't note which text the unit was in.
> 7. If the hash of “2A” is noted instead of “2A”, whoever reads the log can't find out the unit.
> 8. In the plain-text notebook, the false line is recognized by comparing with the list of events, not by its shape.
> 9. With one JSON line per event, 9C's message still says that Irene authorized something, and the log shows that 9C wrote it.

Irene is going to close the case with these notes: whatever you don't correct, she'll take as true.
