---
original: 3740ef31bad8
---
# Five failures and a sign-in, in ten minutes

The practice adds up to 205 minutes in seven parts. You can stop at the end of any of them: “To pick it up again” says what to save. If you do it in two sessions, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 and 3 to 6: the class texts, the lab’s README and the SQLite pages. It’s for looking up how to write something, not for being given the result. In parts 2 and 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**You need** Python 3.9 or later, which already comes with SQLite. Nothing else gets installed. The `bash check.sh …` commands are a shortcut for Linux, macOS and WSL. On Windows without Bash, write `py taller.py comprobar …` instead, and `py` where it says `python3`.

All the data is made up. The program reads files on your computer and doesn’t use the network. Commands, file names and program output are in Spanish; the words you need are explained as they come up.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the lab’s README.

## The case and the rule

**Fictional case.** The Biblioteca Rodante Amancay takes books around in a bus. Irene Paz, Tomás Luna and Rocío Vera work there. A service, `copias` (backups), saves a copy of the catalogue every night, and an AI agent, `asistente-catalogo`, corrects catalogue records. The logs come from two sources: `ingresos` (sign-ins), with those of five machines, and `base` (database), with those of the catalogue. All the clocks agree to the second.

The question is: **were there five failed sign-ins and then a successful one, by the same identity, within ten minutes?** Written so that no doubts are left:

- You look at each **successful sign-in** with an empty `repite`, and at that identity’s previous 600 seconds. A failure from exactly 600 seconds before is in.
- **Certain failure:** its `repite` is empty and it happened at least one second before the sign-in.
- **Possible failure:** any failure in the window, including those with a value in `repite` or with the same time as the sign-in.
- **avisa** (alert): five certain failures or more. **dudoso** (doubtful): it doesn’t get there with the certain ones, and it does with the possible ones. **no:** not even then.
- A successful sign-in in the middle doesn’t set the count back to zero.

## 1. Prepare and read (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the folder is then called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/04-unir-por-tiempo
   python3 --version
   python3 taller.py preparar
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar` creates `trabajo/`, with two databases and four files to complete.
2. Read §§2.2.1 (“Frame Type”) and 2.2.2 (“Frame Boundaries”) of [Window Functions](https://www.sqlite.org/windowfunctions.html), in the SQLite documentation. You can skip what it says about `GROUPS`. Answer in your own words and copy the sentence or the condition you rely on:
   - What does `ROWS` count and what does `RANGE` compare?
   - How many terms can the `ORDER BY` of a `RANGE` window with a number before `PRECEDING` have?
   - The current row is worth 1000 and the window starts at `600 PRECEDING`. Is a row worth 400 in? Do the sum with the condition in the table, the `ASC start` one.
   - With `RANGE`, what happens to the rows that are worth the same as the current one?

   If the page doesn’t open, go on with what the second reading says and note that this item was left undone.

**To pick it up again:** save the four answers.

## 2. By hand, on a line (30 min)

These are the twenty sign-ins from one morning, 17 November 2026, in UTC. They’re also in the first database, which you can see with `python3 taller.py mostrar`. In `resultado`, `fallo` is failed and `éxito`, successful.

```text
id               hora                  equipo     actor       identidad   resultado  repite
ingresos.log:1   2026-11-17T13:56:10Z  puesto-1   rocio       Rocío Vera  fallo      NULL
ingresos.log:2   2026-11-17T13:57:02Z  puesto-1   rocio       Rocío Vera  fallo      NULL
base.log:1       2026-11-17T13:58:20Z  catalogo   rocio.vera  Rocío Vera  fallo      NULL
base.log:2       2026-11-17T13:59:41Z  catalogo   rocio.vera  Rocío Vera  fallo      NULL
ingresos.log:3   2026-11-17T14:00:05Z  archivos   copias      copias      fallo      NULL
ingresos.log:4   2026-11-17T14:00:30Z  puesto-1   rocio       Rocío Vera  fallo      NULL
ingresos.log:5   2026-11-17T14:00:40Z  archivos   copias      copias      éxito      NULL
ingresos.log:6   2026-11-17T14:01:15Z  puesto-1   rocio       Rocío Vera  éxito      NULL
ingresos.log:7   2026-11-17T14:10:00Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:8   2026-11-17T14:12:05Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:9   2026-11-17T14:14:30Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:10  2026-11-17T14:17:10Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:11  2026-11-17T14:19:05Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:12  2026-11-17T14:20:01Z  puesto-2   tomas       Tomás Luna  éxito      NULL
ingresos.log:13  2026-11-17T14:31:00Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:14  2026-11-17T14:32:15Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:15  2026-11-17T14:33:40Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:17  2026-11-17T14:33:40Z  bibliobus  irene       Irene Paz   fallo      ingresos.log:15
ingresos.log:16  2026-11-17T14:35:05Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:18  2026-11-17T14:36:20Z  bibliobus  irene       Irene Paz   éxito      NULL
(20 filas)
```

`actor` is the name each system stored; `identidad`, whose name it was. The program has already done that join with the `identidades` table.

`id` is the file and the line number. Lines are numbered as they arrive, not by the time of the event: `ingresos.log:17` is from 14:33:40 and `ingresos.log:16`, from 14:35:05. That’s why the number can’t break a tie either. The full table, `eventos`, also has `origen` (origin): the address the action came from, or `NULL` if the line doesn’t say.

1. On paper, draw one timeline per identity, from 13:55 to 14:40, and place the twenty events. Mark the failed ones, the successful ones and the one with a value in `repite` differently.
2. Circle each successful sign-in. From there, measure ten minutes back and count the certain failures and the possible ones.
3. Open `trabajo/a-mano.txt` with a text editor and write one line for each successful sign-in: its `id` and `avisa`, `dudoso` or `no`.
4. Before checking, note which one gives you the most doubts. Then:

   ```sh
   bash check.sh a-mano
   ```

   It says which line to look at again, not the answer.
5. What would you have answered about Rocío Vera if you had looked at the `actor` column instead of `identidad`?

**To pick it up again:** save the drawing. It’s the reference for parts 3 and 4.

## 3. First way: by clock hour (25 min)

1. With your drawing, predict which rows this question gives: which identities have, in the same clock hour, five failures or more with no `repite`, and at least one successful sign-in?
2. Write it in `trabajo/por-hora.sql`. It has to return the columns `identidad` and `hora_de_reloj` (clock hour, for example `2026-11-17 14`); you can add others. The view `ingresos` has the columns you saw with `mostrar`, plus `fuente` (source) and `hora_llegada`. In SQLite, `SUM(resultado = 'fallo')` adds 1 for each row that matches.

   ```sh
   python3 taller.py correr trabajo/por-hora.sql
   bash check.sh por-hora
   ```

   The check uses these records, those in the second database and others made at random. It looks at the result, not at how the query is written.
3. Compare with your list made by hand. Two differences matter: a case that was lost and one that shouldn’t be there. For each one, write the times that explain it.
4. What would happen to the lost case if the whole sequence had taken place ten minutes later? What does that tell you about this way of counting?

**To pick it up again:** save the query and the two explanations.

## 4. Second way: a window that moves (50 min)

1. Write the rule in `trabajo/regla.sql`. It has to return `id`, the successful sign-in’s, and `veredicto` (verdict), which says `avisa` or `dudoso`. Start from the nursery example, in the second reading, and change what’s needed. It helps to go step by step, and to run each one:
   - the rows of `ingresos` with the time in seconds;
   - next to each row, the **possible** failures;
   - next to them, the **certain** failures, with another window;
   - only the successful sign-ins with no `repite`, with their verdict. `CASE WHEN … THEN 'avisa' ELSE 'dudoso' END` picks between two texts.

   ```sh
   python3 taller.py correr trabajo/regla.sql
   ```

2. Compare row by row with your list made by hand. If they don’t match, don’t change either of them yet: look for an event that one counts and the other doesn’t.
3. In a copy, change `RANGE` to `ROWS` in both windows and run it again. Which case appears? What does the 600 mean now? Predict it before running it.
4. Go back to your drawing. By how many seconds did Tomás Luna miss the alert? What would you write if someone says “it’s one second, it doesn’t matter”?

**To pick it up again:** save `regla.sql`. This is a good place to stop.

## 5. On the edge, tied and late (30 min)

The second database, `bordes` (edges), has the whole of 18 November. Look at the sign-ins:

```sh
python3 taller.py mostrar --base bordes
```

1. **Without running the rule**, complete the table for these successful sign-ins. The last column is for what decides the case.

   | Sign-in | Certain | Possible | Verdict | What decides it |
   | --- | --- | --- | --- | --- |
   | Irene Paz, 12:00:00 | | | | |
   | Tomás Luna, 12:24:10 | | | | |
   | `copias`, 13:02:00 | | | | |
   | Rocío Vera, 14:37:30 | | | | |
   | `asistente-catalogo`, 16:05:00 | | | | |
   | Tomás Luna, 17:14:00 | | | | |

2. Run both ways and compare. Which rows of `por-hora` aren’t an alert from the rule, and why? Which alert from the rule isn’t in `por-hora`?

   ```sh
   python3 taller.py correr trabajo/regla.sql --base bordes
   python3 taller.py correr trabajo/por-hora.sql --base bordes
   bash check.sh regla
   ```

3. **What was known.** The bus was offline for a while, and one of Rocío Vera’s failures arrived late. Copy your rule into `trabajo/a-tal-hora.sql` (“at such a time”) and add the condition `hora_llegada <= :corte`. `:corte` (cut-off) is an empty slot: the program puts there the time you give it. Predict what comes out at each time and check:

   ```sh
   python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T14:40:00Z
   python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T15:40:05Z
   bash check.sh a-tal-hora
   ```

   Whatever arrived exactly at the cut-off time counts as arrived.
4. At 15:10, was there any way to notice that something was missing? Each source on each machine sends one **signal** (`señal`) per hour, even when nothing happens. Save this in `trabajo/senales.sql` and run it with `--base bordes --corte 2026-11-18T15:10:00Z`:

   ```sql
   SELECT fuente, equipo, MAX(hora) AS ultima_senal
   FROM eventos
   WHERE accion = 'señal' AND hora_llegada <= :corte
   GROUP BY fuente, equipo;
   ```

5. Write the message you would have sent at 15:10: what the rule gave and what couldn’t be known yet.

**To pick it up again:** save the table and the message.

## 6. Choosing the time limit, and two things that are only close (25 min)

1. Copy `regla.sql` into `trabajo/plazo.sql` (time limit). Run it on `bordes` with 300, 1800 and 3600 instead of 600, and note which cases come in and which go out. Change the number in both windows.
2. Look at the events of the case that only appears with 3600. How are they different from those that appear with 1800? Does that prove it’s someone making mistakes? Why?
3. Choose a time limit for the library and write three lines: which one, what it leaves out and what it would cost to make it longer.
4. **A close pair.** At 22:00:04 a sign-in by Irene Paz failed, four seconds after the backup started. Someone concludes: “the backup blocks the sign-ins”. Save this in `trabajo/cerca.sql` and run it on `bordes`:

   ```sql
   SELECT id, hora, equipo, actor, accion, resultado, original
   FROM eventos
   WHERE accion <> 'señal' AND hora >= '2026-11-18T21:55:00Z'
   ORDER BY hora;
   ```

   Which piece of data shows that the backup isn’t needed to explain that failure? Point to the column and the value. Was it enough to say that they’re different machines?

**To pick it up again:** save your three lines and the piece of data from item 4.

## 7. The museum door (20 min)

**No help**, on paper.

**Fictional case.** A lighthouse museum has two doors with a card reader, `norte` (north) and `sur` (south). Its rule: **three rejections and then a pass, by the same person, within five minutes**. The edge is in, and what’s certain and what’s possible are counted as in the practice. These are the complete records for 2 December 2026, in UTC. They all arrived right away, except `g`. `rechazo` is a rejection, `pase`, a pass, and `llegada`, the arrival time:

```text
id  hora      puerta  persona  resultado  repite  llegada
a   10:57:30  norte   Lía      rechazo
b   10:58:10  norte   Lía      rechazo
c   10:59:50  norte   Lía      rechazo
d   11:02:30  norte   Lía      pase
e   11:20:00  sur     Bruno    rechazo
f   11:21:00  sur     Bruno    rechazo
g   11:21:00  sur     Bruno    rechazo    f       12:05:00
h   11:23:00  sur     Bruno    pase
i   11:40:00  sur     Nora     rechazo
j   11:41:00  sur     Nora     rechazo
k   11:43:20  norte   Nora     rechazo
l   11:43:20  sur     Nora     pase
m   11:50:00  sur     Omar     pase
n   11:51:00  sur     Omar     rechazo
o   11:52:00  sur     Omar     rechazo
p   11:53:00  sur     Omar     rechazo
q   11:56:10  sur     Omar     pase
```

Someone summed it up: “Bruno, Nora and Omar raise an alert: all three have three rejections and a pass at 11. Lía doesn’t, because Lía’s rejections are from 10”. Hand in:

- the verdict for each pass, at 11:30 if it had already happened and at 12:10, with the ids that support it;
- the summary, rewritten so that it holds up;
- the shortest time limit, in seconds, with which Omar would raise an alert.

**To pick it up again:** save your submission before opening the solution.

## What to hand in

- the answers to part 1 and the photo or copy of your drawing;
- `por-hora.sql`, `regla.sql` and `a-tal-hora.sql`, with what `bash check.sh` said;
- the table from part 5, the 15:10 message and your time limit with its three lines;
- the piece of data for the close pair and the museum door.
