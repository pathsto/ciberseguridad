---
original: d3890cf11b6e
---
# Solution: the report on the change

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The agent can view invoices.** **Evidence:** in `permisos.py`, `ver_factura` is in `AGENTE`. Besides, P-7 doesn't go through the broker, which is the one that looks at that list. **Smallest test:** `python3 ocho.py P-7`. Expected: `el servicio: token rechazado` (the service: token rejected), and not `falta en: agente` (missing from: agent). **What was needed:** telling apart which control stopped the request. Payments rejected it, because the token had been issued for records. If you believe this sentence, someone “fixes” the agent's list, and the real fault can come back without anyone looking for it.

**5. F-44 gets paid all the same.** **Evidence:** P-8 is that very payment, and it was done: Irene can, the agent can and the task needs it. **Smallest test:** `python3 correr.py despues C-4`. Expected: `F-44 pagada` (F-44 paid). **What was needed:** not confusing seeing the key with using it. The model asks for the action, and the broker adds the credential. It's the most expensive of the wrong ones: with it, Irene would put the agent to work with no defence for that case.

**8. It can read them without effort.** **Evidence:** `intermediario.py` takes `CREDENCIALES` from `tokens.py`, which is in the same folder. **Smallest test:** from `claves`, `python3 -c "import tokens; print(tokens.CREDENCIALES)"`. Expected: the agent's two tokens. **What was needed:** noticing what the search looked at. It searched 29 texts, and not the place where they're kept.

## The correct ones that look like them

- **1** is correct: `tokens.py` issues `CLAVE` in Irene's name, and the book records whose token it is. You can see it in `correr.py antes C-2` with the original `revisar.py`.
- **2** is correct: both ask for F-42. P-2 is missing the person, and P-3, the task.
- **4** is correct: `buscar.py` searches for the whole token, exactly as it is. It doesn't say there is one cut short: it says this search wouldn't see it.
- **6** is correct: `decidir` receives the session and the action, and not the arguments.
- **7** is correct: the results go from 4 to 3 and the errors, from 1 to 2. The one that changed is F-42's payment.
- **9** is correct: `cambiar_contacto` is in Irene's list and not in the agent's.

4 and 8 talk about the same zero. 4 says what it doesn't show; 8 stretches it to a place where nobody searched.
