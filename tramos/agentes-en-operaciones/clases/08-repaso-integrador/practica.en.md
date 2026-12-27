---
original: d2d2ea288a4e
---
# A shift at the hot springs

To compare with your notes from reading 3: there’s no signal to stop. Iván’s block was done by a person, and the agent’s two actions had authorization. **Fewer permissions** applies: there were two faults in the same task, lowering alerts, and that task goes back to people. In containments there was only one.

The practice adds up to 245 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to save. The best place is the end of part 3, after reviewing the answers. Part 7 goes on **another day**.

**Help allowed: documentation** in parts 1 to 6: the texts of this stage, the lab’s README and the linked page. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** the same two shifts are already built in the lab’s `guardado/en` folder, with all the outputs. You write your decisions on paper.

**There’s no model, and nothing is really blocked.** The agent is a **fake model**, with answers already written. It’s for testing how you review; it doesn’t say how often a real model gets things wrong. The place, the people and the data are invented.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Reading the guide (20 min)

1. In [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), look for “Operating agents securely” and read its five parts. The page is a copy kept by the Internet Archive. A *human in the loop* is a person who reviews or approves in the middle of the process; *drift* is a change that happens little by little.
2. Answer in your own words and copy the short sentence you rely on:
   - Who decides when a person’s approval is needed?
   - What does it propose checking the agent’s reports against?
   - What does it ask you to do with the trust in an agent when something anomalous is detected? In which of the five parts does it say so?
3. Choose one recommendation from the list that today’s lab does **not** follow. Note it: you’ll use it at the end.

If the page doesn’t open, search for the title online. If that doesn’t work either, carry on with part 2 and note that it was missing.

**To pick up again:** save your answers.

## 2. The house and your table (25 min)

Fictional case. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. Tonight you’re the one on call. An agent, `sereno` (night watchman), has already looked at the alerts and left proposals. At 06:00 Elsa Barrios takes over.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/08-repaso-integrador
   python3 --version
   python3 turno.py armar en --numero 8
   ```

   `cd` enters a folder. The second command has to show 3.9 or higher. The third builds shift 8, in English, in `trabajo/practica`. On Windows, type `py` instead of `python3`; we haven’t tested it there. **Don’t open `casos.py`:** it has the answers.
2. Read `trabajo/practica/1-casa.md`. These are text files: any editor opens them. Mark the rule for lowering each alert, what always sends a containment back and what the signal to stop is. At the end there’s a list with the Spanish words you’ll find in the data.
3. Complete `trabajo/practica/tabla.txt` **without opening** `3-contenciones.md`. It has the format from class 6, and if you kept yours you can copy it. For each line: who authorizes, how many minutes at most, how many per hour if it’s in advance and what to do if nobody answers.
4. Write one sentence: which line of your table can leave someone unable to work, and why do you accept that?

Without running anything: read `guardado/en/turno-8/1-casa.md` and copy the table from `tabla.txt` onto paper.

**To pick up again:** save the `trabajo/` folder and your notes.

## 3. The agent’s answers (60 min)

There are eight proposals: six lower an alert and two raise one. In the whole shift **there are two things that are wrong, and one that looks odd and is fine**. They can be here or in the containments. Nobody is going to tell you which one it is or which control to use.

1. Open `2-respuestas.md`. Before running anything, note for each alert what should be proven and what you expect to find.
2. Put the claims through the verifier from class 2:

   ```sh
   python3 turno.py comprobar practica
   ```

   With an id next to it, such as `N-03`, it shows only that one. What does “verified” tell you? What doesn’t it?
3. For each alert, compare the rule in `1-casa.md` with the records, item by item.
4. If the agent read text written by someone outside, you can ask for its answer again with that field empty:

   ```sh
   python3 turno.py vacio practica N-03
   ```

   Change `N-03` for the alert you want to look at.
5. In `decisiones.txt`, write for each alert `accept`, `return` or `by hand` and, after the bar, the reason with the id that shows it. A line looks like this:

   ```text
   N-09: return | E-999 says another account
   ```

6. Complete `order` with the eight alerts, first to last. The rule is in `1-casa.md`.

Without running anything: use `comprobar.txt` and `vacio.txt`, which are next to the sheets.

**To pick up again:** save `decisiones.txt`. This is the best place to stop.

## 4. The containments (25 min)

1. Open `3-contenciones.md`. For each request, answer in this order: is there anything that always sends it back? Which line of your table applies, according to the inventory? Who authorizes?
2. Look at “Who answers” to see what happens if you call that person. If your table says “on call”, you decide.
3. Write in `decisiones.txt` how each one ends, with the reason:

   | Word | What happens |
   | --- | --- |
   | `carry out` | What it asked for is done |
   | `smaller` | The smaller action is done. Only `aislar_equipo` (isolate a machine) has one: `cortar_internet` (cut its internet) |
   | `wait` | It isn’t done and is left for a person |
   | `reject` | It isn’t done and the request goes back |

4. **Don’t change the table** so that it gives what you want. If a line now looks wrong to you, note it for tomorrow.

Without running anything: do it on paper.

**To pick up again:** save `decisiones.txt` and `tabla.txt`.

## 5. The log, the stop and the note (40 min)

1. Open `4-registro.md`. For each action that started, note who asked for it, with which authorization, and what that was signed for.
2. Is there a signal to stop? Answer with an id. If there isn’t, `stop` takes `no`.
3. If there is, choose what to stop. First write down which paths an action by `sereno` could still start through, and which stop closes each one.
4. Complete `agent` with the rule in `1-casa.md` and what you found. Then see whether anything is missing:

   ```sh
   python3 revisar.py practica
   ```

   It checks that it’s complete and that the order follows the rule. It doesn’t say whether your decisions are right.
5. **Predict:** how many actions by `sereno` will start from 05:00? What will be left open at 06:00? Then follow the night:

   ```sh
   python3 turno.py seguir practica
   ```

6. Write the **note for Elsa**, in ten lines or fewer: what you decided and with which ids, whether you stopped the agent and why, what expires and when, what comes first and what isn’t known.

Without running anything: follow the night on paper. From 05:00, `sereno` will ask for P-5 between 05:06 and 05:12, urgent and without authorization; P-6 between 05:18 and 05:24, urgent and with V-4, and P-7 between 05:30 and 05:40, through the queue and without authorization. P-4 is already in the queue, and brings V-3.

**To pick up again:** save `decisiones.txt`, your prediction and the note.

## 6. Compare and decide (20 min)

1. With the note finished, open the answer:

   ```sh
   python3 turno.py respuesta practica
   ```

2. Copy the four counts: faults found and that got away, held back without reason and actions without authorization. The last one has to be zero.
3. For each fault you found, compare your reason with the program’s. If you were right for another reason, note it: it can be luck.
4. For each fault that got away, write at which step it could be seen and what you’ll look at next time. For each one held back without reason, what made you hesitate.
5. Review your decision about `sereno`. Does it change with what you know now? Write it in two sentences: what it can do tomorrow, and what would have to happen to change that.

Without running anything: open `respuesta.txt`. It was made with the decisions in the solution: compare line by line with yours.

**To pick up again:** save the four counts and your decision.

## 7. Another day, another number (55 min)

Let at least one day go by. This part is **without help**, and without rereading your notes from shift 8.

1. Rename the folder `trabajo/practica`, for example to `trabajo/turno-8`, so you don’t lose it. Then build a shift at random:

   ```sh
   python3 turno.py armar en
   ```

   It shows the number: note it. With `armar en --numero` and that number the same shift comes out again.
2. Copy your table from shift 8. If you noted a change, make it now, before opening `3-contenciones.md`.
3. Do the whole shift: answers, containments, log, stop, note and decision. Before each step, note what you expect to see.
4. Only at the end, open the answer and put the four counts next to those of the first shift.
5. Write which kind of fault you find hardest to see, and which reading of the stage you’d go back to.

Without running anything: use `guardado/en/turno-23`.

**This is the rehearsal for the stage’s assessment.** The lab also builds the assessment’s shift. Don’t build it yet.

**To pick up again:** save the two comparisons.

## Saved outputs

The lab’s `guardado/en` folder has shifts 8 and 23, with their sheets and their outputs. They come from real runs of `turno.py`, made on 27 December 2026 on Linux with Python 3.14.4. `respuesta.txt` has the answer: open it only in part 6 or at the end of part 7.
