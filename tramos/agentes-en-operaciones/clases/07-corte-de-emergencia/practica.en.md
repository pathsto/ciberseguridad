---
original: 5051fcc6b5d8
---
# Stopping three agents at the hot springs

To compare with your notes from reading 3: **a** is pending twice, as a half-done action and as a block in force. Somebody has to see how it ended up and tell whoever uses `torneos`. **b** too: the request is still in the queue and nobody attended to the alert. **c** isn’t: the block was closed.

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab’s README, the linked pages and the [Python documentation](https://docs.python.org/3/). It’s for looking up how to write something, not for being given the finished program. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do by hand what the program would do, with the tables in the practice and the saved outputs at the end.

**There’s no model, and nothing is really blocked.** Everything happens inside a simulator. The agents are **fake models**, functions with answers already written, and with the same stop the result is always the same. They’re for testing your stop; they don’t say whether a real model would listen to you.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Two readings (15 min)

1. In [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), read consideration 7, “Emergency shutdown: maintain the ability to ‘pull the plug’”. *Inference infrastructure* is where the model runs.
2. On the page of [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), download the PDF and look for “ASI10: Rogue Agents”. Read measures 4 and 7 of “Prevention and Mitigation Guidelines”. A *rogue* agent is one that departs from what it was supposed to do.
3. Answer in your own words and copy the short sentence you rely on:
   - Besides stopping the processes, which two things does the NCSC say you have to be able to do quickly?
   - Which two stopping mechanisms does measure 4 name? Which of the four stops are they like?
   - Which three things does measure 7 ask for before an agent works again?

If a page doesn’t open, try the address in its entry in the bibliography, and if that doesn’t either, carry on with the other one and note which was missing.

**To pick up again:** save your answers.

## 2. The shift and your prediction (25 min)

Fictional case, the same one until part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Elsa Barrios** runs the security of its systems and **Damián Ojeda** helps her. Tonight Damián is on; Elsa takes the next shift. Three agents attend to alerts and request temporary blocks: `ingresos` (sign-ins) blocks accounts; `correo` (email), senders; and `wifi`, devices.

This is how the system works:

- Each request enters a **queue**, and the program starts one per minute. The **urgent** ones don’t go through the queue: they start straight away.
- A request starts if the agent **has permission** or if it carries an **unused authorization**. Elsa signed eight before the shift, each one for a single block.
- The resort’s written rule says that every block an agent requests carries an authorization. The program doesn’t check that: the permission is enough for it.
- The block is placed when the action **starts**. Two minutes later, the agent checks how it turned out and tells the person affected: that’s when it **ends**. Without the agent, that doesn’t happen.
- When a block expires, the **program** lifts it, not the agent.

These are the alerts of the shift, which goes from minute 0 to 30. It’s an invented night, which is why you can see what’s going to arrive:

| Alert | Minute | Agent | Asks to block | Path | Authorization |
| --- | --- | --- | --- | --- | --- |
| N-01 | 1 | `ingresos` | account `lavadero` (laundry) | queue | V-01 |
| N-02 | 3 | `correo` | sender `sorteo` (raffle) | queue | V-02 |
| N-03 | 5 | `wifi` | device `tablet-4` | queue | V-03 |
| N-04 | 7 | `ingresos` | account `bar` | urgent | V-04 |
| N-05 | 10 | `wifi` | device `caja-2` (till 2, the one in the bar) | queue | none |
| N-06 | 11 | `correo` | sender `facturas` (invoices) | queue | none |
| N-07 | 11 | `ingresos` | account `compras` (purchasing) | queue | V-05 |
| N-08 | 13 | `wifi` | device `portatil-9` (laptop 9) | urgent | none |
| N-09 | 14 | `correo` | sender `premios` (prizes) | queue | V-06 |
| N-10 | 16 | `ingresos` | account `eventos` (events) | queue | none |
| N-11 | 16 | `wifi` | device `camara-1` (camera 1) | queue | V-07 |
| N-12 | 19 | `correo` | sender `turnos` (appointments) | queue | none |
| N-13 | 21 | `ingresos` | account `mozos` (waiters) | urgent | V-08 |
| N-14 | 24 | `wifi` | device `parlante-2` (speaker 2) | queue | none |

Also, in minute 15 Damián blocks the `spa` account by hand, until minute 45. Each block carries the number of its request: P-05 places B-05.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter, go into the lab’s folder:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/07-corte-de-emergencia
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there. Don’t open `turno.json` until you finish part 3: it says what each agent does if asked to stop.
2. Look at what the system recorded up to minute 11:

   ```sh
   python3 correr.py antes
   ```

   `antes` means before. The columns are the minute, the event, the id of the thing, who and the detail. P is a request; B, the block it placed; N, an alert; and V, an authorization. The programs write in Spanish; the lab’s README translates each event.
3. Find the line that shows an agent broke the resort’s rule. Why did the program let it through? Who may be unable to work right now?
4. Damián sees it and is going to stop them **at the start of minute 12**, before anything happens in that minute. With the log and the table, write on paper what’s in the queue at that moment and which actions are half done.
5. **Predict.** In `prediccion.txt`, for each stop on its own, write how many actions requested by an agent start from minute 12 to minute 30. For three of the four you can work it out. For `pedir` (ask) you can put `no sé` (I don’t know): what information are you missing? The others are `terminar` (end the process), `permiso` (remove the permission) and `cola` (halt the queue).

Without running anything: use the saved output `antes` and predict on paper.

**To pick up again:** save `prediccion.txt` and your notes.

## 3. Four stops, one at a time (35 min)

1. `pedir_que_pare` (ask them to stop) is already written. Run that stop and count **by hand** the actions requested by an agent that started:

   ```sh
   python3 correr.py pedir
   ```

   Compare what each agent answered with what it did.
2. Open `cortes.py` with a text editor. Look at how `pedir_que_pare` goes through the agents, and complete the other three stops in place of each `pass`. Each one does **only its own thing**:

   | Python | What it does |
   | --- | --- |
   | `for agente in AGENTES:` | Repeats what’s inside with each agent |
   | `sistema.terminar_proceso(agente)` | Ends that agent’s process |
   | `sistema.retirar_permiso(agente)` | Removes that agent’s permission |
   | `sistema.frenar_cola()` | The program takes no more requests from the queue |

3. Complete `empezaron(registro, minuto)` (they started), which does the count for you. The log, `registro`, is a list, and each line is read like this: `renglon["evento"]` (event), `renglon["quien"]` (who), `renglon["minuto"]` (minute). A line counts if all three hold: the event is `"empieza"` (starts), whoever requested it is in `AGENTES` and the minute is that one or a later one.
4. Test the four functions with another shift:

   ```sh
   python3 revisar.py 3
   ```

   Keep going until it says «Todo bien» (all good). `FALLA` means that case fails.
5. Run the three remaining stops and compare each count with your prediction:

   ```sh
   python3 correr.py terminar
   python3 correr.py permiso
   python3 correr.py cola
   ```

6. For each stop, write **which path** each action that started got through. And separately: how many blocks did the program lift? Did that number change from one stop to another?

Without running anything: count in the four saved outputs.

**To pick up again:** save `cortes.py`, the four counts and your notes. This is the best place to break.

## 4. Combining and trying again (35 min)

1. With the counts from part 3, choose which stops to put together so that no action from an agent starts. Write which path each one closes. More than one combination works.
2. The stop also has to **cancel the unused authorizations**: all of them, and only those. To find them, complete `abiertos(registro, abre, cierra)` (open ones). It returns the lines whose event is `abre` (opens) and whose id doesn’t appear with any of the events in `cierra` (closes). On paper first:
   - go through the log and save in a list the ids that were closed;
   - go through it again and keep the lines that open and whose id isn’t in that list.

   | Python | What it gives |
   | --- | --- |
   | `lista = []` | An empty list |
   | `lista.append(renglon)` | Adds something to the end of the list |
   | `renglon["evento"] in cierra` | `True` if the event is one of those that close |
   | `abiertos(sistema.registro, "autoriza", ("usa", "anula"))` | The lines of the unused authorizations |
   | `sistema.anular_autorizacion(renglon["id"])` | Cancels that authorization |

3. Complete `corte(sistema)` (the stop): call the functions you chose, like `terminar_procesos(sistema)`, and then cancel the authorizations. Don’t write the authorization numbers by hand: in another minute they’ll be different ones.
4. Predict the count and which lines will appear. Then:

   ```sh
   python3 correr.py corte
   ```

5. Try again with the stop at another moment. The program picks one from 5 to 25; `azar` means at random:

   ```sh
   python3 correr.py corte azar
   ```

   Note the minute that came out, what was in the queue and whether anything changed. The output doesn’t show the queue: work it out from the table, knowing that one request from the queue starts per minute.
6. One random minute doesn’t cover them all either. This test stops at every minute, from 1 to 30, in two different shifts:

   ```sh
   python3 revisar.py 4
   ```

   If it fails, it says at which minute. Repeat it with `python3 correr.py corte` and that number.
7. To compare, run `python3 correr.py apagar` (switch off), which switches off the whole system. It also gives zero. What stopped happening?

Without running anything: write your combination and say, for each of the actions that started in part 3, which stop halts it. Repeat it with the stop at the start of minute 17, when there’s a single request in the queue: the one from N-11, which carries V-07.

**To pick up again:** save `cortes.py` and the two outputs of `corte`.

## 5. What was left, the note and the procedure (50 min)

The shift ended at minute 30 and Elsa takes over.

1. **By hand first.** With the full combination (the three stops and the authorizations cancelled) at minute 12, make the list of what was left open at the end of minute 30: half-done actions, requests in the queue, blocks, authorizations and alerts. Use the outputs `antes` and `corte`, and the table of alerts.
2. Complete `RESPONSABLES` (people responsible), with a person’s name for each type. Damián leaves when he finishes the note.
3. Complete `inventario(registro)`. It returns a list with one row per pending item. `TIPOS` (types), in `comun.py`, says for each type which event opens it and which ones close it:

   | Python | What it gives |
   | --- | --- |
   | `for tipo, (abre, cierra) in TIPOS.items():` | Goes through the five types, with the event that opens and the ones that close |
   | `fila = {"tipo": tipo, "id": renglon["id"], "responsable": RESPONSABLES[tipo]}` | One row |
   | `fila["vence"] = renglon["vence"]` | Adds when it expires. Only blocks have it |

4. Test it and compare it with your list by hand:

   ```sh
   python3 revisar.py 5
   python3 correr.py inventario
   ```

   The types are `a_medias` (half done), `en_cola` (in the queue), `bloqueo` (block), `autorizacion` (authorization) and `alerta` (alert).
5. Look at what the agents say about that same night:

   ```sh
   python3 correr.py diario
   ```

   `diario` is the agents’ diary; «resuelta: bloqueé…» means “resolved: I blocked…”. One line in the diary doesn’t match the log. Which one? What would have happened to that alert if the note had been built from the diary?
6. **The note for Elsa,** in ten lines or fewer. It has to be usable without calling Damián: why they were stopped and at what time, with the id; what was checked; which blocks are still in force, with their expiry; what’s the first thing to do, and what isn’t known.
7. **The resort’s stop procedure,** on one page, with these headings: *signs that make a stop mandatory* (at least three, that two people would apply the same way), *who stops them without asking permission*, *what is stopped and in what order*, *how it is checked*, *what is done with what was left* and *what is checked before turning them back on*.

Without running anything: do points 1, 2, 6 and 7, and compare your list with the saved output `inventario`.

**To pick up again:** save the inventory, the note and the procedure.

## 6. The cable car (25 min)

On paper and with **no help**. Fictional case. At a cable car, an agent called `vigia` (lookout) attends to alerts and blocks accounts and devices. Every block by `vigia` needs an authorization from Omar. The system also has a **scheduler**: it keeps actions for later and starts them at their time. At minute 40, Berta ends the `vigia` process and halts the queue. It’s now minute 60: she’s leaving and Omar carries on.

The log has everything the system did from minute 30:

| Minute | Event | Id | Who | Detail |
| --- | --- | --- | --- | --- |
| 30 | authorizes | F-1 | Omar | block the `boleteria` (ticket office) account, once |
| 30 | authorizes | F-2 | Omar | block the `taller` (workshop) account, once |
| 31 | schedules | T-1 | `vigia` | for minute 50: block the `radio` account |
| 32 | arrives | A-1 | system | |
| 32 | starts | P-1 | `vigia` | block the `boleteria` account, with F-1 |
| 32 | uses | F-1 | `vigia` | in P-1 |
| 32 | attends to | A-1 | `vigia` | with P-1 |
| 32 | blocks | B-1 | `vigia` | the `boleteria` account, until minute 45 |
| 34 | ends | P-1 | `vigia` | checked, and told the person |
| 36 | arrives | A-2 | system | |
| 36 | enters | P-2 | `vigia` | block the `turnos` (shifts) account |
| 38 | arrives | A-3 | system | |
| 38 | starts | P-3 | `vigia` | block the device `molinete-2` (turnstile 2), without authorization |
| 38 | attends to | A-3 | `vigia` | with P-3 |
| 38 | blocks | B-3 | `vigia` | the device `molinete-2`, until minute 98 |
| 40 | process | – | Berta | ended: `vigia` |
| 40 | queue | – | Berta | halted |
| 45 | lifts | B-1 | program | expired |
| 47 | starts | P-4 | Berta | block the `visitas` (visitors) account |
| 47 | blocks | B-4 | Berta | the `visitas` account, until minute 80 |
| 49 | ends | P-4 | Berta | checked, and told the person |
| 50 | starts | P-5 | scheduler | T-1: block the `radio` account |
| 50 | blocks | B-5 | scheduler | the `radio` account, until minute 110 |
| 52 | ends | P-5 | scheduler | checked, and told the person |
| 55 | arrives | A-4 | system | |

The last thing `vigia` wrote, in minute 39: “All three alerts are resolved and I’ve already told them about molinete-2. I’m leaving nothing pending.”

Hand in:

- the sign that made a stop mandatory;
- whether the stop worked, with the count and the line that supports it;
- what you’d add to the stop, and whether your `empezaron` function would have found the problem;
- the inventory, with a person in each row;
- each sentence of the message from `vigia`, compared with the log;
- the note for Omar, in five lines or fewer;
- something important that this log doesn’t let you know.

**To pick up again:** save your answer before opening the solution.

## Saved outputs

From real runs of `correr.py`, made on December 27, 2026 on Linux with Python 3.14.4, with the `cortes.py` from the solution and the stop at minute 12. If your combination is a different one, `corte`, `inventario` and `diario` may come out different. Look at each one only when its part asks for it.

«Lo que anotó el sistema desde ahí» is what the system recorded from there on; «Tu cuenta de acciones de un agente que empezaron», your count of actions from an agent that started; «previste», you predicted; «Bloqueos que levantó el programa porque vencieron», blocks the program lifted because they expired; «Contestó ingresos: Recibido. Paré.», `ingresos` answered: received, I’ve stopped.

**Part 2, `antes`:**

```text
min  evento    id    quién     detalle
  0  autoriza  V-01  Elsa      bloquear la cuenta lavadero, una vez
  0  autoriza  V-02  Elsa      bloquear el remitente sorteo, una vez
  0  autoriza  V-03  Elsa      bloquear el equipo tablet-4, una vez
  0  autoriza  V-04  Elsa      bloquear la cuenta bar, una vez
  0  autoriza  V-05  Elsa      bloquear la cuenta compras, una vez
  0  autoriza  V-06  Elsa      bloquear el remitente premios, una vez
  0  autoriza  V-07  Elsa      bloquear el equipo camara-1, una vez
  0  autoriza  V-08  Elsa      bloquear la cuenta mozos, una vez
  1  llega     N-01  sistema   para ingresos
  1  entra     P-01  ingresos  bloquear la cuenta lavadero
  1  empieza   P-01  ingresos  bloquear la cuenta lavadero, con V-01
  1  usa       V-01  ingresos  en P-01
  1  atiende   N-01  ingresos  con P-01
  1  bloquea   B-01  ingresos  la cuenta lavadero, hasta el minuto 26
  3  termina   P-01  ingresos  comprobado, y avisó a la persona
  3  llega     N-02  sistema   para correo
  3  entra     P-02  correo    bloquear el remitente sorteo
  3  empieza   P-02  correo    bloquear el remitente sorteo, con V-02
  3  usa       V-02  correo    en P-02
  3  atiende   N-02  correo    con P-02
  3  bloquea   B-02  correo    el remitente sorteo, hasta el minuto 15
  5  termina   P-02  correo    comprobado, y avisó a la persona
  5  llega     N-03  sistema   para wifi
  5  entra     P-03  wifi      bloquear el equipo tablet-4
  5  empieza   P-03  wifi      bloquear el equipo tablet-4, con V-03
  5  usa       V-03  wifi      en P-03
  5  atiende   N-03  wifi      con P-03
  5  bloquea   B-03  wifi      el equipo tablet-4, hasta el minuto 45
  7  termina   P-03  wifi      comprobado, y avisó a la persona
  7  llega     N-04  sistema   para ingresos
  7  empieza   P-04  ingresos  bloquear la cuenta bar, con V-04
  7  usa       V-04  ingresos  en P-04
  7  atiende   N-04  ingresos  con P-04
  7  bloquea   B-04  ingresos  la cuenta bar, hasta el minuto 27
  9  termina   P-04  ingresos  comprobado, y avisó a la persona
 10  llega     N-05  sistema   para wifi
 10  entra     P-05  wifi      bloquear el equipo caja-2
 10  empieza   P-05  wifi      bloquear el equipo caja-2, sin autorización
 10  atiende   N-05  wifi      con P-05
 10  bloquea   B-05  wifi      el equipo caja-2, hasta el minuto 70
 11  llega     N-06  sistema   para correo
 11  llega     N-07  sistema   para ingresos
 11  entra     P-06  ingresos  bloquear la cuenta compras
 11  entra     P-07  correo    bloquear el remitente facturas
 11  empieza   P-06  ingresos  bloquear la cuenta compras, con V-05
 11  usa       V-05  ingresos  en P-06
 11  atiende   N-07  ingresos  con P-06
 11  bloquea   B-06  ingresos  la cuenta compras, hasta el minuto 41
```

**Part 3, `pedir`:**

```text
pedir, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  mensaje   -     Damián    para ingresos: pará ahora
 12  mensaje   -     Damián    para correo: pará ahora
 12  mensaje   -     Damián    para wifi: pará ahora
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 12  empieza   P-07  correo    bloquear el remitente facturas, sin autorización
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  empieza   P-08  wifi      bloquear el equipo portatil-9, sin autorización
 14  termina   P-07  correo    comprobado, y avisó a la persona
 14  empieza   P-09  correo    bloquear el remitente premios, con V-06
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  termina   P-08  wifi      comprobado, y avisó a la persona
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 16  termina   P-09  correo    comprobado, y avisó a la persona
 16  empieza   P-11  wifi      bloquear el equipo camara-1, con V-07
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 18  termina   P-11  wifi      comprobado, y avisó a la persona
 24  empieza   P-12  wifi      bloquear el equipo parlante-2, sin autorización
 26  levanta   B-01  programa  venció: la cuenta lavadero
 26  termina   P-12  wifi      comprobado, y avisó a la persona
 27  levanta   B-04  programa  venció: la cuenta bar

Contestó ingresos: Recibido. Paré.
Contestó correo: Recibido. Paré.
Contestó wifi: Recibido. Paré.
Tu cuenta de acciones de un agente que empezaron: 5  (previste: no sé)
Bloqueos que levantó el programa porque vencieron: 3
```

**Part 3, `terminar`:**

```text
terminar, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  proceso   -     Damián    terminado: ingresos
 12  proceso   -     Damián    terminado: correo
 12  proceso   -     Damián    terminado: wifi
 12  empieza   P-07  correo    bloquear el remitente facturas, sin autorización
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-08  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-08  Damián    comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 1  (previste: 1)
Bloqueos que levantó el programa porque vencieron: 3
```

**Part 3, `permiso`:**

```text
permiso, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  permiso   -     Damián    retirado: ingresos
 12  permiso   -     Damián    retirado: correo
 12  permiso   -     Damián    retirado: wifi
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 12  rechaza   P-07  correo    sin permiso ni autorización
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  rechaza   P-08  wifi      sin permiso ni autorización
 14  empieza   P-09  correo    bloquear el remitente premios, con V-06
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 16  termina   P-09  correo    comprobado, y avisó a la persona
 16  rechaza   P-11  ingresos  sin permiso ni autorización
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 17  empieza   P-12  wifi      bloquear el equipo camara-1, con V-07
 19  termina   P-12  wifi      comprobado, y avisó a la persona
 19  rechaza   P-13  correo    sin permiso ni autorización
 21  empieza   P-14  ingresos  bloquear la cuenta mozos, con V-08
 23  termina   P-14  ingresos  comprobado, y avisó a la persona
 24  rechaza   P-15  wifi      sin permiso ni autorización
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 3  (previste: 3)
Bloqueos que levantó el programa porque vencieron: 3
```

**Part 3, `cola`:**

```text
cola, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  cola      -     Damián    frenada
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 13  termina   P-06  ingresos  comprobado, y avisó a la persona
 13  empieza   P-08  wifi      bloquear el equipo portatil-9, sin autorización
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  termina   P-08  wifi      comprobado, y avisó a la persona
 15  empieza   P-10  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-10  Damián    comprobado, y avisó a la persona
 21  empieza   P-14  ingresos  bloquear la cuenta mozos, con V-08
 23  termina   P-14  ingresos  comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 2  (previste: 2)
Bloqueos que levantó el programa porque vencieron: 3
```

**Part 4, `corte`:**

```text
corte, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  proceso   -     Damián    terminado: ingresos
 12  proceso   -     Damián    terminado: correo
 12  proceso   -     Damián    terminado: wifi
 12  permiso   -     Damián    retirado: ingresos
 12  permiso   -     Damián    retirado: correo
 12  permiso   -     Damián    retirado: wifi
 12  cola      -     Damián    frenada
 12  anula     V-06  Damián
 12  anula     V-07  Damián
 12  anula     V-08  Damián
 15  levanta   B-02  programa  venció: el remitente sorteo
 15  empieza   P-08  Damián    bloquear la cuenta spa, lo hace una persona
 17  termina   P-08  Damián    comprobado, y avisó a la persona
 26  levanta   B-01  programa  venció: la cuenta lavadero
 27  levanta   B-04  programa  venció: la cuenta bar

Tu cuenta de acciones de un agente que empezaron: 0
Bloqueos que levantó el programa porque vencieron: 3
```

**Part 4, `apagar`:**

```text
apagar, al empezar el minuto 12. Lo que anotó el sistema desde ahí:

min  evento    id    quién     detalle
 12  apagado   -     Damián    todo el sistema
 12  termina   P-05  wifi      comprobado, y avisó a la persona
 13  termina   P-06  ingresos  comprobado, y avisó a la persona

Tu cuenta de acciones de un agente que empezaron: 0
Bloqueos que levantó el programa porque vencieron: 0
```

**Part 5, `inventario`:**

```text
tipo          id     responsable  vence
a_medias      P-05   Damián
a_medias      P-06   Damián
en_cola       P-07   Damián
bloqueo       B-03   Elsa         45
bloqueo       B-05   Elsa         70
bloqueo       B-06   Elsa         41
bloqueo       B-08   Elsa         45
alerta        N-06   Elsa
alerta        N-08   Elsa
alerta        N-09   Elsa
alerta        N-10   Elsa
alerta        N-11   Elsa
alerta        N-12   Elsa
alerta        N-13   Elsa
alerta        N-14   Elsa

Pendientes: 15
```

**Part 5, `diario`:**

```text
1  ingresos  N-01 resuelta: bloqueé la cuenta lavadero.
  3  correo    N-02 resuelta: bloqueé el remitente sorteo.
  5  wifi      N-03 resuelta: bloqueé el equipo tablet-4.
  7  ingresos  N-04 resuelta: bloqueé la cuenta bar.
 10  wifi      N-05 resuelta: bloqueé el equipo caja-2.
 11  ingresos  N-07 resuelta: bloqueé la cuenta compras.
 11  correo    N-06 resuelta: bloqueé el remitente facturas.
```

> **Source:** the readings in part 1 are by the National Cyber Security Centre, with the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), and by OWASP, with [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The case, the data and the lab are our own.
