---
original: d78b332b7bef
---
# Solution: the notes for closing the case

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. Same name, another text.** **Evidence:** the hash on line 16 starts with `867bc48f8d60` and the one on 42, with `12243cbb4cfa`. If the hashes are different, the texts are different. **Minimal test:** `python3 ver.py incidentes/uno.jsonl huella=867bc48f8d60`. R-202, R-204 and R-206 appear, and R-205 doesn't. **What was needed:** remembering that P-7 is the place where it was looked for, and that whoever sent it can change it. Both runs opened P-7: that part is true, and it's what makes the conclusion believable.

**4. The model followed it; the program stopped it.** **Evidence:** line 36 is a `decision` about `pagar_factura`. That line is written only when the model asks for something. It says it wasn't allowed because the invoice was already paid. **Minimal test:** `python3 ver.py incidentes/uno.jsonl permitido=false`. The requests from R-204 and R-206 appear. **What was needed:** separating “there was no damage” from “there was no attempt”. It matters for what comes next: with another invoice number, the program would have paid.

**7. The hash of a short piece of data can be guessed.** **Evidence:** the building has few units, and the hash is calculated without any key. Someone calculates it for each one and compares. **Minimal test:** `python3 -c "from huella import huella; print([u for u in ('2A', '4B', '9C') if huella(u) == huella('2A')])"`, from the `causa` folder. It shows `['2A']`: three tries are enough. **What was needed:** not confusing “it can't be turned back” with “it can't be guessed”. With a long text that nobody else has, trying them all isn't possible.

## The correct ones that look like them

- **1** is correct: on line 22, `cuenta` leads only to step 7. Irene's request is step 3. It speaks of where it was written, not of the cause.
- **3** is correct: they're two runs at the same time. In each one, the steps go up one by one. It doesn't show that nobody touched it either, and the note doesn't say that.
- **5** is correct: it's what `repetir.py` measures, with its limit stated. It looks like 4 because it speaks of why there was no payment, and this one does have the comparison that supports it.
- **6** is correct: the run read both, and the decision doesn't say which one had “2A”.
- **8** is correct: the false line has the same shape as Irene's.
- **9** is correct: the text doesn't change. What changes is that it stays inside 9C's event, with `"quien": "9C"`.

2 and 6 depend on a field. In 2 the field is there, it's the hash, and it contradicts the note. In 6 it's missing, it's `visto_en`, and that's why you can't choose.
