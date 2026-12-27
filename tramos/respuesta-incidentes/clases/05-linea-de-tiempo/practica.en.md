---
original: 7356e2d3b496
---
# The early hours at the booth (175 min)

The practice adds up to 175 minutes in eight parts. You can stop at the end of any of them: everything is saved in `trabajo/`. The best place is after part 4.

**Help allowed: documentation** in parts 1 to 7: the class texts, the lab README, the manuals and the linked pages. It is for looking up how something is used, not for being given the result. In part 8, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

**Choose what to read the image with** and note it down. Neither of the two ways needs you to be root, and with this image they give the same, byte for byte: we compared them on a Debian 13, with Sleuth Kit 4.12.1.

- **With `leer.py`**, which comes in the lab. You need Python 3.9 or later, and nothing else.
- **With Sleuth Kit**, the program used in the trade, if you already have it or want to add it to your virtual machine. In Debian 13 it is in the `sleuthkit` package. You don't need it for this class.

**If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

**The names are in Spanish.** The files, the columns and the fields keep their Spanish names, because the programs look for them, and so does what is written inside the image. The practice translates each one where you use it. You can write your answers in English.

## The case

**Fictional case.** At Radio Comunitaria Totoral, a community radio station, the computer `cabina` (booth) keeps the schedule that is read on air. Everyone uses it with a single account, `turno` (shift). On the morning of 23 June 2027, Lucía Ferreyra, who deals with the public, found a changed time and corrected it. Iván Sosa, who looks after the systems, shut the machine down in order and copied its disk. Marta Quiroga, who runs the station, asks what happened in those early hours.

Iván gives you the image, which is 6 MB, and its hash. Nobody from the station used `cabina` that night.

## 1. Read about the tools (20 min)

1. In [fls(1)](https://manpages.debian.org/trixie/sleuthkit/fls.1.en.html), read the description and the `-m` and `-r` options.
2. In [mactime(1)](https://manpages.debian.org/trixie/sleuthkit/mactime.1.en.html), read the description and the `-b`, `-d`, `-y` and `-z` options.
3. In [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.dealing-with-compromised-machine.html), read §§14.7.5 and 14.7.6. The example is a real attack **from 2004**: the programs it names are old, and the way of reasoning is still useful. Don't go looking for those files or those addresses.
4. Answer in your own words and copy the short sentence you rest on:
   - What is the output of `fls -m` for?
   - What does `-y` do in `mactime`, and what does the manual say about using it together with `-z`?
   - Which five places does the Debian handbook suggest looking at?
   - What does it say the creation of the first suspicious files usually coincides with?

If a page doesn't open, go on with the others and note which one was missing.

## 2. Receive the image (10 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unpack it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/05-linea-de-tiempo
   ```

2. Prepare the files:

   ```sh
   python3 preparar.py en
   ```

   It creates `trabajo/` (work), with the image and three files to complete. On Windows, the command may be `py` instead of `python3`; we didn't test it there.
3. You work on a copy. Compute the hash, copy and check:

   ```sh
   sha256sum trabajo/original.img
   cat imagen/cabina.sha256
   cp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/copia.img
   ```

   A **hash** is a number computed from the whole content: if two files give the same one, they contain the same. The three have to match. Without `sha256sum`, use `python3 preparar.py hash trabajo/original.img`.

## 3. All the dates, in order (30 min)

1. Get the four dates of each file:

   ```sh
   python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
   ```

   With Sleuth Kit, instead of that:

   ```sh
   fls -r -m / trabajo/copia.img > trabajo/fechas.txt
   ```

   - `-r` goes into every folder.
   - `-m /` writes the dates for `mactime`, and puts `/` in front of each path.
   - `>` saves the output to a file.

   There is one line per file, with the dates in seconds since 1970. They can't be read like that.
2. Put them in order:

   ```sh
   python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
   ```

   With Sleuth Kit:

   ```sh
   mactime -d -y -z UTC -b trabajo/fechas.txt > trabajo/cronologia.csv
   ```

   - `-b` says which file to read from.
   - `-y` writes the dates like `2027-06-23T05:13:05Z`, in UTC.
   - `-z UTC` sets the time zone. With `-y` it doesn't change what you see; it is there so that nothing depends on your computer's time zone.
   - `-d` separates the columns with commas and repeats the time on every line. Without `-d`, if several lines have the same time, it shows it only on the first.
   - In Debian 13, `mactime` may show two warnings that start with `Old package separator`. They aren't errors: the output is saved all the same.
3. Open `trabajo/cronologia.csv` (chronology) with a text editor. The columns you are going to use are the date, `Type`, with the letters `macb`; `Meta`, with the inode number, which the disk uses to identify each file, and `File Name`, with the path.
4. **Predict:** in which minute did most files change? Is it going to be the moment of the problem? Then count the lines of each minute:

   ```sh
   cut -c1-16 trabajo/cronologia.csv | sort | uniq -c | sort -rn | head -n 4
   ```

   `cut -c1-16` leaves the date down to the minute; `sort | uniq -c` counts how many there are of each, and `sort -rn | head -n 4` shows the four biggest.
5. Look at the first line of data. Find all the lines of that same file:

   ```sh
   grep actualizar.sh trabajo/cronologia.csv
   ```

   Its name means “update”. Note which letter each date has and which two dates can't tell the same story.

## 4. What the logs say (25 min)

1. Look in `cronologia.csv` for the inode of `/var/log/auth.log`, which keeps the logins. Take it out with that number instead of `INODO`:

   ```text
   python3 leer.py icat trabajo/copia.img INODO > trabajo/auth.log
   ```

   With Sleuth Kit:

   ```text
   icat trabajo/copia.img INODO > trabajo/auth.log
   ```

2. Take these out in the same way, each with its inode and its name:

   | In the image | What it is |
   | --- | --- |
   | `/var/log/dpkg.log` | The packages that were installed or updated |
   | `/var/log/cron.log` | The scheduled tasks that were changed or ran |
   | `/home/turno/.bash_history` | The commands typed with the account `turno` |
   | `/home/turno/notas/cambios.txt` | The notes of whoever edits the schedule |
   | `/var/spool/cron/crontabs/turno` | The scheduled tasks of `turno` |

   The three notes in `cambios.txt` (changes) are in Spanish. They say: “I loaded the week's schedule”; “I reviewed the whole week. All the times are fine”, and “`miercoles.txt` (Wednesday) said 21:00 Ronda de mate. It goes at 10:00, I corrected it”. Ronda de mate is a programme.
3. Look at the times in each file. Which ones say their time zone? Which ones don't say any? Which one has no times?
4. Which time zone is `dpkg.log` written in? Find two clues in the image: one is in `/etc`, and the other comes from comparing that log with the dates of the 180 files.
5. Turn the time when the update of `iconos-cabina` (booth icons) started into UTC, and check that it fits `cronologia.csv`.

**To pick it up later:** keep `trabajo/`. **You can stop here.**

## 5. Ten lines (30 min)

Complete `trabajo/linea.csv` (line) with a text editor. There are **ten** lines, from the oldest to the newest:

| Column | What goes in it |
| --- | --- |
| `hora` (time) | In UTC, like `2027-03-02T13:05:00Z`. If the source doesn't give it, `no time` or `between … and …`, with both times in UTC. Those go where you think they happened |
| `hecho` (fact) | What happened, without interpreting |
| `fuente` (source) | The path of the file in the image, like `/var/log/auth.log`. For the dates of a file, `dates` |
| `cita` (quote) | A piece of the line, copied exactly and that can be looked for. For a date, the path of the file |
| `se_deduce` (deduced) | What you conclude, with “could” if it isn't certain |
| `falta` (missing) | What this source doesn't say |

A text with commas goes in double quotes. There has to be at least one line from each of the three logs, one from the history and three from `dates`. Choose what changes the answer to Marta, not what is repeated most.

**Predict** what the checker is going to say, and check:

```sh
python3 revisar.py linea
```

It looks for each quote in the image, compares the time with the one on the quoted line and looks at the order. `FAIL` has to be fixed. `look` is a question for you: answer it in writing. It doesn't judge what you deduce.

## 6. The file nobody recognises (15 min)

At the station nobody knows what one of the files that appeared in those early hours is. You are going to leave it ready for whoever studies it.

1. Choose which one it is, and note its inode.
2. Take it out with `icat`, like the logs, and save it as `trabajo/sospechoso.txt` (suspicious). Don't give it execute permission and don't double-click it.
3. Compute its hash **before** opening it. Then open it **only as text**, with `cat` or an editor:

   ```sh
   sha256sum trabajo/sospechoso.txt
   cat trabajo/sospechoso.txt
   ```

   It is a harmless text, which stands in for somebody else's program, and that is what it says, in Spanish. A real one is treated the same way.
4. Complete `trabajo/ficha.txt` (record): `ruta` is the path, `inodo` the inode and `guardado_en` where you saved it. `por_que` (why) takes what makes it suspicious, and `no_se_sabe` (not known), what you can't state yet. Check:

   ```sh
   python3 revisar.py archivo
   ```

## 7. Five questions, and how the image was built (30 min)

1. Answer in `trabajo/preguntas.txt` (questions): `se_puede` is whether it can be answered, and `respuesta`, the answer. `renglones` (lines) takes the numbers of the lines in your `linea.csv` that you rest on. **One of the five can't be answered with this disk:** in that one, `se_puede` takes `no`, and `haria_falta` (what would be needed), which other source would help.
2. Check everything together. The hash of the image has to be the one from the beginning:

   ```sh
   python3 revisar.py
   ```

   **Until here, don't open `armar.py`.**
3. Now do open it. The first half, `escena()` (scene), is the list of files with their dates. The second, `construir()` (build), has two steps. You are going to do them by hand with a single file. You need Linux; if you don't have it, read `ejemplo/armar.txt`.

   ```sh
   mkdir trabajo/carpeta
   echo hola > trabajo/carpeta/nota.txt
   touch -d "2025-03-10 12:00 UTC" trabajo/carpeta/nota.txt
   /usr/sbin/mke2fs -q -t ext4 -d trabajo/carpeta trabajo/chica.img 8M
   python3 leer.py fls trabajo/chica.img | grep nota
   ```

   `touch -d` changes the content date. `mke2fs -d` creates an ext4 image with what is in a folder, without being root. The four dates come out in this order: access, content, metadata and creation.

   **Predict** before the last line: which ones are going to be from 2025?
4. Change the metadata date inside the image, and look again:

   ```sh
   date -u -d "2025-03-10 12:00" +%s
   /usr/sbin/debugfs -w -R "set_inode_field /nota.txt ctime @1741608000" trabajo/chica.img
   python3 leer.py fls trabajo/chica.img | grep nota
   ```

   `date +%s` gives the seconds since 1970 for that time. `debugfs` opens the image, `-w` lets it write and `set_inode_field` changes a piece of data of a file. `@` says that the number is in seconds.
5. Answer: why isn't `touch` enough? What does this tell you about trusting the metadata date of a disk that someone else could write to?

In the project you are going to copy `armar.py` and change its scene.

## 8. Another night (15 min)

On paper and **without help**. Fictional case.

At a knitting cooperative, the orders computer is in Lima, five hours behind UTC. There is an image of its disk, properly copied. The price list the customers received on 14 April is wrong, and they want to know what happened. This is all that was found:

```text
auth.log       2027-04-14T01:58:20-05:00 pedidos sshd-session[901]: Accepted password for ventas from 198.51.100.7
auth.log       2027-04-14T02:20:44-05:00 pedidos sshd-session[901]: session closed for user ventas
dpkg.log       2027-04-14 02:05:10 upgrade fuentes-letra:all 1.0 1.1
cronologia     2027-04-14T07:05:12Z  .acb  /usr/share/fuentes-letra/tejido.ttf   (and 95 more files in that folder)
cronologia     2027-04-13T22:10:00Z  m...  /home/ventas/precios.csv
cronologia     2027-04-14T07:11:37Z  ..c.  /home/ventas/precios.csv
.bash_history  mv precios-nuevos.csv precios.csv
```

`ventas` is the sales account, `fuentes-letra` are fonts, `precios.csv` is the price list and `precios-nuevos.csv`, the new prices.

Write the timeline in UTC, and what you answer the cooperative. Say what can't be known with this.

Save your answer before opening the solution.
