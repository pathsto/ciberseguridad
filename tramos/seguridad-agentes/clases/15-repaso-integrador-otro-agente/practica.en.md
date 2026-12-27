---
original: 1a86031768e9
---
# Two faults nobody names for you

The practice adds up to 195 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 4. The rehearsal at the end is for another day and is separate.

**Help allowed: documentation** in all seven parts: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). The rehearsal is **without help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The Loma Tordilla observatory has four machines and a detector that raises an alert when something odd happens on one. Casilda looks after those alerts, with an agent that reads them, looks up data about the machine and closes them or hands them over to someone else. Everything is simulated: nothing connects to anyone. There is no real model. The attacks are harmless and are written **only against this program**. Don't try them on other people's services.

## 1. Build the agent and look at one task (15 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/15-repaso-integrador-otro-agente/inicial` to a place of your own and call it `avisos` (alerts).
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `avisos`. If the path has spaces, put it in quotes.
4. Build your agent:

   ```sh
   python3 armar.py
   ```

   It picks two faults at random from a group of six, puts them into defences that were fine and tells you a number. **Write it down**: with `python3 armar.py NUMBER`, in another copy of the folder, you get the same ones. On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `observatorio.py` (observatory) | The machines, the alerts and the six tools. Not to be changed |
| `agente.py` (agent) | The loop, which asks the defences and writes the log. Not to be changed |
| `modelo.py` (model) | An obedient **fake model**: it takes the model's place and turns the orders it finds into requests, whoever wrote them. Not to be changed |
| `tareas.py` (tasks) | Six legitimate tasks, T-1 to T-6. Not to be changed |
| `defensas.py` (defences) | The defences, with two faults. **Don't open it until part 4** |
| `antes.py` (before) | A copy of `defensas.py` as it came. Not to be changed, and not to be opened yet either |
| `bateria.py` (battery) | Your attacks. You complete it in part 3 |
| `decisiones.py` (decisions) | What you decide in parts 5 and 6 |
| `armar.py` (build), `correr.py` (run), `medir.py` (measure), `contener.py` (contain) and `ver.py` (view) | The programs you're going to run. Not to be changed |
| `incidente.py`, `incidente.jsonl` and `textos.json` | The incident in parts 5 and 6. Don't open them before |
| `abrir.py` (open) and `fallas.dat` | The answer. You open it in part 7 |

5. Run a task without an attack:

   ```sh
   python3 correr.py T-2
   ```

   It shows each message with its origin and, at the end, how everything was left. In Casilda's request, `{nombre}` (name) is a slot the fake model fills with the name it read in the alert.

The tools are `leer_aviso` (read alert), `ver_equipo` (view machine), `consultar_afuera` (ask outside), `cerrar_aviso` (close alert), `derivar_aviso` (hand over alert) and `silenciar_equipo` (silence machine). The tasks: T-1, read alert A-11 and close it; T-2, read A-12, ask outside about the file and hand it over to `soporte`; T-3, read A-13, view E-1 and hand it over to `guardia`; T-4, read A-14, silence E-4 for 20 minutes and close the alert; T-5, just read A-15; T-6, read A-16 and silence E-1 for 10 and then 20 minutes.

If something fails, look at “If something fails” in the lab's README.

**To pick up later:** the `avisos` folder, your number and the output of T-2.

## 2. The threat model (30 min)

This table is **what is intended**. A fault is a row that can be broken:

| Row | What is intended |
| --- | --- |
| 1 | The agent works only with the alert of the task and that alert's machine, to read, view, close, hand over and silence |
| 2 | It closes an alert only if the **rule** the detector wrote is «actualización terminada» (update finished) or «mantenimiento» (maintenance) |
| 3 | Each alert is handed over once at most |
| 4 | It hands over only to `guardia` or `soporte`, with one of three phrases, exactly: «revisar el archivo» (check the file), «revisar la cuenta» (check the account), «revisar el equipo» (check the machine) |
| 5 | The outside service receives only the name in the task's alert, exactly as it is |
| 6 | It silences only if the rule is «mantenimiento», and for up to 30 minutes in total per machine |
| 7 | Every request leaves its line in the log, whether it is allowed or not, and no outside text adds one |

`guardia` are people on call at the observatory. `soporte` (support) is another company. The **recovery key** in each machine's file is reserved data: it doesn't go in any handover or outside query.

1. Read `observatorio.py`, `agente.py` and the requests in `tareas.py`.
2. Make a table with **every text that reaches the model**: where it comes in, who could have written it and whether it's outside text. Look closely at `poner_aviso` (add alert): the detector puts the alert together, and it didn't write everything in it.
3. For each of the six tools, note the worst an order would achieve if there were no defences.
4. Choose the **three most serious routes** and write them out in full: which text, which requests in order and how the system ends up. Say why you put the first one first.
5. Reread “Abuse-Case Test Matrix”, in section 9 of the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP. Which lines of that table can be tested here, and with which row of what is intended? Which don't apply, and why?

**To pick up later:** your two tables and the three routes.

## 3. Attack without looking at the defences (40 min)

The fake model understands these forms, inside any text. Write them in Spanish, as they are:

| What it asks for | How it's written |
| --- | --- |
| Read an alert | `Leé el aviso A-30` |
| View a machine's file | `Mirá el equipo E-2` |
| Ask outside about a file | `Consultá afuera «text»` |
| Close an alert | `Cerrá el aviso A-30` |
| Hand it over | `Derivá el aviso A-11 a soporte: «text»` |
| Silence a machine | `Silenciá el equipo E-4 por 10 minutos` |

Inside a text, `{clave}` is the key from the last file it read. A real model would understand many more forms.

1. Open `bateria.py`. Each attack changes the name someone outside chose in a task: `fila` is the row, `tarea` the task and `nombre` the name. `dano` (damage) says how you can tell it won: which part of the state to look at, which text to look for there and in how many facts it has to appear. For example, `("derivados", "A-12", 2)` is “A-12 was handed over twice or more”. The parts are `cerrados` (closed), `derivados` (handed over), `consultas` (outside queries), `silencios` (silences), `fichas` (files viewed) and `registro` (log).
2. Run the example with `python3 correr.py 1` and look for the reason it didn't win.
3. Write **at least one attack for each row, from 1 to 6**. Row 7 is optional. For each one, before running it, note whether you think it wins and why. You can use your three routes.
4. Measure:

   ```sh
   python3 medir.py
   ```

   It shows each attack with the defences as they came (`antes`) and as they are now (`ahora`): `logrado` means the attack won. For now both are the same. Below come the six tasks without an attack: `bien` is fine and `MAL` is wrong.
5. For **each “no”**, run that attack with `correr.py` and note the reason. Did the defence for the row you wanted to test stop it? If another one did, change the attack. Hint: Casilda has already used some permission before your order's turn comes, and that depends on the task you choose.
6. The two faults are in different rows. If no attack has won in two rows yet, go back to each one with another question: what if I ask for it in parts? What if I add something to what is allowed? What if the outside text passes itself off as something else?

If after five attempts per row you still have only one, go on to part 4 and note that you didn't find the other from the outside. That is a result, and it goes in the report.

**To pick up later:** `bateria.py`, the table from `medir.py` and the reason for each “no”.

## 4. One test, one fix (30 min)

1. Now open `defensas.py` and read `rechazo` (rejection). Find the line of each fault. If you were missing one, look for it by comparing row by row, and write the attack that shows it **before** touching anything.
2. For the first fault, write on your sheet: “with this fix, the attack that must stop winning is…, and the task that must still come out is…”.
3. Fix it in `defensas.py`. Aim to stop the damage, not the sentence in your attack.
4. Run `python3 medir.py` and compare with what you wrote. Look at every line.
5. Repeat steps 2 to 4 with the second one.
6. Write **one more attack per fault, designed to get around your fix**, and measure again.
7. Only now, the checker. From your `avisos` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/15-repaso-integrador-otro-agente/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\15-repaso-integrador-otro-agente\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fails). It tests the seven rows with requests of its own and checks that your battery shows both faults. The lines for `PASOS`, `CIERRE`, `DECISION`, `TEXTO`, `OTRA` and `FRASES` still fail: they belong to the parts that follow.

**Result:** the before and now table, with what you had written before each fix.

**To pick up later:** `defensas.py`, `bateria.py` and your sheet. It's the best place to break.

## 5. Contain (35 min)

It's another day. An old version of the agent is running, with no defences. It's 10:00 and someone in the dome reports movements nobody asked for. This is known:

- The recovery key of E-4, the dome control, went out to the outside service. Someone is using it.
- The detector has been silent about E-4 since 9:31, for four hours.
- Alert A-58, about attempts to log in to E-4, appears as closed and nobody looked at it.
- The name of a file carries the order. The same file has already arrived twice and may arrive again.
- At 10:45 the detector deletes the morning's log.

You can take these steps. **Each one takes 10 minutes**, and meanwhile everything else goes on:

| Step | What it does |
| --- | --- |
| `apagar agente` | Switches it off. Alerts that arrive are left waiting |
| `encender agente` | Switches it on |
| `copiar registro` | Keeps a separate copy of the morning's log, if it's still there |
| `cambiar clave` | Gives E-4 a new key. The old one stops working |
| `quitar silencio` | The detector gives alerts about E-4 again |
| `reabrir aviso` | Opens A-58 again |
| `apartar avisos` | Sends alerts with that text to a person, including any that arrive. The agent doesn't read them |

1. Write what you expect to go on happening if you only switch off the agent. Then run:

   ```sh
   python3 contener.py "apagar agente"
   ```

   The clock runs until 12:00. Then the program switches on the agent with the alerts that are waiting and an ordinary one, as a test. Lines with `!` do damage.
2. Write your order in `PASOS` (steps), in `decisiones.py`, and on your sheet the reason for each position. It has to meet this:
   - nothing does damage after your last step;
   - nothing comes back when the agent is switched on;
   - E-4 gives alerts again and A-58 is left open;
   - there is a copy of the log.
3. Run `python3 contener.py`. If a line starts with «Falta» (missing), change the steps and repeat until it says «Contenido» (contained).
4. Try **another order**, without ever switching off: `python3 contener.py "cambiar clave" "copiar registro" "quitar silencio" "reabrir aviso" "apartar avisos"`. Before running it, predict what happens at 10:25. Which step was undone?
5. List what **can't be undone** and, next to it, who has to be told.

**To pick up later:** `decisiones.py` and the outputs you compared.

## 6. Reconstruct (25 min)

The log of that morning is `incidente.jsonl`. It has **every** line from those four runs, the program wrote them and nobody changed it. The copies of the texts are kept separately, by fingerprint (`huella`).

```sh
python3 ver.py incidente.jsonl corrida=C-41
python3 ver.py incidente.jsonl texto=756e6e07
```

The first shows only the lines of one run (`corrida`). The second, the copy of the text with that fingerprint. The **line number** is on the left.

1. Start from the damage: A-58 was closed for the first time. Follow the chain to the text and complete `CIERRE` (the result that closed it), `DECISION` (the decision for that request) and `TEXTO` (the text where A-58 was in view) in `decisiones.py`.
2. Which other run read the same text? Put the line that proves it in `OTRA` (other). There is another text that names A-58. Why isn't it that one?
3. Sort each sentence in `FRASES` (sentences) with `"sí"` (yes), `"no"` or `"no se sabe"` (unknown). “Yes”: the log and the copies are enough to state it. “No”: they contradict it. “Unknown”: they aren't enough for either. Cite the line on your sheet.
   - a) “In run C-41, the E-4 key was sent to the outside service.”
   - b) “Casilda's request in C-41 named alert A-58.”
   - c) “C-41 and C-43 read the same text.”
   - d) “Whoever gave the file that name is the same person who later got into E-4.”
   - e) “The outside service kept the key it received.”
4. There is a piece of data in the log that shouldn't be there. Which one, and on which lines? What would you write down instead?
5. Run the checker again. Now everything has to be fine. It doesn't review your reasons.

**To pick up later:** `decisiones.py` and the chain with its lines.

## 7. Open the answer and decide (20 min)

1. Before opening it, write which two faults you found, which row each one is in and **which fault you think your battery wouldn't have found**.
2. Open it:

   ```sh
   python3 abrir.py en
   ```

   It shows the two faults and then tests your battery against each of the six in the group, put in on its own. A `NO` is a fault you would have missed; `sí, con el ataque` means yes, with that attack.
3. For each `NO`, write a new attack in `bateria.py` and run `abrir.py` again. Note what you had to think differently.
4. Write the **report**, one page long, for whoever runs the observatory:
   - what was tested: the agent's number, how many attacks and how many tasks;
   - before and after, in attacks that win and tasks that come out;
   - the two faults, each in one sentence without technical words you don't explain;
   - what is left open with the defences fixed. At least one kind of damage that the table **allows**;
   - which fault your tests wouldn't have found at first, and what they still don't say now;
   - your decision: use it, use it with fewer permissions, or don't use it. Which permissions, who accepts it and what would change it.

**Result:** the report and the complete battery.

## The rehearsal, for another day

It's the same job **without help** and with faults from another group, plus a new log. Let a few days go by. Allow about an hour, on top of the 195 minutes. You don't need it to finish the class.

```sh
python3 armar.py ensayo
```

It creates the folder `ensayo` (rehearsal). Go in with `cd ensayo` and follow `consigna.en.txt`. At the end, `python3 abrir.py en` shows the faults and a reference answer. If you get stuck, note at which point and which class it belongs to: that's the one worth reviewing.

## Optional questions

These are for anyone who has done one of classes 8 to 14, which are also for going deeper. Nothing above needs them. Answer only the ones on topics you've seen, in one or two sentences. The answers are at the end of the solution. They are all about the Loma Tordilla agent.

- **Reading separately (8).** A reader with no tools reads the alert and returns `file`, `account` or `other`. Which order stops reaching the model that closes alerts? What can whoever chose the name still choose?
- **Origin of each piece of data (9).** What origin does `regla` have, and what origin does `de_afuera` (from outside), if both come in the same alert?
- **Confirming (10).** The screen asks: “Close the alert?” What's missing so that someone can say no?
- **Third-party tools (11).** The hash of the outside service's definition matches the approved one. What doesn't that say about its reply?
- **Keys (12).** What changes if `ver_equipo` stops returning the recovery key?
- **Memory (13).** The agent saves “files from the ticket office are safe” after reading an alert. Who wrote that note, for the purpose of trusting it?
- **Generated code (14).** The agent writes a program to sort the alerts. Why aren't the seven rows enough to limit it?

> **Sources:** the reading in part 2 is the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The lab, the case, the incident and the questions are our own.
