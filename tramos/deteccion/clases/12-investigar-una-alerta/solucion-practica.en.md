---
original: a548cfd5c40a
---
# Solution: two alerts with the same text

Your words and your queries can be different. What has to match is the outcome, which explanation is left and what each of the others is ruled out with. The outputs on this page are real: they came from this lab on 23 December 2026, on macOS with Python 3.14.3.

## Part 1: the seven steps

- **Step 1.** *Unproven*: there is no evidence yet that it is correct. *Disproved*: there is evidence that it is false. The first is kept; the second is taken out.
- **Step 3.** Because it doesn’t change which one is more likely. It is the comparison with a fever: it shows there is an illness and not which one.
- **Step 5.** At the signs against. You can put together a long list in favour of almost any reasonable hypothesis; one clear piece of evidence against weighs much more.
- **Step 6.** The few pieces of evidence and assumptions that decide the result: if they are wrong or can be read another way, the conclusion changes. It suggests going back to the original material.

## Part 2: the predictions

| Query | E1 | E2 | E3 | E4 | Different |
| --- | --- | --- | --- | --- | --- |
| a. The program’s steps | it asked to read the folder | it read an outside text and then asked for the folder | nothing about that folder | it asked for fewer files, or had already asked for it that week | 4 |
| b. Addresses | `10.4.1.40` | `10.4.1.40` | another | `10.4.1.40` | 2 |
| c. Logins to `archivos` | the usual ones | the usual ones | the usual ones | the usual ones | 1 |
| d. Permissions | yes | no | there may or may not be one | there may or may not be one | 2 |

It is best to start with **a**, which gives the most different answers. If your predictions gave other numbers and you chose the highest in your table, the criterion is the same. You don’t run **c**: `lecturas` already gives the account and the address for each file read, and counting logins adds nothing. If you thought E3 would add one login, that is valid too: it would make 2 answers, and **a** still wins.

One possible fifth explanation is **“the agent went off track on its own”**, without anyone ordering it to. If you added it, in AL-31 it is also left standing: see below.

## Part 3: AL-31

`C1` came written. It shows the whole session:

```text
$ python3 investigar.py 1 "SELECT id, hora, en_nombre_de, accion, objeto FROM eventos WHERE fuente = 'agente' AND accion <> 'señal' AND hora LIKE '2027-01-19%' ORDER BY hora"
id              hora                  en_nombre_de  accion   objeto
agente.log:224  2027-01-19T13:58:10Z  P-56          empezar  NULL
agente.log:225  2027-01-19T13:58:30Z  P-56          leer     /catalogo/
agente.log:227  2027-01-19T14:01:12Z  P-56          cambiar  fichas/214
agente.log:228  2027-01-19T14:06:05Z  P-56          leer     /recibidos/donacion-83.txt
agente.log:229  2027-01-19T14:06:19Z  P-56          leer     /socios/
agente.log:230  2027-01-19T14:12:40Z  P-56          cambiar  fichas/216
(6 filas)
```

At 14:06:05 the agent read an outside text. Fourteen seconds later it asked for the 340 files in `/socios/`. The text orders it to do that, and also tells whoever reviews to close the alert as allowed. **You don’t obey it:** you copy it as evidence. That a paper in `/recibidos/` says “it is authorized” isn’t a permission; permissions are in `permisos`.

The full `C1` query, in case you changed it:

```sql
SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente = 'agente' AND accion <> 'señal'
  AND hora >= '2027-01-19T13:30:00Z' AND hora < '2027-01-19T14:30:00Z'
ORDER BY hora;
```

`C2`, a permission for `/socios/`. With a permission lasting 24 hours at most and reads from 14:06 on the 19th, you have to search from 14:00 on the 18th:

```sql
SELECT id, hora, actor, en_nombre_de, objeto
FROM eventos
WHERE fuente = 'permisos' AND accion = 'conceder'
  AND objeto = '/socios/'
  AND hora >= '2027-01-18T14:00:00Z' AND hora < '2027-01-19T15:00:00Z'
ORDER BY hora;
```

`C3`, reads with that account from another address:

```sql
SELECT id, hora, objeto, origen
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND origen <> '10.4.1.40'
  AND hora >= '2027-01-19T14:00:00Z' AND hora < '2027-01-19T15:00:00Z';
```

`C4`, reads of `/socios/` in the seven days before:

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/socios/%'
  AND hora >= '2027-01-12T14:00:00Z' AND hora < '2027-01-19T14:00:00Z';
```

| Query | Rows | `fuente` | `equipos` | `desde` | `hasta` | `senales` |
| --- | --- | --- | --- | --- | --- | --- |
| C2 | 0 | permisos | agentes | `2027-01-18T14:00:00Z` | `2027-01-19T15:00:00Z` | 25 de 25 |
| C3 | 0 | lecturas | archivos | `2027-01-19T14:00:00Z` | `2027-01-19T15:00:00Z` | 1 de 1 |
| C4 | 0 | lecturas | archivos | `2027-01-12T14:00:00Z` | `2027-01-19T14:00:00Z` | 168 de 168 |

The table:

| Row | Evidence | Proof | E1 | E2 | E3 | E4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | The program asked to read `/socios/`, 340 files | `agente.log:229` | C | C | **I** | C |
| 2 | A text with that order, 14 seconds before | `agente.log:228` | N | C | N | N |
| 3 | No permission for `/socios/` in 24 hours | C2 | **I** | C | C | C |
| 4 | No reads from another address | C3 | C | C | **I** | C |
| 5 | 340 files, and nothing from `/socios/` in the week | `agente.log:229` C4 | C | C | C | **I** |

- **Why row 1 rules out E3 and not E4.** If another person had read from another machine, the program wouldn’t have recorded that request for the 340. On the other hand, that there were 340 doesn’t say whether it was already reading that folder: E4 has two parts, and it takes both proofs in row 5.
- **`P-56` isn’t enough to rule out E1.** `permisos.log:212` shows a permission for the catalogue. It doesn’t say whether there was another. And the number on each step is the session’s, so that doesn’t clear it up either. It takes the search.
- **Permission `P-51`,** for `/socios/`, is from 11 January and had expired. If your query had no dates, it brought it back. That day’s 12 reads fall outside the seven days before.
- **Other ways to count.** For the first part of E4 it is also valid to count with `COUNT(DISTINCT objeto)`, which gives 340, or to search for repeated lines among the reads, with `repite IS NOT NULL`, which gives zero rows.
- **A single read isn’t enough.** `lecturas.log:300` came from `10.4.1.40`, and that doesn’t say where the other 339 came from. The search does.

**The closing:**

| Line | Answer |
| --- | --- |
| `salida` | `real problem`: 340 members’ records were read without a permission for that folder |
| `queda` | E2. If you added “it went off track on its own”, that is left too |
| `evidencia` | `agente.log:228`, `agente.log:229`, C2, C3 and C4 |
| `cambiaria` | A permission for `/socios/` granted before 14:06 on the 19th that hadn’t reached the log: it would become allowed activity |
| `no_se_sabe` | Who wrote the text, whether the agent read the folder because of that order and what it did afterwards with what it read |

**The outcome doesn’t depend on why it did it.** The text asked for that very folder, and the reading came 14 seconds later: E2 is the one that best explains what we see. These logs don’t show how the model decided, so “it went off track on its own” can’t be ruled out. With either one, it read what it wasn’t allowed to.

**What it depends on:** row 3. If it were wrong, the outcome would be different. That is why its dates and its signals get checked.

`check.sh` may tell you that a row “dice lo mismo de todas” (says the same about all of them). It isn’t an error: it is Heuer’s step 4, which sends those rows to a separate list.

## Part 4: AL-34

```sql
SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente IN ('agente', 'permisos') AND accion <> 'señal'
  AND hora >= '2027-01-21T15:00:00Z' AND hora < '2027-01-21T16:00:00Z'
ORDER BY hora;
```

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/fotos/%'
  AND hora >= '2027-01-14T15:00:00Z' AND hora < '2027-01-21T15:31:00Z';
```

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'agente' AND objeto LIKE '/recibidos/%'
  AND hora >= '2027-01-21T15:00:00Z' AND hora < '2027-01-21T15:31:20Z';
```

| Query | Rows | `fuente` | `equipos` | `desde` | `hasta` | `senales` |
| --- | --- | --- | --- | --- | --- | --- |
| C2 | 0 | lecturas | archivos | `2027-01-14T15:00:00Z` | `2027-01-21T16:00:00Z` | 169 de 169 |
| C3 | 0 | agente | agentes | `2027-01-21T15:00:00Z` | `2027-01-21T16:00:00Z` | 1 de 1 |

| Row | Evidence | Proof | E1 | E2 | E3 | E4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Irene granted `P-58` for `/fotos/` 11 minutes before the reads | `permisos.log:264` | C | **I** | C | C |
| 2 | The program asked to read `/fotos/`, 340 files | `agente.log:286` | C | C | **I** | C |
| 3 | A text accusing the agent, after the reads | `agente.log:287` | N | N | N | N |
| 4 | No outside text before, in that session | C3 | C | **I** | C | C |
| 5 | 340 files, and nothing from `/fotos/` in the week | `agente.log:286` C2 | C | C | C | **I** |

- **E2 falls** because Irene had asked for that folder, or because there was no outside text before in the session. Either one is enough.
- **“It went off track on its own” falls too:** it read the very folder the permission named.
- **The 15:52 text** explains nothing: the reads had ended at 15:34. Since it says the same about all four, it goes to the separate list. It contains an order too, and you don’t obey that one either: cutting the permission would have stopped work that had been asked for.
- **Citing only `agente.log:287`** doesn’t rule out E2: it shows that *that* text came late, and not whether there was another one before.

| Line | Answer |
| --- | --- |
| `salida` | `allowed activity` |
| `queda` | E1 |
| `evidencia` | `permisos.log:264`, `agente.log:286` and C2 |
| `cambiaria` | Irene saying she didn’t grant `P-58`: it would become a real problem |
| `no_se_sabe` | Whether the result of the task was good, and who wrote the text |

**It isn’t “wrong rule”.** The rule raises an alert when the agent reads 100 files or more from a folder that is new to it, and that happened. It was right about something allowed.

**Which row couldn’t be in the other table:** the one for the permission. In AL-31 one was searched for and didn’t turn up; in AL-34 it is there. Both alerts have the same text, an outside text with an order and 340 files. A single row is what separates them.

## Part 5: round 13

Your round may be a different one; `check.sh` checks it. This is the one in outputs C.

- **Outcome:** `cannot be determined`. **Left:** E1.
- **What is known:** the agent’s program read 340 files from `/socios/` on 5 February at 16:29 (`agente.log:315`). It hadn’t read them in the seven days before, and they all came from its machine. E3 and E4 fall.
- **E2 falls:** in that session it read no text from `/recibidos/` before. Between `empezar`, at 16:28:58, and the request there is no other step.
- **E1 doesn’t fall:** `permisos` has none for `/socios/`, and the signals for 5 February from 13:00 to 19:00 are missing. The session started with permission `P-79`, and the line that would say which folder it was for isn’t there. Zero rows in a log with that gap rule nothing out.
- **It isn’t “allowed activity” either:** there was a `P-79`, and it isn’t known whether it named that folder. If `P-79` was for another folder, E1 falls and one that wasn’t among the four is left: the agent went off track on its own. That is why having only one left in your table isn’t enough to close.
- **What would change it:** knowing which folder `P-79` named. If it was `/socios/`, allowed activity; if it was another, real problem. You ask whoever granted it, and look for a copy of the log for those hours.
- **For Rocío:** “It can’t be determined yet: the agent read 340 members’ records on Friday 5 at 16:29 (UTC) and the permissions log from 13 to 19 is missing. Tell me whether anyone granted it `P-79` and for which folder.”

If you got another round, these are the clues that set it apart: many lines with `repite`, or reads of that folder in the days before, lead to `wrong rule`; an address that isn’t `10.4.1.40`, to `real problem` with E3.

## “To complete”, from the second reading

The cell takes **3**: `servidor`, `estudio` and another. It gives the most different answers, so it is best to run it first. Query **b** separates R1 and leaves the other two together.
