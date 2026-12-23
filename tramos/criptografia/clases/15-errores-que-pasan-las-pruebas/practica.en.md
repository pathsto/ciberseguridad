---
original: 8e1d91b650f6
---
# Five flaws the test doesn't see

The practice adds up to 175 minutes in five parts. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 2.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 5, **no help**. Everything is free and needs no account.

**Before running something**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and write it down:

- **With the library installed:** Linux, Mac or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing:** you read the same programs, write the tests on paper and compare your predictions with the saved output at the end. Next to each result write “read,” not “run.”

Don't open the saved output before writing your prediction.

The workshop, the notebook and the keys are made up. `copias.py` has flaws on purpose: **don't use it to protect anything**. Don't type one of your own passwords at any step.

**If something fails in a way the instructions don't announce, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/15-errores-que-pasan/README.en.md).

**A short glossary.** There's a single lab for both languages, so its files and messages stay in Spanish. These are the ones you'll need to read:

| In the lab | Meaning |
| --- | --- |
| `entrega`, `trabajo` | what was delivered, work |
| `copias.py`, `pruebas.py`, `cuaderno.txt` | backups, tests, notebook |
| `cambiar_byte.py`, `crear_clave.py` | change a byte, create a key |
| `publicados.py`, `comprobar.py` | published cases, check |
| `guardar`, `restaurar`, `codigo` | store, restore, code |
| `cifrar`, `abrir`, `clave`, `copia`, `fecha`, `texto` | encrypt, open, key, backup, date, text |
| `cifrar_con_frase`, `abrir_con_frase`, `clave_de_frase` | encrypt with a phrase, open with a phrase, key from a phrase |
| `leer_clave`, `nuevo_codigo` | read the key, new code |
| `prueba_ida_y_vuelta`, `se_rechaza` | round-trip test, is it rejected |
| `colada`, `Renglones` | pour, lines |
| `pasa`, `FALLA` | passes, fails |
| `bien`, `REVISAR`, `dato`, `Todo pasa` | fine, look again, for information, everything passes |
| `rechazados`, `aceptados`, `abren bien` | rejected, accepted, open correctly |
| `casos con el tag alterado`, `controles con el tag correcto` | cases with the altered tag, controls with the correct tag |

## 1. Read and install (40 min)

**The readings (20 min).** Both are in English.

In [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), by OWASP, read the “Description” section, with its list of questions. *Initialization vector* is another name for the nonce; a *key derivation function* gets a key out of another secret.

1. Copy the questions on the list that would be useful for reviewing a program that keeps encrypted backups on a disk. Leave out the ones that are about something else, and say what.
2. Does any question tell you to look at what the program does when the check fails?

In the [Wycheproof README](https://github.com/C2SP/wycheproof), read the beginning and “Getting started.”

3. Who does it say these cases are for?
4. According to step 4, what is your program's result compared with?

If a page doesn't open, answer with the class readings and write down that you didn't check it.

**The installation (20 min).** The **terminal** is the program where you type commands: it's called Terminal on Linux and on a Mac, and PowerShell on Windows. Type a command, press Enter and wait for it to finish.

1. Get the lab. With `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/15-errores-que-pasan
   ```

   `git clone` downloads the repository and `cd` goes into a folder. Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and use `cd` to go into that same lab folder.
2. Create a **virtual environment**, a folder with its own Python, and install the library there:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   A **library** is code that others wrote and that your program can use. `pip` downloads it; `--only-binary=:all:` accepts only ready-made installers, and what's in quotes asks for that version or a later one. The last command shows which one you got: write it down.

   On Windows, the first one is `py -m venv .venv`, and from there on, throughout the practice, type `.venv\Scripts\python` instead of `.venv/bin/python`.
3. Prepare your copy. You'll change the copy, never the original:

   ```sh
   cp -r entrega trabajo
   ```

   `cp -r` copies a folder with everything inside it. Run this only once.

Without installing: do the readings and open the programs on the [lab's page](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/15-errores-que-pasan).

**To pick up later:** keep your answers and the version.

## 2. The only test passes (30 min)

1. Run the test that came with the program:

   ```sh
   .venv/bin/python trabajo/pruebas.py
   ```

2. Use it as the workshop would. Store a backup and restore it:

   ```sh
   .venv/bin/python trabajo/copias.py guardar 2026-11-03
   .venv/bin/python trabajo/copias.py restaurar 2026-11-03
   ```

3. **The prediction.** Someone who can write to the folder changes one bit of the backup, without the key. What will the program say? What will `trabajo/cuaderno.txt` look like? Run both and open the notebook:

   ```sh
   .venv/bin/python cambiar_byte.py trabajo/copia-2026-11-03.json
   .venv/bin/python trabajo/copias.py restaurar 2026-11-03
   ```

4. Get the notebook back so you can go on: `cp entrega/cuaderno.txt trabajo/`.
5. Open `trabajo/copias.py` with a text editor. This is what you may not have seen before:

   | In the program | What it does |
   | --- | --- |
   | `import …` and `from … import …` | Bring in code from another file or from a library |
   | `b"campanas-001"` | The `b` marks **bytes**: numbers from 0 to 255, one per character in this case |
   | `.encode()` and `.decode()` | Turn a text into bytes, and bytes into a text |
   | `.hex()` and `bytes.fromhex(…)` | Write bytes with the digits 0 to 9 and a to f, two per byte, and back again |
   | `.ljust(32, b"0")[:32]` | Pads with zeros up to 32 and keeps the first 32 |
   | `try` and `except` | Tries the first thing; if an error appears, does the second |
   | `with open(…) as archivo` | Opens a file, to read it or to write it if it says `"w"`, and closes it at the end |
   | `json.dump` and `json.load` | Store a dictionary in a file and read it |

   The program's comments are in Spanish. This is what they claim:

   | Where | The comment, in English |
   | --- | --- |
   | `NONCE` | 12 bytes: the recommended nonce size for AES-GCM |
   | `leer_clave` | The key to the daily backups: 32 bytes, for AES-256 |
   | `cifrar` | Encrypts with AES-GCM. The date goes in as associated data: it's checked when opening |
   | `abrir` | Opens a backup. AES-GCM checks that nobody has altered it |
   | `except` | This way a damaged backup doesn't stop the program |
   | `clave_de_frase` | Turns the phrase into a key: pads it up to the 32 bytes of AES-256 |
   | `cifrar_con_frase` | A backup to take away: it opens with the phrase, without the key file |
   | `nuevo_codigo` | A code of 32 random hexadecimal digits: 128 bits |

6. **Look for the five flaws.** They're flaws of use, not of programming: the program does what it says. The readings already showed some of them: here you have to find them in the program and say what they break. For each one write down:

   | Line | Which promise it breaks | OWASP question that finds it | Does it show in a result, by setting up the situation or only by reading? |
   | --- | --- | --- | --- |

   Spend about 15 minutes on it. The list is at the beginning of part 3: don't look at it before. One of the five isn't in OWASP's list of questions. Which one?
7. Also write down a decision in the program that was made **well**, and what it prevents.

Without installing: **output A** for points 1 to 3.

**To pick up later:** keep your table.

## 3. The tests first (45 min)

The five flaws: the nonce is fixed, the verification error is ignored, the code for collecting a backup comes from `random`, the phrase is used as a key and the key to the backups is in the code. Compare with your table.

**Don't fix anything yet.** You'll write tests in `trabajo/pruebas.py`, under “Escribí tus pruebas acá” (“write your tests here”). Each one is a function whose name starts with `prueba_`. After each one, run the file: it has to say `FALLA`. In `copias.py`, don't change the names of the functions or what they receive.

1. **The nonce, solved.** Copy `prueba_nonce_distinto` from the second reading, run it and watch it fail.
2. **The ignored error, half done.** Complete the ellipses:

   ```python
   def prueba_copia_alterada():
       copia = copias.cifrar(CLAVE, "colada 41", FECHA)
       assert …            # the control: intact, it opens and gives the text
       cifrado = bytearray.fromhex(copia["cifrado"])
       cifrado[0] ^= 1
       copia["cifrado"] = cifrado.hex()
       assert se_rechaza(…)
   ```

   `bytearray` is a list of bytes that can be changed, and `^= 1` flips one bit. `se_rechaza`, which is already in the file, is given the function **without parentheses** and then its data: `se_rechaza(copias.abrir, …)`.
3. **The code made with `random`, on your own.** `random.seed(7)` sets the seed. Add `import random` at the top, with the others. What has to happen with two codes requested with the same seed?
4. **The phrase as a key, on your own.** Make a backup with `cifrar_con_frase`. Then put yourself in the place of someone who read the program and is trying a phrase: make the key by padding it with zeros, as `clave_de_frase` does, and give it to `copias.abrir`. A well-made backup has to reject it. Don't forget the control: with `abrir_con_frase`, the right phrase opens.
5. **The key in the code.** Decide: would any test that compares what comes out show it? If not, write down which line gives it away and what had to happen for someone to see it. If you also write a test that takes the key file away, make it move `clave.txt` aside if it exists and put it back at the end: the checker gives one to the good program, and you'll have your own in part 4.
6. Your test from point 4 fails today. Can you be sure it's because of the phrase? Look at what `abrir` returns when the key isn't the right one.
7. Run the checker. It tests **your tests**: it runs them against a good program and against others in which it left a single flaw. Before that, write down what you expect:

   ```sh
   .venv/bin/python comprobar.py pruebas
   ```

   If it says `REVISAR`, that test doesn't tell the bad program from the good one. The two lines that start with `dato` aren't errors: keep them for part 4.

If `NameError` appears, an `import` is missing or a name is misspelled. If `IndentationError` appears, check the spaces at the beginning of each line.

Without installing: write the tests on paper, predict which ones fail and compare with **output B**.

**To pick up later:** keep `trabajo/pruebas.py` and the output.

## 4. Fix one at a time and repeat (35 min)

Work in `trabajo/copias.py`. After **each** fix, predict which tests pass and which still fail, and run `trabajo/pruebas.py`.

1. **The published cases, before touching anything.** `publicados.py` gives your `abrir` function the 81 `ModifiedTag` cases, and also 81 controls with the correct tag. Predict both numbers and run both commands. The second one gives them straight to the library:

   ```sh
   .venv/bin/python publicados.py
   .venv/bin/python publicados.py --biblioteca
   ```

   Who accepts the altered backups?
2. **The ignored error.** Make `abrir` let the error through instead of returning something. Whoever calls it must not be able to mistake an error for a notebook. Run your tests and `publicados.py` again. What do the 81 cases say now about the other four flaws?
3. **The nonce.** As in the second reading.
4. **The code.** `import secrets` and `secrets.token_hex(16)`, which gives 32 hexadecimal digits.
5. **The phrase.** Add the `import` at the top, and turn the phrase into a key with Argon2id, with the minimum values in the OWASP guide:

   ```python
   from cryptography.hazmat.primitives.kdf.argon2 import Argon2id

   def clave_de_frase(frase, salt):
       return Argon2id(salt=salt, length=32, iterations=2, lanes=1, memory_cost=19456).derive(frase.encode())
   ```

   Your part is missing. `cifrar_con_frase` has to choose a salt with `os.urandom(16)` and store it in the backup: `copia["salt"] = salt.hex()`. `abrir_con_frase` has to read it from there.
6. **The key.** Before changing it, make one more backup: `.venv/bin/python trabajo/copias.py guardar 2026-11-02`. Then run `.venv/bin/python crear_clave.py`, which leaves a new key in `trabajo/clave.txt`, and make `leer_clave` read it. `CARPETA` (folder) is already in the program:

   ```python
   with open(os.path.join(CARPETA, "clave.txt"), encoding="utf-8") as archivo:
       return bytes.fromhex(archivo.read())
   ```

   Predict what happens if you restore the 2026-11-02 backup, which nobody touched. Run it.
7. Why wasn't it enough to move the same key to `clave.txt`? The program's folder is seen by those who work with the workshop. What would you do with the old backups?
8. Run everything together and, before that, write down what you expect. The checker reviews your tests and your program:

   ```sh
   .venv/bin/python comprobar.py
   ```

9. Look at the two `dato` lines. If your tests don't notice a phrase passed through SHA-256, are they wrong? Which line would give that program away?
10. With everything fixed, what can someone who writes to the folder and doesn't have the key still do? Name two things.

Without installing: **output C** for points 1 and 2, **output D** for the fixes, and **output E** for the old backup. Write on paper the lines you would change.

**To finish with the computer:** delete the `.venv` folder from the file manager. On Linux and on a Mac it may be hidden, because its name starts with a dot.

**To pick up later:** keep your two files, the output and your answers.

## 5. The stamp inventory (25 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

A stamp collectors' club keeps each member's inventory encrypted: which stamps they have and where they keep them. The program was written by an assistant and came with tests and a report. The data belongs to the case and was written for the class; it isn't the output of a program.

| | What was looked at | What was found |
| --- | --- | --- |
| A | Test 1 | Encrypts and opens 500 inventories. All 500 come back the same |
| B | Test 2 | Alters an inventory and writes “rejected” if `abrir` ends in any error. It gave “rejected.” The error was `TypeError`: `abrir` was missing a piece of data |
| C | Test 3 | Encrypts a thousand inventories in a row, without closing the program. A thousand different nonces come out |
| D | The code that chooses the nonce | It's a counter. It starts at 1 each time the program is opened and isn't stored anywhere |
| E | Test 4 | Gives the 81 `ModifiedTag` cases to the library, without using `abrir`. All 81 are rejected |
| F | The key | There's only one, always the same. It's read from `clave.txt`, which is in the program's folder. That whole folder is uploaded to a repository that every member can see |
| G | The use | The program is opened every Thursday, and that day the inventories that changed are encrypted |

This is the report:

1. “Our program rejects an altered inventory: tests 2 and 4 show it.”
2. “The nonce doesn't repeat. We tested it with a thousand inventories.”
3. “The key isn't in the code, so whoever looks at the repository doesn't have it.”
4. “Test 1 shows nothing, so it can be deleted.”
5. “The library rejects those 81 altered tags.”

Hand in:

- a verdict on each point and with which row: **correct** if the rows show it, **wrong** if one contradicts it, **unsupported** if none shows it or contradicts it;
- for 1 and 2, the test you would write, with its control, and what you expect it to give today. If it can't be known, say so;
- what you would fix first and why;
- what isn't known from these rows.

**To pick up later:** keep your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run on December 23, 2026 on macOS, with Python 3.12.8 and cryptography 51.0.1.

**Output A.** Part 2, points 1 to 3:

```text
pasa   prueba_ida_y_vuelta

Copia guardada: copia-2026-11-03.json
Cuaderno restaurado. Renglones: 3

primer byte cifrado, antes:   1b
primer byte cifrado, después: 1a
Cuaderno restaurado. Renglones: 0
```

`trabajo/cuaderno.txt` was left empty: 0 bytes.

**Output B.** The solution's tests against the unfixed program, and the checker:

```text
pasa   prueba_ida_y_vuelta
FALLA  prueba_nonce_distinto - AssertionError()
FALLA  prueba_copia_alterada - AssertionError()
FALLA  prueba_codigo_sin_semilla - AssertionError()
FALLA  prueba_frase_completada - AssertionError()
```

```text
== pruebas
bien    tus pruebas pasan con un programa sin las cinco fallas
bien    tus pruebas notan el nonce repetido
bien    tus pruebas notan el error de verificación ignorado
bien    tus pruebas notan el código hecho con random
bien    tus pruebas notan la frase usada como clave
dato    la clave escrita en el código: tus pruebas no la notan
dato    una frase pasada por SHA-256, con salt: tus pruebas no la notan
Todo pasa.
```

It says that your tests pass with a program without the five flaws, and that they notice the repeated nonce, the ignored verification error, the code made with `random` and the phrase used as a key. For information: they don't notice the key written in the code, or a phrase passed through SHA-256 with a salt.

**Output C.** `publicados.py`, first with the unfixed program and then with `--biblioteca`:

```text
casos con el tag alterado: 81
  rechazados: 0
  aceptados:  81
controles con el tag correcto: 81
  abren bien: 81
```

```text
casos con el tag alterado: 81
  rechazados: 81
  aceptados:  0
controles con el tag correcto: 81
  abren bien: 81
```

With the ignored error already fixed, and the other four flaws still there, your program gives the same as `--biblioteca`.

**Output D.** The solution's tests after fixing **only** the ignored error:

```text
pasa   prueba_ida_y_vuelta
FALLA  prueba_nonce_distinto - AssertionError()
pasa   prueba_copia_alterada
FALLA  prueba_codigo_sin_semilla - AssertionError()
FALLA  prueba_frase_completada - AssertionError()
```

With each fix that follows, one more passes. After the phrase, all five pass.

**Output E.** Last line of `restaurar 2026-11-02`, with the new key. The notebook didn't change:

```text
cryptography.exceptions.InvalidTag
```

> **Source:** the readings are [A04:2025 Cryptographic Failures](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), and the README of [Wycheproof](https://github.com/C2SP/wycheproof), by C2SP and contributors, [Apache 2.0](https://github.com/C2SP/wycheproof/blob/main/LICENSE). The 81 cases are from Wycheproof; where they come from and what was changed is in `wycheproof/ORIGEN.md`, in the lab. The Argon2id values, from the [OWASP password guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), checked on December 23, 2026. `Argon2id` and `AESGCM`, in the [cryptography](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/) documentation, which is link only. The program, the tests and the cases are our own.
