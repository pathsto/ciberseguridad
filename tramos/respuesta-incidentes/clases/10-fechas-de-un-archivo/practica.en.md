---
original: e84f16ce3fa1
---
# Six files and several stories (165 min)

The practice adds up to 165 minutes in seven parts. You can stop at the end of any of them: everything is saved in `trabajo/` (work). **The best place is after part 4.**

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README, the manuals and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account, and you don't need to be root.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

You need Linux and Python 3.9 or later. It can be done on macOS, with other results in the birth date: the README says which. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

**The names are in Spanish.** The files, the columns and the tests keep their Spanish names, because the programs look for them. The practice translates each one where you use it. You can write your answers in English.

## 1. Two texts (20 min)

1. In [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html), read the four dates: “Last access timestamp”, “File creation (birth) timestamp”, “Last modification timestamp” and “Last status change timestamp”.
2. In NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), read §4.2.3, on page 4-9. The number is at the foot of each page. It is a guide from 2006.
3. Answer in your own words and copy the short sentence you rest on:
   - According to inode(7), which changes do **not** move the content date?
   - What does it say about the birth date after the file is created?
   - According to NIST, what happens to the creation date and to the modification date when a file is copied? Keep this answer: you'll put it to the test.
   - Which three reasons does it give for a date not being accurate?

If a page doesn't open, go on with the other one and note which was missing.

## 2. Predict (15 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unpack it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/10-fechas-de-un-archivo
   python3 fechas.py preparar en
   ```

   It creates `trabajo/`, with the files to complete.
2. Complete `trabajo/prediccion.csv` (prediction) with a text editor. The columns are `operacion` (operation), `contenido` (content), `metadatos` (metadata), `acceso` (access) and `nacimiento` (birth). There is one line per test: the eight operations, a second read and `touch`.

   | Test | What is done | Which file you look at |
   | --- | --- | --- |
   | `crear` (create) | Write a file that didn't exist | That one |
   | `agregar` (add) | Add a line to it | The same one |
   | `leer` (read) | Read it with `cat` | The same one |
   | `leer-otra-vez` (read again) | Read it again, a few seconds later | The same one |
   | `permisos` (permissions) | Change its permissions with `chmod` | The same one |
   | `renombrar` (rename) | Change its name with `mv`, in the same folder | The same one |
   | `cp` | Copy it with `cp`, no options | The copy |
   | `cp-p` | Copy it with `cp -p` | The copy |
   | `tar` | Put it in a `.tar` and take it out in another folder | The one taken out |
   | `touch` | Ask `touch` for a date in 2019 | The same one |

   Each date takes one word:
   - `now`: it has the time of that test;
   - `same`: the same file keeps the one it had;
   - `original`: the file is new, and it has the original's;
   - `given`: the one `touch` was asked for;
   - `other`, if it is none of those, and `-` if it can't be seen.

   Predict everything, even if you aren't sure. It isn't marked.
3. Check that it is complete:

   ```sh
   python3 revisar.py prediccion
   ```

## 3. Eight operations, one at a time (40 min)

1. Go into the folder for the tests. `LC_ALL=C` makes `stat` write in English, with the names from the reading:

   ```sh
   cd trabajo/carpeta
   export LC_ALL=C
   ```

2. Create the file and look at it. `date` shows the time of the test, to compare:

   ```sh
   date; echo "Lunes 9:00 Noticias" > grilla.txt; stat grilla.txt
   ```

   `stat` shows two lines that start with `Access:`. The first has the permissions. The second is the access date. The others are `Modify`, content; `Change`, metadata, and `Birth`. If you prefer the four with the names used here and in UTC, use `python3 ../../fechas.py mirar grilla.txt` instead of `stat`.

   Complete the `crear` line of `trabajo/observado.csv` (observed), with the same words as in part 2. Leave `nota` (note) empty.
3. Go on with the ones that touch the same file. **One at a time**, with a few seconds between them, and complete its line before moving on to the next. Compare with the previous output:

   ```sh
   date; echo "Lunes 10:00 Folclore" >> grilla.txt; stat grilla.txt
   ```

   ```sh
   date; cat grilla.txt; stat grilla.txt
   ```

   ```sh
   date; cat grilla.txt; stat grilla.txt
   ```

   ```sh
   date; chmod 600 grilla.txt; stat grilla.txt
   ```

   ```sh
   date; mv grilla.txt grilla-lunes.txt; stat grilla-lunes.txt
   ```

4. Now the ones that leave a new file. Before each one you look at the original, because its dates are the reference:

   ```sh
   stat grilla-lunes.txt; sleep 2
   date; cp grilla-lunes.txt copia.txt; stat copia.txt
   ```

   ```sh
   stat grilla-lunes.txt; sleep 2
   date; cp -p grilla-lunes.txt conservada.txt; stat conservada.txt
   ```

   ```sh
   mkdir sacado; tar -cf grilla.tar grilla-lunes.txt
   stat grilla-lunes.txt; sleep 2
   date; tar -xf grilla.tar -C sacado; stat sacado/grilla-lunes.txt
   ```

   Compare down to the seconds: going through a `.tar` can lose the decimals. And look at the original's access date before `cp` and before `cp -p`: why isn't it the same?

## 4. Set a date back and repeat everything (20 min)

1. Ask `touch` for a date in 2019. **Predict** which of the four will give it away:

   ```sh
   date; touch -d "2019-04-02T15:20:10Z" grilla-lunes.txt; stat grilla-lunes.txt
   ```

   `stat` may show another time, because it uses your computer's time zone: it says so at the end of the line. Complete the `touch` line.
2. Go back to the lab folder and repeat the ten with the program. It takes about 20 seconds:

   ```sh
   cd ../..
   python3 fechas.py repetir
   ```

   At the top it says your filesystem. Note it down.
3. Compare your table with that one:

   ```sh
   python3 revisar.py observado
   ```

   `FAIL` is a difference without an explanation: do that test again. **If you get the same again, what you saw counts.** Tell it in `nota`, with your filesystem. `look` is a question for you.
4. Answer on paper:
   - Does the NIST sentence about copying hold with `cp`? And with `cp -p`? How would you write it so that it always holds?
   - What did the second read show? What can't be said by looking at the access date?
   - After `touch`, what was not set back?
   - Which prediction did you get wrong, and which rule were you missing?

**To pick up later:** keep `trabajo/`. **You can stop here.**

## 5. Six cards (40 min)

**Fictional case.** At Radio Comunitaria Totoral, a community radio station, `guiones` (scripts) is the computer where the programmes are written. Iván Sosa, who looks after the systems, found six files that nobody remembers putting there. On 6 October 2027 he noted their dates. It isn't known whether it is an incident: you need to know what could have happened.

1. Open `trabajo/fichas.txt` (cards). Read the assumptions first: the six are solved with them.
2. For each card, apply the rules to each of the four stories, on paper. **At least two are possible in each one.** Don't look for the most likely: look for the ones that can't be ruled out.
3. Complete `trabajo/fichas.csv`:

   | Column | What goes there | Example |
   | --- | --- | --- |
   | `posibles` (possible) | The numbers of the possible stories | `1 and 4` |
   | `descartadas` (ruled out) | The number of each of the others and **one** date that doesn't fit: content, metadata, access or birth | `2 access; 3 content` |
   | `otro_dato` (other data) | What you would look at, outside these four dates, that comes out differently depending on which of the possible ones happened | |

   The example shows the form, and isn't the answer to any of them. If two dates don't fit, one is enough. A text with commas goes in double quotes.
4. **Predict** where it will flag something, and check:

   ```sh
   python3 revisar.py fichas
   ```

   It doesn't say whether your `otro_dato` is good. To test it, answer: if one story happened, what do I see? If the other happened, what do I see? If the two answers are the same, it doesn't separate.

## 6. What if the clock was wrong? (15 min)

So far you assumed that the clock of `guiones` was right. Nobody checked it.

Iván finds a line in the log of `archivo` (archive), another machine at the station. That clock is compared every day with a reliable one:

```text
2027-10-05T15:50:40Z recibido contactos.csv desde guiones
```

It says: received contactos.csv from guiones.

1. Look at card 4. What is odd about that line? Write **two** different explanations, and what you would look at to tell them apart.
2. Iván had already started the log of the case. Open `trabajo/bitacora.csv` (log). It has one entry, and it says more than what is known. **Don't delete it or change it.** Add, below it:
   - a `hecho` (fact) entry that corrects it, with a `1` in `corrige` (corrects), and that says only what the disk shows;
   - a `pregunta` (question) entry, with what is still to be found out.

   The columns are the usual ones in this stage:

   | Column | What goes there |
   | --- | --- |
   | `numero` (number) | 1, 2, 3… |
   | `hora_hecho` (time of the event) | When it happened, in UTC. In the correction, when the dates were looked at |
   | `hora_anotado` (time noted) | When you noted it, in UTC. It is the same or later |
   | `quien` (who) | Who did it, saw it or asked it. You can use `ivan` |
   | `tipo` (type) | `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question) |
   | `que` (what) | One single thing, in one sentence |
   | `motivo` (reason) | Why, if needed |
   | `evidencia` (evidence) | Where it comes from |
   | `corrige` (corrects) | The number of the entry it corrects, or nothing |

   In the case, the dates were looked at on 6 October at 12:00:00Z and you write after 12:20:00Z.
3. Check, and then review everything together:

   ```sh
   python3 revisar.py bitacora
   python3 revisar.py
   ```

## 7. The trout farm (15 min)

On paper and with **no help**. Fictional case.

At a trout farm, two files on the computer `galpon` (shed) worry Noemí, who runs it. They were looked at on 20 November 2027 at 15:00:00Z. The disk is ext4, with `relatime`. Today the clock is right; about the previous days nothing is known.

```text
raciones.csv (feed rations)
content      2027-11-12T08:00:00Z
metadata     2027-11-19T23:40:10Z
access       2027-11-12T08:30:00Z
birth        2027-11-12T08:00:00Z

pedidos.csv (orders)
content      2027-11-19T23:41:55Z
metadata     2027-11-19T23:41:55Z
access       2027-11-19T23:41:55Z
birth        2027-11-19T23:41:55Z
```

Noemí also has an email from 10 November, with `pedidos.csv` attached. She asks two things: “did someone change the rations on the night of the 19th?” and “were the orders written that day?”.

For each file, write two possible stories, one you rule out and with which date, and another piece of data that separates the possible ones. Then, what you answer Noemí, in three or four sentences.

Save your answer before opening the solution.
