---
original: af2924778147
---
# Change a payment without the key, and make it get noticed

The essential part of the practice adds up to 147 minutes in six parts. There are also two **optional** sections, at the end of parts 1 and 2, which add 28. You can do the rest of the class in full without them. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before running something**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and write it down:

- **With the library installed:** Linux, Mac or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing:** you read the same programs, write the same predictions and compare them with the saved output at the end. Next to each result write “read,” not “run.”

Don't open the saved output before writing your prediction.

The payments and the people are made up. **AES-CTR appears only as a demonstration**: don't use it this way to protect anything.

**If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/05-cifrado-autenticado/README.en.md).

**A short glossary.** There's a single lab for both languages, so its files and messages stay in Spanish. These are the ones you'll need to read:

| In the lab | Meaning |
| --- | --- |
| `registros.py`, `comprobar.py`, `trabajo` | records, check, work |
| `clave`, `texto`, `cifrado`, `registro`, `persona` | key, text, ciphertext, record, person |
| `cifrar`, `descifrar`, `cambiar` | encrypt, decrypt, change |
| `guardar`, `abrir` | store, open |
| `LUGAR`, `MASCARA` | place, mask |
| `intercambiar`, `viejo` | swap, old |
| `monto`, `octubre`, `noviembre` | amount, October, November |
| `texto original`, `cifrado alterado`, `se descifra como` | original text, altered ciphertext, decrypts to |
| `bytes del texto`, `bytes cifrados` | bytes of text, encrypted bytes |
| `RECHAZADO`, `No hay ningún texto para mostrar` | rejected, there's no text to show |
| `Libreta de noviembre` | November ledger |
| `Después de intercambiar los dos registros, sin usar la clave` | after swapping the two records, without using the key |
| `Con el registro de octubre de Ilda en el lugar del de noviembre` | with Ilda's October record in the place of the November one |
| `bien`, `REVISAR`, `Todo pasa` | fine, look again, everything passes |
| `cada registro abre en su lugar` | each record opens in its place |
| `intercambiados, se rechazan los dos` | swapped, both are rejected |
| `con un byte cambiado, se rechaza` | with one byte changed, it's rejected |
| `cada cifrado usa un nonce nuevo` | each encryption uses a new nonce |
| `el monto no queda a la vista` | the amount isn't left in plain view |
| `¿guardar y abrir usan los mismos datos asociados?` | do `guardar` and `abrir` use the same associated data? |
| `Abrió el registro de otra persona. ¿Qué sabe abrir sobre a quién busca, y de dónde lo saca?` | it opened someone else's record. What does `abrir` know about who it's looking for, and where does it get that from? |
| `abrir devolvió algo en lugar de dejar pasar la excepción InvalidTag` | `abrir` returned something instead of letting the `InvalidTag` exception through |
| `Aviso: Tu programa compara el nombre…` | notice: your program compares the name, and that protects as long as it never forgets to; you still have to practice what the task asks, passing it as associated data so that AES-GCM does the rejecting |

## 1. Install (25 min)

The **terminal** is the program where you type commands: it's called Terminal on Linux and Mac, and PowerShell on Windows. Type a command, press Enter and wait for it to finish.

1. Get the lab. With `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/05-cifrado-autenticado
   ```

   `git clone` downloads the repository and `cd` goes into a folder. Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and use `cd` to go into that same lab folder.
2. Create a **virtual environment**: a folder with its own Python, where libraries are installed without touching the rest of the system. A **library** is code that other people wrote and your program can use.

   ```sh
   python3 -m venv .venv
   ```

   `python3` is the program that runs Python, `-m venv` uses its module for creating environments and `.venv` is the name of the folder. On Windows it's `py -m venv .venv`.
3. Install the library inside that environment:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   | Part | What it does |
   | --- | --- |
   | `.venv/bin/python` | Uses the environment's Python, not the system's |
   | `-m pip install` | `pip` downloads and installs libraries |
   | `--only-binary=:all:` | Accepts only ready-made installers. If there isn't one for your machine, it fails right away instead of trying to compile |
   | `"cryptography>=48.0.1"` | That version or a later one. The quotes keep the terminal from interpreting the `>` |

   On Windows, from here on and throughout the practice, type `.venv\Scripts\python` instead of `.venv/bin/python`.
4. Check which version you got, and write it down:

   ```sh
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `-c` runs the program between the quotes. `import` loads a library so it can be used.

Without installing: open the programs on the [lab's page](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/05-cifrado-autenticado).

**To pick up later:** keep the version. The `.venv` folder stays there; you don't have to install again.

### Optional: read the standard (20 min)

**This part is optional.** If you skip it, you don't see in the standard itself what goes into authenticated encryption and what comes out. The second and third readings already tell you: go to part 2.

Open [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html#section-2.1) and read §§2.1 and 2.2. They're about two pages. An *octet string* is a sequence of bytes; *MUST*, something mandatory; *MAY*, something allowed. Answer with the sentence that supports it:

1. What are the four inputs of encryption? Mark which one is secret and which one isn't encrypted.
2. What two things can decryption return?
3. Does the nonce have to go in the associated data to be protected?
4. What examples does it give of data worth authenticating without encrypting?

**To pick up later:** keep your four answers.

## 2. Change an amount without the key (22 min)

1. Open `ctr.py` with a text editor. You don't need to understand every line. This is what you may not have seen before:

   | In the program | What it does |
   | --- | --- |
   | `from … import …` | Brings in one part of a library |
   | `os.urandom(32)` | Asks the system for 32 random bytes |
   | `PAGO.encode()` and `.decode()` | Turn a text into bytes, and bytes into a text |
   | `sys.argv` | The list of what you typed after `python`: the name of the program and the two numbers |
   | `f"… {largo}"` | A text with the value of a variable inside it |
   | `if __name__ == "__main__":` | What follows runs only if you run this file, not if another one imports it |

   Find the function `cambiar`. What data does it receive? Is the key among it? The `^` sign is the XOR operation: it flips the bits that are 1 in the **mask**.
2. The payment is `monto=0100 pesos; octubre`. Number the characters from 0 and write down which place each digit is in.
3. The program takes two numbers: the place of the byte and the mask. This one repeats the case from the reading:

   ```sh
   .venv/bin/python ctr.py 6 8
   ```

   Compare the two rows of bytes. How many changed? Did any error appear?
4. **The prediction.** With the table of bits from the first reading, write which amount will appear in each case, and only then run it:

   | Place | Mask | Bits it flips | Prediction | Came out |
   | --- | --- | --- | --- | --- |
   | 7 | 8 | `1000` | | |
   | 7 | 1 | `0001` | | |
   | 7 | 4 | `0100` | | |
   | 6 | 10 | `1010` | | |

   One of the four doesn't leave a number. Which one, and why?
5. What did whoever made the change need to know? What didn't they need?

Without installing: **output A**.

**To pick up later:** keep the table and your answer.

### Optional: find other masks (8 min)

**This part is optional.** If you skip it, you don't practice the calculation backwards, from the amount to the mask. Nothing that follows uses it: go to part 3.

Without trying at random, find the place and the mask that turn `0100` into `0200`, and the ones that turn it into `9100`. Write the working before running them.

**To pick up later:** keep your two workings.

## 3. The same change with AES-GCM (20 min)

1. Open `gcm.py`. Find where it encrypts, where it decrypts and what `except InvalidTag` does. `from ctr import …` brings in functions from the previous program: the same code makes the change.
2. **The prediction.** The text has 25 bytes. How many will it have once encrypted, and why? Run `.venv/bin/python gcm.py`, which doesn't change anything.
3. Predict and run:

   ```sh
   .venv/bin/python gcm.py 6 8
   .venv/bin/python gcm.py 40 1
   ```

   Which part does byte 40 belong to?
4. Does the message say which byte changed? Is the altered amount visible at any point?
5. With this output, can you say there was an attack? What other cause gives the same message?

Without installing: **output B**.

**To pick up later:** keep your answers. If you stop here, next time open the terminal in the same folder.

## 4. Two swapped records (40 min)

In the November ledger there's one record for Ilda and another for Tomasa, both with AES-GCM.

1. You're going to work on a copy:

   ```sh
   mkdir trabajo
   cp registros.py trabajo/
   ```

   `mkdir` creates a folder and `cp` copies a file. Open `trabajo/registros.py`. Look at `guardar` and `abrir`: both receive `persona`. Where do they use it?
2. **The prediction.** Someone without the key swaps the two whole records. Will they open? What will the ledger show?

   ```sh
   .venv/bin/python trabajo/registros.py intercambiar
   ```

3. Explain in two or three sentences why it happened. What did AES-GCM check in each record? What did nobody tell it?
4. **Fix it** in your copy, by putting who each record belongs to in the associated data. First change **only** `guardar`, predict what will happen to the ledger without swapping anything and run `.venv/bin/python trabajo/registros.py`. Then change `abrir`.
5. Run `intercambiar` again. Then run the checker and, before that, write down what you expect it to say:

   ```sh
   .venv/bin/python comprobar.py
   ```

   It tests your copy with other names and other amounts. If it says “REVISAR,” it shows which test didn't pass.
6. Someone else proposes that `guardar` add the name to the record, `{"nonce": …, "cifrado": …, "persona": persona}`, and that `abrir` use `registro["persona"].encode()` as associated data. What would `intercambiar` give with that change? Reason it out first. If you like, try it in another copy.

Without installing: for steps 2 and 3, **output C**. Write on paper the lines you'd change and answer 6. You'll compare with the solution after saving your result.

**To pick up later:** keep your copy, the output from before and after, and your explanation.

## 5. The October record (15 min)

1. **The prediction.** With your copy already fixed, someone replaces Ilda's November record with the October one, which was also hers. Does it open?

   ```sh
   .venv/bin/python trabajo/registros.py viejo
   ```

2. Why doesn't your fix stop it? The text says “octubre”: is that enough?
3. Write which associated data you'd use so that it's rejected and **where whoever opens gets it from**. You don't need to program it.
4. With that change, what two things could someone who writes to the folder and doesn't have the key still do?

Without installing: **output D**, which is from the fixed copy.

**To finish with the computer:** delete the `.venv` folder from the file manager. On Linux and Mac it may be hidden, because its name starts with a dot.

## 6. The seed bank (25 min)

Both routes do this part the same way, on paper. Fictional case.

A seed bank has three cold rooms. In each one, a device sends the temperature every ten minutes to a receiver, which shows it on a board. The messages from all three arrive over the same cable, in any order. The data belongs to the case and was written for the class; it isn't the output of a program.

| | What was looked at | What was found |
| --- | --- | --- |
| A | A message on the cable | `camara=2` (room), `hora=14:00` (time), a nonce and the ciphertext |
| B | The program that sends | It encrypts the temperature with AES-GCM, always in five characters, such as `-18.0`. It uses a new nonce every time. The associated data is the room, `camara=2`, and nothing else |
| C | The program that receives | It takes the room that comes in the message and uses it as associated data. If it opens, it writes the temperature in that room's row, with the time that comes in the message |
| D | The same program, on `InvalidTag` | It discards the message. The board keeps showing the last temperature that opened correctly, with no warning |
| E | The keys | There's only one, and the three devices and the receiver have it |

This is the report by Abel, who installed the system:

1. “If someone on the cable changes `camara=2` to `camara=3`, the receiver rejects the message.”
2. “It's wrong for the receiver to use the room that comes in the message: that way a reading from room 2 can be passed off as one from room 3.”
3. “The time is protected, because the message is encrypted.”
4. “If a message opens with `camara=2`, it came from the device in room 2.”
5. “If someone corrupts the messages on the way, the board will show it.”

Hand in:

- a verdict on each point: which piece of evidence supports or contradicts it;
- the two changes you'd make first and why those;
- for each change, a test that fails today and passes afterwards;
- what a number on that board really says, and what it doesn't.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run by its `probar.sh` on December 23, 2026 on macOS, with Python 3.12.8 and cryptography 51.0.1. The key and the nonce are random: if you run it, the encrypted bytes are different and the rest is the same.

**Output A.** `ctr.py` with `6 8` is in the first reading. These are the four from the table, without the rows of bytes:

```text
7 8    se descifra como:  monto=0900 pesos; octubre
7 1    se descifra como:  monto=0000 pesos; octubre
7 4    se descifra como:  monto=0500 pesos; octubre
6 10   se descifra como:  monto=:100 pesos; octubre
```

**Output B.** `gcm.py` with no changes, with `6 8` and with `40 1`:

```text
texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
se descifra como:  monto=0100 pesos; octubre

texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.

texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.
```

**Output C.** `registros.py intercambiar`, before fixing it:

```text
Libreta de noviembre:
  Ilda: monto=0300 pesos; noviembre
  Tomasa: monto=0700 pesos; noviembre
Después de intercambiar los dos registros, sin usar la clave:
  Ilda: monto=0700 pesos; noviembre
  Tomasa: monto=0300 pesos; noviembre
```

**Output D.** `registros.py viejo`, already fixed:

```text
Libreta de noviembre:
  Ilda: monto=0300 pesos; noviembre
  Tomasa: monto=0700 pesos; noviembre
Con el registro de octubre de Ilda en el lugar del de noviembre:
  Ilda: monto=0900 pesos; octubre
  Tomasa: monto=0700 pesos; noviembre
```

> **Source:** the inputs and outputs are in §§2.1 and 2.2 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html). What a virtual environment is and how it's created, in the [venv](https://docs.python.org/3/library/venv.html) documentation. `AESGCM` and `InvalidTag`, in [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation. All of them are link only. The lab and the cases are our own.
