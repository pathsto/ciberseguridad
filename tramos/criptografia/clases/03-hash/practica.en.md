---
original: 78e4064d45a1
---
# Count attempts and fool your own check

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

All the files are made up and stay on your machine. Nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. Look at a hash and read two sources (30 min)

1. Get the lab. If you have `git`, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings it. If not, on that same page, **Code** and **Download ZIP**, and unzip it.
2. Open a **terminal**: the window where you type commands. On macOS it’s the Terminal app. Go into the lab folder with `cd`, which changes folder. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`:

   ```sh
   cd ciberseguridad/tramos/criptografia/labs/03-hash
   python3 --version
   bash preparar.sh
   ls trabajo/publicado
   ```

   `python3 --version` has to show 3.9 or a higher number. `bash preparar.sh` creates the folder `trabajo/`, with the workshop’s templates. `ls` shows what’s inside.
3. Open `huella.py` with a text editor and read it. It’s only a few lines and has five things you may not have seen:
   - The text between triple quotes at the beginning is the help. The program shows it if you don’t give it any file.
   - `import hashlib` brings in functions that already come with Python, ready to use.
   - `sys.argv` is the list of what you typed in the terminal after `python3`.
   - `open(nombre, "rb")` opens a file to read its **bytes**, the numbers from 0 to 255 that are stored on the disk. SHA-256 works with bytes, not letters.
   - `entera[:6]` keeps the first 6 characters of a string.
4. **The prediction.** How many characters will the full hash of each template have? Will the hashes of two similar templates look alike? Check it:

   ```sh
   python3 huella.py trabajo/publicado/borde.csv trabajo/publicado/escalera.csv trabajo/publicado/roseton.csv
   cat trabajo/publicado/HUELLAS.txt
   ```

   `cat` shows the content of a file. Do the program’s hashes match the ones in the workshop’s list?
5. Read [NIST’s SP 800-175B](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf): §3.1 up to the end of the steps of “Hash Verification”, and §4.2.1, which is a single paragraph. The first says that, if the two hashes match, it can be assumed that the data hasn’t changed. The second says that a hash alone gives no assurance against an adversary. Write in one sentence **which condition** makes both of them right.
6. Read [§2 of RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html#section-2), from the title to the end of §2.2. You can skip the references in square brackets. Note what it says MD5 is no longer acceptable for, and what number it gives for the other task.

Without Linux or macOS: **output A**.

**To pick up later:** keep your sentence from point 5 and the two facts from point 6.

## 2. Two predictions (15 min)

With the hash truncated to 6 digits, write **before running anything**:

1. How many attempts you expect, on average, to find **any two texts** that match. Show the calculation.
2. How many you expect to find **one that matches another given one**. Show the calculation.
3. How many times bigger the second number is.
4. If you repeat the first search 20 times, will they all give a similar number? Write the lowest and the highest you expect to see.
5. How long do you think each search will take on your machine: less than a second, seconds, minutes or hours?

Don’t correct these answers later: write what came out next to them.

**To pick up later:** keep the five predictions.

## 3. Count (40 min)

1. Open `intentos.py` and read `recortada` and `buscar_par`. The rest of the program measures the time and shows the results: you don’t need to understand it. Four new things:
   - `while True` repeats forever: `return` is what gets you out of that loop.
   - `texto.encode()` converts a text into bytes.
   - `f"Plantilla de prueba {ronda}-{intentos}"` builds a string with the value of those variables inside.
   - `return intentos, vistas[huella], texto` returns three results together.

   Answer: what does `vistas` store?, how many texts is attempt number 100 compared with?
2. Run the 20 rounds and compare the average and the extremes with your predictions:

   ```sh
   python3 intentos.py pares
   ```

3. The pair from round 1 was saved in two files. **Predict** what will match and what won’t, and look:

   ```sh
   python3 huella.py trabajo/par-a.txt trabajo/par-b.txt
   ```

4. Now the other task. In `intentos.py`, `buscar_dado` isn’t done. Complete it in place of `return None`: it has to try texts like the ones in `buscar_par`, compare each truncated hash with the one for `DADO` and return how many attempts it made and the text it found. Before writing, decide: is a dictionary needed?
5. Run it. First it measures how many texts per second your machine tries. With that number and your prediction, work out how long it should take. It may be less than a minute or several:

   ```sh
   python3 intentos.py dado
   ```

   If after 15 minutes of trying your function doesn’t work, use the solved one with `python3 intentos.py dado 2 resuelto`, open `resuelto.py` and note what you were missing. The result of round 2 has to be the same with both. If it’s been running for more than 10 minutes and you want to stop it, Ctrl-C does it and shows `KeyboardInterrupt`; try round 1: `python3 intentos.py dado 1`.
6. A single run says little. Run another round, for example `python3 intentos.py dado 6`, and then compare with this table. It’s from 40 rounds we ran when writing the class, from 1 to 40:

   | | Attempts to match the given template |
   | --- | --- |
   | The one that took fewest | 175,771 |
   | The middle one (half took fewer) | 10,497,109 |
   | Average | 16,450,712 |
   | The one that took most | 91,080,690 |

   Does the average look like your calculation? Why are more than half of the rounds below the average?
7. Decide with your numbers: the workshop wants to dictate over the phone only the first 6 digits of each hash, so that a deliberate change is detected. What do you answer?

Without Linux or macOS: **output B**. Write the function on paper all the same.

**To pick up later:** keep the counts next to your predictions. You can delete the files that start with `par-`, `dado` and `otro`.

## 4. Change the file and the list (30 min)

Now you play two parts: the workshop’s and that of someone who got the folder’s password. The files are yours and for testing.

On macOS, if `sha256sum` doesn’t exist, use `shasum -a 256` instead in all the commands. Before each check, write what it will say about each file.

1. **Monday.** Go into the published folder, run the check and save a copy of the list in `cuaderno/`, the notebook. That copy stands for the one a workshop wrote in its notebook on Monday, and nobody else touches it. `cp` copies a file, and `..` is the folder above:

   ```sh
   cd trabajo/publicado
   sha256sum -c HUELLAS.txt
   cp HUELLAS.txt ../cuaderno/lunes.txt
   ```

2. **Tuesday.** Someone gets in and adds a false piece. `>>` adds a line at the end of the file:

   ```sh
   printf '4,rojo,41,81\n' >> roseton.csv
   sha256sum -c HUELLAS.txt
   ```

3. **A minute later** they rebuild the list. With a single `>`, the file is written again from scratch:

   ```sh
   sha256sum borde.csv escalera.csv roseton.csv > HUELLAS.txt
   sha256sum -c HUELLAS.txt
   ```

   What did that person have to know to do it? Did they need any secret besides getting into the folder?
4. **Wednesday.** Compare the same thing with Monday’s notebook:

   ```sh
   sha256sum -c ../cuaderno/lunes.txt
   ```

5. **Another workshop**, more trusting, only writes the hashes in its notebook on Wednesday:

   ```sh
   cp HUELLAS.txt ../cuaderno/miercoles.txt
   sha256sum -c ../cuaderno/miercoles.txt
   ```

   The two notebooks are equally well kept. Why does one warn and the other not?
6. **Decide where the workshop’s list goes.** Make a table with three possible places and, for each one: who can write there, who updates the list when a template really changes and in which case it would fail. Choose one.
7. Go back to the lab folder with `cd ../..`.

Without Linux or macOS: **output C**.

**To pick up later:** keep the five outputs with their predictions and your table.

## 5. Six situations (20 min)

1. `trabajo/situaciones.en.txt` has six situations of the same workshop. See them with `cat trabajo/situaciones.en.txt`. Without Linux or macOS, use **round 3**, in the saved output.
2. In each one, someone runs the check with the list the text says. Write in `trabajo/respuestas.txt` one line per situation, with the letter and one of these words:
   - `warns`: at least one file gives `FAILED`.
   - `reach`: everything says `OK`, because whoever made the change also wrote the list being used.
   - `late`: everything says `OK`, and whoever made the change didn’t write the list being used. Another person or a program computed it when the file was already changed.

   Open the file with your editor, or in the terminal with `nano trabajo/respuestas.txt`: Ctrl-O and Enter save, Ctrl-X exits.
3. **Before checking**, note which one gives you the most doubt and why. Run `bash check.sh`. It says what to review, not the answer.

The program does in memory what each situation tells and runs the check: it doesn’t compare with a list of written answers.

**To pick up later:** keep your lines and the round number, which is in `trabajo/numero.txt`.

## 6. The tower clocks (30 min)

Both routes do this part the same way, on paper and **with no help**. Fictional case.

An association looks after three tower clocks. Each one is adjusted with a file downloaded from a folder on the server. Ruth approves the adjustments. Today is 10 March, and Iván has to load the three files into the clocks. The table sums up the facts of the case, written for the class; they aren’t output from a program.

| | Fact |
| --- | --- |
| A | The folder `ajustes/` has `norte.cfg`, `sur.cfg`, `puerto.cfg` and `HUELLAS.txt`. The account `publicar` can write on the whole server. Ruth and an agent that tidies files use it. |
| B | On 3 March Ruth approved the three files and sent the three full hashes in a printed letter. Iván has it in his drawer. |
| C | On 10 March, `sha256sum -c HUELLAS.txt`, run in the folder, gives three `OK` lines. |
| D | On 10 March, the hashes of `norte.cfg` and `puerto.cfg` match the letter. The one for `sur.cfg` doesn’t. |
| E | The agent’s log says: “6 March: I tidied `ajustes/` and regenerated `HUELLAS.txt`”. It doesn’t say whether it changed any content. |

This is Iván’s report:

1. “All three files are the ones Ruth approved, because the folder’s check gives three `OK` lines.”
2. “`norte.cfg` and `puerto.cfg` have today the same content that Ruth approved on 3 March.”
3. “The agent changed `sur.cfg`.”
4. “So that it doesn’t happen again, let’s move `HUELLAS.txt` to another folder on the same server.”
5. “The letter is inconvenient: let the next one bring only the first 6 digits of each hash.”

Hand in:

- a verdict on each point: which fact supports or contradicts it;
- which files you load today, which one you don’t, and what you ask Ruth and by what means;
- what you do depending on what she answers;
- where the reference should be, who updates it and when;
- what can’t be known with this evidence.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3. Repeated lines were removed. The counts are the same on any machine; the times aren’t. In the output, `ronda` is round, `intentos` is attempts and `promedio` is average.

**Output A.** `huella.py` with the three templates. The hashes in `HUELLAS.txt` are the same:

```text
994d26 994d26a91c822f94fb28280e3c2fabc961f59761f042d67c3505e549f99976b0 trabajo/publicado/borde.csv
d60a95 d60a95ea2d695d84fbe2a61a876d2265857e474d58349a4a862bc8c23920c940 trabajo/publicado/escalera.csv
06693f 06693fdb9263bae026dfe762927ec46263fba1781d2aa2b9b04d773d7abbb380 trabajo/publicado/roseton.csv
```

**Output B.** `intentos.py pares` and the hashes of the pair from round 1:

```text
ronda  1:   5991 intentos
ronda  2:   7102 intentos
ronda  3:   2862 intentos
ronda  4:   7482 intentos
ronda  5:   5469 intentos
ronda  6:   4126 intentos
ronda  7:  10367 intentos
ronda  8:   8767 intentos
ronda  9:   6209 intentos
ronda 10:   8627 intentos
ronda 11:   3707 intentos
ronda 12:   2045 intentos
ronda 13:   5836 intentos
ronda 14:   4196 intentos
ronda 15:   3914 intentos
ronda 16:   3154 intentos
ronda 17:   3497 intentos
ronda 18:   4420 intentos
ronda 19:   1757 intentos
ronda 20:   1959 intentos
promedio: 5074
b1a8a1 b1a8a1decdfd2891a145f7d5157f7054d67a2ba9f4bd71a7e06f45c0135fed0f trabajo/par-a.txt
b1a8a1 b1a8a11270e872120a1018d137013fd87c14d553ba793c9b94bdc806fb784bf7 trabajo/par-b.txt
```

`intentos.py dado`, with the function completed, in rounds 2 and 1, and the hashes of the two texts from round 2. “Esta máquina prueba unos … textos por segundo” means that this machine tries about that many texts per second:

```text
Esta máquina prueba unos 2110000 textos por segundo.
ronda 2: 11134070 intentos, 6 segundos
Quedaron en trabajo/dado.txt y trabajo/otro.txt
Esta máquina prueba unos 2200000 textos por segundo.
ronda 1: 857804 intentos, 0 segundos
Quedaron en trabajo/dado.txt y trabajo/otro.txt
734058 73405819ca9ca979c2a1d130bc771bd1b0a145f2f7bc3470ec56bfba734ac9a3 trabajo/dado.txt
734058 734058f8f3bee5d9b71ebf974c4a1504cea798e44a591305ffc86ba5729bc629 trabajo/otro.txt
```

**Output C.** The five checks from part 4, in order:

```text
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
$ sha256sum -c ../cuaderno/lunes.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
$ sha256sum -c ../cuaderno/miercoles.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
```

**Round 3 of part 5:**

- **A.** The list is on another page, and whoever changes the templates cannot edit it. Every night a program of the workshop computes the folder’s hashes and publishes them there. On Tuesday afternoon someone changes a template. On Wednesday you use the page’s list.
- **B.** An agent tidies the folder and can also edit the page where the list is. On Tuesday, because of a misunderstood instruction, it changes a measurement and updates the list. On Wednesday you use the page’s list.
- **C.** The list is on another page, edited with the same account as the folder. On Tuesday someone signs in with that account, changes a template and rebuilds the list. On Wednesday you use the list on the other page.
- **D.** The list is on another page, under an account that only the manager has, and she updates it by hand. On Tuesday someone signs in with the folder’s account and changes a template. On Wednesday you use the page’s list, which nobody touched.
- **E.** On Tuesday someone changes a template in the folder. On Wednesday you download everything, compute the hashes yourself and write them in your notebook, which nobody else touches. On Thursday you check your files against the notebook.
- **F.** The list is on another page. On Tuesday someone gets that page’s account, but not the folder’s, and changes one digit in a line. The templates stay the same. On Wednesday you use the page’s list.
