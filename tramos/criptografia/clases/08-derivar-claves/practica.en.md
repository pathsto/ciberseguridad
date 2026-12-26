---
original: 5268ee4073d2
---
# Two keys from a single secret

The essential part of the practice is parts 1, 3, 4, 5 and 6, and adds up to 140 minutes. Part 2 and a reading, at the end of part 1, are **optional** and add 45. You can do the rest of the class in full without them. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In parts 5 and 6, **no help**. Everything is free and needs no account.

**Before running something**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and write it down:

- **With the library installed:** Linux, Mac or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing:** you read the same programs, write the same predictions and compare them with the saved output at the end. Next to each result write “read,” not “run.”

Don't open the saved output before writing your prediction.

The sheets, the people and the secrets are made up. **Don't use a password of your own in any step.** `pin.py` is an insecure demonstration: it searches for a PIN that it drew itself.

**If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/08-derivar-claves/README.en.md).

**A short glossary.** There's a single lab for both languages, so its files and messages stay in Spanish. These are the ones you'll need to read:

| In the lab | Meaning |
| --- | --- |
| `caso.py`, `tren.py`, `comprobar.py`, `trabajo` | case, train, check, work |
| `secreto`, `clave`, `uso`, `LARGO` | secret, key, use, length |
| `derivar`, `cifrar`, `abrir`, `probar` | derive, encrypt, open, try |
| `pasajeros`, `caldera` | passengers, boiler |
| `filtrar`, `Se filtró` | leak, what leaked |
| `salida`, `coincide` | output, matches |
| `Faltan datos` | data is missing |
| `vagón 2, asiento 11: Nélida, viaja con silla de ruedas` | car 2, seat 11: Nélida, travels with a wheelchair |
| `9 de junio: se cambió la válvula 2` | June 9: valve 2 was replaced |
| `RECHAZADO` | rejected |
| `largo de la clave` | length of the key |
| `abrió con el PIN 6989, en el intento 6990, en 0.022 segundos` | opened with PIN 6989, on attempt 6990, in 0.022 seconds |
| `un cálculo lleva 0.0130 segundos; los 10000, unos 130 segundos` | one calculation takes 0.0130 seconds; all 10,000, about 130 seconds |
| `bien`, `REVISAR`, `Todo pasa` | fine, look again, everything passes |
| `ninguna clave es el secreto` | no key is the secret |
| `cada uso tiene su clave` | each use has its own key |
| `mismo secreto y mismo uso, misma clave` | same secret and same use, same key |
| `otro secreto, otra clave` | another secret, another key |
| `cada clave sale del secreto con HKDF` | each key comes from the secret through HKDF |
| `el secreto no está en info` | the secret isn't in info |
| `Las dos claves son iguales. ¿Dónde usa derivar el dato «uso»?` | the two keys are equal. Where does `derivar` use the `uso` input? |
| `Quien se lleva esa clave se lleva el secreto` | whoever takes that key takes the secret, and with it all the others |
| `info va a la vista: no puede llevar el secreto, ni una parte` | info is in plain view: it can't carry the secret, or any part of it |
| `Cambia en cada llamada: mañana no podrías volver a abrir la planilla` | it changes on every call: tomorrow you couldn't open the sheet again |
| `La clave no depende del secreto` | the key doesn't depend on the secret |
| `No encuentro una llamada a HKDF que reciba el secreto y dé esa clave` | I can't find a call to HKDF that takes the secret and gives that key. There are other ways to separate keys, but this program can't check them |
| `Aviso: las claves están separadas, pero info es igual en las dos` | notice: the keys are separated, but info is the same in both. You still have to practice what the task asks: changing info and nothing else |
| `derivar tiene que devolver 32 bytes` | `derivar` has to return 32 bytes. Is the `return` missing? What did you put in `length`? |

## 1. Install (20 min)

The **terminal** is the program where you type commands: it's called Terminal on Linux and on Mac, and PowerShell on Windows. Type a command, press Enter and wait for it to finish.

1. Get the lab. With `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/08-derivar-claves
   ```

   `git clone` downloads the repository and `cd` goes into a folder. Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and use `cd` to go into that same lab folder.
2. Create a **virtual environment**: a folder with its own Python, where libraries are installed without touching the rest of the system. A **library** is code that other people wrote and that your program can use.

   ```sh
   python3 -m venv .venv
   ```

   `python3` is the program that runs Python, `-m venv` uses its module for creating environments and `.venv` is the name of the folder. On Windows it's `py -m venv .venv`.
3. Install the library inside that environment:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   `pip` downloads and installs libraries. `--only-binary=:all:` accepts only ready-made installers: if there isn't one for your machine, it fails right away instead of trying to compile. What's between quotes asks for that version or a later one.

   On Windows, from here on and in the whole practice, type `.venv\Scripts\python` instead of `.venv/bin/python`.
4. Check which version you got, and write it down:

   ```sh
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `-c` runs the program between quotes. `import` loads a library so you can use it.
5. Prepare your copies. You'll change the copies, never the originals:

   ```sh
   mkdir trabajo
   cp caso.py tren.py trabajo/
   ```

   `mkdir` creates a folder and `cp` copies files. On Windows, copy them one at a time: `cp caso.py trabajo/` and then `cp tren.py trabajo/`.

Without installing: open the programs on the [lab's page](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/08-derivar-claves).

**To pick it up later:** keep the version. The `.venv` folder stays there; you don't have to install again.

### Optional: read the standards (25 min)

**This part is optional.** If you skip it, you don't see in the standards what `info` is for or why a key goes to a single use. The three readings already explain it: go to part 3, or to part 2 if you want to do it.

Both are in English. From [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#section-3.2), read §§3.2 and 4. From [NIST's SP 800-57](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), §5.2: it starts on page 33 and goes on to 34, by the number printed at the foot. In total it's about two pages.

| In the text | What it is |
| --- | --- |
| *input keying material*, IKM | The secret you start from |
| *bind* | To tie one thing to another: here, the key to its use |
| *low entropy* | That it comes from few likely values |
| *dictionary attack* | Trying a list of likely passwords |
| *shall* | Something mandatory in the standard |

Answer with the sentence that supports it:

1. According to §3.2 of the RFC, what is `info` for? What examples does it give of what it can carry?
2. What technical requirement does `info` have to meet?
3. According to §4, what can HKDF do with the entropy there is, and what can't it do?
4. Two ingredients are needed against someone who tries passwords. Which one does HKDF accept and which one doesn't it bring?
5. NIST's §5.2 gives three reasons for not using one key for two things. Which one weighs most for the train's sheets?
6. In which case does it allow a single key to give two services?

If a document doesn't open, answer with the readings and note that you didn't check it.

**To pick it up later:** keep your six answers.

## 2. Optional: a case with a known result (20 min)

**This part is optional.** If you skip it, you don't check that your library gives the result the RFC publishes. In part 3, the checker tests your function with other secrets: go to that part.

How do you know you're using HKDF correctly? All keys look equally odd. You need a published case, with its inputs and its result.

1. Open [appendix A.1 of RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#appendix-A.1). It has the four inputs and two results: `PRK`, which is an intermediate step, and `OKM`, which is the key that comes out.
2. Open `trabajo/caso.py` with a text editor and fill in `IKM`, `SALT`, `INFO`, `LARGO` (the RFC's `L`) and `OKM`. The values are in **hexadecimal**: each byte is written with two characters, from 0 to 9 and from `a` to `f`. Copy without the `0x` at the start and without what's in parentheses.
3. **The prediction.** How many characters will the output have, if `L` counts bytes? Run:

   ```sh
   .venv/bin/python trabajo/caso.py
   ```

   It has to say `coincide:  True`. If it says `False`, compare what you copied, value by value. If `ValueError` appears, there's a character left that isn't hexadecimal.
4. **The prediction.** Change the last digit of `INFO`: `f9` to `f8`. How many characters of the output will stay the same, in the same place? Run it and look at the first ten. Then put `f9` back.
5. What does it prove that the case matches? Which mistake in your next program wouldn't it detect?

Without installing: **output A**.

**To pick it up later:** keep both outputs.

## 3. One key per sheet (40 min)

1. Open `trabajo/tren.py`. You don't need to understand every line. This is what you may not have seen before:

   | In the program | What it does |
   | --- | --- |
   | `from … import …` | Brings in part of a library |
   | `os.urandom(32)` | Asks the system for 32 random bytes |
   | `.encode()` and `.decode()` | Turn text into bytes, and bytes into text |
   | `.hex()` and `bytes.fromhex(…)` | Show bytes in **hexadecimal**, with two characters per byte, from 0 to 9 and from `a` to `f`, and the other way round |
   | `try` and `except InvalidTag` | Tries something. If the library signals `InvalidTag`, it takes the other path. That signal is an **exception**: it stops the program, unless the code says what to do |
   | `nonce` | A value AES-GCM asks for each time it encrypts and that isn't repeated with the same key. It isn't secret and is stored with the encrypted data |
   | `sys.argv` | The list of what you typed after `python` |
   | `f"… {uso}"` | Text that carries the value of a variable inside |

   Look at `derivar`. It takes `secreto` and `uso`. What does it do with `uso`?
2. **The prediction.** As it stands, what will someone who takes the boiler key be able to open? Run:

   ```sh
   .venv/bin/python trabajo/tren.py
   .venv/bin/python trabajo/tren.py filtrar caldera
   ```

   The first shows the start of each key and opens the sheets. The second tests what opens with a single thing leaked.
3. **Write `derivar`** in your copy. It has to return a 32-byte key with HKDF, SHA-256 and the program's `SALT`, and an info that changes according to `uso` and nothing else. The second reading shows how it's called in Python.
4. **The prediction.** Fill in the table before running anything, with “opens” or “rejected”:

   | What leaks | Passengers | Boiler |
   | --- | --- | --- |
   | `caldera` | | |
   | `pasajeros` | | |
   | `secreto` | | |

   Then run all three, with `filtrar caldera`, `filtrar pasajeros` and `filtrar secreto`. Compare.
5. The program tries what leaked in two ways: as a key and as if it were the secret. Why does the second need to be tried?
6. Run the checker. Before that, write down what you expect it to say:

   ```sh
   .venv/bin/python comprobar.py
   ```

   It tests your function with other secrets. If it says `REVISAR`, it shows what didn't pass.
7. What would you send the workshop: the secret, the program, the salt, the info or a key? Say which ones they could have without any problem.

If `derivar` gives an error, read the last line of the message. `TypeError` usually means that `.encode()` is missing. `AlreadyFinalized`, that you used the same `HKDF(…)` twice. If you can't find it, copy `tren.py` again and start over.

Without installing: for point 2, **output B**; for 4, **output C**. Write `derivar` on paper and compare it with the solution after saving your result.

**To pick it up later:** keep your copy, the table and the checker's output.

## 4. The same salt and the same info (15 min)

1. In your copy, make `derivar` use the same info for both uses, for example `"tren-vapor/v1"`.
2. **The prediction.** Will any error appear? What will `tren.py` show? And `filtrar caldera`? Run both.
3. What was lost? What still works? Which of the two commands let you notice, without looking at the keys?
4. A colleague suggests: “To avoid it, make the salt `os.urandom(32)` inside `derivar`.” The keys would be different. What would stop working?
5. Go back to your version from part 3 and run `comprobar.py` again.

Without installing: **output D**.

**To pick it up later:** keep the outputs and your answers.

## 5. No help: HKDF or a slow function? (35 min)

**The PIN (15 min).** `pin.py` draws a four-digit PIN, encrypts a note with a key it gets from it through HKDF and then searches for it. To search, it uses only what's in plain view.

1. **The prediction.** How many attempts are needed, at most? How long will it take? Run it three times:

   ```sh
   .venv/bin/python pin.py
   ```

2. The key has 32 bytes. Why was it found anyway?
3. The last line measures one Argon2id calculation on your machine and works out the time for all 10,000. Is it enough to protect a PIN?

Without installing: **output E**.

**The five secrets (20 min).** Fictional case. A hot-air balloon workshop wants to derive keys for its files. It has these five secrets:

| | The secret | Where it came from |
| --- | --- | --- |
| A | 32 bytes, in a file | From `os.urandom` |
| B | `El viento del norte no perdona, 1987` (the north wind doesn't forgive, 1987) | The owner chose it |
| C | `40718265` | Eight digits that a safe drew when it was manufactured |
| D | Twelve words on a piece of paper, separated by spaces | A program drew each one from 2,048 |
| E | 64 hexadecimal characters | It's the SHA-256 of the password the whole workshop uses |

For each one, write:

- who chose, and from how many values, if it can be counted;
- whether HKDF is right, a slow function is, or neither is enough;
- which part of the secret could have misled you.

For C, calculate how long it would take to go through all the values with Argon2id, with the time that `pin.py` measured.

Finally, correct this sentence, in two or three lines: “with HKDF and a long salt, a weak password is turned into a strong key.”

**To pick it up later:** keep the table and the corrected sentence.

**To finish with the computer:** delete the `.venv` folder from the file manager. On Linux and on Mac it may be hidden, because its name starts with a dot.

## 6. No help: the salt works (30 min)

Both routes do this part the same way, on paper. Fictional case.

A salt works has twelve ponds, with twelve sensors in each. Each sensor sends its measurements, encrypted with AES-GCM, to the office. The data belongs to the case, written for the class; it isn't output from a program.

| | What was looked at | What was found |
| --- | --- | --- |
| A | The secret | 32 bytes from `os.urandom`. It's only on the office computer |
| B | How each key is derived | HKDF with SHA-256. There's one salt for all of them and it's written in the program. The info is `"pileta"` (pond) followed by the pond number and the sensor number, with nothing in between |
| C | Each sensor | It stores its own key, and nothing else. The office loaded it when installing the sensor |
| D | A theft | On Tuesday someone took sensor 3 from pond 7. On Wednesday another one was put in the same place, and the program derived its key as usual |
| E | The copy of the secret | A USB drive in the dining room, with the secret encrypted. The key that opens it comes from the manager's password, with HKDF, a random salt and the info `respaldo` (backup). The salt is on the same drive |

This is the report by Rufino, who installed the system:

1. “The salt is the same for all the sensors and it's in plain view: it's the first thing to change.”
2. “Because of the theft there's no need to change the keys of the sensors in the other 143 places.”
3. “The new sensor already has its key, so the stolen one's is no longer any use.”
4. “No two sensors have the same key.”
5. “Whoever finds the drive would have to guess a 32-byte key.”

Hand in:

- an assessment of each point: which data supports or contradicts it;
- the two changes you'd make first and why those;
- for each change, a test that fails today and passes afterwards;
- what would remain unprotected, and something that can't be known with this data.

**To pick it up later:** save your assessment before opening the solution.

## Saved output for the route without installing

It's real output from this lab, from December 23, 2026, on macOS with Python 3.12.8 and cryptography 51.0.1. The secret, the nonces and the PIN are random: if you run it, the start of the keys, the PIN and the times change. The output in A is always the same.

**Output A.** `caso.py` filled in, and with the last digit of `INFO` changed:

```text
salida:    3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865
coincide:  True

salida:    9cb41d4b92ce7c7709c40f48fd3f9fa44c30bbb3d76dd55f3bec92e870d0fe5ec45a22f6b49cb6e91937
coincide:  False
```

**Output B.** `tren.py` and `tren.py filtrar caldera`, just as they come:

```text
pasajeros: clave d0a78471…, vagón 2, asiento 11: Nélida, viaja con silla de ruedas
caldera: clave d0a78471…, 9 de junio: se cambió la válvula 2

Se filtró: caldera
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Output C.** With `derivar` already written, the three leaks:

```text
Se filtró: caldera
  pasajeros: RECHAZADO (InvalidTag)
  caldera: 9 de junio: se cambió la válvula 2

Se filtró: pasajeros
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: RECHAZADO (InvalidTag)

Se filtró: secreto
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Output D.** With the same info for both uses:

```text
pasajeros: clave cdc64052…, vagón 2, asiento 11: Nélida, viaja con silla de ruedas
caldera: clave cdc64052…, 9 de junio: se cambió la válvula 2

Se filtró: caldera
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Output E.** `pin.py`, three times:

```text
largo de la clave: 32 bytes
HKDF: abrió con el PIN 6989, en el intento 6990, en 0.022 segundos
Argon2id: un cálculo lleva 0.0130 segundos; los 10000, unos 130 segundos

largo de la clave: 32 bytes
HKDF: abrió con el PIN 0392, en el intento 393, en 0.001 segundos
Argon2id: un cálculo lleva 0.0123 segundos; los 10000, unos 123 segundos

largo de la clave: 32 bytes
HKDF: abrió con el PIN 2002, en el intento 2003, en 0.006 segundos
Argon2id: un cálculo lleva 0.0125 segundos; los 10000, unos 125 segundos
```

> **Source:** the case in part 2 is the one in appendix A.1 of [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#appendix-A.1); the questions in part 1, about its §§3.2 and 4 and about §5.2 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs). `HKDF` and `Argon2id`, in [Key derivation functions](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), and `AESGCM` and `InvalidTag`, in [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), from the cryptography library. The Argon2id values in `pin.py` are a minimum from [OWASP's password guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The RFC and the documentation are only linked. The lab and the cases are our own.
