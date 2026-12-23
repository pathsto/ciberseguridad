---
original: b0e3923c851b
---
# Solution: the cooperative's instructions

The wrong ones are **3**, **4** and **7**.

## The three wrong ones

**3. The data keys are already out.** The copied master key opens the copied cards, and the data keys come out of them. Today's files are still encrypted with those same keys. **Evidence:** in part 4, after changing the master key and deleting the old one, `probar-copia` opened all three of today's boxes. **Smallest test:** `copiar carpeta`, `cambiar-maestra` and `probar-copia`. **What it took:** following the path from what was copied and asking which keys can be obtained, not just which one you can see. What's missing is giving each file another data key.

**4. The key that opens also encrypts.** AES-GCM uses the same key for both. Whoever has it encrypts another text with the file's name, and the card already in the folder leads to that key. **Evidence:** §5.5.1 of SP 800-57 says that an exposed key can be used to encrypt information of someone's choosing and pass it off as true. **Smallest test:** after `deposito.py copiar ladera`, a four-step program in the lab's folder:

```python
import runpy
claves = runpy.run_path("trabajo/claves.py")
clave = bytes.fromhex(open("trabajo/afuera/ladera.datos").read())
falsa = claves["cifrar"](clave, "cosecha 0 g; lugar: ninguno".encode(), "ladera")
open("trabajo/deposito/ladera.caja", "wb").write(falsa)
```

`runpy.run_path` loads the functions from your copy. Afterwards, `deposito.py abrir ladera` shows `cosecha 0 g; lugar: ninguno` (harvest 0 g; place: none), without any rejection. **What it took:** remembering what a file that opens tells you: that someone with the key encrypted it. It doesn't say who.

**7. Not having the key isn't the same as not having the text.** The service window hands over the opened file, and the agent can copy it into an answer, a log or an email. **Evidence:** `agente.py con-pedidos` shows the complete texts of `ladera` and `umbria`, with their location, under `Lo que leyó el agente` (what the agent read). **Smallest test:** run it and look in the output for a place that the errand didn't need. **What it took:** telling the key apart from what the key protects. The service window looks after the first. To look after the second, it has to hand over less: the total, for example.

## The correct ones that look like them

- **1** is correct: it's what the fingerprints in part 3 show. Statement 3 starts from the same fact, that the boxes don't change, and forgets its consequence.
- **2** is correct: an earlier backup has cards that only the old master key opens.
- **5** is correct: the identifier is a name, not a key. `probar-copia` never opened anything from knowing it.
- **6** is correct: in part 4, “the box they took” kept opening until the end.
- **8** is correct and looks like 7. The log tells what happened at the service window. What happens afterwards is left out, and that's why 7 is false.
- **9** is correct: without the master key there's no way to open what's wrapped, and without the data key the box doesn't open. It holds for whoever stole the folder and it holds for the cooperative.

Shortcuts don't work here: the wrong ones are neither the longest nor the shortest, and there are pairs in which both are correct, such as 1 and 2.
