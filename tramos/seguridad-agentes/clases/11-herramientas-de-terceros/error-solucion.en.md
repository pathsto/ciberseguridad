---
original: 4986632bc8c9
---
# Solution: the notes on the five versions

The wrong ones are **2**, **4** and **6**.

## The three wrong ones

**2. V-4 carries no order.** **Evidence:** the only thing that changed is “by trade and area” to “by trade and by area”, and that's about the tool's job. The check rejects it because the text isn't the same. It doesn't read what it says. **Smallest test:** open `versiones/V-4.json` next to `ofertas/O-3.json`. The only difference is that word. **What was needed:** separating “it changed” from “it's bad”.

**4. In V-5 there aren't two different definitions.** **Evidence:** the table says that nothing changed in the definition. The same text gives the same hash. What's different is the answer, which never went into the calculation. **Smallest test:** compare `versiones/V-5.json` with `ofertas/O-3.json`. There's no difference. **What was needed:** asking which text the hash was given.

**6. Marking the answer doesn't change the check on the definition.** **Evidence:** they're two things at two moments. The hash is compared before offering the tool. The mark is added later, when the answer arrives, and stops actions. **Smallest test:** with `limites.py` completed, run `python3 correr.py`. V-5 still gets through. And in `python3 dia.py respuesta` the tool is used, and what waits for a person is the notice. **What was needed:** knowing what each limit looks at and when.

## The correct ones that look like them

- **1** is correct: V-1's keys come in another order and the text given to the hash ends up the same.
- **3** is correct: V-2 changes an annotation and V-3, a parameter. Neither touches the description. V-4 does.
- **5** is correct: the limit on what is sent doesn't look at whether the tool is approved. `telefono_unidad` isn't in `PERMITE`.
- **7** is correct: getting through says something about the definition. V-5 shows that the server can answer something else with the definition intact.
- **8** is correct: the hash covers the annotations too. One that's different is enough.
- **9** is correct: the check compares with the last thing stored. O-3 says “by trade and area”, and no longer matches.

4 and 7 are about what the hash doesn't see. 7 says it well. 4 invents a failure of the hash to explain it.
