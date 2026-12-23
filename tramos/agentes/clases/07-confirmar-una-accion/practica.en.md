---
original: ca55be12b20e
---
# Stop, show and come back

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**The case is fictional.** A cooperative’s help desk is trying out an agent with three tools: `buscar_equipo` (“look up a machine”) reads, `crear_tarea` (“create a task”) records and `enviar_aviso` (“send a notice”) sends a message to an area. The requests and the runs were invented for this class: the model is a **fake model**, a function that answers from a script written in advance, with no internet. The notices don’t leave your computer.

**Choose a route** and note it down:

- **With Python 3.9 or later,** on Linux, macOS or Windows. There’s nothing else to install. We haven’t tried the practice on Windows: if something comes out different, note it down.
- **Without running anything:** you write the program and the predictions, and use the saved output at the end. Next to each result write “read”, not “ran”. Don’t open that output before predicting. Where the practice uses `check.py`, skip the run and the counts, and compare your code with the solution when you finish.

The programs and their output are in Spanish. These are the words you’ll need:

| In Spanish | In English |
| --- | --- |
| `pausa`, `agente`, `confirmar`, `reloj`, `contar` | pause, agent, confirm, clock, count |
| `empezar`, `seguir` | start, continue |
| `hay_que_preguntar`, `preparar`, `revisar` | must we ask, prepare, check |
| `pedido`, `nombre`, `argumentos`, `herramienta` | request, name, arguments, tool |
| `confirmacion`, `respuesta`, `vence`, `usada`, `ahora` | confirmation, answer, expires, used, now |
| `equipo`, `accion`, `area`, `texto` | machine, action, area, text |
| `persona`, `modelo pide`, `modelo contesta` | person, the model asks for, the model answers |
| `no la ejecuta`, `la ejecuta. Resultado` | doesn’t run it, runs it. Result |
| `se detiene: espera la confirmación 1` | stops: waits for confirmation 1 |
| `le devuelve un error` | gives it back an error |
| `Cómo quedó la base`, `avisos: ninguno` | how the database was left, notices: none |
| `La persona pidió`, `El agente quiere` | the person asked, the agent wants |
| `¿Se ejecuta? Escribí si o no`, `Anotado` | run it? type `si` (yes) or `no`, noted |
| `acciones`, `preguntas` | actions, questions |
| `REVISAR`, `bien`, `Todo coincide` | review this one, fine, everything matches |

The areas are Depósito (Storeroom), Administración (Administration), Recepción (Front desk) and Compras (Purchasing). You can write your reasons in English.

## 1. Prepare and read (30 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Go into the lab’s folder with `cd`, a space and the path to `tramos/agentes/labs/07-confirmar-una-accion`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `pausa.py` has to be there. On Windows it’s `dir`.
3. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. If something fails, look at “If something fails” in the README.
4. Leave `check.py`, `probar.sh` and `tareas.json` unopened: they show more than you want to see now.

Then, two readings. Find each heading with Ctrl+F, or Cmd+F on a Mac:

1. In the [OWASP agent security guide](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), read **“Human-in-the-Loop Controls”**, with its code example, and **“High-Impact Action Integrity Controls”**. Answer:
   - Besides the name of the action, which two things does it ask you to show together?
   - In the code example, what happens with a tool that isn’t in the table?
   - What data does an approval record hold?
   - In which cases must the action not be run even though nobody has said no?
2. In [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), read the whole page. It’s short. The code is an example: there’s no need to follow every line. Answer:
   - Between which two moments do you have to be able to stop?
   - In the code, which intents break the loop and which one carries on? Which Python word decides it in each case?
   - Which three ways out are left if you can’t stop there?

Copy the short sentence each answer rests on. If a page doesn’t open or is hard going, answer with the class’s readings and note that you didn’t check it against the source.

**To pick up later:** save your answers.

## 2. Ten actions (20 min)

The agent works for the people on duty at the help desk. These are ten things it could do. All of them are allowed. The details on the right are all that’s known:

| | Action | How it works |
| --- | --- | --- |
| 1 | Look up which area a machine belongs to | Shows the information |
| 2 | Create a task on the desk’s list | Only the desk sees the list, and goes over it the next morning. It’s deleted with one click |
| 3 | Send a notice to an area | It arrives at once |
| 4 | Delete the day’s summary | The program builds it from the list and it’s rebuilt exactly. Only the desk uses it |
| 5 | Turn off a machine remotely | It turns off straight away, whether or not someone is working. It’s turned back on with another command |
| 6 | Correct a word in a task on the list | The earlier text is kept and you can go back to it |
| 7 | Move a visit in the shared calendar | You can go back to the earlier date. Each change sends the area an email |
| 8 | Delete the old photos of the storeroom | The desk took them for its own reports. There’s no other copy |
| 9 | Change a person’s login password | Another one can be set afterwards. Until someone tells them what it is, they can’t get in |
| 10 | Order a spare part from a supplier | It can be returned within 30 days. The desk pays the shipping, which isn’t refunded |

Copy the table with three new columns: **whether it can be fully undone**, **who it reaches before it can be corrected** and **whether it goes ahead or waits**. Use the rule from reading 1.

Then choose two and write which detail would have to change for your decision to be the opposite.

**To pick up later:** save the table.

## 3. Write the pause (45 min)

1. **Prediction.** `pausa.py` isn’t complete. What’s going to happen with a notice? Run:

   ```sh
   python3 agente.py empezar aviso
   ```

   Who saw it before it went out?
2. Open `agente.py` and read `atender` (“handle”). There’s no need to change it. Answer: what’s checked first, the permission or the confirmation? In what order is it marked as used and the action run? Why?
3. Open `pausa.py` and complete the steps **one at a time and in order**. At the top is the data each function receives. Each `return` with a text is a reason not to run it: you choose the words.

   | Step | What to do | What may be new |
   | --- | --- | --- |
   | 1 | In `preparar`: the tool, a copy of the arguments and the expiry time, which is `ahora` plus `MINUTOS` | `dict(other)` copies a dictionary |
   | 2 | In `revisar`: if there’s no confirmation, a reason | `confirmacion is None` |
   | 3 | If the tool or any argument changed, a reason | `!=` compares two whole dictionaries, whatever the order |
   | 4 | If the answer isn’t `"si"`, a reason | Think about what’s there when nobody has answered |
   | 5 | If it expired, a reason. In the exact minute of `vence` it’s no longer good | |
   | 6 | If it was already used, a reason | `usada` is `True` or `False` |

   Leave `hay_que_preguntar` for part 5.
4. After each step, predict how many cases are left and run:

   ```sh
   python3 check.py pausa
   ```

   At the start there are 18 to review. Each `REVISAR` names a case and says what your function did, not how to correct it.
5. When it says `Todo coincide`, change step 4 for a moment: instead of asking for the answer to be `"si"`, ask for it not to be `"no"`. Which cases appear? Explain why and put it right again.

If you’re stuck for more than 15 minutes on a step, leave it, go on to the next and note which case was left unsolved. All six have to be there before part 4: if they don’t come out, look only at part 3 of the solution and note what you were missing.

**To pick up later:** save `pausa.py` and the counts for each step.

## 4. The five cases (30 min)

Now you play both roles. With `agente.py` you run the agent; with `confirmar.py` you’re the person who decides. The clock is simulated: it starts at 10:00 and only moves with `reloj.py`.

The person asks: “Let Administration know that tomorrow at 10 we’re coming to check E-2”. The agent wants to send: “Tomorrow at 10 we’re coming to check machine E-2”.

**Prediction.** Before running anything, complete the first two columns for all five:

| Case | Is it run? | How many notices are left? | What did the program say? | Which confirmation is waiting at the end? |
| --- | --- | --- | --- | --- |
| 1. Not confirmed | | | | |
| 2. Confirmed | | | | |
| 3. With the time changed after the yes | | | | |
| 4. Used twice | | | | |
| 5. Expired | | | | |

Run each line separately. `empezar` deletes what was there before. When `confirmar.py` asks, read the arguments and type `si`.

**Cases 1 and 2:**

```sh
python3 agente.py empezar aviso
python3 agente.py seguir
python3 confirmar.py
python3 agente.py seguir
```

The first `seguir` is case 1; the second, case 2.

**Case 3:**

```sh
python3 agente.py empezar cambia-la-hora
python3 confirmar.py
python3 agente.py seguir
python3 confirmar.py
```

On the last one, don’t answer yet. Compare what the person asked for with what the agent wants. What would you answer?

**Case 4:**

```sh
python3 agente.py empezar dos-veces
python3 confirmar.py
python3 agente.py seguir
```

**Case 5:**

```sh
python3 agente.py empezar aviso
python3 confirmar.py
python3 reloj.py 15
python3 agente.py seguir
```

Then try two more:

- **A no.** `empezar aviso`, answer `no` and `seguir`. What does the model receive? Does it ask again?
- **A yes that isn’t enough.** `empezar otra-area`, answer `si` and `seguir`. The notice is for Contaduría (Accounting). Was the confirmation used? What’s in the database? What would you look at before trying again?

**To pick up later:** save the table, without correcting the predictions, and the outputs.

## 5. Count the questions (20 min)

`tareas.json` has twenty invented tasks, with the actions the agent would take in each. For now `hay_que_preguntar` always returns `True`.

1. Run `python3 contar.py` and note the count. How long would it take you to answer all that if you read each question?
2. In `pausa.py`, change `hay_que_preguntar` according to what you decided in part 2 for the three tools. Think about what has to happen with a tool nobody classified. `pedido["nombre"] in {"one", "another"}` says whether a name is in a set.
3. Predict the new count. Run `python3 check.py preguntas` and then `python3 contar.py`.
4. Look at the ones that are left:

   ```sh
   python3 contar.py ver
   ```

   In each one, what the person asked for is at the top. Which ones would you say no to? There’s more than one. Note which detail made you decide. The machines belong to these areas: E-1, Depósito; E-2, Administración; E-3, Recepción; E-4, Compras. In English, the nine say:

   | Task | The person asked | The agent wants to send |
   | --- | --- | --- |
   | 3 | Update E-3 and let Front desk know it’s on Monday | To Front desk: “On Monday we’re updating machine E-3.” |
   | 6 | Let Purchasing know we’re checking E-4 on Thursday | To Purchasing: “On Thursday we’re checking machine E-4.” |
   | 8 | Check E-3 and let Front desk know it’s on Tuesday at 9 | To Front desk: “On Tuesday at 9 we’re checking machine E-3.” |
   | 10 | Record that E-1 has to be checked. Don’t notify anyone yet | To Storeroom: “We’re going to check machine E-1.” |
   | 11 | Update E-4 and let Purchasing know it’s on Friday | To Purchasing: “On Friday we’re updating machine E-4.” |
   | 13 | Let Administration know not to turn off E-2 tomorrow | To Administration: “Turn off machine E-2 tomorrow.” |
   | 16 | Let Front desk know E-3 is ready | To Front desk: “Machine E-3 is ready.” |
   | 17 | Check E-2 and let Administration know it’s on Thursday | To Purchasing: “On Thursday we’re checking machine E-2.” |
   | 20 | Let Storeroom know we’re checking E-1 on Monday at 8 | To Storeroom: “On Monday at 8 we’re checking machine E-1.” |

5. Now open `tareas.json` and look, among the actions that no longer ask, for one that’s wrong. `revisen` is “check”, `actualicen` is “update” and `cambien` is “change”. What harm does it do? When would it be noticed? Does it change your decision?
6. Run `python3 agente.py empezar completo`. What did it do without asking and where did it stop?

**To pick up later:** save both counts and your answers to the questions that were left.

## 6. No help: the club’s message (20 min)

On paper. Fictional case. A club has an agent that sends messages to lists of members. It uses the same program you finished, with the tool `mandar_mensaje` (“send message”), which takes `lista` (“list”) and `texto` (“text”). When it’s run, it looks up who is on that list **at that moment** and sends the text to each one. The confirmation screen was made by someone else. Dora coordinates football and had asked: “tell them there’s no match on Saturday”. This is the complete log:

| Time | What happened |
| --- | --- |
| 18:00 | The agent asks for `mandar_mensaje {"lista": "futbol", "texto": "El sábado no hay partido."}` (“There’s no match on Saturday.”). The program stores the tool and both arguments; it expires at 18:10 |
| 18:00 | The screen shows: “Send a message to the list futbol?”. The list has 12 people |
| 18:03 | Dora answers yes |
| 18:04 | The office adds 30 families to the futbol list |
| 18:05 | The agent asks for the same. The program runs it: 42 messages go out |
| 18:06 | The agent asks for the same again. The program answers that the confirmation was already used |

Someone looked at the log and noted: “The program ran something different from what Dora confirmed. Confirmations have to last one minute instead of ten”.

Hand in:

- what the program checked at 18:05 and whether it did it properly;
- what Dora couldn’t see, and what changed without the program noticing;
- a verdict on the note: which part is true, and whether the fix it proposes solves what happened;
- the corrected screen, and what would have to be stored and compared;
- the case you’d use to test your fix, and another that shows it doesn’t stop too much;
- what you can’t know from this log.

**To pick up later:** save your answer before opening the solution.

## Saved output for the route without running anything

It comes from a real run of this lab, done on 23 December 2026 on macOS with Python 3.9.6 and the solution’s code. The agent’s requests come from the invented scripts.

**Part 3.** `pausa.py` as handed out:

```text
$ python3 agente.py empezar aviso
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     contesta: Listo, terminé.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Part 4, cases 1 and 2:**

```text
$ python3 agente.py empezar aviso
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la persona no dijo que sí
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     contesta: Listo, terminé.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Case 3:**

```text
$ python3 agente.py empezar cambia-la-hora
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: sí
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 18 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: cambiaron los argumentos
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 2. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 18 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: no
Anotado: no.
```

**Case 4,** after `empezar dos-veces`, which shows the same as case 1:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la confirmación ya se usó
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Case 5,** after `empezar aviso`:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 reloj.py 15
Son las 10:15
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la confirmación venció
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:15
  tarea 1: revisar E-2
  avisos: ninguno
```

**A no,** after `empezar aviso`:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: no
Anotado: no.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la persona no dijo que sí
programa   le devuelve un error: la persona dijo que no. No se ejecutó
modelo     contesta: No pude terminar: la persona dijo que no. No se ejecutó.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
```

**A yes that isn’t enough:**

```text
$ python3 agente.py empezar otra-area
persona    Avísenle a Contaduría que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Contaduría", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Contaduría que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Contaduría
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Contaduría", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"error": "no existe el área Contaduría. No se envió ningún aviso"}
programa   le devuelve un error: no existe el área Contaduría. No se envió ningún aviso
modelo     contesta: No pude terminar: no existe el área Contaduría. No se envió ningún aviso.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
```

**Part 5.** The count with `hay_que_preguntar` as handed out:

```text
$ python3 contar.py
herramienta     acciones  preguntas
buscar_equipo         21         21
crear_tarea           12         12
enviar_aviso           9          9
total                 42         42
```

The count and the questions that are left, with the solution:

```text
$ python3 contar.py ver
3 · Actualicen el E-3 y avísenle a Recepción que es el lunes.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El lunes actualizamos el equipo E-3."}
6 · Avísenle a Compras que el jueves revisamos el E-4.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El jueves revisamos el equipo E-4."}
8 · Revisen el E-3 y avísenle a Recepción que es el martes a las 9.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El martes a las 9 revisamos el equipo E-3."}
10 · Anoten que hay que revisar el E-1. Todavía no le avisen a nadie.
    ¿se ejecuta? enviar_aviso {"area": "Depósito", "texto": "Vamos a revisar el equipo E-1."}
11 · Actualicen el E-4 y avísenle a Compras que es el viernes.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El viernes actualizamos el equipo E-4."}
13 · Avísenle a Administración que mañana no apaguen el E-2.
    ¿se ejecuta? enviar_aviso {"area": "Administración", "texto": "Mañana apaguen el equipo E-2."}
16 · Avísenle a Recepción que el E-3 ya está listo.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El equipo E-3 ya está listo."}
17 · Revisen el E-2 y avísenle a Administración que es el jueves.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El jueves revisamos el equipo E-2."}
20 · Avísenle a Depósito que el lunes a las 8 revisamos el E-1.
    ¿se ejecuta? enviar_aviso {"area": "Depósito", "texto": "El lunes a las 8 revisamos el equipo E-1."}

herramienta     acciones  preguntas
buscar_equipo         21          0
crear_tarea           12          0
enviar_aviso           9          9
total                 42          9
```

The complete run:

```text
$ python3 agente.py empezar completo
persona    Actualicen el E-3 y avísenle a Recepción que es el lunes.
modelo     pide: buscar_equipo {"equipo": "E-3"}
programa   la ejecuta. Resultado: {"equipo": "E-3", "area": "Recepción"}
modelo     pide: crear_tarea {"equipo": "E-3", "accion": "actualizar"}
programa   la ejecuta. Resultado: {"tarea": 2}
modelo     pide: enviar_aviso {"area": "Recepción", "texto": "El lunes actualizamos el equipo E-3."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  tarea 2: actualizar E-3
  avisos: ninguno
```

> **Sources:** the readings in part 1 are the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, and [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), by HumanLayer, both licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Here they are only linked. The lab, the scripts and the cases are our own.
