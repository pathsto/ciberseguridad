---
original: 2f50f24d81a4
---
# Week number 15

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 3, with the cases already in order.

**Help allowed: documentation.** The stage’s texts, your notes, the lab’s README and the SQLite and Python manuals. Use them to look up how something is written, not to be given the query or the conclusion. Everything is free and needs no account.

**This time there are no written steps.** Each part says what has to be done by the end; what to look at and with which query is up to you. Before each one, write in `trabajo/antes.md` what you expect to see. Afterwards, what came out.

You need Linux or macOS, with Bash and Python 3.9 or later. On Windows, WSL will do. If you can’t use a computer like that, follow the outputs in the solution and write down “read”, not “run”.

**If something fails, don’t go on to the next part.** Write down the command and the message, and look at “If something fails” in the README. If you’re stuck for more than fifteen minutes on a part, write what you know and what you’re missing, and go back to the reading for that step.

**Fictional case.** The Amancay Mobile Library (Biblioteca Rodante Amancay) lends books at one main site and from a bus. Irene Paz, Tomás Luna and Rocío Vera work there. There’s a shared account, `mostrador`; a backup service, `copias`; and an AI agent that tidies the catalogue, `asistente-catalogo`. It’s your turn to review a week of logs. The README explains the tables, the library’s rules and the card for each detection rule. The programs’ messages are in Spanish; the README translates the ones you need.

## 1. The route, with the name NIST gives it (15 min)

1. Reread **DE.AE**, with all its parts, in table 3 of the [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) guide: it’s on pages 25 and 26 of the document. The parts are DE.AE-02, 03, 04, 06, 07 and 08; the guide has neither 01 nor 05. *CTI* is cyber threat intelligence, information about threats. *SIEM* and *SOAR* are programs that gather logs and automate responses. If the guide doesn’t open, the text of those parts, without the recommendations, is in Spanish in the [CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf).
2. Next to each part, write in which of the seven steps from the first reading you’re going to do it. One can go in more than one step.
3. Which of your steps isn’t directly asked for by any of those parts? Which part will you **not** be able to do with this week of data?
4. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/15-repaso-integrador
   python3 --version
   bash preparar.sh 15
   python3 semana.py consulta "SELECT * FROM esperadas"
   ```

   `python3 --version` has to show 3.9 or a higher number. The 15 is the number of the week: with the same one, everyone gets the same. **Don’t open the other programs:** they have the answers.
5. Read the whole README, especially the cards for the three rules.

**To pick up later:** save your DE.AE table.

## 2. What there is and whose it is (35 min)

By the end you need:

- **`trabajo/fuentes.csv`**, with each stretch of the week in which a source on a machine sent no data. Keep the query that shows it at hand.
- **`trabajo/unir.sql`**, with the identity of each event that isn’t a signal. Check for yourself that as many rows come out as there are events.

Also write down whether any source arrived late, and what that changes.

**To pick up later:** save `trabajo/`.

## 3. From the alerts to a queue (25 min)

1. **Before seeing the alerts**, write in `antes.md` your criterion for ordering cases.
2. Run the rules. All three, as they came:

   ```sh
   python3 semana.py alertas
   python3 semana.py probar
   ```

3. By the end you need **`trabajo/casos.csv`**: each alert in a single case, the cases in order and a reason for each place. If your criterion gives you an order you’re not convinced by, change the criterion, not the place, and write down why.

**To pick up later:** save `trabajo/`. This is the best place to stop.

## 4. Investigate (30 min)

Start with the first one in your queue. If you close it as an allowed activity, or if it can’t be determined, go on to the next, until you find a **real problem**. It may well be the first one already.

For each case, write two or more explanations before running queries, and choose the query that best separates them. Look at what that account and that address did **before and after** the alert, in every source.

By the end you need **`trabajo/cierres.csv`**, with one line for each case you closed. In `citas` for the real problem go the event that shows what was done with the members’ data and what happened next.

**To pick up later:** save `trabajo/` and your explanations.

## 5. Tell it (30 min)

By the end you need:

- **`trabajo/linea.csv`**, with the real problem’s case: from the first trace to the last, with the times corrected and in that order. If there were many failures or many reads in a row, the first and the last are enough. Include the end of the session.
- **`trabajo/preguntas.csv`**, with the four questions Irene asks you. You can see them with `python3 semana.py preguntas en`.
- **`trabajo/nota.md`**, for whoever carries on with the case without having seen anything. It has to say whether you escalate and by which criterion.

Then, one more question for each line of the timeline: according to its card, which rule should have raised an alert for this? **One stayed silent.** Write which one, for which event and which part of the query you think is failing. Don’t touch it yet.

**To pick up later:** save `trabajo/` and your diagnosis.

## 6. Compare with the answer (15 min)

1. First check that the files can be read. This doesn’t say whether they’re right:

   ```sh
   bash check.sh forma
   ```

2. **Write which of the six parts you trust least**, and why. Then:

   ```sh
   bash check.sh
   ```

   It compares sources, join, cases, closures, timeline and questions. If something’s missing, it says what to look at. Correct it and write down what had led you astray.
3. Ask for the whole answer:

   ```sh
   python3 semana.py respuesta en
   ```

4. Answer: what did you find? What got away from you? Was the gap reported as a gap, in the questions **and in the note**? Was that your diagnosis of the rule?

**To pick up later:** save your four answers.

## 7. Fix the rule (30 min)

1. Add to `trabajo/pruebas.csv` the case that got away, as short as you can. Look at the ones already there to see the form, and don’t delete any.
2. **Predict** what will come out and run the tests. The new case has to fail. If it passes, it doesn’t show the cause:

   ```sh
   python3 semana.py probar
   ```

3. Fix the query in `trabajo/reglas/`. Change only what contradicts the card.
4. Run all the tests again, and then the rules on the week. Beforehand, write how many new alerts you expect:

   ```sh
   python3 semana.py probar
   python3 semana.py alertas
   ```

5. Check the fix with tests you haven’t seen:

   ```sh
   bash check.sh regla
   ```

   Any query that meets the card is accepted.
6. Write in two sentences what you now know about that rule and what you don’t.

**To pick up later:** rename the folder, with `mv trabajo semana-15`. You’ll need it to compare when you do the other week.
