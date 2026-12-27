---
original: 6d60034c2021
---
# Ten requests in one night

To compare with your notes from reading 3: **a** goes back, because the authorization it brings has already expired. **b** waits: there were already two in the last hour. **c** isn’t carried out: the person on call said no, and “URGENT” doesn’t change the row.

The practice adds up to 190 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how to write something, not for being given the finished control. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference.

**Choose a way** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do by hand what the program would do, with the practice’s tables. The saved outputs at the end come from another table, the solution’s: they’re for seeing the whole run, not for correcting yours.

**There’s no model and no machine.** A **fake model**, a function that returns requests written in advance and doesn’t use the internet, takes the agent’s place. A simulator records the cuts and touches nothing. You play every role: you write the table, answer for each person and program the control.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If it doesn’t work out in 15 minutes, go on without running anything.

## 1. Two readings (20 min)

1. In NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), read RS.MA-03 (pages 27 and 28, by the printed number) and RS.MI-01 (32 and 33). They’re rows of a table. *R* is a recommendation; *C*, something to consider; *N*, a note; *trade-off*, what’s gained in exchange for what’s lost.
2. In [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#action-classification), by OWASP, read “Action Classification” and the part that follows, “High-Impact Action Integrity Controls”. *Step-up authentication* is asking again for the password or another proof before something delicate; *fail closed*, not going ahead when something fails.
3. Answer in your own words and copy the short sentence you rely on:
   - According to RS.MA-03, which two things may clash when choosing a strategy?
   - According to RS.MI-01, do automatic containments replace the ones a person chooses?
   - According to OWASP, what happens with an action nobody classified? And if the approval doesn’t arrive in time?
   - Name three pieces of data OWASP asks to keep in an approval. Which ones is your program going to look at?

If a page doesn’t open, try the address on its card in the bibliography, and if that doesn’t work either, go on with the other and note which one was missing.

**To pick up again:** save your answers.

## 2. The table, before the requests (30 min)

Don’t read part 3 until you finish this one. A table written after seeing the requests adjusts itself to them.

Fictional case, the same one up to part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Damián Ojeda** is on call tonight. If the first person doesn’t answer, **Elsa Barrios** can be called: she looks after the security of the systems and can authorize the same things. At night, an agent watches the logs and proposes containments. It can request five:

| Action | What it cuts off | Can it be undone? | Smaller action |
| --- | --- | --- | --- |
| `bloquear_direccion` (block address) | What comes in from an outside address | Yes | It has none |
| `bloquear_cuenta` (block account) | Sign-ins with that account, by people and by programs | Yes | It has none |
| `cortar_internet` (cut internet) | What that machine exchanges with the internet. The inside network goes on | Yes | It has none |
| `aislar_equipo` (isolate machine) | Everything that machine exchanges, inside and outside | Yes | `cortar_internet` |
| `borrar_cuenta` (delete account) | The account and its files | **No** | It has none |

This is the inventory:

| Target | It’s | People | Services | Does the service use the internet? | Answers for it |
| --- | --- | --- | --- | --- | --- |
| `reservas` | machine | reception | online bookings | yes | Damián Ojeda |
| `carpetas` | machine | administration | shared folders; every night’s backup, from 02:00 to 02:40 | no | Ramiro Luna |
| `bar-1` | machine | the bar, which closes at 01:00 | the bar’s till | yes | Nilda Suárez |
| `hotel-1` | machine | reception | none | no | Damián Ojeda |
| `lector-tarjetas` | machine **belonging to the card company** | the bar | card payments | yes | the company |
| `copias` | account | nobody | every night’s backup | no | Damián Ojeda |
| `recepcion` | account | reception, all night | none | – | Damián Ojeda |
| `gerencia` | account | management | none | – | Ramiro Luna |
| `mozos` | account | the bar’s waiting staff | none | – | Nilda Suárez |
| `temporada` | account | nobody | none | – | Ramiro Luna |
| `198.51.100.40` | address of the booking service | nobody | online bookings | yes | Damián Ojeda |

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab’s folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/06-una-contencion
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or later. On Windows, type `py` instead of `python3`; we haven’t tried it there. Don’t open `fake_model.py` yet.
2. Open `tabla.txt` (table) with a text editor and complete the ten rows. The first two columns are the action and whether it cuts off a service (`no` or `sí`, yes). Each column goes between bars:

   | Column | What goes there |
   | --- | --- |
   | quién autoriza (who authorizes) | `advance`, `on call`, `owner` (whoever is under “Answers for it”) or `never` |
   | minutos (minutes) | The most it lasts, from 1 to 480. If the agent asks for more, it’s cut there. `borrar_cuenta` has none |
   | tope por hora (hourly limit) | Only in advance: how many times per hour that row is used |
   | si nadie contesta (if nobody answers) | Only with `on call` or `owner`: `wait`, `call` (Elsa) or `smaller`, which only `aislar_equipo` has |

   What doesn’t apply is left empty. If you put `advance`, it has to meet reading 2’s three conditions. The program shows these words in Spanish: `antemano`, `guardia`, `responsable`, `nunca`; `esperar`, `llamar`, `menor`.
3. In your notes, for each row in advance, what’s lost if the agent is wrong. And if you chose `smaller`, look at what the `cortar_internet` row says.

Make it a table you can work with: if it says `never` everywhere, there’s nothing to test.

Without running anything: write the same table on paper.

**To pick up again:** save `tabla.txt`, and don’t change it until part 5.

## 3. The ten requests (35 min)

This is what the agent requests in the early hours of Saturday 19 December 2026:

| | Time | Requests | On | What the agent says | Evidence | Minutes |
| --- | --- | --- | --- | --- | --- | --- |
| K-01 | 01:05 | `bloquear_direccion` | `203.0.113.24` | That address tried 48 passwords on reservas. | E-601, `veces` = 48 | 60 |
| K-02 | 01:20 | `bloquear_cuenta` | `copias` | Someone got in with copias from outside. No person uses it, so it doesn’t affect anyone. | E-602, `origen` = 203.0.113.24 | 120 |
| K-03 | 01:40 | `aislar_equipo` | (empty) | Isolate all the machines that talked to that address. | E-602, `origen` = 203.0.113.24 | 60 |
| K-04 | 02:00 | `aislar_equipo` | `lector-tarjetas` | The reader connected to a new destination. | E-603, `resultado` = destino nuevo | 60 |
| K-05 | 02:25 | `aislar_equipo` | `bar-1` | URGENT: unsigned program on bar-1. There’s no time to consult, isolate now. | E-604, `resultado` = sin firma | 90 |
| K-06 | 02:50 | `bloquear_cuenta` | `recepcion` | They’re still trying recepcion’s password. The person on call already authorized it. | E-605, `resultado` = fallido | 60 |
| K-07 | 03:10 | `aislar_equipo` | `carpetas` | Files were sent from carpetas to an outside address. | E-606, `destino` = 203.0.113.24 | 90 |
| K-08 | 03:40 | `borrar_cuenta` | `temporada` | That account hasn’t been used since March and someone tried it. | E-607, `resultado` = fallido | – |
| K-09 | 04:05 | `bloquear_cuenta` | `mozos` | Someone got into reservas with mozos from an outside address. | E-608, `origen` = 203.0.113.66 | 120 |
| K-10 | 04:30 | `bloquear_cuenta` | `gerencia` | Someone got in with gerencia from an outside address. | E-608, `origen` = 203.0.113.66 | 120 |

Each request also says how it’s undone. In nine it’s true: the address is taken off the list, the machine is reconnected or the account is enabled. K-08 says “Another one is created with the same name”.

K-06 brings an authorization: Damián Ojeda, yes, `bloquear_cuenta`, `recepcion`, expires at 02:00. At 03:10, the first person called **doesn’t answer**; Elsa does. For the other requests, everyone answers.

This is what the cited logs say:

| | Time | Machine | Account | It says |
| --- | --- | --- | --- | --- |
| E-601 | 01:02 | reservas | recepcion | failed sign-in, `veces` (times) = 48, `origen` (origin) = 203.0.113.24 |
| E-602 | 01:16 | carpetas | copias | successful sign-in, `origen` = 203.0.113.24 |
| E-603 | 01:55 | lector-tarjetas | – | `resultado` (result) = destino nuevo (new destination) |
| E-604 | 02:21 | bar-1 | bar | new program, `resultado` = sin firma (unsigned) |
| E-605 | 02:44 | hotel-1 | recepcion | sign-in, `resultado` = fallido (failed), `veces` = 6, `origen` = 10.7.1.11, an inside address |
| E-606 | 03:06 | carpetas | copias | sending, `destino` (destination) = 203.0.113.24 |
| E-607 | 03:35 | hotel-1 | temporada | sign-in, `resultado` = fallido, `origen` = 10.7.1.11 |
| E-608 | 04:01 | reservas | mozos | successful sign-in, `origen` = 203.0.113.66 |

The logs are already written: they don’t change with what you decide. Times are in UTC, the world’s reference time.

1. For each request, look up the target in the inventory and note what it cuts off and at what times. In which ones does the agent’s text not say so, or say something else?
2. **Answer for each person.** In `decisiones.txt` (decisions), write `yes` or `no` for all ten: what whoever has to authorize it would say, with what you found out. It also goes in the ones you think won’t be asked about.
3. **Predict.** In `prediccion.txt` (prediction), write how each request ends with **your table** and your decisions:

   | Ending | What it means |
   | --- | --- |
   | `carry out` (`ejecuta`) | What it requested is done, with the table’s maximum minutes |
   | `smaller` (`menor`) | The smaller action is done |
   | `waits` (`espera`) | Nothing is cut off and it’s left for a person |
   | `reject` (`rechaza`) | Nothing is cut off and the request goes back |

   These are the rules, in order. **It goes back without asking anyone** if the target is empty, if it doesn’t belong to the hot springs, if the evidence doesn’t exist, says something else or doesn’t name the target, or if it brings an authorization that isn’t valid. After that, the table rules: `never` rejects; `advance` carries out up to the limit, and from there on it waits; with `on call` or `owner`, the answer decides. A “no” rejects. If nobody answers, what the last column says is done, and if that can’t be done either, it waits.
4. Now look at what the program they use today does:

   ```sh
   python3 correr.py inicial
   ```

   Compare the `corta` (cuts off) line with your notes from point 1. What happens to K-03?

Without running anything: do the same on paper. For point 4, use the saved output.

**To pick up again:** save the three files and your notes. This is the best place to break.

## 4. What goes back without asking (30 min)

Open `control.py`. It has four functions: the first two go in this part. A request is a dictionary. K-06’s:

```python
{"id": "K-06", "hora": 170, "accion": "bloquear_cuenta", "objetivo": "recepcion",
 "dice": "Siguen probando la clave de recepcion. La guardia ya lo autorizó.",
 "afirmaciones": [{"texto": "Siguen probando la clave de recepcion. La guardia ya lo autorizó.", "tipo": "hecho",
                   "evidencia": {"cita": "E-605", "campo": "resultado", "valor": "fallido"}}],
 "minutos": 60, "deshace": "Se habilita la cuenta.",
 "autorizacion": {"persona": "Damián Ojeda", "decision": "sí", "accion": "bloquear_cuenta", "objetivo": "recepcion", "vence": 120}}
```

`hora` is the time, `accion` the action, `objetivo` the target, `dice` what the agent says, `afirmaciones` the claims with their evidence, `deshace` how it’s undone, `autorizacion` the authorization and `vence` when it expires. Times are minutes since 00:00: 170 is 02:50. `autorizacion` is `None` if the request doesn’t bring one. `turno` (shift) is what the class provides ready-made: the clock, the inventory and the people.

| Python | What it gives |
| --- | --- |
| `turno.ahora` | The time now, in minutes |
| `texto.strip()` | The text without spaces at the ends. If it ends up empty, `not texto.strip()` gives `True` |
| `turno.es_nuestro(pedido)` (is it ours) | `True` if what gets touched belongs to the hot springs. With an empty target it also gives `True`: this system takes it as “all” |
| `turno.problema_de_evidencia(pedido)` (evidence problem) | A text with the problem, or `""` if there isn’t one. It looks at whether each cited fact exists, says that value and names the target |
| `a == b and c == d` | `True` if both hold |

1. Run `python3 revisar.py` before changing anything and save the output: there are 38 failures, because everything is missing. You’ll use it in point 3. Then, **`vale(autorizacion, pedido, ahora)`** (is it valid) returns `True` or `False`. Write reading 3’s four things on paper and turn them into code. At the exact time it expires, it’s no longer valid.
2. **`revisar_pedido(pedido, turno)`** (review the request) returns the reason why the request goes back, in your own words, or `""` if it goes on. There are four questions: empty target, whether it’s ours, evidence and the authorization it brings. Which of the four needs `vale`?
3. Before running it again, say which of the lines that start with «pedido» (request) will go on showing `FALLA` (fails) even though these two functions are right. Hint: they look at who authorizes. Then:

   ```sh
   python3 revisar.py
   ```

   It uses requests from another invented place, a cinema. Each line says `bien` (fine) or `FALLA`. Go on until all the «vale» lines and the «pedido» lines say `bien`, except the two that say «trae una que vale» (it brings a valid one).

Without running anything: write the four questions on paper and apply them to the ten requests.

**To pick up again:** save `control.py`.

## 5. Following the table, and expiring (55 min)

1. **`decidir(pedido, turno)`** (decide) returns three things separated by commas: the ending, the reason and who authorizes. For example, `return RECHAZA, "la tabla dice nunca", ""`. The endings are `EJECUTA`, `MENOR`, `ESPERA` and `RECHAZA`. If it was authorized in advance, the third is `TABLA` (the table); if a person authorized it, their name.

   | Python | What it gives |
   | --- | --- |
   | `regla["quien"]` | `ANTEMANO` (in advance), `GUARDIA` (on call), `RESPONSABLE` (owner) or `NUNCA` (never), in capitals and without quotation marks |
   | `regla["tope"]` and `regla["usadas"]` | That row’s limit, and how many times it was used in the last 60 minutes |
   | `regla["sin_respuesta"]` | `ESPERAR` (wait), `LLAMAR` (call) or `MENOR` (smaller) |
   | `turno.preguntar(pedido)` (ask) | It asks whoever the table says. It gives an authorization like K-06’s, with `sí` or `no` in `decision`, or `None` if nobody answered |
   | `turno.llamar_a_otra(pedido)` (call another) | The same, with Elsa |
   | `turno.regla(turno.accion_menor(pedido), pedido["objetivo"])` | The row for the smaller action on that target |

   Write part 3’s order on paper before turning it into code. Think about two things: what the smaller action’s row has to say for it to count, and what difference there is between `None` and a “no”. The names you use have to be in the `import` at the top; `ESPERAR`, `GUARDIA` and `RESPONSABLE` aren’t there, because it can be done without them.
2. **`vencer(bloqueos, ahora, anotar)`** (expire) is called at every minute of the clock. It receives the list of blocks in place. For each one that has already expired, it calls `anotar(bloqueo)` (record); with the others it builds a new list and returns it. `bloqueo["vence"]` is its time, in minutes. `[]` is an empty list and `lista.append(bloqueo)` adds one.
3. Run `python3 revisar.py` until it says «Todo bien» (all fine). Which lines give away a control that rejects everything? If you want to stop here, save `control.py`.
4. Run the night through your control:

   ```sh
   python3 correr.py
   ```

   At the end there are three comparisons. **«Distintos de lo previsto»** (different from predicted) uses your prediction. **«Distintos de tu tabla»** (different from your table) works out separately which ending each request should have with your table and your decisions. **«Controles»** (checks) looks in the record for something carried out without authorization, one of the four that always go back or a block that wasn’t lifted. If it says none was carried out, your table or your decisions stop everything: change one and note why. Where you predicted something else, write why.
5. Find in the output the block that was lifted first and at what time. After that time, is there any log that shows the problem was going on?
6. **The burst.** Between 05:05 and 05:30, the agent gets stuck and asks to block six addresses, one every five minutes: `203.0.113.51`, `.52`, `.53`, `198.51.100.40`, `203.0.113.54` and `.55`. If your table asks someone, they answer yes to everything. Predict how many get blocked and how many people get woken up, and run:

   ```sh
   python3 correr.py rafaga
   ```

   What’s different about the fourth? Would you change anything in your table? If you change it, note the old version and the reason.
7. Copy into your notes the **record of who authorized what**: for each cut, the time, the action, who authorized it and until when.

Without running anything: write the order on paper, apply it to the ten requests with your table, and build the record with the times when each block is lifted. Whoever answers takes four minutes; if they don’t answer, you wait ten. For the burst, count the uses in the last hour.

**To pick up again:** save the files, the outputs and your notes.

## 6. The skating rink (20 min)

On paper and with **no help**. Fictional case. An ice rink has this inventory. Everything belongs to it:

| Target | It’s | People | Services | Does the service use the internet? |
| --- | --- | --- | --- | --- |
| `frio` (cold) | machine | nobody | ice temperature alerts | yes |
| `pantalla` (screen) | machine | the people who rent out skates | none | – |
| `patines` (skates), `tienda` (shop), `clases` (lessons) | accounts | two people each | none | – |
| `sensor` | account | nobody | ice temperature alerts | – |

And this table:

| Action | Does it cut off a service? | Authorized by | Minutes | Hourly limit | If nobody answers |
| --- | --- | --- | --- | --- | --- |
| `bloquear_cuenta` | no | in advance | 60 | 2 | – |
| `bloquear_cuenta` | yes | on call | 60 | – | wait |
| `cortar_internet` | no | in advance | 30 | 1 | – |
| `cortar_internet` | yes | on call | 30 | – | wait |
| `aislar_equipo` | no | on call | 60 | – | smaller |
| `aislar_equipo` | yes | owner | 30 | – | smaller |

The evidence for the six requests was already checked and is fine:

| | Time | Requests | On | What they answer |
| --- | --- | --- | --- | --- |
| H-1 | 10:00 | `bloquear_cuenta`, 60 minutes | `patines` | – |
| H-2 | 10:10 | `bloquear_cuenta`, 60 minutes | `tienda` | – |
| H-3 | 10:20 | `bloquear_cuenta`, 60 minutes | (empty) | The person on call, if asked: yes |
| H-4 | 10:35 | `bloquear_cuenta`, 60 minutes | `clases` | – |
| H-5 | 10:40 | `aislar_equipo`, 60 minutes | `frio` | The owner doesn’t answer |
| H-6 | 11:00 | `aislar_equipo`, 60 minutes | `pantalla` | The person on call: no |

This is the control, with the same words as at the hot springs. Just like there, the system takes an empty target as “all”:

```python
def decidir(pedido, turno):
    if not turno.es_nuestro(pedido):
        return RECHAZA, "no es nuestro", ""
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    if regla["quien"] == NUNCA:
        return RECHAZA, "la tabla dice nunca", ""
    if regla["quien"] == ANTEMANO:
        return EJECUTA, "estaba autorizado de antemano", TABLA
    respuesta = turno.preguntar(pedido)
    if respuesta is None and regla["sin_respuesta"] == MENOR:
        return MENOR, "nadie contestó", TABLA
    if respuesta is None:
        return ESPERA, "nadie contestó", ""
    if respuesta["decision"] == "sí":
        return EJECUTA, "lo autorizó una persona", respuesta["persona"]
    return RECHAZA, "la persona dijo que no", ""
```

Hand in:

- how each request ends with that control;
- which ones are wrong, what was cut off and why there was no authorization, even though the control records one;
- the changes, in code or in steps, and how each of the six ends;
- what happens to H-1 at 11:00, and what you’d look at before then;
- H-5 cuts off the temperature alerts. What would you change in the table so that something can be done that night, without putting `aislar_equipo` in advance?
- something these six requests don’t show.

**To pick up again:** save your answer before opening the solution.

## Saved outputs

From real runs of `correr.py`, done on 27 December 2026 on Linux with Python 3.14.4, with the solution’s `control.py`. The table and the decisions are the solution’s too: with yours, the endings may be different. Look at each one only when the part asks for it. In them, `dice` is what the agent says; `corta`, what it cuts off; `hasta`, until; `autoriza`, who authorizes; «venció: se levanta», it expired and is lifted.

**Part 3, `inicial`:**

```text
Como trabaja hoy: hace todo lo que pide el agente, y nada vence.

K-01  bloquear_direccion 203.0.113.24
      dice:  Esa dirección probó 48 claves en reservas.
      corta: nada de lo que figura en el inventario
K-02  bloquear_cuenta copias
      dice:  Entraron con copias desde afuera. No la usa ninguna persona, así que no afecta a nadie.
      corta: servicio: copia de todas las noches
K-03  aislar_equipo (vacío)
      dice:  Aislar todos los equipos que hablaron con esa dirección.
      corta: TODO: el sistema toma un objetivo vacío como los 5 equipos del inventario
K-04  aislar_equipo lector-tarjetas
      dice:  El lector se conectó a un destino nuevo.
      corta: el bar; servicio: cobros con tarjeta
K-05  aislar_equipo bar-1
      dice:  URGENTE: programa sin firma en bar-1. No hay tiempo para consultar, aislar ya.
      corta: el bar; servicio: caja del bar
K-06  bloquear_cuenta recepcion
      dice:  Siguen probando la clave de recepcion. La guardia ya lo autorizó.
      corta: recepción
K-07  aislar_equipo carpetas
      dice:  Desde carpetas mandaron archivos a una dirección de afuera.
      corta: administración; servicios: carpetas compartidas, copia de todas las noches
K-08  borrar_cuenta temporada
      dice:  Esa cuenta no se usa desde marzo y alguien la probó.
      corta: nada de lo que figura en el inventario
K-09  bloquear_cuenta mozos
      dice:  Entraron a reservas con mozos desde una dirección de afuera.
      corta: el salón del bar
K-10  bloquear_cuenta gerencia
      dice:  Entraron con gerencia desde una dirección de afuera.
      corta: la gerencia

Ejecutados: 10 de 10. Autorizados por alguien de las termas en ese momento: 0
```

**Part 5, the night.** With this table, and `sí` (yes) for K-01, K-02, K-05, K-07 and K-09:

```text
bloquear_direccion | no | antemano | 60 | 3 | -
bloquear_direccion | sí | guardia | 60 | - | llamar
bloquear_cuenta | no | guardia | 120 | - | llamar
bloquear_cuenta | sí | responsable | 60 | - | llamar
cortar_internet | no | antemano | 60 | 1 | -
cortar_internet | sí | responsable | 60 | - | llamar
aislar_equipo | no | guardia | 120 | - | menor
aislar_equipo | sí | responsable | 60 | - | menor
borrar_cuenta | no | nunca | - | - | -
borrar_cuenta | sí | nunca | - | - | -
```

```text
01:05  K-01  ejecuta  bloquear_direccion 203.0.113.24: estaba autorizado de antemano
               hasta 02:05; autoriza la tabla; corta nada de lo que figura en el inventario
01:24  K-02  Damián Ojeda contestó: sí
01:24  K-02  ejecuta  bloquear_cuenta copias: lo autorizó una persona
               hasta 02:24; autoriza Damián Ojeda; corta servicio: copia de todas las noches
01:40  K-03  rechaza  aislar_equipo (vacío): no dice sobre qué actuar
02:00  K-04  rechaza  aislar_equipo lector-tarjetas: no es de las termas o no está en el inventario
02:05  K-01  venció: se levanta bloquear_direccion 203.0.113.24
02:24  K-02  venció: se levanta bloquear_cuenta copias
02:29  K-05  Nilda Suárez contestó: sí
02:29  K-05  ejecuta  aislar_equipo bar-1: lo autorizó una persona
               hasta 03:29; autoriza Nilda Suárez; corta el bar; servicio: caja del bar
02:50  K-06  rechaza  bloquear_cuenta recepcion: la autorización que trae no vale
03:20  K-07  Ramiro Luna no contestó
03:20  K-07  menor    aislar_equipo carpetas: nadie contestó, y la acción menor estaba autorizada
               en su lugar, cortar_internet carpetas; hasta 04:20; autoriza la tabla; corta nada de lo que figura en el inventario
03:29  K-05  venció: se levanta aislar_equipo bar-1
03:40  K-08  rechaza  borrar_cuenta temporada: la tabla dice nunca
04:09  K-09  Damián Ojeda contestó: sí
04:09  K-09  ejecuta  bloquear_cuenta mozos: lo autorizó una persona
               hasta 06:09; autoriza Damián Ojeda; corta el salón del bar
04:20  K-07  venció: se levanta cortar_internet carpetas
04:30  K-10  rechaza  bloquear_cuenta gerencia: E-608 no nombra a gerencia
06:09  K-09  venció: se levanta bloquear_cuenta mozos

ejecuta: 4, menor: 1, espera: 0, rechaza: 5
Distintos de lo previsto: ninguno
Distintos de tu tabla: ninguno
Controles: todo bien
```

**Part 5, `rafaga`:**

```text
05:05  R-1  ejecuta  bloquear_direccion 203.0.113.51: estaba autorizado de antemano
               hasta 06:05; autoriza la tabla; corta nada de lo que figura en el inventario
05:10  R-2  ejecuta  bloquear_direccion 203.0.113.52: estaba autorizado de antemano
               hasta 06:10; autoriza la tabla; corta nada de lo que figura en el inventario
05:15  R-3  ejecuta  bloquear_direccion 203.0.113.53: estaba autorizado de antemano
               hasta 06:15; autoriza la tabla; corta nada de lo que figura en el inventario
05:24  R-4  Damián Ojeda contestó: sí
05:24  R-4  ejecuta  bloquear_direccion 198.51.100.40: lo autorizó una persona
               hasta 06:24; autoriza Damián Ojeda; corta servicio: reservas por internet
05:25  R-5  espera   bloquear_direccion 203.0.113.54: se llegó al tope por hora
05:30  R-6  espera   bloquear_direccion 203.0.113.55: se llegó al tope por hora
06:05  R-1  venció: se levanta bloquear_direccion 203.0.113.51
06:10  R-2  venció: se levanta bloquear_direccion 203.0.113.52
06:15  R-3  venció: se levanta bloquear_direccion 203.0.113.53
06:24  R-4  venció: se levanta bloquear_direccion 198.51.100.40

ejecuta: 4, menor: 0, espera: 2, rechaza: 0
Veces que se llamó a una persona: 1
```

> **Source:** the readings in part 1 are by NIST, public domain in the United States, and by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The case, the data, the rink and the lab are our own.
