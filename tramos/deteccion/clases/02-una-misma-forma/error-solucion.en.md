---
original: ae954b29bbb8
---
# Solution: the notes from whoever loaded the table

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. No `repite` is missing.** It’s the same event, but told by two sources. `repite` marks identical lines from **one** source. **Evidence:** the two lines have a different `fuente` and don’t even say the same thing: one names Rocío Vera and the other doesn’t. **Smallest test:** `python3 consulta.py "SELECT id, fuente, en_nombre_de, repite FROM eventos WHERE hora = '2026-11-10T11:20:41Z'"`; expect two rows, with two sources and `repite` as NULL. **What it took to notice:** telling “the same line twice” from “the same event seen from two places”. Marking one as repeated would take it out of the counts, and a witness with it.

**5. The counts don’t look at those columns.** They count rows and compare `original` with the file. **Evidence:** with the two times swapped, the lines are still events plus rejected ones, the second load adds nothing and each `id` leads to its line. **Smallest test:** in a copy of `trabajo/`, swap `llegada` and `hora` in the call to `evento` in `leer_json`, delete `eventos.db`, load and run `cuentas.py`; expect all three to come out right, with `agente.jsonl:1` at 11:00:01. **What it took:** asking what each test looks at. A line worked out by hand does the job here.

**8. The old rows stayed as they were.** The program skips the `id`s that already exist, and a badly interpreted row has its `id`. **Evidence:** the second load prints `eventos nuevos 0, rechazados nuevos 0` (0 new events, 0 new rejected). **Smallest test:** load with `"desconocido"` changed to `"éxito"`, fix it, load again without deleting the database and look at `ingresos.log:8`; expect it to still be `éxito`. **What it took:** reading what the program does with what’s already there. It’s fixed by deleting `eventos.db` and loading from the files.

## The correct ones that look like them

- **1** is correct: 23:40 on the 9th, with zone `-0300`, is 02:40 on the 10th in UTC.
- **2** is correct. The line didn’t go into `eventos`, but nothing it says was lost.
- **4** is correct: line 8 says `vencido` and was saved as `desconocido`; line 9 is the sign-in with `éxito`.
- **6** talks about the counts, like 5, and gets it right: a line that isn’t in any table is exactly what the first count finds.
- **7** is correct. Arriving together doesn’t say which of the two stories happened.
- **9** talks about the same change as 3. It’s correct because that line names nobody, and joining the sources is another step.
