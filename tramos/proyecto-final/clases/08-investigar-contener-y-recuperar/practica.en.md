---
original: 309cb37a96d3
---
# An incident at La Percha Andariega

**Help allowed: documentation** in parts 1 to 8: the texts in this phase, the two case sheets, the two linked guides, your country’s law and the documentation for Python and SQLite. Don’t give the logs to an assistant so it tells you what happened: that’s what you’re going to practise. In part 9, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The practice adds up to 505 minutes in nine parts and doesn’t fit in one session. The two best places to stop are after part 3, with the timeline, and after part 6, before recovering.

The case is fictional and the logs are invented. **The authorisation on the case sheet is only valid for the case folder, on your computer.** Here you investigate and defend: there’s no need to repeat what the person who got in did, or to connect to their address.

**What you need from before.** Your `proyecto` folder from phase 1, with Git. La Percha Andariega is a fictional organization that lends out costumes; your copy isn’t touched, because the incident is built in another folder. The law from phase 2 and the rules from phase 7 help, and if you don’t have them each part says what to do.

The programs’ messages are in Spanish, and so are the names of files, columns and commands. You can write the tables in English.

## 1. Read five parts of two guides (40 min)

**[SP 800-61r3, from NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf).** In table 3, read the rows that start with RS.AN, analysis, on pages 28 to 30; RS.MI, containment and eradication, on 32 and 33; and RC.RP, recovery, on 34. These are the numbers printed at the foot of the page.

1. Which two things do RS.AN-06 and RS.AN-07 ask you to keep, besides the conclusion? If nobody is going to court, are the collected logs still evidence?
2. What is the difference between containment, RS.MI-01, and eradication, RS.MI-02? Give an example of each at La Percha.
3. What does RC.RP-03 ask for before using a backup? And RC.RP-05 before going back to work?

**[SP 800-86, from NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf).** Read sections 3.3, Analysis, and 3.4, Reporting, on pages 3-6 and 3-7.

4. Which two results can a well-done analysis end with?
5. What should you do when an event has two possible explanations?
6. Why isn’t the same report any use to both Simón and a theatre group?

**If something doesn’t open**, go on to part 2: the readings are enough. Write down which questions were left unanswered.

**To pick it up again:** save your answers.

## 2. Save the evidence before touching anything (40 min)

1. Go into the `proyecto` folder, update the repository, save the lab folder in a variable and copy the submission files. If you close the terminal, repeat only the `LAB` line:

   ```sh
   git -C ../ciberseguridad pull
   LAB=../ciberseguridad/tramos/proyecto-final/labs/08-investigar-contener-y-recuperar
   cp -R "$LAB/plantillas/en" etapa-8
   printf 'caso/\nevidencia/\nsin-*/\n' >> .gitignore
   ```

   The last line tells Git not to save those folders: they can be built again. On Windows, type `py` where it says `python3`. We haven’t tested the practice on Windows or on a Mac: if something comes out differently, write it down.

2. Read `ficha.en.md`, in the lab folder. It has the exact words that go in the tables.

3. Build the incident. With number 27 you’ll see the same data as the solution. With another one, the case changes:

   ```sh
   python3 "$LAB/armar.py" --numero 27 --destino caso
   ```

   Don’t open `caso/respuesta.cerrada`, `armar.py` or `resumen.py`, and don’t run `respuesta.py` yet: they have the answer. Don’t read `caso/resumen.en.md` yet either. It’s better to look at the logs before someone else’s opinion.

4. **Before opening any file in `caso/percha`**, copy the whole folder and calculate the hash of each file:

   ```sh
   cp -R caso/percha evidencia
   python3 "$LAB/huellas.py" evidencia > etapa-8/huellas.txt
   python3 "$LAB/huellas.py" caso/percha --comparar etapa-8/huellas.txt
   git add .
   git commit -m "Phase 8: evidence hashes, before touching anything"
   ```

   A **hash** (`huella`) is a number that comes from the file’s contents. Here it’s SHA-256. If the contents change, the hash comes out different. The third command compares the original with the list, and it has to say that all 37 files match: `Coinciden los 37 archivos`. The commit records when you calculated them.

   In a real system the website would be on and writing. Here it’s off, so the copy is complete.

5. **Prediction:** if you add an empty line to one log, how many hashes change? Try it on a duplicate, not on `evidencia`:

   ```sh
   cp -R evidencia sin-cuidado
   echo >> sin-cuidado/registros/ingresos.txt
   python3 "$LAB/huellas.py" sin-cuidado --comparar etapa-8/huellas.txt
   ```

6. From here on there are two folders with two uses:
   - **`evidencia/` is read and not changed.** Look at the databases with `consultar.py`, which works on a duplicate. Opening them with another program can leave new files next to them.
   - **`caso/percha/` is the one you fix**, in parts 6 and 7.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- `can't open file`: you aren’t in `proyecto`, or `LAB` is empty. `echo "$LAB"` shows its value.
- `caso ya existe` (already exists): you had already built it. If you touched something without copying it first, add `--forzar`, delete `evidencia` and repeat step 4.
- `NO COINCIDE` (doesn’t match): something changed between the copy and the comparison. Build everything again.
- **You don’t have Git.** Download the repository ZIP again, carry on without the Git commands and write down the date and time when you calculated the hashes.

**To pick it up again:** the commit with the hashes is saved.

## 3. The timeline (110 min)

1. Before looking for what happened, see which sources were logging:

   ```sh
   python3 "$LAB/juntar.py" evidencia --horas
   ```

   `sin señal` means the signal is missing. If a source is missing hours, write that row in `etapa-8/linea.csv` now, with `not known` and the name of the file. It’s easier than remembering it later.

2. Start from the only thing you’ve been told: there is a complaint. Read the messages and look for that loan:

   ```sh
   python3 "$LAB/consultar.py" evidencia/base.db "SELECT id, grupo_id, texto, recibido FROM mensajes"
   python3 "$LAB/consultar.py" evidencia/base.db "SELECT prestamos.id AS prestamo, prestamos.estado, pedidos.id AS pedido, grupos.nombre FROM prestamos JOIN pedidos ON pedidos.id = pedido_id JOIN grupos ON grupos.id = grupo_id"
   ```

   The messages are in Spanish. The complaint says a group’s loan shows as cancelled (`cancelado`), that they didn’t cancel it, and from which date they need it. Write down the request number: it isn’t the same as the loan’s.

3. `juntar.py` puts the five logs in order, and in front of each line it writes the file and the number, like `base.csv:12`. That’s your citation. Look for who cancelled that request, and change the `N` for its number:

   ```sh
   python3 "$LAB/juntar.py" evidencia --con cancelar --con pedidos/N
   ```

   You’ll see a trace. Search for the trace with `--con`: it turns up in the other sources, and one of them says from which address. Then search for the address, first across the whole week. If there are a lot of lines, narrow the time with `--desde` and `--hasta`, for example `--desde 2026-11-25T14:00 --hasta 2026-11-25T17:00`, with the times in your case.

   If the line is only in `base.csv` and `red.csv`, look at the time: it may be from when another source wasn’t logging.

4. **Prediction:** is that the only loan cancelled like this? Look for all the week’s cancellations with `--con cancelar`. For each one, answer: with which account?, from which address?, had anyone asked for it? Two cancellations can leave almost the same line and have different reasons.

5. See what else that address did before cancelling. Which pages did it open? One of them shows a person’s data. And in the hours when one source is missing, what can be seen in the others?

6. Fill in `etapa-8/linea.csv`, in order. It needs at least eight rows:

   | Column | What goes in it |
   | --- | --- |
   | `desde`, `hasta` | From and until: the moment, in UTC, as `2026-11-25T14:30:05Z` or shorter. If there’s only one, `hasta` is `-` |
   | `que_paso` | What can be seen, without saying more than the line does |
   | `fuente` | The source: the file and the line. If there are several, separate them with `;`. What comes from a table, such as which group a loan belongs to, is cited as `base.db` |
   | `certeza` | `fact`, `inference` or `not known`, as the case sheet explains them |

   Two example rows, from another case:

   ```text
   2026-11-10T11:02:14Z,-,The report is opened with the account pilar,web.jsonl:31,fact
   2026-11-10T13:00,2026-11-10T14:59,Who signed in: that log has no lines,ingresos.txt,not known
   ```

   If a text has commas, it goes in double quotes. Write down what happened before, during and after: activity that looks like the problem and is permitted goes in the timeline too.

7. Reread the `que_paso` column. Where it gives a person’s name, ask yourself whether the line shows the person or their account.

**If something fails:**

- `no such column`: check the quotes in the query. The table names are in `evidencia/base.sql`.
- A search gives zero: try with less text. `--con` tells upper case from lower case.
- The line number doesn’t match your editor: some count from zero. Use the one from `juntar.py`.

**To pick it up again:** save a commit. It’s a good place to stop.

## 4. Three explanations, and what contradicts them (50 min)

1. Write **at least three** explanations for the cancellations nobody asked for. Make them really different:
   - one in which someone used an account that isn’t theirs;
   - one with nobody meaning any harm;
   - one in which another part of the system did it, or in which they got in another way.

   For the last one, read `evidencia/web/sesiones.py`: it shows what a session is made of and what you need to have one.

2. **Prediction.** Before going back to the logs, write for each one which lines would have to be there if it were true. It goes in `esperaba_ver`.

3. Now look for what does **not** fit. Fill in `etapa-8/explicaciones.csv`:

   | Column | What goes in it |
   | --- | --- |
   | `id` | `E1`, `E2`, `E3`… |
   | `explicacion` | What would have happened, in one sentence |
   | `esperaba_ver` | What you expected to see: the trace it would leave |
   | `en_contra` | What contradicts it, with its line. If there is nothing, say so |
   | `estado` | `stands`, `contradicted` or `cannot be decided` |

4. If two explanations leave the same trace, the logs don’t separate them. Write what you would need: asking someone, for example.

5. **If you did phase 7**, run your rules on the evidence:

   ```sh
   python3 "$LAB/../07-vigilar-y-saber-cuando-no-se-ve/vigilar.py" evidencia etapa-7 > etapa-8/mis-reglas.txt
   ```

   At the end of the file, write down what they saw and what they didn’t. **Seeing nothing is also a result:** it says what your monitoring isn’t looking at. If you didn’t do it, carry on.

**To pick it up again:** save the explanations.

## 5. The assistant’s summary (50 min)

1. Now do read `caso/resumen.en.md`. It has a very confident tone. Some sentences are true, others aren’t, and for others there’s no way of knowing.

2. Fill in `etapa-8/afirmaciones.csv`, one row for each numbered sentence:

   | Column | What goes in it |
   | --- | --- |
   | `n` | The sentence’s number |
   | `veredicto` | `proven`, `contradicted` or `unsupported` |
   | `evidencia` | The file and the line. For `unsupported` it can be `-` or what you looked at |
   | `por_que` | Why, in one sentence |

   - To say **contradicted** you need something that can’t be true together with the sentence. Not appearing in the logs isn’t enough.
   - If a sentence is about the backups, check it with `consultar.py`. If it’s about how the website works, read the code.
   - Watch the small words: “all”, “nobody”, “before”.

3. Does any sentence send you back to the timeline? Correct it and write down what changed.

**To pick it up again:** save a commit.

## 6. What gets cut off first (55 min)

1. **Decide before touching.** Fill in `etapa-8/decisiones.csv`, in the order you’d do it, with two rows or more:

   | Column | What goes in it |
   | --- | --- |
   | `orden` | `1`, `2`, `3`… |
   | `que_se_corta` | What is cut off: the access or the service |
   | `que_frena` | What it stops: what the person who got in can no longer do |
   | `que_se_pierde` | What is lost: who it bothers and how much. Every cut has a cost |
   | `quien_autoriza` | Who authorises it, according to the case sheet |
   | `hasta` | Until when, or how you know it’s been enough |

   Ask yourself what they got in with, and whether there’s another door that opens with the same thing. Deciding not to cut something off is also a decision.

2. Test whether what worked before still does. The command opens the website of a duplicate on `127.0.0.1` and closes it. Change `ACCOUNT` for the one that was used. If there were two, test each one:

   ```sh
   python3 "$LAB/cortar.py" caso/percha probar ACCOUNT --evidencia evidencia
   ```

   `ENTRA` means it gets in, and `ya no entra`, that it no longer does. `sesión` is the session and `clave`, the password.

3. **Prediction:** after changing only that account’s password, what will the test say? Write it down and make your cuts. These are the two that come with the lab. After each one, repeat the test:

   ```sh
   python3 "$LAB/cortar.py" caso/percha clave ACCOUNT
   python3 "$LAB/cortar.py" caso/percha secreto
   ```

   The **secret** is the text the website signs each session with. If it changes, every open session stops being valid.

4. Is the old secret written anywhere else? Read it in `evidencia/web/ajustes.json` and look for the files it appears in. On Windows, search with your editor:

   ```sh
   grep -rl "THE SECRET" evidencia
   ```

   Decide what to do with that note and, if you need to, change it by hand in `caso/percha`.

5. Paste the commands and their output into `etapa-8/recuperacion.txt`, with the test from before and the one from after.

**If something fails:**

- `la web de esa copia no arrancó` (that copy’s website didn’t start): see whether you changed anything else in `caso/percha/web`. `evidencia/web` has the files as they were.
- The old session still gets in: look at what it’s signed with, in `sesiones.py`.

**To pick it up again:** save a commit. It’s the other good place to stop: what they used to get in no longer works.

## 7. Recover only what is needed (65 min)

1. There are five backups in `evidencia/copias`. The three from November are from that week. Check each one, for example:

   ```sh
   python3 "$LAB/consultar.py" evidencia/copias/base-2026-11-25.db
   ```

   `integridad: ok` means SQLite found no damage. A backup that opens isn’t enough. Is it from before or after the harm? Query the affected loans in it, with the `SELECT` from part 3.

2. **Prediction:** if you replaced `base.db` with the newest healthy backup from before the harm, what work from the following days would be lost? Find at least two changes in `base.csv`.

3. In `etapa-8/recuperacion.csv`, write **only** what has to go back to its state:

   | Column | What goes in it |
   | --- | --- |
   | `tabla` | `prestamos` (loans) or `pedidos` (requests) |
   | `id` | The number in that table |
   | `estado` | The state it should have had, in Spanish as in the database. The case sheet says which goes with which |
   | `de_donde` | The backup or the line that shows it |

   Each loan goes with its request: that’s two rows. If something isn’t in any healthy backup from before the harm, look for the log it was recorded in.

4. First, the rehearsal. Read each line and only then run it without `--ensayo`:

   ```sh
   python3 "$LAB/recuperar.py" caso/percha etapa-8/recuperacion.csv --ensayo
   python3 "$LAB/recuperar.py" caso/percha etapa-8/recuperacion.csv
   ```

   The changes are recorded in the `cambios` table, with the action `recuperar`. The cancellations are still there too: what happened isn’t deleted.

5. Add to `recuperacion.txt` what the backups, the rehearsal and the recovery answered.

6. Run the checker. It will say `FALLA` (fails) for the notice, which you haven’t written yet. At the end it runs the ten tasks of normal use, on a duplicate:

   ```sh
   sh "$LAB/check.sh" caso evidencia etapa-8
   ```

   Without `sh`, for example on Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\08-investigar-contener-y-recuperar\comprobar.py caso evidencia etapa-8`.

**If something fails:**

- `NO SIRVE` (no use): that backup can’t be used. Write it down and go on to another.
- `No cambié nada` (I changed nothing): one row couldn’t be done. They all go together or none does.
- **You recovered something you shouldn’t have.** In `recuperacion.csv`, give that row the state it had in the evidence and run `recuperar.py` again. The row stays: it shows you corrected it.
- Normal use doesn’t pass: read which task fails. Don’t go on to the notice until it passes.

**To pick it up again:** save a commit.

## 8. The notice and the checklist (70 min)

1. Fill in `etapa-8/aviso.md`, with its four parts. Use the law you chose in phase 2. If you didn’t do it, look on an official site for your country’s personal data law, and in it for what it says about incidents: who has to be told and how soon.
   - **If your law says nothing about telling people**, write that. The decision is still yours: is it useful for those people to know?
   - **If you decide not to tell someone**, part 3 has the reason, with what supports it.
   - The text is for a person from a theatre group: what happened, which of their data was seen, what you did, what they can do and who they can talk to. No acronyms, and no reassuring more than you should.

   It’s an exercise and doesn’t replace someone who knows the law. Don’t send the notice to anyone: the people in the case don’t exist.

2. Run the checker again, until it no longer says `FALLA`.

3. Tick this checklist only if you can point to where it is:

   - [ ] The evidence’s hashes match, and are from before touching anything.
   - [ ] Each fact cites its source.
   - [ ] What falls in the gap says “not known”.
   - [ ] The permitted activity isn’t accused.
   - [ ] What was recovered matches what you expected, and normal use passes.

   If you’d rather validate it with your agent, the request to copy is in the project’s description. As the assignment, instead of this whole practice, paste this and then the phase’s case sheet, your five tables, `recuperacion.txt`, `aviso.md`, `caso/resumen.en.md`, the lines you cite and the checker’s output:

   ```text
   Validate only this checklist:
   - The evidence’s hashes match and were calculated before touching anything. The checker’s output counts. My Git history shows the date: if I didn’t paste it, tell me what to look for and don’t count it as missing.
   - Each fact in the timeline cites a line or a file, and doesn’t say more than what can be seen there. The name of an account doesn’t prove which person it was.
   - The hours in which a source didn’t log say “not known”. What another source does show for those hours can be a fact.
   - The permitted activity that looks like the problem is explained with what justifies it, and doesn’t appear as part of the incident or among what was recovered. A row that leaves it cancelled, to correct a mistake, is fine.
   - There are three explanations or more, and for each one it says what contradicts it, or that I found nothing. It’s fine to end with one that stands, with two that can’t be separated or with none that is certain, if it says what is missing to decide.
   - Each statement in the summary has its verdict according to the case sheet’s definitions, and the proven and contradicted ones cite evidence. Don’t tell me which are the right ones: tell me whether what I cite shows what I say.
   - The decisions say what each cut stops, what is lost and who authorises it. There is a test from before and another from after. A different order is also fine if it’s explained.
   - What was recovered is only what was affected, it says where each state came from, and normal use passes.
   - The notice names the law with its link, says who is told and who isn’t and why, and separates what is known from what isn’t. Not telling anyone is also fine if the reason rests on the law and the evidence.
   Don’t give an opinion on whether I understood the case: I compare that later with the sealed answer.
   ```

4. Save everything **before opening the answer**:

   ```sh
   git add .
   git commit -m "Phase 8: investigate, contain and recover"
   ```

5. Only then, compare it:

   ```sh
   python3 "$LAB/respuesta.py" caso etapa-8 > etapa-8/comparacion.txt
   ```

   Read `comparacion.txt`. It’s in Spanish: `bien` means it matches, and `mirá`, look at this. First it says what the program put in, with the loans, the addresses and the times; the solution to this practice explains the one for case 27 in English. Where it says `mirá`, go back first to the line that explains it. If you correct something, do it in another commit and write at the end of the file what had made you believe the earlier version.

   The answer knows things the logs don’t show, because it was written by whoever built the case. If something is there and you wrote “not known”, see whether there was a line that showed it. If there wasn’t, your answer is the good one.

   When you finish, save that too:

   ```sh
   git add .
   git commit -m "Phase 8: comparison with the answer"
   ```

**To pick it up again:** the submission is saved. Part 9 is left.

## 9. No help: three messages on a Friday (25 min)

On paper. Fictional case, another incident, a month later:

> **From Simón, 10:20.** “Someone got in with Pilar’s account. To save time I’ve already changed her password and deleted the logs folder, which was full of junk from whoever got in. What do I look at now?”

> **From Teo, 12:40.** “I found last night’s backup. I’ll put all of it back and that’s that: we recover everything in one go.”

> **From Olga, 16:05.** “The website’s log was off from 2 to 6. There’s nothing for that time, so in the notice I’m putting that they didn’t see anyone’s phone number. Is that all right?”

For each one, hand in:

- what you answer, in two or three sentences;
- what can be stated and what can’t, and what you’d look at to find out;
- what is done first and what is lost by doing it.

**To pick it up again:** save your answer before opening the solution.

## Going deeper: read without running

Optional, if you did the Malware class. The incident can be solved without this, and it isn’t part of the 505 minutes.

In `para-profundizar/encontrado.en.txt`, inside the lab, there is a text that imitates a suspicious program. It’s written in an invented language: no computer can run it. Read it and write, in `etapa-8/encontrado.md`:

1. what it would do, line by line, in one sentence each;
2. what trace it would leave in the five logs, in the folder and in the hashes, and which part would leave none;
3. what can’t be known by reading it.

There is just one rule being practised: **a suspicious file is read as text and isn’t opened to see what it does.** This one is inert. With a real one, you also work on a copy and on a separate machine.
