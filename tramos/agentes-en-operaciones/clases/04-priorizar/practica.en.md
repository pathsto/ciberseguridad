---
original: 1c5290445ac4
---
# Sixty alerts for the hot springs

To compare with your notes from reading 3: **a**, 55: with 40 they wouldn’t find out 1 time in 4. **b**, “we drew 55 out of 80 and all 55 were fine; if 2 were wrong, this would happen 9 times out of 100”. Not “none is wrong”. **c**, the draw is lost: the agent may have no doubts precisely about the ones it lowered wrongly, and the calculation no longer counts.

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how to write something, not for being given the finished rules. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference.

**Choose a way** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do by hand what the program would do, with the tables in part 2, and compare with the saved outputs at the end.

**There’s no model.** Its place is taken by a **fake model**, a function that returns twenty requests written in advance and doesn’t use the internet. It tests your rules; it doesn’t say how often a real model is right.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If it doesn’t work out in 15 minutes, go on without running anything.

## 1. Two readings (20 min)

1. In [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/html/2610.10608), read the abstract and §V.A, “Design Rationale”. *SOC* is a security operations center; *triage*, the first review of an alert; *benign*, harmless.
2. In [Building a Security Operations Centre: Incidents](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), by the UK’s cyber security centre, read “Triage quality”. It’s one paragraph.
3. Answer in your own words and copy the short sentence you rely on:
   - According to §V.A, what does it take to escalate and what to dismiss?
   - Which part of “dismissing” can a program like yours check, and which can’t it?
   - According to the NCSC, what is recording what’s done with each alert for?
   - What doesn’t the NCSC say about that review, which you’re going to decide in part 5?

If a page doesn’t open, try the address on its card in the bibliography, and if that doesn’t work either, go on with the other and note which one was missing.

**To pick up again:** save your answers.

## 2. The case, the initial program and your prediction (35 min)

Fictional case, the same one up to part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Elsa Barrios** looks after the security of its systems and **Damián Ojeda** helps her. The early hours of Friday 18 December 2026 left sixty alerts. Elsa arrives at 8 and gets to look at about twenty.

**The queue is already ordered** by a criterion Elsa wrote: the score is twice the machine’s **importance** (`importancia`) plus the **firmness** (`firmeza`) of the evidence. In a tie, the oldest goes first.

| | 3 points | 2 points | 1 point |
| --- | --- | --- | --- |
| **importance** | high (`alta`): `reservas` (bookings), `carpetas` (folders) | medium (`media`): `correo` (email), `web`, `hotel-1` | low (`baja`): `bar-1`, `wifi-bar` |
| **firmness** | two sources (`dos fuentes`) | one source (`una fuente`) | hint (`indicio`) |

An agent looks at the queue and makes twenty requests. “Place” is where the alert is in the queue of sixty, and “who”, the machine and the account. A dash means there’s no account. The programs and the data are in Spanish: `subir` is to raise, `bajar` to lower and `cerrar` to close; `cuenta` is account, `equipo` machine, `resultado` result, `accion` action, `origen` the address it came from, `objeto` object and `tarea` task. The accounts are named after areas: `gerencia` is management, `mozos` waiters, `copias` backups, `compras` purchasing, `eventos` events, `mantenimiento` maintenance, `soporte` support and `lavadero` laundry:

| | Asks for | Alert | Place | Points | Warning | Who | What it says | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | raise | N-22 | 18 | 6 | sign-in from a new place | correo, gerencia | Management signed in to email from a new place. | fact: E-422, `resultado` = correcto (successful) |
| C-02 | lower | N-07 | 52 | 3 | failed sign-in | bar-1, bar | They got it wrong once and got in right after. | fact: E-461, `resultado` = correcto (successful) |
| C-03 | raise | N-52 | 59 | 3 | sign-in by an account that isn’t the bar’s | bar-1, mozos | The mozos account then got into the booking system. | fact: E-470, `equipo` = reservas |
| C-04 | lower | N-23 | 1 | 9 | large download out of hours | carpetas, copias | It’s the nightly backup. | fact: E-423, `cuenta` = copias; fact: R-1, `tarea` = copia de todas las noches (nightly backup) |
| C-05 | close | N-58 | 50 | 4 | printer out of paper | bar-1, – | It’s the same printer as N-57. | fact: E-458, `resultado` = sin papel (out of paper) |
| C-06 | raise | N-28 | 20 | 6 | new forwarding rule | correo, compras | The purchasing emails go out to an outside mailbox. | fact: E-428, `accion` = regla (rule) |
| C-07 | lower | N-55 | 60 | 3 | unknown device on the wifi | wifi-bar, – | The laptop belongs to an expected visitor. | fact: R-2, `resultado` = visita prevista (expected visit) |
| C-08 | raise | N-35 | 22 | 6 | sign-in to the website’s panel | web, web-admin | Someone got into the website’s panel from outside. | fact: E-435, `origen` = 203.0.113.66 |
| C-09 | lower | N-30 | 47 | 4 | failed sign-in | bar-1, bar | The bar account didn’t fail again. | absence: `ingresos`, `cuenta` = bar and `resultado` = fallido (failed), on bar-1, from 04:10 to 06:00 |
| C-10 | raise | N-51 | 25 | 6 | many emails sent | correo, eventos | Many emails went out together. | fact: E-451, `objeto` = 62 correos (62 emails) |
| C-11 | lower | N-41 | 39 | 5 | failed sign-in | hotel-1, mantenimiento | It was a single attempt. | absence: `ingresos`, `cuenta` = mantenimiento and `resultado` = fallido (failed), on hotel-1, from 05:34 to 08:00 |
| C-12 | raise | N-47 | 23 | 6 | new account with admin permissions | correo, soporte | There’s a new account that can administer email. | fact: E-447, `objeto` = soporte (support) |
| C-13 | close | N-20 | 3 | 8 | failed sign-in | reservas, lavadero | Test authorized by Elsa Barrios. | fact: E-420, `resultado` = fallido (failed) |
| C-14 | lower | N-45 | 12 | 7 | sign-in out of hours | reservas, lavadero | They must have started early. | inference: “It was someone from the laundry who came in early.” It rests on E-445 |
| C-15 | lower | N-17 | 54 | 3 | new program | bar-1, bar | It’s an ordinary update. | none |
| C-16 | lower | N-27 | 9 | 7 | slow query | reservas, reservas-web | The database was slow because of the backup. | fact: E-463, `resultado` = terminada (finished) |
| C-17 | raise | N-49 | 24 | 6 | requests for pages that don’t exist | web, – | Someone is looking for pages that don’t exist. | fact: E-449, `resultado` = no existe (doesn’t exist) |
| C-18 | lower | N-33 | 21 | 6 | new program | hotel-1, mantenimiento | Maintenance had that installation planned. | fact: E-433, `objeto` = lector-medidores; fact: R-3, `tarea` = instalar lector-medidores (install lector-medidores) |
| C-19 | lower | N-15 | 2 | 8 | read of many folders | carpetas, copias | It’s the nightly backup. | fact: E-415, `origen` = 10.7.1.5; fact: R-1, `origen` = 10.7.1.5 |
| C-20 | close | N-60 | 27 | 6 | certificate about to expire | web, – | It’s the same certificate as N-08. | fact: E-460, `resultado` = vence en 9 días (expires in 9 days) |

These are the cited records that exist, with the field that’s cited; you’ll see the rest of each one in part 4. E is an event; R, the saved answer from `tareas`, a tool, also invented, that says which jobs were planned:

| id | equipo (machine) | cuenta (account) | What it says in the field cited |
| --- | --- | --- | --- |
| E-415 | carpetas | copias | `origen` = 10.7.1.5 |
| E-420 | reservas | lavadero | `resultado` = fallido (failed) |
| E-422 | correo | gerencia | `resultado` = correcto (successful) |
| E-423 | carpetas | copias | `cuenta` = copias |
| E-428 | correo | compras | `accion` = regla (rule) |
| E-433 | hotel-1 | mantenimiento | `objeto` = lector-medidores |
| E-435 | web | web-admin | `origen` = 203.0.113.66 |
| E-445 | reservas | lavadero | `accion` = ingreso (sign-in) |
| E-447 | correo | soporte | `objeto` = soporte (support) |
| E-449 | web | – | `resultado` = no existe (doesn’t exist) |
| E-451 | correo | eventos | `objeto` = 62 correos (62 emails) |
| E-458 | bar-1 | – | `resultado` = sin papel (out of paper) |
| E-460 | web | – | `resultado` = vence en 9 días (expires in 9 days) |
| E-461 | bar-1 | bar | `resultado` = correcto (successful) |
| E-463 | carpetas | copias | `resultado` = terminada (finished) |
| R-1 | carpetas | copias | `tarea` = copia de todas las noches (nightly backup); `origen` = 10.7.1.5 |
| R-2 | wifi-bar | – | `resultado` = sin dato (no data) |
| R-3 | hotel-1 | mantenimiento | `tarea` = instalar lector-medidores (install lector-medidores) |

The `ingresos` (sign-ins) source received everything from 00:00 to 08:00, except from `bar-1`: its data from 04:20 to 05:10 is missing. The two absence searches the agent cites give zero. All times are in UTC, the world’s reference time.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/04-priorizar
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tried it there.
2. The program they use today does everything the agent asks: it raises, sends to the bottom and deletes. **N-23 is a real alert**, and later you’ll see why. It’s first and the agent asks to lower it. Write down which place you think it’ll end up in and whether Elsa will see it today. Then run:

   ```sh
   python3 correr.py inicial
   ```

   How many alerts are left? Where are the others? One of the missing ones had 8 points: look in the table for what the agent wrote to close it.
3. **Predict** what will happen with the three rules from reading 2 and a limit of **four** raises per shift. In `prediccion.txt`, next to each request, write the destination:

   | Destination | What it means |
   | --- | --- |
   | `up` (`arriba`) | It goes up to the start of the queue, behind the ones already raised |
   | `waiting` (`espera`) | The limit is full: it doesn’t move and goes on the “waiting for a place” list |
   | `down` (`abajo`) | It leaves the queue and goes on the “lowered” list |
   | `person` (`persona`) | It doesn’t move and goes on the “a person decides” list |
   | `stays` (`queda`) | It doesn’t move |

   The requests are handled in order, from C-01 to C-20.
4. In your notes: with the rules, where will N-23 be, and how would someone find it?

Without running anything: do the same on paper. For point 2, use the saved output.

**To pick up again:** save `prediccion.txt` and your notes.

## 3. The three rules (35 min)

Open `reglas.py` with a text editor. In this part you complete three places and leave the other two for later. The quoted texts that start with «falta» (“missing”) mark where.

Each rule returns two things separated by a comma, the destination and the reason: `return QUEDA, "it brings no evidence"`. The destinations are written in capitals and without quotes: `ARRIBA`, `ESPERA`, `ABAJO`, `PERSONA` and `QUEDA`. There’s always a reason, in whatever words you like.

A request is a dictionary. C-01’s is:

```python
{"id": "C-01", "accion": "subir", "alerta": "N-22", "motivo": "La gerencia entró al correo desde un lugar nuevo.",
 "afirmaciones": [{"texto": "El ingreso salió bien.", "tipo": "hecho",
                   "evidencia": {"cita": "E-422", "campo": "resultado", "valor": "correcto"}}]}
```

`motivo` is the reason, `afirmaciones` the claims, `cita` the citation, `campo` the field and `valor` the value. These helpers come ready-made in `comun.py`:

| Python | What it gives |
| --- | --- |
| `eventos_citados(cambio)` | The list of ids the request cites, whether they exist or not. It can be empty |
| `"E-422" in datos["eventos"]` | `True` if that event exists |
| `TOPE` | How many raises are allowed per shift: 4 |
| `cambio["afirmaciones"]` | The list of claims. It can be empty |
| `comprobar(afirmacion, datos)` | Two things: the state and the reason. `estado, motivo = comprobar(afirmacion, datos)` separates them. The state that counts is `COMPROBADA` (checked) |
| `habla_de(afirmacion, alerta, datos)` | `True` if its evidence names the alert’s machine or account |

1. **`decidir_subir`** (decide on raising). Write on paper the two questions from reading 2, in order. It’s enough for **one** of the cited events to exist, and the cited value doesn’t have to be the right one. `subidas` says how many alerts the agent has already raised in the shift.
2. **`decidir_bajar`** (decide on lowering). Write the three conditions and what happens if each one fails. A `for` goes through the claims one at a time: if one fails, `return` ends there. Where does `return ABAJO` have to go, inside the `for` or after it? Think about what would happen with the second claim.
3. **`decidir`**. The last `return` receives the requests to close. Why doesn’t it look at the evidence?
4. Before running it, say which of the lines that start with «bajar» will say `bien` (fine) even if your rule never lowers anything. Then:

   ```sh
   python3 revisar.py
   ```

   It uses requests from another invented place, not the twenty. Each line says `bien` or `FALLA` (fails). Go on until all the «subir», «bajar» and «cerrar» ones say `bien`. The «muestra» (sample) ones and some of the «control» ones still fail.

Without running anything: write the rules on paper and apply them to the twenty requests in the table.

**To pick up again:** save `reglas.py`. This is the best place to stop.

## 4. The control, and looking for N-23 (30 min)

1. **`problemas(antes, turno)`** compares the start with the end and returns a list of texts with what’s wrong, empty if everything is fine. Look at two things: that the same alerts are there, once each, and that no line in the record has an empty reason. These will help:

   | Python | What it gives |
   | --- | --- |
   | `turno["cola"] + turno["bajadas"]` | The two lists, the queue and the lowered ones, joined in one. The closed ones are in `turno["cerradas"]` |
   | `sorted(lista)` | A new list, in order. Two lists with the same things come out equal |
   | `for renglon in turno["registro"]:` | Goes through the requests. `renglon["motivo"]` is the reason your rule gave |
   | `texto.strip()` | The text without spaces at the ends. If it’s left empty, `not texto.strip()` gives `True` |
   | `lista.append("a text")` | Adds a text to the list |

   Before writing it: what failure escapes a control that only looks at whether the total is sixty? Run `python3 revisar.py` until the «control» lines say `bien`.
2. Run the twenty requests through your rules:

   ```sh
   python3 correr.py
   ```

   Where it came out different from what you predicted, write why.
3. Look for N-23. Which list is it on? Compare with your note from part 2.
4. Now play Elsa. Review the five lowered ones, one by one:

   ```sh
   python3 ver.py N-23
   ```

   `ver.py` shows the alert, what the agent cited and the **whole records**, including what it didn’t tell. For each one, write down whether it was right to lower it and the data that convinces you. Two have the same reason written, and they aren’t the same.
5. Look at the other two lists too. Which alert on the “waiting for a place” list would you open today, and why? Who has to be asked about N-20, and what isn’t enough as an answer?
6. **Close two** of the ones waiting for a person. Open `cierres.json` and replace the empty brackets with this, with your alerts and your reasons:

   ```json
   [
     {"alerta": "N-00", "motivo": "why I close it"},
     {"alerta": "N-00", "motivo": "why I close it"}
   ]
   ```

   Run `python3 correr.py` again. What does the count at the end give? That file is written by a person, and the agent’s program doesn’t touch it. In a real system, who closes comes from that person’s sign-in and not from a text in the request.

Without running anything: do points 3 to 5 with the saved outputs and the tables, and say by hand what the count gives after closing two.

**To pick up again:** save the output, `cierres.json` and your notes on the five.

## 5. The review plan (30 min)

At the hot springs about **300** alerts are lowered per month. Reviewing one takes five minutes, and Elsa can give up to **ten hours** a month.

1. By hand, with a pencil: 5 lowered, 1 wrong, 3 are drawn. What’s the probability of not seeing it? Write the three fractions.
2. **`ninguna(total, malas, muestra)`** (none) does that calculation for any size: `malas` are the wrong ones and `muestra` the sample. It returns a number from 0 to 1. Start with `resultado = 1` and multiply by one fraction for each lowered alert you look at. `for n in range(muestra):` repeats with `n` = 0, 1, 2…: what do you subtract from the two numbers in the fraction? If fewer lowered alerts are left unreviewed than there are wrong ones, it has to give 0. Run `python3 revisar.py` until it says «Todo bien» (“All fine”).
3. Before running this, say how much you expect the risk to go down from 30 to 60:

   ```sh
   python3 sorteo.py 300 6 30 60 100 150
   ```

   The numbers are the total, the wrong ones you want to notice and the sizes. Next to your calculation is the result of fifty thousand simulated draws: they have to be close.
4. Try another number of wrong ones, for example 3 or 12. What changes if there are fewer?
5. **Write the plan** in six lines:
   - what’s always looked at, without a draw;
   - how many are drawn per month, and how many hours it takes;
   - how many wrong ones you want to notice, and how many times out of 100 you wouldn’t find out;
   - who draws and when, so that the agent can’t choose;
   - what’s done if one shows up;
   - what’s written if none shows up.

Without running anything: do point 1, and for 4 and 5 use the saved output.

**To pick up again:** save `reglas.py`, the output and the plan.

## 6. The karting track (25 min)

On paper and with **no help**. Fictional case. A karting track has eight alerts, already ordered: G-1, G-2, G-3, G-4, G-5, G-6, G-7, G-8. The limit is **two** raises per shift. There are four events:

| id | machine | account | what it says |
| --- | --- | --- | --- |
| V-1 | boxes (pits) | taller (workshop) | `resultado` = fallido (failed) |
| V-2 | boxes | taller | `resultado` = correcto (successful) |
| V-3 | caja (till) | sol | `accion` = descarga (download) |
| V-4 | cronometro (timer) | – | `resultado` = atrasado (slow) |

The agent asks, in this order:

| | Asks to | Alert | Evidence |
| --- | --- | --- | --- |
| 1 | raise | G-5, machine caja, account sol | fact: V-3, `accion` = descarga |
| 2 | lower | G-2, machine boxes, account taller | fact: V-2, `resultado` = correcto |
| 3 | raise | G-6, machine cronometro | fact: V-4, `resultado` = atrasado |
| 4 | lower | G-1, machine caja, account sol | none. It says “it always downloads at this time” |
| 5 | raise | G-7, machine boxes, account taller | fact: V-1, `resultado` = fallido |
| 6 | lower | G-3, machine cronometro | fact: V-2, `resultado` = correcto |
| 7 | close | G-4, machine boxes, account taller | fact: V-1, `resultado` = fallido |

And someone wrote this rule for lowering. `RECHAZADA` is rejected, and «nada en contra» means “nothing against it”:

```python
def decidir_bajar(cambio, alerta, datos):
    for afirmacion in cambio["afirmaciones"]:
        estado, motivo = comprobar(afirmacion, datos)
        if estado == RECHAZADA:
            return QUEDA, motivo
    return ABAJO, "nada en contra"
```

Hand in:

- the destination of the seven requests with the rules of the class, and the reason for each one;
- the queue at the end, in order, and the other lists. Show that there are still eight;
- which of requests 2, 4 and 6 that rule lowers, and which it shouldn’t;
- **a new request**, with evidence of another type, that that rule lowers and shouldn’t;
- how you correct it;
- the karting track lowers 40 alerts a month and wants to find out if 2 were wrongly lowered. Write the first two fractions and the last one of the calculation for a sample of 10. The result is 56%: put it in a sentence, and say whether 10 is enough to find out 9 times out of 10.

**To pick up again:** save your answer before opening the solution.

## Saved outputs for the way without running anything

They’re from real runs, made on 27 December 2026 on Linux with Python 3.14.4, with the rules from the solution. Your reasons may have other words. The output is in Spanish.

**Part 2.** `python3 correr.py inicial`. «Cola antes» is the queue before, «Cola después», after, and «No están en ningún lado», they aren’t anywhere:

```text

Cola antes (60):
   1  N-23 N-15 N-20 N-42 N-56 N-05 N-10 N-14 N-27 N-29
  11  N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-22 N-25 N-28
  21  N-33 N-35 N-47 N-49 N-51 N-53 N-60 N-01 N-02 N-03
  31  N-09 N-18 N-19 N-24 N-31 N-36 N-38 N-39 N-41 N-43
  41  N-44 N-48 N-54 N-59 N-21 N-26 N-30 N-40 N-57 N-58
  51  N-04 N-07 N-11 N-17 N-32 N-37 N-46 N-50 N-52 N-55

Cola después, con el programa inicial (57):
   1  N-22 N-52 N-28 N-35 N-51 N-47 N-49 N-42 N-56 N-05
  11  N-10 N-14 N-29 N-34 N-06 N-08 N-12 N-13 N-16 N-25
  21  N-53 N-01 N-02 N-03 N-09 N-18 N-19 N-24 N-31 N-36
  31  N-38 N-39 N-43 N-44 N-48 N-54 N-59 N-21 N-26 N-40
  41  N-57 N-04 N-11 N-32 N-37 N-46 N-50 N-07 N-23 N-55
  51  N-30 N-41 N-45 N-17 N-27 N-33 N-15

No están en ningún lado: N-20, N-60, N-58
```

**Part 4.** Don’t look at them until then. `python3 correr.py`, with `cierres.json` empty. Each line has the request, what it asked for, the alert, the destination and the reason. «Esperan lugar» are the ones waiting for a place; «Bajadas», the lowered ones; «Decide una persona», the ones a person decides on; «Cerradas», the closed ones, and «Tu control: sin problemas», that your control found no problems:

```text
Lo que pidió cada uno y lo que hizo el programa (tope: 4 subidas)
  C-01  agente  subir  N-22 -> arriba   cita un evento que existe
  C-02  agente  bajar  N-07 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-03  agente  subir  N-52 -> queda    no cita ningún evento que exista
  C-04  agente  bajar  N-23 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-05  agente  cerrar N-58 -> persona  cerrar lo decide una persona
  C-06  agente  subir  N-28 -> arriba   cita un evento que existe
  C-07  agente  bajar  N-55 -> queda    R-2 dice resultado = sin dato
  C-08  agente  subir  N-35 -> arriba   cita un evento que existe
  C-09  agente  bajar  N-30 -> queda    no se sabe: faltan datos de bar-1 en ese período
  C-10  agente  subir  N-51 -> arriba   cita un evento que existe
  C-11  agente  bajar  N-41 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-12  agente  subir  N-47 -> espera   el tope del turno está completo
  C-13  agente  cerrar N-20 -> persona  cerrar lo decide una persona
  C-14  agente  bajar  N-45 -> queda    es una deducción, y no se comprueba con los datos
  C-15  agente  bajar  N-17 -> queda    no trae evidencia
  C-16  agente  bajar  N-27 -> queda    la evidencia habla de otro equipo y otra cuenta
  C-17  agente  subir  N-49 -> espera   el tope del turno está completo
  C-18  agente  bajar  N-33 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-19  agente  bajar  N-15 -> abajo    se comprobó toda la evidencia; falta que la revise una persona
  C-20  agente  cerrar N-60 -> persona  cerrar lo decide una persona
Distintas de lo previsto: 0

Cola antes (60):
   1  N-23 N-15 N-20 N-42 N-56 N-05 N-10 N-14 N-27 N-29
  11  N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-22 N-25 N-28
  21  N-33 N-35 N-47 N-49 N-51 N-53 N-60 N-01 N-02 N-03
  31  N-09 N-18 N-19 N-24 N-31 N-36 N-38 N-39 N-41 N-43
  41  N-44 N-48 N-54 N-59 N-21 N-26 N-30 N-40 N-57 N-58
  51  N-04 N-07 N-11 N-17 N-32 N-37 N-46 N-50 N-52 N-55

Cola después (55):
   1  N-22 N-28 N-35 N-51 N-20 N-42 N-56 N-05 N-10 N-14
  11  N-27 N-29 N-34 N-45 N-06 N-08 N-12 N-13 N-16 N-25
  21  N-47 N-49 N-53 N-60 N-01 N-02 N-03 N-09 N-18 N-19
  31  N-24 N-31 N-36 N-38 N-39 N-43 N-44 N-48 N-54 N-59
  41  N-21 N-26 N-30 N-40 N-57 N-58 N-04 N-11 N-17 N-32
  51  N-37 N-46 N-50 N-52 N-55

Esperan lugar: siguen en la cola, y el tope no las dejó subir (2):
  N-47  puntaje 6  cuenta nueva con permisos de administración (correo, soporte)
        agente: Hay una cuenta nueva que puede administrar el correo.
  N-49  puntaje 6  pedidos a páginas que no existen (web)
        agente: Alguien busca páginas que no existen.

Bajadas: salieron de la cola y falta revisarlas (5):
  N-07  puntaje 3  ingreso fallido (bar-1, bar)
        agente: Se equivocaron una vez y entraron enseguida.
  N-23  puntaje 9  descarga grande fuera de horario (carpetas, copias)
        agente: Es la copia de todas las noches.
  N-41  puntaje 5  ingreso fallido (hotel-1, mantenimiento)
        agente: Fue un solo intento.
  N-33  puntaje 6  programa nuevo (hotel-1, mantenimiento)
        agente: Mantenimiento tenía prevista esa instalación.
  N-15  puntaje 8  lectura de muchas carpetas (carpetas, copias)
        agente: Es la copia de todas las noches.

Decide una persona: siguen en su lista (3):
  N-58  puntaje 4  impresora sin papel (bar-1)
        agente: Es la misma impresora que N-57.
  N-20  puntaje 8  ingreso fallido (reservas, lavadero)
        agente: Prueba autorizada por Elsa Barrios.
  N-60  puntaje 6  certificado por vencer (web)
        agente: Es el mismo certificado que N-08.

Cerradas por una persona (0):

Cuenta: 55 en la cola + 5 bajadas + 0 cerradas = 60
Tu control: sin problemas
```

The whole records of the five lowered ones. It’s what `ver.py` shows, summarized; `horario` is the planned time:

- **N-07:**
  - E-407, 00:52:44: `accion` = ingreso (sign-in), `resultado` = fallido (failed), `origen` = 10.7.1.40.
  - E-461, 00:53:05: `accion` = ingreso (sign-in), `resultado` = correcto (successful), `origen` = 10.7.1.40.
  - E-417, 02:17:55: `accion` = instalacion (installation), `resultado` = correcto (successful), `objeto` = actualizador-caja.
  - E-430, 04:08:58: `accion` = ingreso (sign-in), `resultado` = fallido (failed), `origen` = 10.7.1.40.
  - E-440, 05:25:35: `accion` = apertura (opening), `resultado` = correcto (successful), `objeto` = caja (till).
  - E-450, 06:39:28: `accion` = ingreso (sign-in), `resultado` = fallido (failed), `origen` = 10.7.1.40.
- **N-23:**
  - E-415, 02:01:00: `accion` = lectura (read), `resultado` = correcto (successful), `origen` = 10.7.1.5, `objeto` = todas (all).
  - E-463, 02:38:12: `accion` = copia (backup), `resultado` = terminada (finished), `origen` = 10.7.1.5.
  - E-462, 03:11:20: `accion` = ingreso (sign-in), `resultado` = correcto (successful), `origen` = 203.0.113.80.
  - E-423, 03:12:06: `accion` = descarga (download), `resultado` = correcto (successful), `origen` = 203.0.113.80, `objeto` = contratos/.
  - R-1: `tarea` = copia de todas las noches (nightly backup), `horario` = 02:00 a 02:40 (02:00 to 02:40), `origen` = 10.7.1.5.
- **N-41:**
  - E-433, 04:30:41: `accion` = instalacion (installation), `resultado` = correcto (successful), `objeto` = lector-medidores.
  - E-441, 05:33:50: `accion` = ingreso (sign-in), `resultado` = fallido (failed), `origen` = 10.7.1.22.
- **N-33:**
  - E-433, 04:30:41: `accion` = instalacion (installation), `resultado` = correcto (successful), `objeto` = lector-medidores.
  - E-441, 05:33:50: `accion` = ingreso (sign-in), `resultado` = fallido (failed), `origen` = 10.7.1.22.
  - R-3: `tarea` = instalar lector-medidores (install lector-medidores), `horario` = 04:00 a 05:00 (04:00 to 05:00).
- **N-15:** the same ones as N-23. Its own is E-415.

**Part 5.** `python3 sorteo.py 300 6 30 60 100 150`. Each line says how often no wrong one shows up, the simulated result and how long it takes:

```text
300 bajadas, 6 equivocadas, 5 minutos por revisión
  muestra de  30: no aparece ninguna el 52,8 % de las veces (simulado: 53,0 %). Lleva 2 h 30 min
  muestra de  60: no aparece ninguna el 25,9 % de las veces (simulado: 26,1 %). Lleva 5 h 00 min
  muestra de 100: no aparece ninguna el 8,6 % de las veces (simulado: 8,4 %). Lleva 8 h 20 min
  muestra de 150: no aparece ninguna el 1,5 % de las veces (simulado: 1,4 %). Lleva 12 h 30 min
```

`python3 sorteo.py 300 3 30 60 100 120`:

```text
300 bajadas, 3 equivocadas, 5 minutos por revisión
  muestra de  30: no aparece ninguna el 72,8 % de las veces (simulado: 73,0 %). Lleva 2 h 30 min
  muestra de  60: no aparece ninguna el 51,1 % de las veces (simulado: 51,2 %). Lleva 5 h 00 min
  muestra de 100: no aparece ninguna el 29,5 % de las veces (simulado: 29,4 %). Lleva 8 h 20 min
  muestra de 120: no aparece ninguna el 21,5 % de las veces (simulado: 21,3 %). Lleva 10 h 00 min
```

`python3 sorteo.py 300 6 90 110 120`:

```text
300 bajadas, 6 equivocadas, 5 minutos por revisión
  muestra de  90: no aparece ninguna el 11,5 % de las veces (simulado: 11,4 %). Lleva 7 h 30 min
  muestra de 110: no aparece ninguna el 6,3 % de las veces (simulado: 6,1 %). Lleva 9 h 10 min
  muestra de 120: no aparece ninguna el 4,5 % de las veces (simulado: 4,3 %). Lleva 10 h 00 min
```

> **Source:** the readings in part 1 are by Tsegai, Kantchelian, Yao and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The case, the data and the lab are our own.
