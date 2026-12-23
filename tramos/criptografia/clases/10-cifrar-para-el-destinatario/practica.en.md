---
original: 0506d112de7d
---
# Backups the laptop can’t open

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before running anything**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python:** on Linux, macOS or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing anything:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction. The workshop, the files and the keys are made up, and everything stays on your computer: the “people” and the “machines” in this practice are folders.

The programs’ names, texts and output are in Spanish. `ABRE` is “opens”, `NO ABRE` is “doesn’t open”, `copia` is “backup”, `huella` is “fingerprint” and `clave` is “key”.

**If something fails, don’t go on to the next step.** Note down the command and the message, and look at “If something fails” in the [lab’s README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/10-copias-para-el-taller/README.en.md).

## 1. Install it and make a backup (40 min)

The **terminal** is a window where you type a command, press Enter and read the answer. On macOS and Linux it’s called Terminal; on Windows, PowerShell.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the lab’s folder. `cd` changes folder: type `cd`, a space and the path to `tramos/criptografia/labs/10-copias-para-el-taller`, or drag the folder onto the window so that it types it for you. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `primera_copia.py` has to be there.
3. Create a **virtual environment**: a folder with its own Python, where libraries are installed without touching the rest of the computer. Then **activate** it, so that `python` is the one in that folder. One command per line.

   On Linux and macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   ```

   On Windows:

   ```powershell
   py -m venv trabajo\entorno
   trabajo\entorno\Scripts\Activate.ps1
   ```

4. Install the library. `pip` is the program that downloads them; `--only-binary=:all:` asks it for a ready-made version, so that nothing has to be compiled:

   ```sh
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   If it isn’t working after 15 minutes, switch to the route without installing: you learn the same.
5. Open `primera_copia.py` with a text editor and read it before running it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `from … import …` | Brings in a tool someone else wrote, from a library |
   | `b"Martes…"` | The `b` asks for the **bytes** of the text: the numbers from 0 to 255 it’s stored with. Bytes are what gets encrypted |
   | `.decode()` | The way back: from bytes to text |
   | `Suite(…)` | Chooses HPKE’s three pieces: how the secret is encapsulated, how the key is derived and what encrypts |
   | `SUITE.encrypt(texto, publica, info=…)` | Encrypts with the public key |
   | `SUITE.decrypt(copia, privada, info=…)` | Opens with the private key |

6. **The prediction.** Will the two backups of the same text be equal? Do both open? Write it down, run `python primera_copia.py` and compare.
7. On the line that starts with `texto =`, put a text of your own that’s much shorter or much longer, without accented letters: Python doesn’t accept them after `b`. Using the first run, predict how long the backup will be. Run it again.
8. What can someone find out who sees the encrypted file and has no key?

Without installing: **output A**.

**To pick up later:** save your predictions and the output. Each time you open a new terminal, repeat the `cd` and the command that activates the environment.

## 2. Read the specification (25 min)

Open [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html#section-9.1). Read §9.1 up to where 9.1.1 starts and then [§9.7.3](https://www.rfc-editor.org/rfc/rfc9180.html#section-9.7.3), which is one paragraph. It’s about a page, and it’s dense: read it twice.

Terms that help: *sender*, whoever sends; *recipient*, whoever receives; *skR*, the recipient’s private key; *PSK*, a key the two parties already shared; *replay*, repeating an old message; *forward secrecy*, that exposing a key today doesn’t open what was encrypted before.

There are four modes: Base, PSK, Auth and AuthPSK. Answer, and next to each answer copy the words that support it:

1. In which modes is it proven who sent the message? Which one is missing from that list?
2. `SUITE.encrypt` takes the text, the public key and the info. Is there anything there that only the sender has? Which of the modes does it match?
3. In Base mode, what has to hold for the messages to stay secret? Until when?
4. Which replays does HPKE protect against? In this lab each file is encrypted with a separate `encrypt`, which starts from scratch. Does that protection help it?

**To pick up later:** save your four answers.

## 3. Store a key with two parts (35 min)

1. Run `python preparar.py`. It creates these folders inside `trabajo`:

   | Folder | Plays | Has |
   | --- | --- | --- |
   | `taller` | the workshop’s computer | the two parts of the private key |
   | `notebook` | Odilia’s laptop | the two parts of the public key and the original files |
   | `ajena` | some other organization | another private key |

   Look at the sizes it shows and compare them with the table in reading 3. In the key files, each byte is written with two characters.
2. Open `hibrida.py`. `def` defines a function, and `return` says what it gives back. Two steps (`Paso 1` and `Paso 2`) are missing.
3. Run `python check.py`. It will mark everything with `REVISAR` (review), because the functions still return `None`, which is “nothing”.
4. **Step 1:** complete `armar_privada`. Replace `return None` with what’s missing. Reading 3 shows the example.
5. **Step 2:** complete `armar_publica`. It’s the same idea with three other tools, which are already in the `import` lines at the top. What’s written inside the function takes four spaces in front.
6. After each step, predict how many marks are left and run `python check.py`.
7. A workmate suggests: “Instead of loading the X25519 part, let’s create a new one with `generate()`; it’s the same length anyway”. What would `check.py` say, and why?

`bash check.sh` does the same as `python check.py`. If it isn’t working after 25 minutes, go on with **output C** and come back to this part after reading the solution.

Without installing: write both functions on paper and compare the length of each part with **output B**.

**To pick up later:** save your `hibrida.py`.

## 4. What opens and what doesn’t? (40 min)

1. Read `respaldar.py`, which runs on the laptop. Which keys does it read? Run it with `python respaldar.py`. Next to each file it shows a **fingerprint**: the first 16 characters of the original’s SHA-256. Copy the three fingerprints **on paper**.
2. Read `abrir.py`. `try` means “try this”. If the library reports that something didn’t work, it does so with an **exception**, and what’s in the `except` with that name runs. `InvalidTag` is the one for authenticated encryption; `TypeError`, the one for receiving a thing of another type.
3. **The prediction.** Copy the table and complete it before running anything:

   | Test | Which of the three backups open? Why? |
   | --- | --- |
   | 1. The workshop, with its private key | |
   | 2. The laptop, with what it has | |
   | 3. Another organization, with its private key | |
   | 4. The workshop, with another purpose in the info | |
   | 5. The workshop, after someone swapped two backups | |
   | 6. The workshop, after someone put in a made-up `visitas.txt` | |
   | 7. The workshop, after someone put back an old backup | |

4. Run the first four and compare:

   ```sh
   python abrir.py
   python abrir.py --con notebook
   python abrir.py --con ajena
   python abrir.py --uso taller/fotos/v1
   ```

5. `tercero.py` plays an outsider: it can write to the backup folder and has the public key. Read it and look for whether it opens any private key. Then, test 5:

   ```sh
   python tercero.py intercambiar
   python abrir.py
   ```

6. Test 6. The first command makes good backups again:

   ```sh
   python respaldar.py
   python tercero.py inventar
   python abrir.py
   ```

   Compare the fingerprints with the ones you copied on paper. Which one changed? Use §9.1 to explain why it opened. Why did it help to have the fingerprints on paper, and what would have happened if they’d been in the backup folder?
7. Test 7. Make good backups and let the outsider keep one:

   ```sh
   python respaldar.py
   python tercero.py llevarse
   ```

   Open `trabajo/notebook/originales/visitas.txt` with the editor, change it to `Martes, San Roque: la llave ahora la tiene Elvio` (“Tuesday, San Roque: Elvio has the key now”) and save it. Then:

   ```sh
   python respaldar.py
   python tercero.py reponer
   python abrir.py
   ```

   What would the info have to carry for this not to open? Where would the workshop get it from?

Without installing: **output C**.

**To pick up later:** save the table with your predictions and what each test gave.

## 5. The recovery test (20 min)

1. Make good backups with `python respaldar.py` and note down the fingerprints. Keep the private key in a second place. `cp -r` copies a whole folder:

   ```sh
   cp -r trabajo/taller trabajo/caja
   ```

2. **One part gets lost.** Predict what happens if the workshop is left without the X25519 half, and if someone tries to complete it with a half that isn’t theirs. `mv` moves a file and `cp` copies it:

   ```sh
   mv trabajo/taller/privada-x25519.txt trabajo/perdida.txt
   python abrir.py
   cp trabajo/ajena/privada-x25519.txt trabajo/taller/privada-x25519.txt
   python abrir.py
   ```

   Suppose `caja` didn’t exist. What does the workshop have left of what was backed up, and where does it get it from?
3. **The recovery.** Run `python abrir.py --con caja` and compare the fingerprints with the ones you noted. What does that comparison tell you that `ABRE` didn’t?
4. **New keys.** This command replaces the workshop’s and the laptop’s keys, and doesn’t touch the backups:

   ```sh
   python preparar.py --claves-nuevas
   ```

   Predict what `python abrir.py` and `python abrir.py --con caja` give, and run them. Now suppose that the key in `caja` isn’t held by the workshop, but by someone who copied it. What did the change protect and what didn’t it?

Without installing: **output D**.

**To pick up later:** save your answers. When you finish the class, delete the `trabajo` folder: it has the test keys and the virtual environment.

## 6. The cave reports (25 min)

On paper and with **no help**. Fictional case.

A cave exploration group keeps secret where the ones with ancient paintings are, so that nobody damages them. It uses HPKE in Base mode, with the same library as you. All dates are in March 2026.

| | Record |
| --- | --- |
| A | The group’s three tablets encrypt reports with the group’s public key. They don’t have the private one, and they delete each report after sending it |
| B | The public key is on the group’s web page, so that any neighbour can report a cave |
| C | The info for every report is `cuevas/informe/v1`. It’s written on the same page |
| D | The reports arrive in an online folder. Anyone who has the link can read it and add files |
| E | On the 5th a report appeared that says it’s from tablet 2. It tells of a visit on the 4th. It opened with the group’s private key |
| F | Tablet 2 was out of battery, in a cupboard at the head office, from the 1st to the 10th |
| G | On the 8th the head office’s computer was stolen. It had the private key in an unencrypted file. Until that day it was used only there |
| H | On the 9th they used the second copy of the key, which was at Bruno’s house. With it they opened the 40 reports that were in the folder |

This is the summary going around:

1. “Tablet 2 sent the report on the 5th: otherwise it wouldn’t have opened with the group’s key.”
2. “Whoever has the computer and the link to the folder can read the 40 reports.”
3. “Since Bruno’s copy opens everything, it’s enough to keep using that key.”
4. “A neighbour sent the report on the 5th.”
5. “If the info had carried the date, the report on the 5th wouldn’t have opened.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if one contradicts it or if the reason it gives doesn’t hold, **unsupported** if none shows it or contradicts it;
- what you’d do today, in order, and what can no longer be fixed;
- one change to be able to know which tablet sent each report, and how you’d check it with one case that has to pass and one that doesn’t;
- what you can’t know from these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on macOS, with Python 3.12.16 and cryptography 51.0.1. The command comes after `$`.

**Output A.** `primera_copia.py`, as delivered and with the text `No`:

```text
$ python primera_copia.py
El texto mide 49 bytes. La copia mide 1185
Cifré dos veces el mismo texto. Las dos copias son iguales: False
La primera abre: Martes: San Roque. La llave queda bajo la maceta.
La segunda abre: Martes: San Roque. La llave queda bajo la maceta.
```

```text
El texto mide 2 bytes. La copia mide 1138
Cifré dos veces el mismo texto. Las dos copias son iguales: False
La primera abre: No
La segunda abre: No
```

**Output B.** `preparar.py`, and `check.py` with both functions incomplete, with step 1 and complete:

```text
$ python preparar.py
trabajo/taller/privada-mlkem.txt: 64 bytes
trabajo/taller/privada-x25519.txt: 32 bytes
trabajo/ajena/privada-mlkem.txt: 64 bytes
trabajo/ajena/privada-x25519.txt: 32 bytes
trabajo/notebook/publica-mlkem.txt: 1184 bytes
trabajo/notebook/publica-x25519.txt: 32 bytes
Tres archivos inventados en trabajo/notebook/originales
```

```text
$ python check.py
REVISAR  armar_privada, con una clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_publica, con una clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_privada, con otra clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_publica, con otra clave. la función devuelve None: falta completarla, o falta return
Para revisar: 4 de 4
```

```text
$ python check.py
bien     armar_privada, con una clave
REVISAR  armar_publica, con una clave. la función devuelve None: falta completarla, o falta return
bien     armar_privada, con otra clave
REVISAR  armar_publica, con otra clave. la función devuelve None: falta completarla, o falta return
Para revisar: 2 de 4
```

```text
$ python check.py
bien     armar_privada, con una clave
bien     armar_publica, con una clave
bien     armar_privada, con otra clave
bien     armar_publica, con otra clave
Todo coincide: las claves guardadas se vuelven a armar
```

**Output C.** The seven tests in part 4, in order:

```text
$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella b32fb97b06ae90b1  copia de 1185 bytes

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella b32fb97b06ae90b1  Martes, San Roque: la llave queda bajo la maceta

$ python abrir.py --con notebook
NO ABRE  medidas.txt      TypeError: esta clave no es privada
NO ABRE  presupuesto.txt  TypeError: esta clave no es privada
NO ABRE  visitas.txt      TypeError: esta clave no es privada

$ python abrir.py --con ajena
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --uso taller/fotos/v1
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag
```

```text
$ python tercero.py intercambiar
Intercambié las copias de visitas.txt y medidas.txt

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
NO ABRE  visitas.txt      InvalidTag
```

```text
$ python tercero.py inventar
Puse un visitas.txt inventado en lugar de la copia verdadera

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella 27be9aa65e4dc0fc  Martes, San Roque: dejar la puerta abierta para el flete
```

With the original changed. You may get a different fingerprint for that file if your editor adds or removes an empty line:

```text
$ python tercero.py llevarse
Me guardé la copia de visitas.txt de hoy

$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella c230e254bc27c907  copia de 1185 bytes

$ python tercero.py reponer
Puse de nuevo la copia de visitas.txt que me había guardado

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella b32fb97b06ae90b1  Martes, San Roque: la llave queda bajo la maceta
```

**Output D.** Part 5, with the original already changed. First without the X25519 half, then with someone else’s half and then with `caja`:

```text
$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella c230e254bc27c907  copia de 1185 bytes

$ python abrir.py
Falta trabajo/taller/privada-x25519.txt

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --con caja
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella c230e254bc27c907  Martes, San Roque: la llave ahora la tiene Elvio
```

With the new keys and the backups from before:

```text
$ python preparar.py --claves-nuevas
trabajo/taller/privada-mlkem.txt: 64 bytes
trabajo/taller/privada-x25519.txt: 32 bytes
trabajo/notebook/publica-mlkem.txt: 1184 bytes
trabajo/notebook/publica-x25519.txt: 32 bytes

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --con caja
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella c230e254bc27c907  Martes, San Roque: la llave ahora la tiene Elvio
```

> **Source:** the reading in part 2 is [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html), by R. Barnes, K. Bhargavan, B. Lipp and C. Wood. `encrypt`, `decrypt` and the info field, from cryptography’s manual for [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/); saving and loading each part, from the ones for [ML-KEM](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/) and [X25519](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/x25519/). The virtual environment, from Python’s documentation for [venv](https://docs.python.org/3/library/venv.html). All are only linked. The lab and the cases are our own.
