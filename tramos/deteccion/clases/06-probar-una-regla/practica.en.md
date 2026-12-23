---
original: 8730d511f9c6
---
# A rule for the members list

The practice adds up to 190 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the finished rule. In part 7, **no help**. Everything is free and needs no account.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference.

You need Linux or macOS, with Bash and Python 3.9 or later. On Windows, WSL will do, the Linux that is installed inside Windows. Nothing else gets installed: SQLite comes inside Python, and Sigma is written and read, not run. If you can’t use a computer like that, do the cases on paper and follow the output in the solution; write “read”, not “ran”.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

**Fictional case.** The Biblioteca Rodante Amancay, a travelling library, lends books from a branch and a bus. Irene Paz, Tomás Luna and Rocío Vera work there, with the accounts `irene`, `tomas` and `rocio`. There’s an account they share, `mostrador` (front desk); a service that copies the data, `copias` (backups); and an AI agent that tidies the catalogue, `asistente-catalogo`. The database is on the host `servidor`, and the bus carries a copy on `pc-camion`.

The lab’s files are in Spanish. `exportar` is export, `socios` is members, `libros` is books, `éxito` is success, `fallo` is failure and `desconocido` is unknown.

**The hypothesis is already written:**

> Someone uses administrator permissions to take the members list. You’d see a successful `sudo` (source `ingresos`) and then, **on the same host**, a successful export of `socios` (source `base`). Between the two there are 0 to 600 seconds, with both edges included. If they fall in the same second, it isn’t known which came first; here the decision was to raise an alert anyway. It doesn’t matter if the accounts are different: with `sudo` you can switch to another one. Exports known to be by `copias` are routine and raise no alert. A repeated line isn’t another export.

## 1. Get the files and read Sigma (25 min)

1. If you don’t have the lab: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; in that case the folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/06-probar-una-regla
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/` (work), where you’ll write. **Don’t open `rotas/` (broken) or `revisar.py` until part 4:** they have the answers.
2. Read three parts of the [Sigma specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html): “LogSource”, “Detection” (“General”, “Lists” and “Maps” are enough) and “Special Field Values”. Answer in your own words and copy the short sentence you rely on:
   - What is `definition` inside `logsource` for? Does the converter use it?
   - Are two conditions in the same map joined with “and” or with “or”? And two values in a list?
   - What does it say about `null`, and who decides what effect it has?
3. Copy the hypothesis and mark its five parts: which event is searched for, what had to happen nearby, what joins them, within what time limit and what is excepted.

**To pick up again:** keep your answers and the `trabajo/` folder.

## 2. Eight events, before the rule (35 min)

All the tests start from a single successful `sudo`, by `irene`, on `servidor`, at **14:00:00**. You write the export that comes after it, or before, and whether the rule has to raise an alert.

1. On paper, make a table of eight events: at least two that raise an alert and three similar ones that don’t. Among the eight there has to be one exactly on the edge of the time limit and one with an empty actor. In the ones that raise no alert, change only one thing. Next to each one, write down which mistake in the rule it would uncover.
2. Copy them into `trabajo/casos.csv`, one per line:

   ```sh
   nano trabajo/casos.csv
   ```

   In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. The file already brings the first one, which counts as one of the eight:

   ```text
   nombre,hora,equipo,actor,accion,objeto,resultado,avisa
   a los cinco minutos,14:05:00,servidor,tomas,exportar,socios,éxito,sí
   ```

   The columns are name, time, host, actor, action, object, result and whether it raises an alert. The names can be in English. An empty value is two commas in a row. In `resultado` you write `éxito`, `fallo` or `desconocido`, and in `avisa`, `yes` or `no`. All the events are from the source `base`.
3. Before checking, write down which one makes you hesitate and why. Then:

   ```sh
   bash check.sh casos
   ```

   It compares your `avisa` column with the hypothesis. If a line doesn’t match, read the hypothesis again with that event in front of you. It doesn’t look at whether your cases are good: you’ll see that in part 4.
4. Open `trabajo/test_regla.py`. It uses `unittest`, the Python module for writing tests:
   - Each method that starts with `test_` is a test. `setUp` runs before each one and builds a new database, with the 14:00:00 `sudo`.
   - `test_casos` goes through your eight lines. `subTest` makes sure that, if one fails, the rest still get tested.
   - `agregar` (add) loads an event and `avisos` (alerts) runs the rule and returns the `id`s it raises an alert for. `assertEqual` compares that with what was expected.
5. One test is missing that doesn’t fit on one line, because it needs two exports. Write `test_repetida` where the comment says, with the same indentation as the other methods:
   - Add the export `E1` at 14:05:00. Copy the form of `agregar` that’s in `test_casos`, with the values written out.
   - Add `E2` the same way, with `hora_llegada="14:40:00"` (arrival time) and `repite="E1"`. In the table, `repite` holds the `id` of the first identical line.
   - Check that a single alert comes out, `["E1"]`.

**To pick up again:** keep `trabajo/`. The rule doesn’t exist yet and the tests are going to fail: that’s fine.

## 3. The rule in SQL, and an exception that silences too much (45 min)

1. Complete the four `____` gaps in `trabajo/regla.sql`. `e` is the export and `s`, the `sudo`.
2. On the exception’s line (“acá va la excepción”, here goes the exception), write **this version**, even if you’re suspicious of it:

   ```sql
     AND NOT e.actor = 'copias'
   ```

3. **Predict** which of your cases are going to fail. Then run the tests from `trabajo/`:

   ```sh
   cd trabajo
   python3 -m unittest
   cd ..
   ```

   If they all pass, it says `OK`. If not, for each failure it shows the case, what came out and what was expected. `Lists differ: [] != ['E1']` means that the rule stayed silent and should have raised an alert. If they all pass, your empty actor case also stays silent for another reason: load one that changes only the actor.
4. Look for the cause. This command opens SQLite in memory and asks it about three actors. Before running it, complete a table with three rows and two columns on paper:

   ```sh
   python3 -c "
   import sqlite3
   con = sqlite3.connect(':memory:')
   for actor in ('copias', 'tomas', None):
       print(actor, con.execute('SELECT NOT ? = ?, ? IS NOT ?', (actor, 'copias', actor, 'copias')).fetchone())
   "
   ```

   `1` is true, `0` is false and `None` is `NULL`. The first column is the exception you wrote.
5. Explain in two sentences why the rule stayed silent with the empty actor, and what the hypothesis said about that case. Fix the exception and run the tests again.
6. Check the rule with situations that aren’t among your cases:

   ```sh
   bash check.sh regla
   ```

   If something is missing, it says in which situation and whether the rule stayed silent (“calló”) or raised an alert it shouldn’t have (“avisó y no tenía que avisar”). It accepts any query that meets the hypothesis, returns an `id` column and gives a single row per export.

**To pick up again:** keep `trabajo/`, your table and your two sentences. This is a good place to stop.

## 4. The other way round: breaking the rule (20 min)

1. Make a copy and break it yourself. Take out the repeated lines condition:

   ```sh
   grep -v repite trabajo/regla.sql > trabajo/sin-repite.sql
   cd trabajo
   REGLA=sin-repite.sql python3 -m unittest
   cd ..
   ```

   `grep -v` copies everything except the lines that say `repite`. `REGLA=` tells the tests which file to use, only in that command. **Predict** which test fails and which list it shows. If everything passes, review `test_repetida`.
2. The `rotas/` folder brings four versions, each with a different mistake. Without opening them, write down how many you think your tests will uncover. Then:

   ```sh
   bash check.sh rotas
   ```

   First it runs your tests with a rule that meets the hypothesis: they have to pass. Then, with each broken version: at least one has to fail.
3. If a version passes all your tests (“pasa todas tus pruebas”), open it, compare it line by line with your rule and add the case that was missing. Repeat until you uncover them all.
4. Open all four. For each one write down what changed, which of your cases uncovered it and what the library would lose: does it silence too much or raise too many alerts?

**To pick up again:** keep `trabajo/` and your four sentences.

## 5. A day of logs (20 min)

1. Look at 12 November, from 13:00 to 17:00 UTC:

   ```sh
   python3 correr.py ver
   python3 correr.py senales
   ```

   The first one shows the events; a hyphen is an empty value. The second, the signals: each source on each host sends one at the start of the hour, even if nothing happens. If the signal is missing, there’s no data for that hour.
2. **Mark by hand** which exports have to raise an alert. Only then run the rule:

   ```sh
   python3 correr.py
   ```

3. Which alert would have been lost with `NOT e.actor = 'copias'`? Try it in a copy of the rule, `trabajo/con-not.sql`, and run `python3 correr.py trabajo/con-not.sql`.
4. At 15:20 the `sudo` is by `copias` and at 15:26 `asistente-catalogo` exports, at the request of `tomas`. The rule raises an alert. Does it meet the hypothesis? Does it show that the agent used `sudo`? Write down what you’d look at first.
5. At 16:15 there’s a `sudo` by `rocio` on `servidor`, and no alert. Can you write “after that `sudo` nobody exported the list”? Rely on the signals.

**To pick up again:** keep your answers.

## 6. The rule in Sigma and its card (25 min)

1. Complete `trabajo/regla.yml`: the gaps, the exception and what to do if there’s no actor. Use spaces, not tabs. A hint: put `actor: null` in a separate group. Inside `seleccion` it would be joined with “and”, and the piece would only look at exports with no actor.
2. No program reviews it. Check it against this list:
   - It names both sources, each one in its piece.
   - `group-by` names what joins the two events, and `timespan`, the time limit.
   - The names under `rules` are the `name`s of the pieces, in the order they happen.
   - Read your `condition` aloud with three actors: `copias`, `tomas` and none. It raises an alert for the last two.
   - `falsepositives` has a concrete case, not “there may be some”.
3. Complete `trabajo/ficha.md`, the card. Its parts are what it looks for, which logs it needs and how you know they’re arriving, known false positives, what it doesn’t see, first step for whoever responds, and how and when it was tested. For “what it doesn’t see”, go through the five parts of the rule and find at least three similar events that would happen without an alert. In “how it was tested”, put how many cases, which broken versions they uncover and on what data.
4. Test the card: pick the 14:40 alert and follow your “first step” with the day’s data. If you don’t get to know what to look at next, change it.

**To pick up again:** keep `trabajo/`.

## 7. A new case, with no help (20 min)

**Fictional case.** A kite workshop keeps its logs in a similar table. It wants to know if someone comes in and deletes plans straight away. `borrar` is delete, `planos` is plans, `ingreso` is sign-in and `limpieza` is cleaning:

> Someone signs in successfully and, 0 to 600 seconds later, the same account deletes `planos`. Deletions known to be by `limpieza` raise no alert. If the deletion doesn’t say who did it, it raises an alert when there was any successful sign-in within that time limit.

The rule:

```sql
SELECT b.id
FROM eventos AS b
WHERE b.accion = 'borrar' AND b.objeto = 'planos' AND b.repite IS NULL
  AND (b.actor <> 'limpieza' OR b.actor IS NULL)
  AND EXISTS (
      SELECT 1 FROM eventos AS i
      WHERE i.accion = 'ingreso' AND i.resultado = 'éxito'
        AND i.actor = b.actor
        AND strftime('%s', b.hora) - strftime('%s', i.hora) BETWEEN 0 AND 600
  );
```

And a stretch of logs, complete:

```text
id  hora      actor     accion   objeto  resultado
I1  10:00:00  ana       ingreso  taller  éxito
B1  10:04:00  ana       borrar   planos  éxito
B2  10:05:00  -         borrar   planos  éxito
I2  10:06:00  limpieza  ingreso  taller  éxito
B3  10:07:00  limpieza  borrar   planos  éxito
B4  10:10:00  ana       borrar   planos  éxito
I3  10:20:00  beto      ingreso  taller  fallo
B5  10:21:00  beto      borrar   planos  éxito
```

On paper, without running anything:

1. For each deletion, what does the rule do and what does the hypothesis ask for?
2. There’s one difference. Which condition causes it?
3. Fix the rule.
4. Write two test cases: one that fails with the earlier rule and passes with yours, and another that watches that your fix doesn’t raise too many alerts.
5. Name something allowed that the fixed rule will raise an alert for.
