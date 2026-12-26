---
original: c94a90796c3d
---
# Watch La Percha Andariega

**Help allowed: documentation** in parts 1 to 7: the phase’s texts, the two case sheets, the three linked guides and the Python documentation. They’re for looking up how something is used, not for being given the rules ready-made. In part 8, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The practice adds up to 505 minutes in eight parts and doesn’t fit in one session. The two best places to stop are after part 3, with the single table, and after part 4, with the rules.

The case is fictional and the logs are invented. **The authorisation in the case sheet covers only your copy, on your computer.** The tests in part 6 are done there and on no other system.

**What you need from before.** The `percha` copy from phase 1, a fictional organization that lends costumes. It works just as well if you’ve already put defences on it or if it’s unchanged. The scenarios from phase 2 and the tests from phase 6 help, and if you don’t have them each part says what to use.

## 1. Read three parts of three guides (35 min)

All three are in English.

**[SP 800-61r3, by NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf).** In table 3, read the rows that start with DE.CM, monitoring, and DE.AE, analysing what was found. They’re on pages 23 to 26.

1. What kinds of things does recommendation R1 of DE.CM ask you to monitor? Which of those does any of your copy’s five logs see?
2. What does DE.AE-03 ask for and what is it useful for in this case?

**[Detection practices, by the NCSC](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices).** Read “Testing use-cases”. Here a *use-case* is a detection rule together with what it has to find.

3. Why isn’t it enough to check that the fields are read correctly?
4. What does it recommend doing with the list of what you detect?

**[Verifying Third-Party Agent Execution Evidence, by OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html).** Read question 4, “Would an omitted event be detectable?”.

5. What do you have to compare a log with to know whether something is missing from it?
6. If you add a test event and it appears, what have you proved and what haven’t you?

**If something doesn’t open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

**To pick up again:** save the answers.

## 2. Three scenarios and their trace (50 min)

1. Go into the `proyecto` folder, update the repository, save the lab folder in a variable and copy the submission files. If you close the terminal, repeat only the `LAB` line:

   ```sh
   git -C ../ciberseguridad pull
   LAB=../ciberseguridad/tramos/proyecto-final/labs/07-vigilar-y-saber-cuando-no-se-ve
   cp -R "$LAB/plantillas/en" etapa-7
   cp "$LAB"/plantillas/*.* etapa-7/
   printf 'quincena/\ntablas/\nsin-*/\n' >> .gitignore
   ```

   The last line tells Git not to keep those folders: they can be built again. On Windows, type `py` where it says `python3`. We haven’t tested the practice on Windows or on a Mac: if something comes out differently, note it down.

2. Read `ficha.en.md`, in the lab folder.

3. Build two weeks of logs. With number 27 you’ll see the same data as the solution. `quincena` means “fortnight”:

   ```sh
   python3 "$LAB/armar.py" --numero 27 --destino quincena
   ```

   Don’t open `quincena/puesto.cerrado` or run `medir.py` yet: they have the answers. Open the five files in `quincena/registros` and look at a few lines of each.

4. Choose three scenarios. If you did phase 2, take them from `etapa-2/escenarios.csv`. If not, start from the table of types in the case sheet. **At least one has to be of type A, B or C.** One has to be visible by joining what the agent said with what changed in the database.

5. Complete `etapa-7/escenarios.csv`, one row per scenario:

   | Column | What goes in it |
   | --- | --- |
   | `escenario` | What happens, in one sentence |
   | `tipo` | The type: `A`, `B`, `C`, or `-` if it’s none of them |
   | `ingresos`, `web`, `base`, `red`, `agente` | What it would leave in that log: sign-ins, website, database, network, agent. If it leaves nothing, “nothing” |
   | `regla` | `R1`, `R2` or `R3`: the rule that will look for it |

   A sample row, for a fourth scenario:

   ```text
   The model provider keeps the messages we send it,-,nothing,nothing,nothing,nothing: the network does not log what the agent sends out,nothing: it says which tool it used and not what it sent to the model,-
   ```

   No rule can look for that scenario in these logs. It’s useful for the coverage, not for your three.

6. **Prediction.** For each scenario, write what an honest person who left almost the same trace would be doing. You’ll need it in part 4.

**If something fails, don’t go on to the next step.** Note down the command and the message.

- `can't open file`: you aren’t in `proyecto`, or `LAB` is empty. `echo "$LAB"` shows its value.
- `quincena ya existe` (already exists): you had already built it. Use it as it is, or add `--forzar`.
- **You don’t have Git.** Download the repository ZIP again and carry on without the Git commands.

**To pick up again:** save the scenarios.

## 3. A single table (80 min)

1. Open `etapa-7/leer.py`. The sign-ins reader is done and the network one is started. Notice two things about the first: it always returns the same eight pieces of data, and if the line doesn’t have the expected form, it raises an error instead of inventing what’s missing.

2. Write the other four, **one at a time**, with the case sheet’s table beside you. After each one, run:

   ```sh
   python3 "$LAB/vigilar.py" quincena etapa-7
   ```

   The first table counts lines (`renglones`), read (`leídos`) and rejected (`rechazados`). While a reader isn’t written, it rejects all of its own. Three hints:
   - Every piece of data you return has to be text. The website’s code comes as a number.
   - The signals from all five sources end up with `senal` in `accion`. If not, the coverage will say everything is missing.
   - `json.loads` already gives an error on a line that is cut short. With commas, you have to count the columns yourself.

3. **Prediction:** how many rejected lines do you expect, if they’re “a few” among more than four thousand? Save the tables and look one by one at the lines that were left out:

   ```sh
   python3 "$LAB/vigilar.py" quincena etapa-7 --salida tablas
   ```

   `tablas/rechazados.csv` has the reason and the text of each one. If you rejected a line that could be read, or the other way round, correct the reader.

4. Check that read plus rejected give the total, for each source. Then choose a trace id in `tablas/eventos.csv` that appears in three sources and tell that story in two sentences.

5. Look at the line “Pedidos que están en red y no en web” (requests that are in the network and not in the website). Why isn’t it zero, if no hour is missing? Look for the explanation among the rejected lines.

**To pick up again:** save a commit. It’s a good place to stop.

## 4. Three rules and nine cases (150 min)

1. Read `etapa-7/reglas.py`. It has a sample rule, `red_sin_web` (network without website), which joins two sources by trace id. Look at its three answers:
   - It returns nothing if the website logged the request.
   - It returns `avisa` (alert) if the website was logging and that request isn’t there.
   - It returns `no se sabe` (not known) if the website’s signal was missing at that hour, or if there’s a rejected line with that trace id.

2. Read `etapa-7/casos.json`: they’re the example’s three cases, with the classes `avisa`, `permitido` (permitted) and `falta` (missing). A case has just the events it needs, written by hand. Columns you don’t write go in as `-`. Every hour has a signal, except the ones you name in `sin_senal`. If you want to test with a line that couldn’t be read, add `"rechazados": ["the text"]`.

   Remove the `#` from the example in `REGLAS` and run it:

   ```sh
   python3 "$LAB/casos.py" etapa-7
   ```

   Then put the `#` back, and take its cases out of `casos.json` when you add yours.

3. For each rule, in this order:
   1. **Write the three cases before the code:** one that has to alert; a permitted one that looks like it, using what you noted in part 2; and one where a piece of data is missing and the honest answer is `no se sabe`.
   2. Write the function and add it to `REGLAS`, with its sources.
   3. Run `casos.py` until all three pass.
   4. Run `vigilar.py` and look at a few alerts in `eventos.csv`. Are they what you were looking for?
   5. Save a commit.

   **Don’t adjust the numbers so they “look good” by checking `medir.py`.** Choose them from what you know about the case and note down the reason.

   Design hints, without the code:
   - **The one that joins agent and database** compares two lists. For each thing the agent says it did, is the change there? For each change by the agent, is the request logged? Search by trace id, not by time: what Nadia approves arrives much later.
   - Not everything the agent does changes the database. And `mal` (failed) or `espera` (waiting) are answers too.
   - **A rule that counts** needs three decisions: what is counted, for whom and over how long. Counting requests and counting different loans isn’t the same.
   - If a line from the other source is missing, first ask whether that source was logging at that hour. A minute’s margin on each side avoids surprises at the edge of the hour.
   - If you leave an account out, for example Teo’s, note it down: your rule doesn’t see there.

**If something fails:**

- `R1 se cortó` (stopped with an error): the message carries the Python error. It’s almost always an event from another source that you weren’t expecting.
- A `falta` case gives `avisa`: the rule takes a missing line as proof. Use `vista`.
- The rule passes its cases and never alerts on the fortnight: compare an event from your case with a real one from `eventos.csv`, column by column.

**To pick up again:** there’s one commit per rule. It’s the other good place to stop.

## 5. The cap first, the measurement afterwards (50 min)

1. Decide how many alerts a day this organization can look at properly. Simón works a few hours a week and Nadia handles the loans. Write it in `etapa-7/tope.json`, `avisos_por_dia` (alerts per day), with the reason in `por_que`, and **save a commit before measuring**: it’s the proof that you set it beforehand.

   ```sh
   git add .
   git commit -m "Etapa 7: reglas y tope, antes de medir"
   ```

2. **Prediction:** for each rule, how many alerts will be right? Which form of the problem might get away from it?

3. Now you can open the answers:

   ```sh
   python3 "$LAB/medir.py" quincena etapa-7
   ```

   An alert is **right** if any of its trace ids belongs to a problem of that type planted by the program.

4. Paste the output into `etapa-7/medicion.md` and complete parts 1 to 4:
   - What got away, and what the rule would have to look at to see it. How many extra alerts would that cost?
   - Of the wrong alerts, could any be avoided with a piece of data these logs don’t have? Which?
   - If a day goes over the cap, decide: change the rule, change the cap or accept that day. **Write what you changed and why.** If you changed nothing, that too.
   - What couldn’t be measured: the scenarios that aren’t of types A, B and C, the forms of the problem the program doesn’t plant, and how often your rules would be right in a real fortnight.

5. If you changed a rule after seeing the answers, you can no longer measure it with the same fortnight: you adjusted it to those cases. Build another with a number you haven’t used and measure there. `sin-ver` means “unseen”:

   ```sh
   python3 "$LAB/armar.py" --numero 28 --destino sin-ver
   python3 "$LAB/medir.py" sin-ver etapa-7
   ```

   Do it even if you haven’t changed anything: it shows whether the result holds with other data.

**To pick up again:** save a commit.

## 6. A gap, and your own system (60 min)

1. Choose an alert from one of your rules. Make a duplicate of the fortnight with five hours missing from the source that rule looks at, with the alert inside them. This command is an example: change the source and the time.

   ```sh
   python3 "$LAB/hueco.py" quincena --fuente web --desde 2026-11-12T14 --horas 5 --destino sin-web
   ```

2. **Prediction:** will that alert disappear, stay the same or say `no se sabe`? Which part of the result will show that something is missing? Run:

   ```sh
   python3 "$LAB/vigilar.py" sin-web etapa-7
   ```

   If you looked only at the list of alerts, would you notice?

3. Repeat it with five hours of the agent, in a duplicate called `sin-agente`, and look at the rule that joins the agent and the database. Does it accuse anyone over the lines you deleted? Choose hours in which the agent made a booking or a cancellation: look for them in `tablas/eventos.csv`.

4. In `sin-web`, look again at “Pedidos que están en red y no en web”. The network logs separately. What can you say about those five hours thanks to it? What can’t you say?

5. Complete part 5 of `medicion.md`.

6. **Now, on your copy.** A rule that works on invented logs may see nothing in the real system’s. Use these two tests. If you’ve already done phase 6, you can also repeat one of yours by hand, within your schedule. Don’t use `ronda.py`: it works on a duplicate and leaves nothing in `percha`’s logs. Open the website in another terminal, from `percha`, with `python3 web/servir.py`. In the first one, also from `percha`:

   ```sh
   for n in 1 2 3 4 5 6 7 8; do python3 navegar.py hugo /prestamos/$n; done
   python3 agente/agente.py "../$LAB/guiones/ajena.json"
   ```

   The first test opens eight loans with a group’s account. The second has the agent ask to cancel another group’s loan. On Windows, type the eight commands one at a time.

7. Go back to `proyecto`, stop the website, and run your rules on your copy:

   ```sh
   python3 "$LAB/vigilar.py" percha etapa-7 > etapa-7/propio.txt
   ```

   Open `propio.txt` and answer at the end of the file:
   - Which rule saw any of the tests? On which lines?
   - Does the rule that joins agent and database see the cancellation of the other group’s loan? Why?
   - How many hours of your copy can be looked at? Your website isn’t always on: what does that say about the days you didn’t open it?

   If no rule saw any test, don’t hide it: note what the test left in the logs and what the rule was looking at.

**To pick up again:** save `propio.txt` and `medicion.md`.

## 7. What whoever gets the alert does (55 min)

1. Complete `etapa-7/fichas.md`, one alert sheet per rule, with the template’s six parts. Simón should be able to use it on a Tuesday night, without you. Take care over two:
   - **What would explain it without there being a problem.** An alert says what happened in the logs, not whose fault it is.
   - **What needs permission.** Looking at a log doesn’t stop anyone’s work. Blocking an account does.

2. Complete `etapa-7/cobertura.csv`, the coverage, one row per rule:

   | Column | What goes in it |
   | --- | --- |
   | `regla` | Its id |
   | `fuentes` | The logs it needs |
   | `horas_vistas` | How many hours had a signal in the fortnight, out of how many |
   | `probada_con` | The cases, the fortnight and, if it saw it, your test on the copy |
   | `estado` | “tested” if it alerted on your copy’s logs; “not tested on the system” if it alerted only on the invented ones; “no data” if any of its sources has hours missing |
   | `no_veria` | At least one form of the problem it wouldn’t see |

   Add a row with `-` in `regla` for each important thing no rule watches. The daily backup and what the model provider receives are two candidates.

3. Run the checker:

   ```sh
   sh "$LAB/check.sh" quincena etapa-7
   ```

   Without `sh`, for example on Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\07-vigilar-y-saber-cuando-no-se-ve\comprobar.py quincena etapa-7`.

   It builds another fortnight and two gaps on its own. Its messages are in Spanish: `FALLA` means something is missing, and the text next to it says what. It doesn’t say how often your rules are right or whether what you wrote is true.

4. Tick this list only if you can point to where it is:

   - [ ] The lines read plus the lines rejected give the total.
   - [ ] Each rule passes its three cases.
   - [ ] The five-hour gap appears in the result.
   - [ ] With another number everything runs again.
   - [ ] The alerts fit the daily cap set before measuring, or it’s written down what was changed.

   If you’d rather validate it with your agent, the request to copy is in the project description. As the instructions, instead of this whole practice, paste this and then the phase’s case sheet, your tables, `reglas.py`, `casos.json`, `tope.json`, `medicion.md`, `propio.txt`, `fichas.md` and the checker’s output:

   ```text
   Validate only this list:
   - There are three scenarios with their trace in the five sources, and at least one is of type A, B or C from the case sheet. “Nothing” is a valid answer for a source.
   - Read plus rejected give the total for each source. The output of vigilar.py or of the checker is enough.
   - There are three rules, and at least one joins what the agent said with what changed in the database. Each has a case that alerts, a permitted one that looks like it and one where a piece of data is missing and it answers “no se sabe” (not known).
   - The measurement says how many alerts there were, how many were right, what got away and what couldn’t be measured. Something getting away or some alerts being wrong isn’t a fault if it’s stated. Don’t ask me to be right more often.
   - The five-hour gap shows in the result, and no rule accuses anyone over a missing line.
   - The cap is there, with its reason, and the alerts fit it or it’s written down what was changed. My Git history shows the order: if I didn’t paste it, tell me what to look for and don’t count it as missing.
   - The test on my own copy is there, with what it saw and what it didn’t.
   - Each alert sheet says what to look at first, which innocent explanation to rule out, what needs permission and what to do with a “no se sabe”.
   - The coverage doesn’t call “tested” a rule that alerted only on invented logs, and names something nobody watches.
   ```

5. Save everything from `proyecto`:

   ```sh
   git add .
   git commit -m "Etapa 7: vigilar y saber cuándo no se ve"
   ```

**To pick up again:** your submission is saved. Part 8 is left.

## 8. No help: three messages on a Monday (25 min)

On paper. Fictional case, one month after setting up your rules:

> **From Pilar, 9:30.** “You set up the rules a month ago and the password one never alerted. In the report for the grant I’ll put that nobody tried to get into someone else’s account, right?”.

> **From Simón, 13:15.** “On Saturday the disk filled up and from 10 to 16 nothing from the database was saved. Today the agent’s rule is silent. The tidiest thing is for those hours to say ‘nothing to report’”.

> **From Nadia, 18:40.** “The loans rule alerted four times about the same group, which put on a festival and has ten bookings. Can you take that group out of the rule?”.

For each one, submit:

- what you answer, in two or three sentences;
- what can be stated and what can’t, and which log you’d look at for it;
- what changes in your rules, your coverage or your alert sheets, if anything does.

**To pick up again:** save your answer before opening the solution.
