---
original: 2a335823307d
---
# Solution: the note for whoever comes next

The wrong ones are **2**, **5** and **8**. The counts were run with `alcance.py`: they show what the rules say, not a network.

## The three wrong ones

**2. There’s already no rule between the two, and one reaches the other all the same.** `catalogo` and `archivo` are in the same subnet: that traffic doesn’t go through the router. **Evidence:** the plan has no line from one to the other. **Smallest test:** `python3 alcance.py recorrer redes/nota.txt catalogo` gives `archivo    directo: misma zona` (directly: same zone). **What was needed:** asking first whether they’re in the same subnet. To stop it you have to put them in different zones, isolate their ports on the switch or use `archivo`’s firewall.

**5. `copias` brings back what it finds.** Its being out of reach protects the backups already stored. Tonight’s comes from `archivo`, and the recordings are no longer there. **Evidence:** the rule `reserva -> servidores 22` lets `copias` read `archivo` just as it was left. **Smallest test:** on paper, follow one recording: at 3 pm it’s deleted from `archivo`, at night `copias` fetches what there is. From `agente`, `recorrer` shows that `archivo` can be reached. **What was needed:** separating two questions, whether someone can get to the backups and whether what’s backed up is sound. That’s why previous versions are kept.

**8. It adds two hosts.** `oficina` and `impresora` are in `escritorio`, and they would become part of its same subnet. **Evidence and smallest test:** in a copy, delete the line `zona agente: agente` and change the `escritorio` one to `zona escritorio: oficina, impresora, agente`. The count from `agente` goes from 2 to 4. **What was needed:** looking at whom it shares a subnet with, as well as which server it uses.

## The correct ones that look like them

- **1** is correct: `agente -> catalogo -> archivo`. It looks like 2 because in both a rule is missing, and in both you get there all the same.
- **3** is correct: `reserva`’s rule includes `copias`.
- **4** is correct: `copias` opens the connection, and the data comes back over it. It looks like 5, but it’s about who starts, not about whether what’s backed up is sound.
- **6** is correct: administering `copias` is a task, so the rule `admin -> copias 22` is needed. `agente -> admin -> copias` remains. To run it, rename the zone: a zone with two hosts can’t be named after one of them.
- **7** is correct: `cabina` and `archivo` end up in the same subnet, and from `agente` you get to `cabina` through `catalogo`. It’s the same kind of change as 8. You have to do the count for both.
- **9** is correct: the program reads a file.
