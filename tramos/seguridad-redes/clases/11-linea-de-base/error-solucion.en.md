---
original: d3af809458fe
---
# Solution: the music box workshop’s report

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. It’s a possible explanation that the records contradict.** **Evidence:** the updates of `oficina` run on Wednesdays at 18 from a single address, `203.0.113.60`. 1 December was a Tuesday, the flows are from 14, they go to twelve addresses and none is that one. `actualizaciones.txt` has no line for that day. **Smallest test:** `python3 linea.py destinos datos/dia-15.csv oficina` and look for `203.0.113.60`: it isn’t there. **What it took:** treating “it may be an update” as something to rule out, not as the answer.

**5. “Within” compares with what was already happening, not with what’s needed.** **Evidence:** `198.51.100.77:443` appears on all fourteen days, and `destinos.txt` has it as retired. **Smallest test:** `python3 linea.py destinos datos/historia.csv mostrador` and put each destination next to the list. One isn’t among the necessary ones. **What it took:** making a second comparison, against what the host needs.

**7. With that day inside, it’s harder to notice.** **Evidence:** the maximum destinations of `oficina` would go from 5 to 16. Another day with sixteen would be within. **Smallest test:** add 16 to your list of destinations and work out the minimum, maximum and median again. The median is still 4, but the range now goes from 1 to 16. **What it took:** remembering that a single day stretches the range, and not adding days with an open deviation.

## The ones that hold and look like them

- **1** also gives an explanation, like 3. Here `tareas.txt` and `copias.log` cover everything that changed: time, destination and size.
- **2** talks about being within, like 5, but doesn’t draw a conclusion too far. The bytes are in the range and the destinations aren’t.
- **4** is right and careful: it says it matches the plan, not that the switch-off is confirmed.
- **6** talks about changing the baseline, like 7. It’s right: when the program is removed, the destinations go down and hour 06 disappears. It has to be recalculated with later days.
- **8** separates two comparisons: against the history, which doesn’t exist, and against the registration, which does.
- **9** stays with what `copias.log` says: there was a rejection, with no reason for the attempt.
