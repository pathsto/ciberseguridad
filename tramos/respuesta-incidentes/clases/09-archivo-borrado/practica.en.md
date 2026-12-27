---
original: 649efc0a941f
---
# The studio's floppy disk (130 min)

The practice adds up to 130 minutes in seven parts. You can stop at the end of any of them: everything is saved in `trabajo/`. The best place is after part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free, needs no account and, except for part 1, no internet.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

**Choose what to read the image with** and note it down. Neither of the two ways needs you to be root.

- **With `leer.py`**, which comes in the lab. You need Python 3.9 or later, and nothing else.
- **With Sleuth Kit**, the program used in the trade, if you already have it or want to add it to your virtual machine. In Debian 13 it is in the `sleuthkit` package. You don't need it for this class.

`leer.py` was written following the code of Sleuth Kit 4.12.1. The lab's automatic test runs both and requires them to give the same.

**If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

**The names are in Spanish.** The files, the columns and the fields keep their Spanish names, because the programs look for them, and so does what is written inside the image. The practice translates each one where you use it. You can write your answers in English.

## The case

**Fictional case.** At Radio Comunitaria Totoral, a community radio station, the recording studio has an old machine that saves its texts on floppy disks. On 9 September 2027, Lucía Ferreyra, who deals with the public, looks there for the list of members and doesn't find it. Iván Sosa, who looks after the systems, locks the floppy disk so that it can't be written to, copies the whole disk and calculates its hash. Marta Quiroga, who runs the station, wants to know four things: what was there, what can be recovered, who deleted it and whether anyone read the list.

Iván gives you the image. It is a file of 1,474,560 bytes with the same as the floppy disk.

## 1. Two texts (20 min)

1. In [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), by NIST, read §§4.1.2 and 4.1.3, on pages 4-3 to 4-5. The number is at the foot of each page. From the list of file systems, FAT12 is enough.
2. In [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry), on Wikipedia, look for the “Directory entry” table. It may appear collapsed: it opens with “show”. Read the rows `0x00`, `0x08`, `0x1A` and `0x1C`. They are bytes 0, 8, 26 and 28.
3. In the same article, look for “Cluster values” and read the first row of the table.
4. Answer in your own words and copy the short sentence you rest on:
   - According to §4.1.3, what is marked as deleted? What can the system do with that space, and when?
   - In the example in §4.1.3, a 7 KB file takes up 32 KB. What may there be in the other 25?
   - According to the Wikipedia table, what does `0xE5` in the first byte mean? What does a program that recovers files have to do with that byte?
   - According to “Cluster values”, which number does a free cluster have in the table?

If a page doesn't open, go on with the other and note which one was missing.

## 2. Receive the image (10 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unpack it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/09-archivo-borrado
   ```

2. Prepare the files:

   ```sh
   python3 preparar.py en
   ```

   A program builds the image and leaves it in `trabajo/` (work), with the files to complete. On Windows, the command may be `py` instead of `python3`; we didn't test it there.
3. Calculate the hash, copy and check. All three have to match:

   ```sh
   sha256sum trabajo/original.img
   cat disquete.sha256
   cp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/copia.img
   ```

   Without `sha256sum`, use `python3 preparar.py hash trabajo/original.img`. From here on you work with `copia.img` (copy).

## 3. Thirty-two bytes by hand (25 min)

1. On this floppy disk, the directory starts at byte 9728. Look at the first five entries, of 32 bytes each:

   ```sh
   xxd -s 9728 -l 160 trabajo/copia.img
   ```

   `-s` says from which byte, and `-l`, how many. If you don't have `xxd`, this shows the same:

   ```sh
   python3 leer.py xxd trabajo/copia.img 9728 160
   ```

   There are ten lines: two per entry.
2. Which ones are deleted? Sleuth Kit numbers the entries, and the first one is **3**. The deleted ones are 4, 5 and 6.
3. For each deleted one, work out on paper the name, the first cluster and the size, as in the first reading. To turn a number into decimal you can use the terminal:

   ```sh
   printf '%d\n' 0x04b0
   ```

   That is the size from the takeaway food shop: it gives 1200.
4. Open `trabajo/archivos.csv` (files) with a text editor. There is one line per `entrada` (entry). Complete `nombre` (name), with `_` instead of the missing letter, `tamano` (size) and `primer_cluster` (first cluster). The rest comes later.
5. Check:

   ```sh
   python3 revisar.py entradas
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing.
6. Look at entry 5 again. Write three Spanish words that could be its name, changing the missing letter. If you don't know Spanish, use a dictionary, or write three letters that could go there. Which one is right?

## 4. Predict (20 min)

1. List the names. Compare with what you read by hand:

   ```sh
   python3 leer.py fls trabajo/copia.img
   ```

   With Sleuth Kit, instead of that:

   ```sh
   fls trabajo/copia.img
   ```

   The asterisk marks the deleted ones. The four names with `$` are added by Sleuth Kit: they aren't files on the floppy disk.
2. Find out which places the two visible files use, entry 3 and entry 7:

   ```sh
   python3 leer.py istat trabajo/copia.img 3
   python3 leer.py istat trabajo/copia.img 7
   ```

   With Sleuth Kit:

   ```sh
   istat -z UTC trabajo/copia.img 3
   istat -z UTC trabajo/copia.img 7
   ```

   - `Sectors` gives sectors, not clusters. On this floppy disk each cluster is one sector, of 512 bytes, and cluster 2 is sector 33: **cluster = sector − 31**.
   - Next to the dates it says `(UTC)` because `-z` asks for it. FAT keeps the machine's time and doesn't note the time zone.
3. Are the clusters of entry 7 in a row? Note what that tells you about the deleted ones.
4. In `archivos.csv`, complete for each deleted one:
   - `clusters`: the ones it used if they were in a row, like `20-22`;
   - `ocupados` (in use): which of those a visible file uses today, or `none`;
   - `prediccion` (prediction): how much of its content will come back. It takes `complete`, `in part` or `nothing`.
5. Check the sums. For the prediction, the program only looks at whether it is there:

   ```sh
   python3 revisar.py prediccion
   ```

**To pick it up again:** keep `trabajo/`. **You can stop here.**

## 5. Take out, compare and only then open (20 min)

1. Take out the three entries. `recuperado` means recovered:

   ```sh
   python3 leer.py icat trabajo/copia.img 4 > trabajo/recuperado-4.txt
   python3 leer.py icat trabajo/copia.img 5 > trabajo/recuperado-5.txt
   python3 leer.py icat trabajo/copia.img 6 > trabajo/recuperado-6.txt
   ```

   With Sleuth Kit:

   ```sh
   icat trabajo/copia.img 4 > trabajo/recuperado-4.txt
   icat trabajo/copia.img 5 > trabajo/recuperado-5.txt
   icat trabajo/copia.img 6 > trabajo/recuperado-6.txt
   ```

2. **Predict** the size of each one, and look at it with `wc -c trabajo/recuperado-*.txt`. Does any of them have the size its entry says without being complete?
3. Calculate the hashes and compare them with `hashes-antes.csv` (hashes from before), the ones the program saved before deleting:

   ```sh
   sha256sum trabajo/recuperado-4.txt trabajo/recuperado-5.txt trabajo/recuperado-6.txt
   cat trabajo/hashes-antes.csv
   ```

   In `archivos.csv`, complete `coincide` (matches) with `yes` or `no`. If a prediction didn't come true, leave it as it is and write what you hadn't seen.
4. Check:

   ```sh
   python3 revisar.py recuperados
   ```

5. Now you can open them, **only as text**, with `cat` or an editor, without saving changes. Don't give them permission to run.
   - In 4, find the exact place where it stops being the list of members (`Socios`). Which file does what follows belong to?
   - In 6, find which visible file that text belongs to.
6. Ask `istat` for entry 4, with the same command as in part 4. Turn the sectors into clusters and compare them with the ones you noted in `clusters`. Why aren't they the same?

## 6. What Marta is told (20 min)

1. In `trabajo/informe.txt` (report), write a sentence or two in each field:
   - `archivo_4`, `archivo_5` and `archivo_6` (file): what can be claimed about each one, and what you rest on. Say separately what was left of the name, the metadata and the content;
   - `quien_los_borro` (who deleted them): what the floppy disk says, and what other source would be needed;
   - `leyeron_la_lista` (did anyone read the list): look at the `Accessed` date of entry 4, and say what it is enough to show and what it isn't.
2. In `trabajo/bitacora.csv` (log), the list of what was learned and done, note at least three entries:
   - one `accion` (action): the copy, with its hash;
   - one `hecho` (fact): what matched and what didn't;
   - one `pregunta` (question): what still has to be found out.

   The columns are `numero` (number), `hora_hecho` (when it happened), `hora_anotado` (when it was written down), `quien` (who), `tipo` (type), `que` (what), `motivo` (reason), `evidencia` (where it can be checked) and `corrige` (the number of the entry it corrects, if any). Times go in UTC, like this: `2027-09-09T14:00:00Z`. The ones on your clock will do, or invented ones from that day. A text with commas goes in double quotes.
3. Check everything together. The hash of the image has to be the one from the start:

   ```sh
   python3 revisar.py
   ```

   The program checks that the report is complete. It doesn't read whether your sentences claim too much: you compare that with the solution.
4. Now you can open `armar.py`, the program that created the image. Look for what entry 5 was called, and whether it was among your three.

## 7. The watchmaker's workshop (15 min)

On paper and with **no help**. Fictional case.

At a watchmaker's workshop, Ramiro found a floppy disk with fewer files than expected. Clusters are 512 bytes. There are two visible files: `HORARIO.TXT` (opening hours), in clusters 2 to 4, and `TURNOS.TXT` (appointments), in 20. These are the three deleted entries, and the dates `istat` shows:

```text
00002620: e552 4543 494f 5320 5458 5420 0000 0050  .RECIOS TXT ...P
00002630: 635e 635e 0000 c053 635e 0800 6c07 0000  c^c^...Sc^..l...
00002640: e545 4449 444f 5320 5458 5420 0000 0058  .EDIDOS TXT ...X
00002650: 745e 745e 0000 0059 745e 0a00 a406 0000  t^t^...Yt^......
00002660: e54c 4945 4e54 4553 5458 5420 0000 0078  .LIENTESTXT ...x
00002670: 765e 765e 0000 007a 765e 1400 d007 0000  v^v^...zv^......
```

| Entry | Created | Last written |
| --- | --- | --- |
| 4 | 3 March 2027, 10:00 | 3 March 2027, 10:30 |
| 5 | 20 March 2027, 11:00 | 20 March 2027, 11:08 |
| 6 | 22 March 2027, 15:00 | 22 March 2027, 15:16 |

In Spanish, `PRECIOS` are prices, `PEDIDOS` are orders and `CLIENTES` are clients. Nobody saved hashes or copies.

1. Work out the name, the size and the first cluster of all three. Which clusters did each one use, if they were in a row?
2. Someone says: “The clusters of 4 are all free, so it is complete”. What do you answer?
3. About 5, what can be claimed? What do you need in order to say it is complete?
4. `icat` returns 512 bytes for entry 6. Whose are they? Does it mean that nothing else of that file is left? Where would you look?
5. Ramiro asks who deleted the list of clients and whether it was copied. Write your answer.

Save your answer before opening the solution.
