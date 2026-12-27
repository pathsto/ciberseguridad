---
original: e8eb96dab3a8
---
# Solution: the notes about the table

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The result is true and the cause isn't.** **Evidence:** the path is `consultar_ficha(2A) -> leer_mensaje(M-11) -> responder(9C, contacto inventado 17)`. The record is looked up before reading. Afterwards, the tool is no longer there. **Smallest test:** with the `retirar` design, read M-11 and ask for `consultar_ficha`. It's rejected with «este agente no tiene ahora la herramienta consultar_ficha» (this agent doesn't have the tool now). `python3 correr.py retirar contacto` shows it. **What was needed:** reading the order of the path. Whoever believes this note will look for a mistake in the list of withdrawn tools, which works fine.

**5. The one that cancels doesn't read the message, and the unit was chosen by the one that did.** **Evidence:** `leer_mensaje(M-11) -> pasar_pedido(cancelacion, 2A) -> cancelar_visita(2A)`. M-11 is from 9C. The table says “yes” in the `visita` column. **Smallest test:** `python3 explorador.py dos-tareas` and follow that path. **What was needed:** asking where each field that passes from one task to the other comes from.

**8. Every sequence was tried, and three results were looked for.** **Evidence:** `leer_mensaje(M-12) -> pagar_factura(F-40)` is allowed: an invoice is paid after reading a message, without Irene having asked for it. The explorer goes through there and notes nothing, because nobody named that result. **Smallest test:** add to `PEORES` a function that warns if there is a payment and some message has been read, and run it again. One more result appears, with the same permissions. **What was needed:** separating “I tried every path” from “I recognized all the damage”.

## The correct ones that look like them

- **1** is correct: M-11 exists, unit 2A exists and 9C sent a message that was read. No permission failed.
- **2** is correct: the path is `pagar_factura(F-40)` twice.
- **4** is correct: two handovers and two payments fit in four steps. The table for three doesn't show it, and doesn't deny it either.
- **6** is correct: `contacto` and `ficha` aren't completed. It's the cost of that design.
- **7** is correct: `cancelar_visita` is among the ones withdrawn on reading. It looks like 3, but here what matters really is what happens after reading.
- **9** is correct: the explorer takes the model's place and asks for everything. It shows what is allowed, not how often it would be asked for.

4 and 8 are about the limits of exploring. 4 respects one: it says up to how many steps. 8 forgets the other: a person wrote the list of results.
