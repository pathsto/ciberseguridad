---
original: 76c88a978f8b
---
# Open the shop again (205 min)

The practice adds up to 205 minutes in seven parts. You can stop at the end of any of them: everything stays in `trabajo/` (work). **The best place is after part 3:** there are two halves, and it is best to do them on different days.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free, with no account and, except for part 1, no internet.

**Before checking,** write what you expect to see. **Afterwards,** compare and explain the difference.

You need Python 3.9 or later, which already includes SQLite. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**It is all fictional.** Radio Comunitaria Totoral sells T-shirts and records. Marta Quiroga is the director, Iván Sosa looks after the systems and Lucía Ferreyra deals with the public. Omar helps with the sales.

On 17 August 2027, Lucía sees a mug at 600 pesos. It costs 6,000. At 13:05 UTC, Iván isolates `tienda` (shop), the machine where the sales run. Then Iván copies its disk and turns it off. **You carry on from there, on the 18th.** Marta wants to open on the 19th at 12:00 UTC.

- The intruder used an SSH key that opened `root`. It is in the timeline.
- The exposed credentials have already been changed, except one: the one used to get in.
- `archivo` (archive), another machine at the radio, fetches a backup of the database every morning and stores each operation as it happens. **From `tienda` you can't change what is already on `archivo`.** A new backup comes from `tienda`: if the database was already altered, so is the backup.

The practice files are folders and texts. **Nothing is installed or run:** neither the scripts nor the tasks. The keys are example texts. File and folder names stay in Spanish.

## 1. Three texts (25 min)

1. In [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.dealing-with-compromised-machine.html), read §14.7.4.
2. In NIST's [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), read RS.MI-02 on page 33, and RC.RP-03 to RC.RP-06 on page 34. The number is at the foot of each page.
3. In NIST's [SP 800-184](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-184.pdf), read §2.3.4, on pages 10 and 11.
4. Answer in your own words and copy the short sentence you rely on:
   - According to the handbook, which backups should you **not** reinstall from?
   - Which two things does RS.MI-02 name that may have to be eliminated?
   - What is checked according to RC.RP-03, and what according to RC.RP-05? When?
   - According to §2.3.4, which two things is it best to know before starting to recover? Do you need to know the full cause?

If a page doesn't open, go on with the others and note which one was missing.

**To pick up again:** save your answers.

## 2. Two trees (35 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/08-erradicar-y-recuperar
   python3 equipo.py preparar en
   ```

   `preparar en` creates `trabajo/` in English. `referencia/` (reference) is the configuration of `tienda` that Iván stored elsewhere in March. `sospechoso/` (suspicious) is the same part, taken from the disk copy. The texts are in `caso/` (case).
2. Read `trabajo/caso/linea-de-tiempo.csv` (timeline) and `trabajo/caso/credenciales.csv` (credentials). They come already solved. Note which key they got in with and how it ends.
3. Look for what has changed since 1 August, and keep the list for later:

   ```sh
   find trabajo/sospechoso -type f -newermt 2027-08-01
   ```

   `-type f` keeps only files, and `-newermt`, those with a content date later than that one.
4. Compare the two trees, first by file and then line by line:

   ```sh
   LC_ALL=C diff -rq trabajo/referencia trabajo/sospechoso
   LC_ALL=C diff -ruN trabajo/referencia trabajo/sospechoso
   ```
5. Open `trabajo/caso/trabajos.csv` (jobs), the list of what someone asked for. Fill in `trabajo/cambios.csv` (changes) with a text editor, **one line per change, not per file**:
   - `file`: its path on the machine, like `/etc/hostname`;
   - `what_changed`;
   - `job`: its code, like `T-31`, or `nobody`;
   - `why`.

   If a text has a comma, it goes in double quotes.

   Among the changes you marked “nobody”, which one is in a file that wasn't in the list from step 3?
6. **Predict** how many files it will flag, and check:

   ```sh
   python3 revisar.py cambios
   ```

7. Only now open `trabajo/caso/fechas.csv` (dates), with the dates from the disk. Find that file, the one that wasn't in the list from step 3, and explain on paper what each of its two dates says.

**To pick up again:** save `trabajo/`.

## 3. Remove, close and decide (40 min)

1. Read `trabajo/caso/alcance.txt` (scope). In `trabajo/informe.txt` (report), fill in `not_looked_at:` and `radio:`. `radio` starts with one of these two words, **clean** or **reinstall**, and goes on with the reason.
2. Fill in `club:` in the same way, with this case.

   **Fictional case.** At a chess club, someone used the `torneos` account on the computer `salon`. That account writes only in its own folder and in `/srv/torneos`, and can't use `sudo`. The logs are kept on another machine and don't show that it got more permissions. Both folders and its scheduled tasks were compared in full with the backup from the day before: there was one added key, and it has already been removed. The system programs were compared too, with hashes kept elsewhere (a hash is a short digest of a file: if the file changes, so does the hash), and there are no differences. The password was changed, the sessions were closed and the machine is up to date.
3. Iván is going to install Debian 13 on `tienda`, and put on top whatever you leave in `reparado/` (repaired). First, try each way back on what was there. **Predict** how many of the five will open:

   ```sh
   python3 equipo.py regresos sospechoso
   ```

   The program reads the files and says what they would allow. It doesn't connect to anything.
4. Build `reparado/` from the reference, and use an editor to carry over each change that a job explains. **Don't touch the key they got in with yet.**

   ```sh
   cp -Rp trabajo/referencia trabajo/reparado
   ```

   `cp -Rp` copies a whole folder with its dates. The `.ssh` folders start with a dot: `ls -A` shows them. A file that a job added can be copied whole from `sospechoso/` only if that job explains **all** of it.
5. **Predict** what will come out now, and run it:

   ```sh
   python3 equipo.py regresos reparado
   ```

   None of the four things they left is there. Can they come back anyway?
6. Close the entry point in `reparado/` without taking away Iván's access, and try again. Fill in `entry:` in the report: which key they got in with, what it opened and how it was closed.
7. Check everything in the first half:

   ```sh
   python3 revisar.py primera
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing.

**To pick up again:** save `trabajo/`. **You can stop here.**

## 4. Four backups (25 min)

1. In `trabajo/copias/` (backups) there are four, from 06:00 UTC on 14, 15, 16 and 17 August. Before looking, write which one you would use and why.
2. Look at them one at a time, starting with the oldest:

   ```sh
   python3 base.py ver copia-14
   ```

   The program opens it for reading only. It shows what `integrity_check` answers, the price of each product and how many sales there are. The products are a T-shirt (Remera), a cloth bag (Bolsa de tela), a notebook (Cuaderno), a mug (Taza), a record of folk songs (Disco de coplas), a sticker (Calco) and a cap (Gorra).
3. For each backup, compare the prices with `trabajo/caso/lista-de-precios.csv` (price list), printed on 10 August, and with `trabajo/caso/operaciones.csv` (operations), the log `archivo` stored. It starts on the 13th. In `type`, `price` is a price change, and `new`, a new product.
4. Fill in `trabajo/copias.csv`:
   - `opens` and `usable`: `yes` or `no`;
   - `integrity`: what `integrity_check` answered;
   - `altered_data`: which value no legitimate operation explains, if there is one, and what it is. If it can't be seen, write that.
5. Write on paper which is the **first altered record** and between which two times it changed. Can the exact time be known?
6. **Predict** and check:

   ```sh
   python3 revisar.py copias
   ```

**To pick up again:** save `trabajo/`.

## 5. A new database (35 min)

1. Open `trabajo/caso/confirmaciones.csv` (confirmations): what Iván found out about each operation.
2. Fill in `trabajo/decisiones.csv` (decisions), with the fourteen in the log. `decision` takes `load`, `do-not-load`, `already-there` or `doubtful`, as in the third reading. `why` takes the reason. The doubtful one isn't loaded yet.
3. **Predict** how many sales the new database will have and how much they will add up to. Do the sum on paper: start from the total of the backup you chose.
4. Restore, with the name of your backup instead of `copia-NN`:

   ```sh
   python3 base.py restaurar copia-NN
   ```

   The program copies the whole database to `trabajo/nueva.db` (new) and loads, in order, what you marked `load`. You can correct and run it again: it always starts from the backup.
5. Compare the result with your sum. Compare it with `copia-17` too: does the same number of sales mean they are the same ones?
6. Check:

   ```sh
   python3 revisar.py base
   ```

7. Answer on paper: in 108 each mug was charged at 600. Why is it loaded at that price, if the correct one is 6,000? What would have to be discussed with that person?

**To pick up again:** save `trabajo/`.

## 6. Before opening (25 min)

1. In `trabajo/informe.txt`, fill in:
   - `doubtful:` which operation, by its number, and what is missing to settle it;
   - `to_open:` at least three conditions that can be tested, separated by semicolons;
   - `go_back_if:` which signal, who decides and what is done;
   - `watch_until:` a date with a time, like `2027-08-20T12:00Z`, and what must have run before then. See when each task in `reparado/etc/cron.d/` runs: the first two numbers are the minute and the hour, in UTC, and the fifth, the day of the week, where 1 is Monday.
2. In `trabajo/bitacora.csv` (incident log), the list of what was known, decided and done, write four entries from 18 August, with the times in UTC:
   - a `decision` by Marta, who authorises it: reinstall `tienda`, with its reason;
   - an `accion` (action): taking out the key they got in with, named by how it ends, with its evidence;
   - a `decision` or `accion`: the backup you chose, by its name, and why;
   - a `pregunta` (question): the doubtful operation, by its number.

   The columns are `numero` (number), `hora_hecho` (when it happened), `hora_anotado` (when it was written), `quien` (who), `tipo` (type), `que` (what), `motivo` (reason), `evidencia` (where it can be checked) and `corrige` (the number of the entry it corrects, if any). A time goes like this: `2027-08-18T14:00:00Z`.
3. Check everything:

   ```sh
   python3 revisar.py
   ```

   The program looks for paths, keys, numbers and dates. It doesn't read whether your reasons are good: you compare that with the solution.

**To pick up again:** save `trabajo/`.

## 7. The tool library (20 min)

On paper and with **no help**. Fictional case.

A library lends tools and charges a deposit. On 3 September 2027, at 21:15 UTC, someone got into the computer `prestamos` with the password of the `mostrador` account, which can use `sudo` for everything. It was noticed on the 6th at 9:00 and the computer was isolated. Nobody has changed that password yet.

- **The reference** was stored elsewhere on 4 September at 8:00. `diff` against what is there now shows a single difference: the task `/etc/cron.d/inventario`, new.
- **The list of jobs** says: “5 September: add the `inventario` task”.
- `/root/.ssh/authorized_keys` is the same on both sides. It has two keys: that of Carla, who administers it, and one that says `soporte@remoto`. Nobody knows whose it is.
- **The log of operations and the backups** are on another machine, and they can't be changed from `prestamos`. The backups are from 5:00:

| Backup | `integrity_check` | Deposit for the drill |
| --- | --- | --- |
| 3 September | `ok` | 5,000 |
| 4 | `ok` | 500 |
| 5 | Doesn't open | |
| 6 | `ok` | 500 |

| Operation | Time | What | What is known |
| --- | --- | --- | --- |
| 200 | 2 September, 18:00 | Loan of a ladder | Signed card |
| 201 | 3 September, 10:00 | Loan of a sander | Signed card |
| 202 | 3 September, 21:40 | Return of an angle grinder | No signature. Nobody has looked yet to see if it is on the shelf |
| 203 | 5 September, 11:00 | Loan of a saw | Signed card |

No operation changes the deposit for the drill.

1. Someone says: “The only difference is explained: they left nothing”. What do you answer?
2. Clean or reinstall? What couldn't be reviewed?
3. Which backup do you restore from? What do you say about the ones from the 5th and the 6th?
4. What do you do with each of the four operations?
5. If they reinstall, restore and open, how can someone still get back in?
6. Write two conditions for opening, one signal for going back and until when you would watch it.

**To pick up again:** save your six answers before opening the solution.
