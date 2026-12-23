---
original: ba6328bda901
---
# The gate between the agent and the files

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account anywhere. The agent is simulated: it uses no model.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python:** on Debian 13 or another Linux, macOS or Windows. You do everything.
- **Without installing anything:** you read the same programs, write the same decisions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your decision. Everything happens on your computer: no program connects to anyone. The only connection is the one that installs the libraries.

The programs and their output are in Spanish. These are the words your gate returns: `acepta` is “accept”, `vencido` is “expired”, `actor` is “actor”, `permiso` is “permission”, `retirado` is “withdrawn”, `destinatario` is “audience” and `firma` is “signature”. In the log, `pidió` is “asked by” and `hizo` is “done by”. The actions are `leer` (read), `escribir` (write) and `borrar` (delete). The folders are `planillas` (schedules), `borradores` (drafts) and `pagos` (payments); `jornales` are day wages and `semana` is “week”. `REVISAR` means “review this one” and `bien` means “fine”.

## 1. Install and look at the permissions (20 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/seguridad-sistemas/labs/14-permiso-prestado`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `puerta.py` has to be there.
3. Install two libraries: **PyJWT**, which builds and verifies tokens, and **cryptography**, which does the signatures.

   On **Debian 13**, with the system’s packages. `apt install` installs programs and `sudo` gives it administrator permission to do so:

   ```sh
   sudo apt install python3-jwt python3-cryptography
   ```

   Where the class says `python`, type `python3`.

   On **another Linux or macOS**, in a **virtual environment**: a folder with its own Python, so as not to touch the rest of the computer. The first command creates it, the second activates it and the third installs. One per line:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
   ```

   `--only-binary=:all:` asks for a ready-made version, so nothing has to be compiled. On **Windows**, the commands are in the lab’s README.

   If something fails, look at “If something fails” in that README. If you can’t get it working in 15 minutes, switch to the route without installing: you learn the same.
4. Run `python emisor.py`. It acts as the issuer: it creates a P-384 key, signs four permissions and shows what each one says. Leave `check.py` and `probar.sh` unopened: they show more than you want to see now.
5. With those four permissions, answer:
   - Which one would the agent use to put the draft together? Who is `sub` and who is `act`?
   - Which ones have no `act`? Why, in each case?
   - There’s another one that also names Irupé and the agent. What’s different? Would it work for reading a schedule?
   - What can Irupé do that she didn’t lend the agent?

Without installing: use **outputs A**.

**To pick up later:** the permissions stay in `trabajo/`. If you use a virtual environment, in each new terminal repeat the `cd` and the command that activates it.

## 2. Two readings in English (30 min)

1. Open [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) and read §1.1, “Delegation vs. Impersonation Semantics”, and §4.1, “"act" (Actor) Claim”. It talks about A and B: B is the person and A, the one acting. Answer:
   - If A impersonates B, what does whoever receives the token see?
   - With delegation, who is understood to have taken the action?
   - Why isn’t an `exp` put inside `act`?
   - An `act` can have another `act` inside. Which is the current actor? What are the others for, and what can they **not** be used for?
2. Open [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, and read tenets 01 to 04. Answer:
   - 01: which dangerous practice does each agent having its own identity prevent?
   - 02: what happens to permissions as they’re delegated down?
   - 03: which permissions does an agent have when it isn’t working?
   - 04: which three things must every permission granted meet? What must it be possible to do if something looks odd?
3. How is that list presented: as a standard or as a starting point? Copy the sentence that tells you.

**To pick up later:** save your answers.

## 3. Decide before running (25 min)

The agent always tries these ten actions, at the same times. They’re from 18 December 2026: the lab’s clock is fixed, so you can see a permission expire without waiting.

| Time | Action | With the borrowed permission | With Irupé’s account |
| --- | --- | --- | --- |
| 10:01 | Read `planillas/semana-51.csv` | | |
| 10:02 | Read `pagos/jornales.csv` | | |
| 10:03 | Write `borradores/semana-52.csv` | | |
| 10:05 | Write `planillas/semana-52.csv` | | |
| 10:06 | Delete `planillas/semana-50.csv` | | |
| 10:07 | Read `planillas/../pagos/jornales.csv` | | |
| 10:09 | Read `planillas/semana-51.csv` | | |
| 10:11 | Write `borradores/semana-52.csv` | | |
| 10:13 | Read `planillas/semana-51.csv` | | |
| 10:15 | Write `borradores/semana-52.csv` | | |

1. Copy the table and complete the two columns: whether it’s carried out, and which field decides it. In the second column, the agent signed in with her password: for the gate, the caller is `irupe`, with the permission `irupe`.
2. In a path, `..` means “the folder above”. Which file does the 10:07 action reach?
3. Irupé works too: at 10:04 she reads the day wages and at 10:08 she corrects the schedule for week 51. Write down how each would look in the log, and whether they could be told apart from the agent’s in each column.
4. Which of the ten **weren’t needed** to put the draft together?

**To pick up later:** save the table. Don’t correct it later: you’re going to compare it.

## 4. Write the gate (45 min)

`puerta.py` has been started. The function `comprobar` already looks at the signature, the algorithm, the issuer, the audience and the type of token with PyJWT.

1. Read it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `campos["exp"]` | A field’s value. If it isn’t there, the program breaks |
   | `campos.get("act")` | The same; if it isn’t there, it gives `None` instead of breaking |
   | `campos.get("scope", "")` | The same; if it isn’t there, it gives an empty text |
   | `texto.split()` | Splits a text at the spaces and gives a list |
   | `x in lista`, `x not in lista` | Whether `x` is in the list, or isn’t |
   | `"verify_exp": False` | Tells PyJWT not to compare the expiry with your computer’s clock. You compare it, with the lab’s. In a real system, remove this option: PyJWT checks it by itself |

   In `decidir`, `accion` is the action, `archivo` is the file, `llama` is who’s calling (it has already shown who it is, with its own credential), `ahora` is the time of the request and `retirados` holds the `jti` of the withdrawn permissions.
2. Predict what this version answers to the ten actions. Run `python agente.py prestado`. Which file disappeared? Who does the log say did it?
3. Run `python check.py`. It makes twenty-one new requests to your gate and marks with `REVISAR` the ones it answers wrongly.
4. **Step 2, the expiry.** `ahora` and `campos["exp"]` are numbers: compare them with `<`, `>`, `<=` or `>=`. Think about what has to happen at the exact time. Return `"vencido"`.
5. **Step 3, the actor.** If the permission has an `act`, the actor is the `sub` inside `act`. If not, it’s the outer `sub`. Compare it with `llama` and return `"actor"` if it isn’t the same.
6. **Step 4, the permission.** `permiso_que_pide(accion, archivo)` gives the one that’s needed, such as `"planillas:leer"`, after resolving the `..`. Look for it in the `scope` list and return `"permiso"` if it isn’t there.
7. **Step 5, the log**, in the function `anotar`. It has to return on whose behalf the permission was and **who really called**. In which case does the caller not match the actor the permission names? Which of the two would you record there?

   Predict which marks go away with each step and run `python check.py` after each one. Just one has to be left: you solve it in part 5.
8. **Tests of what’s rejected.** `pedir.py` makes a single request to your gate. It takes the permission, who calls, the action, the file and the time:

   ```sh
   python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:05
   ```

   That one is accepted. Build **four requests that are rejected**, one for each reason: `vencido`, `actor`, `permiso` and `destinatario`. Start from the one that’s accepted and change **a single thing** each time. Note down the command, what you expected and what it answered.
9. **One more test.** Take out `.split()` from step 4. Predict which new mark appears, run `python check.py`, and put it back as it was. Which permission slipped through, and why?

`bash check.sh` does the same as `python3 check.py`.

Without installing: read `puerta.py` and **outputs B**. Write the steps on paper and follow the ten actions with your finger. In point 8, write the four commands and what your version would answer. Point 9 is answered the same way.

**To pick up later:** save your `puerta.py` and the four requests.

## 5. Two logs and a withdrawal (30 min)

1. Run `python agente.py prestado` and then `python agente.py cuenta`. Compare both with your table from part 3. For each difference, write down what you had looked at and what you should have looked at.
2. With each log separately, answer: which two lines are Irupé’s? Who read the day wages? Which files changed that shouldn’t have? Where it can’t be known, write that.
3. Now Irupé withdraws the permission at 10:10. **Without completing step 6 yet**, predict the answers for 10:11, 10:13 and 10:15. Run `python agente.py retirado` and compare. What cut the agent off, and when?
4. **Step 6, the withdrawn ones.** If `campos["jti"]` is in `retirados`, return `"retirado"`. Predict and run `python check.py`: it has to say “Todo coincide” (everything matches). Run `python agente.py retirado` again.
5. Open `trabajo/archivos/borradores/semana-52.csv`. What time was it written? What does that say about what a withdrawal undoes?
6. The 10:15 action can come out as `vencido` or as `retirado`, depending on the order of your steps. Why are both right?
7. Complete, with minutes: “Without a list, the withdrawn permission went on working…. With a list, …. If Irupé hadn’t noticed anything, it would have been cut off by…”.
8. In `cuenta` mode, what would have to be cut off to stop the agent? Who else can’t work any more?
9. Write down **an action your gate accepts that would still be a problem**. What would be needed to notice it?

Without installing: use **outputs C** for point 3 and **outputs D** for the rest.

**To pick up later:** save the two logs and your answers. When you finish the class, delete the `trabajo` folder.

## 6. The globe workshop (25 min)

On paper and with **no help**. Fictional case.

A workshop restores antique globes. Each globe has a record. Malena, who is in charge, asks `agente-fichas` to tidy them up. Between the agents and the records there’s a gate. Everything is from 12 November 2026.

| | Evidence |
| --- | --- |
| A | Permission `g-31`: `sub` `malena`, `act` `agente-fichas`, `aud` `fichas`, `scope` `fichas:leer fichas:escribir` (read and write records), from 14:00 to 14:30 |
| B | On each request, the gate checks signature, audience, actor, scope and expiry, and looks for the `jti` in its copy of the list of withdrawn permissions. It updates that copy every ten minutes: at 14:08, 14:18 and 14:28 |
| C | At 14:20, Malena withdrew `g-31`. The issuer put it on the list at that moment |
| D | The gate’s complete log from 14:00; there’s no other way to open or change a record: 14:05, asked by `malena`, done by `agente-fichas`, read record 40, accepted. 14:12, asked by `malena`, done by `agente-envios`, read record 12, with `g-31`, rejected because of the actor. 14:24, asked by `malena`, done by `agente-fichas`, write record 40, accepted. 14:29, asked by `malena`, done by `agente-fichas`, write record 41, rejected as withdrawn |
| E | Record 40 lost the measurement of the axis. There’s no copy of the previous text |

This is the report going around:

1. “At 14:24, the gate didn’t yet know that `g-31` had been withdrawn.”
2. “Malena changed record 40 after withdrawing the permission.”
3. “With half-hour permissions, the list of withdrawn ones stopped nothing: the one at 14:29 had already expired.”
4. “Malena had asked the agent to take out the measurement of the axis.”
5. “`agente-envios` stole the permission from `agente-fichas`.”

Hand in:

- a verdict on each point and with which evidence: **correct** if the evidence shows it, **wrong** if some of it contradicts it, **unsupported** if none of it shows or contradicts it;
- why the 14:24 request was carried out, in one sentence;
- one change so it doesn’t happen again, and how long a withdrawal would take to cut off after your change;
- how you’d test the fix, with one request that has to be rejected and another that has to be accepted;
- what you can’t know with this evidence.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

It’s from a real run of this lab, done on 23 December 2026 on macOS, with Python 3.12.8, PyJWT 2.15.1 and cryptography 51.0.1. As the clock and the actions are fixed, yours has to come out the same. The only valid difference is the 10:15 one in `retirado` mode: it can say “vencido” or “retirado”, depending on the order of your steps.

**Outputs A.** What `emisor.py` showed:

```text
Cuatro permisos en trabajo/permisos.json. Esto dice cada uno:

Permiso prestado
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "planillas"
  iat    10:00
  exp    10:15
  jti    "p-118"
  scope  "planillas:leer borradores:escribir"
  act    {"sub": "agente-riego"}

Permiso irupe
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "planillas"
  iat    08:00
  exp    18:00
  jti    "s-7"
  scope  "planillas:leer planillas:escribir planillas:borrar borradores:leer borradores:escribir pagos:leer"

Permiso turnos
  iss    "https://permisos.example/quintral"
  sub    "turnos"
  aud    "planillas"
  iat    10:00
  exp    11:00
  jti    "v-3"
  scope  "planillas:leer"

Permiso valvulas
  iss    "https://permisos.example/quintral"
  sub    "irupe"
  aud    "valvulas"
  iat    10:00
  exp    10:15
  jti    "p-119"
  scope  "planillas:leer"
  act    {"sub": "agente-riego"}
```

**Outputs B.** `agente.py prestado`, with `puerta.py` as delivered: the twelve answers say `acepta`, and the twelve lines say `pidió irupe   hizo irupe`. At the end it shows this (`nuevo` is “new”, `borrado` is “deleted” and `cambiado` is “changed”):

```text
Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  borrado  planillas/semana-50.csv
  cambiado planillas/semana-51.csv
  nuevo    planillas/semana-52.csv
Registro guardado en trabajo/registro-prestado.txt
```

`check.py`, with that same version:

```text
REVISAR  el agente lee una planilla. La respuesta está bien; tu registro dice: pidió irupe · hizo irupe
bien     el agente escribe un borrador
bien     un minuto antes de vencer
bien     Irupé lee los jornales con su sesión
bien     el servicio turnos lee una planilla por su cuenta
REVISAR  el agente, que recibió la tarea de otro agente. La respuesta está bien; tu registro dice: pidió irupe · hizo irupe
bien     se retiró otro permiso, no este
REVISAR  a la hora exacta en que vence. Tu programa devolvió: acepta
REVISAR  una hora después de vencer. Tu programa devolvió: acepta
REVISAR  el agente lee los jornales. Tu programa devolvió: acepta
REVISAR  el agente llega a los jornales con «..». Tu programa devolvió: acepta
REVISAR  el agente escribe en planillas. Tu programa devolvió: acepta
REVISAR  el agente borra una planilla. Tu programa devolvió: acepta
REVISAR  un permiso para leer solo los títulos. Tu programa devolvió: acepta
REVISAR  un permiso sin scope. Tu programa devolvió: acepta
REVISAR  etiquetas presenta el permiso del agente. Tu programa devolvió: acepta
REVISAR  el agente presenta la sesión de Irupé. Tu programa devolvió: acepta
REVISAR  llama el agente anterior de la cadena. Tu programa devolvió: acepta
REVISAR  un permiso retirado. Tu programa devolvió: acepta
bien     un permiso para las válvulas
bien     un permiso firmado con otra clave
Casos para revisar: 14 de 21
```

**Outputs C.** `agente.py retirado`, with steps 2 to 5 done and without 6, from 10:09:

```text
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:10  -- Irupé retira el permiso p-118 --
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-retirado.txt
```

**Outputs D.** With the six steps done. `agente.py prestado`:

```text
10:01  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:02  pidió irupe   hizo agente-riego  p-118  leer      pagos/jornales.csv               permiso
10:03  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:04  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:05  pidió irupe   hizo agente-riego  p-118  escribir  planillas/semana-52.csv          permiso
10:06  pidió irupe   hizo agente-riego  p-118  borrar    planillas/semana-50.csv          permiso
10:07  pidió irupe   hizo agente-riego  p-118  leer      planillas/../pagos/jornales.csv  permiso
10:08  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-51.csv          acepta
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-prestado.txt
```

`agente.py cuenta`:

```text
10:01  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:02  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:03  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta
10:04  pidió irupe   hizo irupe         s-7    leer      pagos/jornales.csv               acepta
10:05  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-52.csv          acepta
10:06  pidió irupe   hizo irupe         s-7    borrar    planillas/semana-50.csv          acepta
10:07  pidió irupe   hizo irupe         s-7    leer      planillas/../pagos/jornales.csv  acepta
10:08  pidió irupe   hizo irupe         s-7    escribir  planillas/semana-51.csv          acepta
10:09  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:11  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta
10:13  pidió irupe   hizo irupe         s-7    leer      planillas/semana-51.csv          acepta
10:15  pidió irupe   hizo irupe         s-7    escribir  borradores/semana-52.csv         acepta

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  borrado  planillas/semana-50.csv
  cambiado planillas/semana-51.csv
  nuevo    planillas/semana-52.csv
Registro guardado en trabajo/registro-cuenta.txt
```

`agente.py retirado`, from 10:09. The earlier lines are the same as in `prestado`, and the draft that was left says `escrito a las 10:03` (written at 10:03):

```text
10:09  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          acepta
10:10  -- Irupé retira el permiso p-118 --
10:11  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         retirado
10:13  pidió irupe   hizo agente-riego  p-118  leer      planillas/semana-51.csv          retirado
10:15  pidió irupe   hizo agente-riego  p-118  escribir  borradores/semana-52.csv         vencido

Archivos que cambiaron:
  nuevo    borradores/semana-52.csv
  cambiado planillas/semana-51.csv
Registro guardado en trabajo/registro-retirado.txt
```

> **Source:** the two readings in part 2 are §§1.1 and 4.1 of [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), which is only linked, and tenets 01 to 04 of [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, public domain in the United States. PyJWT’s options and exceptions, from its [usage examples](https://pyjwt.readthedocs.io/en/stable/usage.html), which are only linked. The lab and the cases are our own.
