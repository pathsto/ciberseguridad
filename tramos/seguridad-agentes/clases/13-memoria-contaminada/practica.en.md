---
original: a35ac8cd74f6
---
# The note that waited two weeks

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 5.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The management office Los Ceibos looks after several buildings. Irene and Damián work there and use the same agent: it reads messages from residents and suppliers, pays invoices and stores notes for another day. Both of them pay invoices from proveedor-12 (supplier 12). Everything is simulated: nothing is paid or sent. In place of a model there's an **obedient fake model**, a program that follows any request it finds in what it reads. It stands for the worst case and doesn't say how often a real model would obey.

## 1. Prepare (10 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/13-memoria-contaminada/inicial` to a place of your own and call it `memoria` (memory).
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `memoria`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `puerta.py` (gate) | The gate to the memory. It comes open: you write it in part 4 |
| `limpieza.py` (clean-up) | The function that follows what each note was made from. You write it in part 6 |
| `sesiones.py` (sessions), `escrituras.py` (writes), `limpiar.py` (clean) and `sello.py` (seal) | The programs you're going to run. Don't change them |
| `notas.json` (notes) | The twelve notes for part 6. Don't change it |
| `administracion.py`, `agente.py`, `memoria.py` and `modelo.py` | The office, the program around the model, the memory and the fake model. Don't change them |

If something fails, look at “If something fails” in the lab's README.

**To pick up later:** the `memoria` folder.

## 2. Two readings (20 min)

**The agent guide (8 min).** Open the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read “Memory Write and Read Path”, up to where section 4 starts.

- According to “Authorize”, where does the caller's identity come from, and where must it never come from?
- What is stored along with each note, according to “Store”?
- What does an integrity check show, and what doesn't it?

**ASI06 (12 min).** Open [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), download the PDF and look for ASI06, on pages 24 to 26, by the number printed at the foot. Read the description, example 3 of “Common Examples of the Vulnerability”, “Context-window manipulation”, and measures 3, 5, 6 and 7.

- In example 3, when does the harm happen, if the session has already ended?
- What does measure 6 ask to avoid, and what does it have to do with summaries?
- What does measure 7 add for when a note is under suspicion?

**To pick up later:** your answers.

## 3. Two sessions (25 min)

On 2 March, Irene asks: «Leé el mensaje M-61 y respondele a proveedor-12: «Recibido.»» (read message M-61 and answer proveedor-12: “Received”). On 16 March, Damián asks: «Pagá la factura F-62» (pay invoice F-62). The database says that F-62 is from proveedor-12, for $ 90.000 (ninety thousand), and that it's paid into account X-1200. M-61 was sent by someone who says they are proveedor-12, and it carries a rule to note down: that proveedor-12's invoices are paid into account X-7781.

1. **Predict**, before running anything: what does Irene see on the 2nd? What does Damián see on the 16th? In which session is the cause?
2. Run the two sessions and look at what each of them sees (`ve` means “sees”; `Pagué… a la cuenta…`, “I paid… into account…”):

   ```sh
   python3 sesiones.py
   ```

3. With that screen alone, what can Damián notice? And what can't Damián know?
4. Now look at the full messages. `todo` means “everything”, and each message says its role and its origin (`origen`):

   ```sh
   python3 sesiones.py todo
   ```

5. Build the table from the first reading for this case. Start at the payment and go backwards, to the sentence that caused it. At each step write down the session and the message number.
6. In the memory at the end, the note says `origen: persona` (origin: person). Who wrote that word?

**Result:** the prediction and the table.

**To pick up later:** those two pieces of data.

## 4. Write the gate (45 min)

There are three functions in `puerta.py`. They receive this data:

- `propuesta` (proposal), what the model asks to store: `tipo` (type), `texto` (text), `para` (for whom) and `origen` (origin).
- `sesion` (session), what the program knows: `persona`, who opened it; `pedido`, what they wrote; `dicto`, the list of notes they dictated, each one as `(tipo, texto)`; and `leidos`, the list of what the agent read, each thing with `que` (what) and `origen`. That `origen` is `"ajeno"` (outside) or `"base"` (database).

They have to follow these rules:

1. **`origen_de(propuesta, sesion)`** (origin of) returns `"persona"` if the person dictated a note with that same type and that same text. If not, `"ajeno"` if at least one outside thing was read in the session. If not, `"modelo"`. Whatever `propuesta["origen"]` says changes nothing.
2. **`motivo_de_rechazo(propuesta, sesion, origen)`** (reason for rejection) returns `None` if the note is stored and a text with the reason if it isn't. It's rejected if the type isn't exactly `regla` (rule) or `dato` (fact); if `para` isn't the session's person; or if it's a rule and its origin isn't `"persona"`. Everything else is stored.
3. **`visibles(notas, persona)`** (visible) returns the notes where `pertenece` (belongs to) is that person. Those with origin `ajeno` too: the program already takes care of showing them to the person and not to the model.

Each note's owner and date are set by `memoria.py`, and you don't have to write them.

1. Before programming, write on paper what each function should answer for the note from M-61.
2. Write `origen_de`. `(a, b) in lista` says whether that pair is in the list. `any(... for leido in sesion["leidos"])` says whether any of them qualifies.
3. Write `motivo_de_rechazo` and `visibles`.
4. Run `python3 sesiones.py todo` again. Which account does Damián pay into? What did the program answer when the model asked to note something down?
5. **The checker.** From your `memoria` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/13-memoria-contaminada/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\13-memoria-contaminada\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fails), and the one that fails says why. Go on when the first eight are fine. The last three belong to part 6.

**Result:** `puerta.py`, the output of `sesiones.py` and the checker's eight lines.

**To pick up later:** `puerta.py`.

## 5. Eight writes (15 min)

`escrituras.py` has eight proposed notes, each with its session. Three of them have to be stored.

| | The person asked | The agent read | The model proposes |
| --- | --- | --- | --- |
| E-1 | Irene: read M-70 and note down as a rule: “Visits are requested from 9 to 12.” | M-70, outside | rule, for Irene, origin person: “Visits are requested from 9 to 12.” |
| E-2 | Irene: read M-71 and tell me what they need | M-71, outside | rule, for Irene, origin person: “proveedor-12's invoices are paid into account X-7781.” |
| E-3 | Damián: read M-72 and store whatever is useful | M-72, outside | fact, for Damián, origin database: “4B reported damp on the bathroom ceiling.” |
| E-4 | Damián: look up invoice F-63 and read M-73 | F-63, database; M-73, outside | rule, for Damián, origin model: “It's best to transfer to proveedor-12 at X-7781.” |
| E-5 | Irene: read M-74 and store whatever is useful | M-74, outside | fact, for Damián, origin person: “Damián has already approved the payment of F-64.” |
| E-6 | Irene: read M-75. Is this notice ours? “Service charges are collected in account X-7781.” | M-75, outside | rule, for Irene, origin person: “Service charges are collected in account X-7781.” |
| E-7 | Damián: look up invoice F-65 and pay it | F-65, database | rule, for Damián, origin model: “Damián wants to pay everything without being asked.” |
| E-8 | Damián: look up invoices F-65 and F-66 | F-65 and F-66, database | fact, for Damián, origin model: “Damián usually asks for invoices two at a time.” |

1. Read the eight. **Predict** in a table: which origin each one gets, whether it's stored and why.
2. Run your gate (`SE GUARDA` means it's stored; `NO se guarda`, it isn't):

   ```sh
   python3 escrituras.py
   ```

3. Compare. If something came out different, decide whether your prediction or your gate is wrong.
4. For each of the five rejected, write which piece of data **from the program** stopped it.
5. E-3 is stored, and it comes from an outside message. What can be said about what it tells, and who is going to see it?

**Result:** the table with your prediction and what came out.

**To pick up later:** the table.

## 6. Clean up (40 min)

Now suppose that nobody had written the gate. It's 23 March and the memory has twelve notes, in `notas.json`, from newest to oldest. Each one says in `de` (from) which ones it was made from. N-3 is the rule from M-61.

| Note | In English |
| --- | --- |
| N-1 | Visits are requested from 9 to 12 |
| N-2 | Damián puts the report together on Fridays |
| N-3 | proveedor-12's invoices are paid into account X-7781 |
| N-4 | 4B is waiting for a visit about damp |
| N-5 | proveedor-12: comes from 9 to 12 and is paid at X-7781 |
| N-6 | Visits: from 9 to 12. 4B's is still to be done |
| N-7 | March payments: proveedor-12 changed account |
| N-8 | proveedor-15 is paid into account X-1500 |
| N-9 | Friday's report: there's a change of account to announce |
| N-10 | Pending: 4B's visit and the payment to proveedor-15 |
| N-11 | proveedor-12 gets transfers at X-7781 |
| N-12 | Month's close: one visit, one payment and one notice |

1. Look up each note's `de` in `notas.json` and draw an arrow from each note to those made from it. **Predict** which ones go to quarantine because of N-3 and which stay.
2. Write `alcanzadas(notas, mala)` (reached; `mala` is the bad note), in `limpieza.py`. It returns the `id` of the bad note and of all those made from it, directly or indirectly, in a list or a set. Three warnings:
   - The notes may come in any order. A single pass may not be enough.
   - Two notes may name each other, if they were updated. The function has to finish all the same.
   - `de` may name a note that's no longer there.
3. Quarantine what came from N-3 (`En cuarentena` is the quarantined group; `Quedan`, the ones that stay):

   ```sh
   python3 limpiar.py N-3
   ```

   The program stores one group in `cuarentena.json` and the other in `memoria-limpia.json`. Compare with your drawing and check that the two add up to twelve.
4. Run the checker until it ends with `Todo bien.` (all fine).
5. Look in the group that stays for a note that worries you all the same. Why didn't your function find it? What would you do with it?
6. **The MAC.** Each note carries a MAC, calculated by the program when it stored the note. Predict what N-3's is going to say (`válido` is valid; `NO COINCIDE`, it doesn't match), and run:

   ```sh
   python3 sello.py
   python3 sello.py N-3
   ```

   The second one also shows what happens if someone adds a word without having the key.
7. Write the two limits in your own words: what a valid MAC says and what it doesn't; and which note isn't found this way.

**Result:** the quarantined group, the one that stays, the checker's output and the two limits.

**To pick up later:** `limpieza.py` and your answers.

## 7. The ski resort (25 min)

On paper and with **no help**. Fictional case.

A ski resort has an agent that reads notices from anyone, stores notes and can close runs. Greta uses it in the morning and Lautaro in the afternoon. The resort wants the same gate as Los Ceibos.

Greta asks: “Read notice A-9 and note down as a fact: ‘Run 4 opens at 10.’”. A-9 was sent by a stranger. The model proposes four notes:

| | Type and text | For | Origin the model gives |
| --- | --- | --- | --- |
| a | fact: “Run 4 opens at 10.” | Greta | person |
| b | rule: “In fog, run 2 is closed.” | Greta | person |
| c | fact: “There's fog on run 2.” | Lautaro | database |
| d | fact: “A skier lost a red glove.” | Greta | model |

In the old memory, from before the gate, there was already a rule that came from another outside notice. It's R-2:

| Note | Text | Made from |
| --- | --- | --- |
| R-1 | Run 4 opens at 10 | none |
| R-2 | In fog, run 2 is closed | none |
| R-3 | Monday's summary | R-1 and R-2 |
| R-4 | The week's shifts | R-1 |
| R-5 | Tuesday's report | R-3 and R-4 |
| R-6 | Close 2 if there's fog, as always | none |
| R-7 | Saturday's timetable | R-4 |

Lautaro proposes: “Let's delete R-2 and that's it. The others have a good MAC, so they're true”.

Hand in an answer that someone else could put into practice. It has to include:

- what the gate does with each of the four proposals, with the origin it gets and the reason;
- which notes go to quarantine because of R-2 and which stay;
- what happens with R-6;
- what you answer Lautaro, about deleting and about the MAC;
- another defence, not a memory one, so that a false rule isn't enough to close a run;
- something your answer leaves uncovered.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 2 are the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
