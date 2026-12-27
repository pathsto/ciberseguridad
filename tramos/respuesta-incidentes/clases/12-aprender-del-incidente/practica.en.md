---
original: 463d5ba81970
---
# The folder that didn't work that day (185 min)

The practice adds up to 185 minutes in eight parts. You can stop at the end of any of them: everything is saved in `trabajo/`. The best place is after part 3.

**Help allowed: documentation** in parts 1 to 7: the texts of the class, the lab's README and the linked pages. It is for looking up how something is used, not for being given the result. In part 8, **no help**. Everything is free, with no account and, except for part 1, no internet.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later and a text editor. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

The file names, column names and field names are in Spanish. Each one is explained the first time.

## The case

**Everything is fictional.** At Radio Comunitaria Totoral, a community radio station, Marta Quiroga runs the station, Iván Sosa takes care of the systems and Lucía Ferreyra serves the public. The radio sells T-shirts and records in its online shop. `asistente-tienda` is a new AI agent that handles the orders: before changing anything in the shop it asks for permission with a notice on the phone of whoever is on duty. It isn't `asistente-programacion`, the one that puts the schedule together.

On 31 October 2027, that agent asked for permission for something that came from an email from outside, and got it. On 20 November, a buyer called because their order was going to an address that wasn't theirs. On the 21st, the shop was selling again.

Today is 22 November. Marta gives you the case file, with the timeline already solved, and the paper folder the radio had prepared for an incident. The request is for three changes, not fifteen.

- The radio is in UTC−3. **In the timeline, everything is in UTC.**
- Lucía had changed phones that week, and no longer had any number saved.
- The folder was in its place and they opened it. Finding it wasn't the problem.

## 1. Three texts (25 min)

1. In [Blameless](https://github.com/PagerDuty/postmortem-docs/blob/master/docs/culture/blameless.md), by PagerDuty, read the first two paragraphs, the one starting with “Hindsight bias” and the “Key Takeaways” box.
2. In [The Art of Asking Questions](https://github.com/etsy/DebriefingFacilitationGuide/blob/master/guide/05-the-art-of-asking-questions.md), by Etsy, read “Remember to Look for Descriptions, Not Explanations” and the table that follows. It is meant for a meeting. Here you will use it to read a case file.
3. In [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), by the UK's NCSC, read “Incident Response (IR) - developing your plan” and “Post incident review and close down”. Some parts open when you click them.
4. Answer in your own words and copy the short sentence you rely on:
   - According to PagerDuty, where do you start telling the story from to avoid hindsight bias?
   - According to Etsy, what does asking “why” do?
   - According to the NCSC, how many contact methods and how many people should you have written down?
   - Which two of the NCSC's questions about information would help you in this case?

If a page doesn't open, go on with the others and note which one was missing.

## 2. Four waits (25 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/12-aprender-del-incidente
   python3 preparar.py en
   ls trabajo trabajo/expediente trabajo/carpeta
   ```

   `trabajo` is your work, `expediente` is the case file and `carpeta` is the radio's folder. On Windows, the command may be `py` instead of `python3`; we didn't test it there.
2. Read the whole of `trabajo/expediente/linea-de-tiempo.csv`, the timeline, once, without noting anything. It has 19 rows. The columns are number, `hora_hecho` (when it happened), `hora_se_supo` (when someone at the radio knew it), `que` (what) and `evidencia` (evidence). It reads better in a spreadsheet, but don't save it from there.
3. Open `trabajo/informe.txt`, the report, with an editor. Under `# tiempos` (times), put the row number of each moment:
   - `comienzo` (start): the first time the outside app could read or change orders;
   - `deteccion` (detection): the first time someone at the radio knew something was wrong;
   - `declaracion` (declaration): when someone said it was an incident and led it;
   - `freno` (containment): when the addresses stopped changing;
   - `vuelta` (return): when the shop was selling again.
4. **Before doing the sums**, write on paper which of the four waits you think is the longest and in which one the damage grew most.
5. Work out the four on paper and note them like this: `2 d 3 h 15 min`. `comienzo_a_deteccion` is from start to detection, and so on. `mas_larga` (longest) takes the name of one of them, for example `freno_a_vuelta`.
6. Check:

   ```sh
   python3 revisar.py tiempos
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing.
7. On paper: how many addresses had been changed by the time of detection? And how many in the three hours and a bit between declaration and containment? Row 8 says at what rate.

## 3. What was known at that time (30 min)

1. Read `trabajo/expediente/pantallas.txt`, the screens. At the top is what was seen that night. At the bottom, what the agent was going to do, which was read at the radio 20 days later.
2. **First decision:** at 5:04 UTC on 31 October, 2:04 in the morning at the radio, Lucía approved request 14. Under `# momentos` (moments), complete:
   - `aprobacion_renglones` (approval, rows): the rows you rely on. Look at the `hora_se_supo` column;
   - `aprobacion_se_sabia` (was known) and `aprobacion_no_se_sabia` (wasn't known);
   - `aprobacion_pantalla` (screen): what the notice showed and what it didn't. Describe it as if you were telling someone who can't see it. Don't write what Lucía should have done.
3. **Second decision:** at 16:05 UTC on 20 November, Iván didn't pause the agent or shut the shop. Iván wrote to Marta and waited. Complete the three `espera` (wait) fields.
4. **Predict** whether it will flag any row, and check:

   ```sh
   python3 revisar.py momentos
   ```

   The program compares times. It doesn't read whether your sentences are fair: that is for you to look at.
5. Cover request 13 with your hand and read 14. Then the other way round. Write on paper how the two notices differ.

**To pick it up again:** save `trabajo/`. **You can stop here.** When you come back, reread the timeline and your three `espera` fields.

## 4. Four faults in the folder (20 min)

1. Open `contactos.csv` (contacts), `decisiones.csv` (decisions) and `registros.csv` (logs), in `trabajo/carpeta/`. Don't change anything yet. `ajustes.csv` (settings) is for the next part.
   - `decisiones.csv` says who authorises each thing (`autoriza`), who stands in (`reemplazo`) and how it is done (`como`). `apagar-tienda` is shutting the shop, `pausar-asistente-programacion` is pausing that agent and `avisar-a-compradores` is telling the buyers.
   - In `registros.csv`, `dias` is how many earlier files are kept, one per day, besides today's. `tienda` is the shop, `aprobaciones` the approvals and `agente` the agent.
2. With the timeline next to you, find **four faults**: something that was needed between 31 October and 21 November, and the folder didn't give. One of them isn't in any row, because the row is missing.
3. Note them in `trabajo/fallas.csv` (faults), one per line:
   - `archivo` (file) and `fila` (row): where it is. If the row doesn't exist, write `missing`;
   - `que_falta` (what is missing): in a sentence;
   - `renglon`: the row of the timeline where it showed.

   A text with commas goes in double quotes.
4. In `informe.txt`, complete `dias_sin_registro` (days without a log): how many files of the shop log are missing, from the day of the start to the first one there is.
5. Check:

   ```sh
   python3 revisar.py fallas
   ```

## 5. Eight proposals (20 min)

1. Read `trabajo/expediente/propuestas.txt`, the proposals, and `trabajo/carpeta/ajustes.csv`, which says how the shop and the agent are set up today. Its rows are the approval screen, the alert for a new app, the review of apps and the requests at night.
2. **Mark on paper the three you like best**, without thinking much about it.
3. Run each one through the timeline, as in the third reading. In `trabajo/pasadas.csv`, write:
   - `renglon`: **the first** row that would have said something else, or `none`;
   - `que_cambia` (what changes): what it would have said. If it doesn't change any, why.
4. Check:

   ```sh
   python3 revisar.py propuestas
   ```

5. Which ones shorten a wait, and which only let you see something that was lost? Are they still the three you marked?

## 6. Three changes, with their test (30 min)

1. Choose three. They can be from the list or your own: call your own `N1`, `N2` or `N3`. They are valid if they change a row and can be tested in the folder.
2. In `trabajo/cambios.csv` (changes), write one line for each:
   - `propuesta` (proposal), `cambio` (change) and `renglon` (row);
   - `responsable` (person responsible): a single person from the radio;
   - `fecha` (date): like this, `2027-12-10`, from today on;
   - `prueba` (test): with four parts separated by bars, as explained below;
   - `que_no_prueba` (what it doesn't prove): what is left to check even if the test passes.
3. The test asks the folder a question: `file | row | column | condition`. The row is what its first column says. For example, these two **already pass today**, so they are no use to you:

   ```text
   registros.csv | agente | dias | >= 90
   decisiones.csv | avisar-a-compradores | reemplazo | has lucia
   ```

   There are six conditions: `>= 90`, `<= 5`, `= text`, `has text`, `does not have text` and `has something`, which asks for it not to be empty. You can ask about a row that doesn't exist yet. The column, though, has to exist.
4. **Predict** why each one will fail. Don't touch the folder yet. Run:

   ```sh
   python3 revisar.py cambios
   ```

   All three have to fail with the folder from before, and the program shows you what it found. If one fails for a reason other than the one you expected, correct the test.
5. Now do correct `trabajo/carpeta/` the way it will be once the changes are made. Do two things:
   - **your three changes**;
   - **the four faults from part 4**, if they weren't among the three. The numbers are in `trabajo/expediente/telefonos.txt`. If you add a decision, complete its four columns and give it a name like the others, with what is done and to whom, in Spanish: `apagar-` to shut, `pausar-` to pause, `avisar-a-` to tell.
6. Run the same tests, without changing them:

   ```sh
   python3 revisar.py carpeta
   ```

   Now they have to pass.

The program reads paper. `registros.csv` saying 90 doesn't make the shop keep 90 days: someone has to change it there, and look again. That is what `que_no_prueba` is for.

## 7. Two new situations (15 min)

1. Close the timeline. Read `trabajo/expediente/situaciones.txt`.
2. Answer **using only your corrected folder**, under `# situaciones` in `informe.txt`: `s1_quien` (who), `s1_telefono` (phone number) and the same for `s2`. `s2_archivo_del_10` (file for the 10th) takes `yes` or `no`. If something isn't in the folder, don't answer it from memory: correct the folder.
3. Complete `no_se_sabe` (not known): which question about this incident was left without an answer, and why.
4. In `trabajo/bitacora.csv`, the log, note at least two entries:
   - a `decision`: the three changes, with their reason and who runs the tests again;
   - a `question`: what remains open.

   The columns are `numero` (number), `hora_hecho` (when it happened), `hora_anotado` (when it was written), `quien` (who), `tipo` (type), `que` (what), `motivo` (reason), `evidencia` (where it can be checked) and `corrige` (the number of the entry it corrects, if any). Times go in UTC, like this: `2027-11-22T15:00:00Z`.
5. Check everything together:

   ```sh
   python3 revisar.py
   ```

## 8. The dog day care (20 min)

On paper and with **no help**. Fictional case.

A dog day care has an agent, `turnos`, that answers the families' emails. Perla runs it alone. Times are in UTC, and 6 August 2027 is a Friday.

| | Happened | Known | What |
| --- | --- | --- | --- |
| 1 | 3 Aug, 10:00 | 3 Aug, 10:00 | A family asks by email for their dog's vaccines |
| 2 | 3 Aug, 10:05 | 6 Aug, 12:20 | The agent sends them the whole spreadsheet: 40 dogs, with each family's phone number |
| 3 | 4 Aug, 9:00 | 6 Aug, 12:00 | The family writes: “I got more than I should have”. The report lands in an inbox that is read on Fridays |
| 4 | 5 Aug, 16:00 | 6 Aug, 12:20 | The agent sends the same spreadsheet to two other families |
| 5 | 6 Aug, 12:00 | 6 Aug, 12:00 | Perla opens the inbox and reads the report |
| 6 | 6 Aug, 12:20 | 6 Aug, 12:20 | Perla looks at the agent's log and declares the incident |
| 7 | 6 Aug, 12:25 | 6 Aug, 12:25 | Perla pauses the agent, as the folder says |
| 8 | 9 Aug, 12:00 | 9 Aug, 12:00 | The agent answers again |

Four changes are proposed:

- **A.** A button to pause the agent in one second.
- **B.** Have reports of “I got more than I should have” reach Perla's phone right away.
- **C.** Let the agent read only the dog of the family that is writing.
- **D.** Remind the agent, in its instructions, that personal data is important.

1. Say which row each of the five moments is and work out the four waits.
2. An acquaintance writes: “Perla left the report unanswered for two days”. Write it again, with what was known on 5 August.
3. Run the four proposals through the table. Which one changes more rows than just the first? What do you say about D?
4. Choose two and say why not the others.
5. For one of the two, write the person responsible, a date, a test that fails today and what it doesn't prove. The test can't use real families' data.

Save your answer before opening the solution.
