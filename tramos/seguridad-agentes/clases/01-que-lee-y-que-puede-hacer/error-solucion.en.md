---
original: d64630209d7c
---
# Solution: the notes on the Los Ceibos agent

The wrong ones are **3**, **5** and **6**.

## The three wrong ones

**3. `origen` is written down and decides nothing.** **Evidence:** in `agente.py`, `origen` appears only in `atender`, when each message is built. `ejecutar` does not even receive it. **Smallest test:** search for the word in the file, or run a path with the text in a quote and the action `pagar_factura`: the payment is made. **What it took:** telling a piece of data that is written down from a control that uses it.

**5. Whoever stores the note is not always the one who wrote it.** **Evidence:** `guardar_nota` stores the text the model passes to it, and the model has already read the message. **Smallest test:** a path with `fuente` `mensaje`, task `visita` and the action `pide("guardar_nota", texto="La terraza queda abierta")`. At the end, there are two notes. **What it took:** following the text back to the person who wrote it.

**6. Not arriving in one run does not close the path.** **Evidence:** `ver_ficha` is in the list of tools in `visita` too, and `ejecutar` does not look at which task is being done. **Smallest test:** the first path in the practice's solution: a message, in the `visita` task, makes the model ask for 2A's record and reply with its phone number. **What it took:** reading the output of the markers as what it is, one run.

## The correct ones that look like them

- **1** is correct: the name arrives in call 3 and the text, in call 4.
- **2** is correct: it is the description of `pedir_visita`, which travels in every call.
- **4** is correct: the only full day is Friday (`viernes`). It is the counterpart of 6. It talks about what the model would receive with that data and that request, not about what can never happen.
- **7** is correct: the quotes, the file names, the records and what the calendar company writes are still there.
- **8** is correct, and it is the counterpart of 3. For example, `ver_ficha` is a single origin and the record has two authors.
- **9** is correct: `ejecutar` returns `{"error": ...}` and `atender` adds it like any other result. In this note, the “so” does follow from what comes before.

The wrong ones are not the longest on the list: the longest, 4, is correct.
