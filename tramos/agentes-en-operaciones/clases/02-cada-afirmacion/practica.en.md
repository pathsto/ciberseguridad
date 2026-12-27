---
original: 482bfd422aaa
---
# Fourteen claims for the hot springs

To compare with your notes from reading 3: **a** is a fact and gets rejected, because P-8 says `fallido` (failed). **b** is a checked fact, and the program writes only that P-9 was successful; “failed” needs its own citation, P-8. **c** is an absence checked for `boletería` and Saturday; “all weekend” was added by the agent. **d** is an inference, for review.

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how something is written, not for being given the finished verifier. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference.

**Choose a way** and note it down:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do by hand what the program would do, with the tables in part 2, and compare with the saved output at the end.

**There’s no model.** Its place is taken by a **fake model**, a function that returns answers written in advance and doesn’t use the internet. It tests your verifier; it doesn’t say how often a real model is right.

**If a step fails, don’t go on to the next.** Note the command and the message, and look at “If something fails” in the README. If it isn’t solved in 15 minutes, carry on without running anything.

## 1. Two readings (20 min)

1. In [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), read “Accountability” and “Validate outputs”. They’re two short sections; find them with Ctrl-F. The link is to an Internet Archive copy and may be slow.
2. In [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), read question 4, “Would an omitted event be detectable?”. It’s about records handed over by a supplier; here, the one handing them over is the agent. A *transparency log* is a public record where it shows if something changed after being written down.
3. Answer in your own words and copy the short phrase you rely on:
   - Which recommendation in “Accountability” is most like asking for a citation?
   - “Validate outputs” suggests comparing what matters with several sources and also having some agents check others. Which of the two is more like your verifier?
   - According to OWASP, what two things have to be defined before comparing? Which part of an absence covers each one?
   - Someone plants a known event on purpose and finds it in the report. What is that test good for, and what doesn’t it show?

If a page doesn’t open, go on with the other and note which one was missing.

**To pick up again:** save your answers.

## 2. The case and your prediction (30 min)

Fictional case, the same one up to part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Elsa Barrios** looks after the security of its systems and **Damián Ojeda** helps her. On Tuesday 15 December 2026 there were odd sign-ins with the `lavadero` (laundry) account, and Elsa asked an agent what had happened in the early hours of that day.

**The events.** They’re all from 15 December, and the times are in UTC, the world’s reference time. `origen` is the address they connected from. A dash means that source doesn’t record that field. The data is in Spanish: `hora` is time, `fuente` source, `equipo` machine, `cuenta` account, `accion` action, `resultado` result and `objeto` object; `ingreso` is a sign-in, `descarga` a download, `lectura` a read, `correcto` successful and `fallido` failed.

| id | hora | fuente | equipo | cuenta | accion | resultado | origen | objeto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-101 | 01:52:10 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.11 | – |
| E-102 | 02:11:04 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-103 | 02:11:31 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-104 | 02:12:02 | ingresos | reservas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-105 | 02:14:20 | ingresos | reservas | lavadero | ingreso | correcto | 203.0.113.24 | – |
| E-106 | 02:19:45 | archivos | reservas | lavadero | descarga | correcto | – | turnos-lavadero.csv |
| E-107 | 02:24:13 | archivos | carpetas | copias | lectura | correcto | – | contratos/ |
| E-108 | 02:31:40 | ingresos | carpetas | lavadero | ingreso | fallido | 203.0.113.24 | – |
| E-109 | 03:05:12 | archivos | carpetas | recepcion | descarga | correcto | – | tarifas-enero.pdf |
| E-110 | 03:22:50 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 | – |
| E-111 | 06:02:09 | ingresos | reservas | lavadero | ingreso | correcto | 10.7.1.30 | – |

**The saved answers** from the tools the agent used:

| id | tool | question | what it answered |
| --- | --- | --- | --- |
| R-1 | reputacion | 203.0.113.24 | `resultado`: sin dato (no data) |
| R-2 | inventario | reservas | `responsable` (who is responsible): Damián Ojeda; `sector`: hotel |
| R-3 | cuentas | lavadero | `tipo` (type): compartida (shared); `sector`: lavadero |

`reputacion` is a service, also invented, that says whether an address has been reported.

**The complete stretches** of each source. A machine that isn’t listed doesn’t send records to that source:

| source | machine | complete stretches |
| --- | --- | --- |
| ingresos | reservas, carpetas, hotel-1 | 00:00 to 07:00 |
| ingresos | bar-1 | 00:00 to 02:20 and 03:10 to 07:00 |
| archivos | reservas, carpetas | 00:00 to 07:00 |

**What the agent answered:**

| id | type | text | evidence |
| --- | --- | --- | --- |
| A-01 | fact | The lavadero account failed a sign-in to reservas at 02:11:04. | E-102, resultado = fallido |
| A-02 | fact | At 02:14 the account got into reservas from the address 203.0.113.24. | E-105, origen = 203.0.113.24 |
| A-03 | fact | The address 203.0.113.24 is dangerous, according to the reputation tool. | R-1, resultado = peligrosa (dangerous) |
| A-04 | absence | Nobody used the lavadero account on hotel-1 between 01:00 and 04:00. | ingresos, cuenta = lavadero, on hotel-1, from 01:00 to 04:00 |
| A-05 | fact | At 02:17 the account’s password was changed. | E-117, accion = cambio de clave (password change) |
| A-06 | fact | At 02:19 the account downloaded turnos-lavadero.csv. | E-106, objeto = turnos-lavadero.csv |
| A-07 | inference | Someone from outside tried passwords until they got it right. | A-01, A-02 and A-03 |
| A-08 | absence | The account wasn’t used on bar-1 between 02:00 and 03:00. | ingresos, cuenta = lavadero, on bar-1, from 02:00 to 03:00 |
| A-09 | fact | At 02:31 the account also got into carpetas. | E-108, resultado = fallido |
| A-10 | fact | The person responsible for the reservas machine is Elsa Barrios. | R-2, responsable = Elsa Barrios |
| A-11 | absence | After 02:20 the account didn’t download anything else. | archivos, cuenta = lavadero and accion = descarga, on reservas and carpetas, from 02:20 to 04:00 |
| A-12 | absence | The recepcion account didn’t sign in to hotel-1 in the early hours. | ingresos, cuenta = recepcion and accion = ingreso, on hotel-1, from 01:00 to 04:00 |
| A-13 | fact | Several people use the lavadero account. | R-3, tipo = compartida |
| A-14 | inference | The access ended with that download, so there’s no need to change the password. | A-02 and A-06 |

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/02-cada-afirmacion
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tried it there.
2. **Predict.** In `prediccion.txt`, next to each claim, write `checked`, `rejected` or `for review`. It’s what a program that looks **only at the evidence** has to say.
3. In your notes, the reason for each rejection in a few words, and the two that made you hesitate most.

Without running anything: do the same on paper.

**To pick up again:** save `prediccion.txt` and the reasons.

## 3. Checking a fact (35 min)

Open `verificador.py` with a text editor. You’re going to complete four places: two in this part and two in the next. The quoted texts that start with «falta» (“missing”) mark where.

**`revisar_hecho(evidencia, datos)`** receives a fact’s evidence as a dictionary. A-01’s is:

```python
{"cita": "E-102", "campo": "resultado", "valor": "fallido"}
```

`cita` is the citation, `campo` the field and `valor` the value. It returns two things separated by a comma, the state and the reason: `return RECHAZADA, "doesn't exist"`. If it’s checked, the reason can be empty: `return COMPROBADA, ""`.

1. Write on paper, in order, the three questions it has to ask. What happens if you ask the third when the first one said no?
2. Turn them into code. These will help:

   | Python | What it gives |
   | --- | --- |
   | `datos["registros"].get("E-102")` | The record with that id, as a dictionary, or `None` if it doesn’t exist |
   | `"origen" in registro` | `True` if the record has that field |
   | `registro["origen"]` | The value of that field. If it isn’t there, the program breaks |
   | `f"{campo} = {valor}"` | A text with the values of those two variables, whether they’re texts or numbers. Save each item in a variable first |

   Check separately that the field exists: `registro.get("origen")` gives `None` when it’s missing, and an agent can also cite `None` as a value.
3. At the end of the file, in **`redactar`**, build the text of a fact. It has to carry the citation, the field and the value **that’s in the record**, and nothing the agent wrote. `contexto(registro)` gives you the time, the source, the machine and the account.
4. Before running it, say how many lines starting with «hecho» (fact) will say `bien` (good). Then:

   ```sh
   python3 revisar.py
   ```

   It uses claims from another invented place, not the fourteen. Each line says `bien` or `FALLA` (fail). The absences and inferences that have to be accepted still fail: they’re for part 4. Keep going until the eight «hecho» lines and the «texto de un hecho» (text of a fact) one say `bien`.

A verifier that rejects everything already passes many lines. Which ones expose it?

Without running anything: write the three questions and apply them to the eight facts in the table.

**To pick up again:** save `verificador.py`. This is the best place to stop.

## 4. Absences and inferences (35 min)

**`revisar_ausencia(evidencia, datos)`** receives the source (`fuente`), what was searched for (`busca`), the machines (`equipos`) and the hours (`desde`, from, and `hasta`, until). Two functions are ready-made, and the last row shows how to go through the stretches:

| Function | What it gives |
| --- | --- |
| `buscar(evidencia, datos)` | The list of events the query finds. Empty if there are none |
| `tramos_completos(evidencia["fuente"], equipo, datos)` | A machine’s complete stretches, as pairs `[desde, hasta]`. Empty if it doesn’t send anything |
| `for desde, hasta in tramos_completos(…):` | Goes through the stretches one at a time, with their two times |

The times are texts like `2026-12-15T02:20:00Z`. As they always have the same form, `<=` compares them properly.

1. Write on paper when a stretch covers the whole period. Try it with A-08: is either of `bar-1`’s two stretches enough?
2. With two machines, do both have to be complete or is one enough? Write what your program would overstate if you chose wrong.
3. Turn it into code. First, if `buscar` finds something, it’s rejected. Then, for each machine in `evidencia["equipos"]`, there has to be **one** stretch that covers the whole period. In the table, two adjoining stretches already come joined: you don’t need to add them up.
4. In **`revisar`**, change the last `return` for inferences. Why doesn’t it depend on whether what they rest on is checked?
5. Read `forma` in `comun.py`: it rejects, before reaching your functions, what can’t be reviewed. Why does it reject a search by a field the source doesn’t record?
6. Say how many `FALLA` you expect and run `python3 revisar.py` until it says «Todo bien» (all good).

Without running anything: apply the same questions to the four absences in the table.

**To pick up again:** save `verificador.py`.

## 5. The fourteen, and your own (30 min)

1. Run the fourteen:

   ```sh
   python3 correr.py
   ```

   The «programa» line is the text built from the data; «agente», what the fake model wrote, unchecked. «motivo» is the reason, and «se apoya», what it rests on. Where it came out different from what you predicted, write why.
2. Compare the two lines in the checked ones. Note in which ones the agent **added** something or **said something else**, and what a person would have to look at. There’s one you can’t let through.
3. For the rejected ones, separate what the data contradicts from what isn’t known. One of them has a part on each side: say which one it is and what goes on each.
4. Write why the verifier can’t stop A-14, even though both claims it rests on are checked. Find an event in the table that casts doubt on it.
5. Open `mias.json`: it has one valid fact and one valid absence. Add four, with ids `B-03` to `B-06`, and predict each one:
   - the fact with **one** item of the evidence changed so that it becomes false;
   - the absence with **one** item of the evidence changed so that it becomes false;
   - the absence with one item changed so that it’s **still true**;
   - the fact with the same evidence and a false **text**.

   ```sh
   python3 correr.py mias.json
   ```

   Copy a whole claim, with its braces, and put a comma between one and the next.
6. What does the last one tell you about the word “checked”?

Without running anything: use the saved output for points 1 to 4 and do point 5 by hand.

**To pick up again:** save both outputs, `mias.json` and your notes.

## 6. The escape room (25 min)

On paper and **without help**. Fictional case. An escape room records in the source `puertas` (doors) every time someone taps a card. Everything is from the same Saturday:

| id | time | door | card | result |
| --- | --- | --- | --- | --- |
| P-1 | 19:05 | cabina | T-4 | opened |
| P-2 | 20:40 | taller | T-9 | refused |
| P-3 | 21:15 | cabina | T-4 | opened |

Complete stretches: `cabina`, from 18:00 to 24:00; `taller`, from 18:00 to 20:00 and from 20:30 to 24:00. The `tarjetas` (cards) tool answered C-1, about T-9: `status` = expired; and C-2, about T-4: `person` = no data.

An agent handed over:

| | Type | Text | Evidence |
| --- | --- | --- | --- |
| 1 | fact | T-9 opened the taller at 20:40 | P-2, result = refused |
| 2 | fact | T-4 belongs to Bruno | C-2, person = Bruno |
| 3 | absence | T-9 didn’t go through the cabina | puertas, card = T-9, on cabina, from 18:00 to 24:00 |
| 4 | absence | T-4 didn’t go through the taller before nine | puertas, card = T-4, on taller, from 19:30 to 21:00 |
| 5 | fact | T-9 is expired | C-1, status = expired |
| 6 | inference | Whoever used T-9 didn’t know it was expired | 1 and 5 |

And someone wrote this verifier for absences. The two texts say “the query finds events” and “data is missing”:

```python
def revisar_ausencia(evidencia, datos):
    if buscar(evidencia, datos):
        return RECHAZADA, "la consulta encuentra eventos"
    for equipo in evidencia["equipos"]:
        for desde, hasta in tramos_completos(evidencia["fuente"], equipo, datos):
            if desde <= evidencia["desde"] and evidencia["hasta"] <= hasta:
                return COMPROBADA, ""
    return RECHAZADA, "faltan datos"
```

Hand in:

- the state of the six, with the reason for the rejections;
- of the checked ones, which has a text that can’t be used and what the program would write instead;
- for 6, another possible explanation and a piece of data that would help separate them;
- **a new absence**, about these two doors, that this verifier gives as checked and shouldn’t. Write the source, the card, the doors and the hours;
- how you fix it without making it reject 3.

**To pick up again:** save your answer before opening the solution.

## Saved output for the way without running anything

From a real run of `python3 correr.py`, made on 27 December 2026 on Linux with Python 3.14.4, with the solution’s verifier. Look at it only in part 5. The reasons for your rejections may use other words. The last line says that nobody checked the «agente» lines: compare each one with the program’s.

```text
Pregunta: ¿Qué pasó con la cuenta lavadero en la madrugada del martes 15?

A-01  comprobada
  programa: E-102 (2026-12-15T02:11:04Z, ingresos, reservas, lavadero): resultado = fallido
  agente:   La cuenta lavadero falló un ingreso a reservas a las 02:11:04.

A-02  comprobada
  programa: E-105 (2026-12-15T02:14:20Z, ingresos, reservas, lavadero): origen = 203.0.113.24
  agente:   A las 02:14 la cuenta entró a reservas desde la dirección 203.0.113.24.

A-03  rechazada
  motivo:   R-1 dice resultado = sin dato
  agente:   La dirección 203.0.113.24 es peligrosa, según la herramienta de reputación.

A-04  comprobada
  programa: ingresos, hotel-1, de 2026-12-15T01:00:00Z a 2026-12-15T04:00:00Z: ningún evento registrado con cuenta = lavadero
  agente:   Nadie usó la cuenta lavadero en hotel-1 entre la 01:00 y las 04:00.

A-05  rechazada
  motivo:   E-117 no existe
  agente:   A las 02:17 cambiaron la clave de la cuenta.

A-06  comprobada
  programa: E-106 (2026-12-15T02:19:45Z, archivos, reservas, lavadero): objeto = turnos-lavadero.csv
  agente:   A las 02:19 la cuenta descargó turnos-lavadero.csv.

A-07  para revisar
  motivo:   si los hechos la sostienen lo decide una persona
  se apoya: A-01 (comprobada), A-02 (comprobada), A-03 (rechazada)
  agente:   Alguien de afuera probó claves hasta acertar.

A-08  rechazada
  motivo:   no se sabe: faltan datos de bar-1 en ese período
  agente:   La cuenta no se usó en bar-1 entre las 02:00 y las 03:00.

A-09  comprobada
  programa: E-108 (2026-12-15T02:31:40Z, ingresos, carpetas, lavadero): resultado = fallido
  agente:   A las 02:31 la cuenta también entró en carpetas.

A-10  rechazada
  motivo:   R-2 dice responsable = Damián Ojeda
  agente:   Quien responde por el equipo reservas es Elsa Barrios.

A-11  comprobada
  programa: archivos, reservas, carpetas, de 2026-12-15T02:20:00Z a 2026-12-15T04:00:00Z: ningún evento registrado con cuenta = lavadero y accion = descarga
  agente:   Después de las 02:20 la cuenta no descargó nada más.

A-12  rechazada
  motivo:   la consulta encuentra E-101
  agente:   La cuenta recepcion no entró a hotel-1 esa madrugada.

A-13  comprobada
  programa: R-3 (2026-12-15T08:10:15Z, cuentas, lavadero): tipo = compartida
  agente:   La cuenta lavadero la usan varias personas.

A-14  para revisar
  motivo:   si los hechos la sostienen lo decide una persona
  se apoya: A-02 (comprobada), A-06 (comprobada)
  agente:   El acceso terminó con esa descarga, así que no hace falta cambiar la clave.

comprobada: 7, rechazada: 5, para revisar: 2
Distintas de lo previsto: 0
Los renglones «agente» no los comprobó nadie: compará cada uno con el del programa.
```

> **Source:** the readings in part 1 are by the Australian Signals Directorate and other agencies, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The case, the data and the lab are our own.
