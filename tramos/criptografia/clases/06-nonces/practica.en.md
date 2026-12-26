---
original: bd0cf16b22b4
---
# Read a message without the key, and review how nonces are chosen

The essential part of the practice is parts 1, 2, 4 and 5, and adds up to 117 minutes. Part 3 and two sections, at the end of parts 1 and 2, are **optional** and add 58. You can do the rest of the class in full without them. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 2.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 5, **no help**. Everything is free and needs no account.

**Before running something**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and write it down:

- **With the library installed:** Linux, Mac or Windows, with Python 3.9.2 or later. You do everything.
- **Python only:** you install nothing else. You use the captures that already come with the lab and skip the steps marked “with the library”.

The messages are made up. **Both experiments are insecure demonstrations**: AES-CTR on its own, a repeated nonce and a random 16-bit nonce are no good for protecting anything.

**If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/06-nonces/README.en.md).

**A short glossary.** There's a single lab for both languages, so its files and messages stay in Spanish. These are the ones you'll need to read:

| In the lab | Meaning |
| --- | --- |
| `avisos.py`, `recuperar.py`, `contar.py`, `comprobar.py` | messages, recover, count, check |
| `capturas`, `trabajo` | captures, work |
| `repetido`, `corto`, `nuevo` | repeated, short, new |
| `cifrado 1`, `cifrado 2`, `conocido` | ciphertext 1, ciphertext 2, the known text |
| `combinar`, `recuperar` | combine, recover |
| `COMPLETAR` | to complete |
| `¿mismo nonce? sí / no` | same nonce? yes / no |
| `bytes de cada uno` | bytes in each one |
| `cifrados combinados` | combined ciphertexts |
| `aviso conocido`, `aviso recuperado` | known message, recovered message |
| `falta completar la función recuperar` | the recuperar function still has to be completed |
| `puesto 3: prueba de la tarde, todo en orden, sigo` | station 3: afternoon test, all in order, carrying on |
| `puesto 8: hoy sin novedad` | station 8: nothing new today |
| `puesto 6: prueba de la manana, sin nada raro` | station 6: morning test, nothing odd |
| `Los dos avisos cifrados quedaron en…` | the two encrypted messages are in… |
| `bien`, `REVISAR`, `Todo pasa` | fine, look again, everything passes |
| `recupera el aviso entero si el conocido es más largo` | recovers the whole message if the known one is longer |
| `con uno conocido corto, recupera hasta ahí` | with a short known one, recovers up to there |
| `sirve también con los 16 bytes del tag al final` | also works with the 16 bytes of the tag at the end |
| `Dio … Escribí en papel qué queda al combinar los dos cifrados, y qué falta sacar` | it gave … Write on paper what's left after combining the two ciphertexts, and what still has to be taken out |
| `recuperar devuelve None: falta completarla, o falta el return` | recuperar returns None: it still has to be completed, or the return is missing |
| `nonces posibles` | possible nonces |
| `corrida 1: se repitió en el mensaje 209` | run 1: it repeated at message 209 |
| `la más corta`, `la más larga`, `promedio` | the shortest, the longest, average |

## 1. Prepare the lab (25 min)

The **terminal** is the program where you type commands: it's called Terminal on Linux and Mac, and PowerShell on Windows. Type a command, press Enter and wait for it to finish.

1. Get the lab. With `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/06-nonces
   ```

   `git clone` downloads the repository and `cd` goes into a folder. Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and go into that same lab folder with `cd`.
2. Create a **virtual environment**: a folder with its own Python, where libraries are installed without touching the rest of the system. A **library** is code that other people wrote and your program can use.

   ```sh
   python3 -m venv .venv
   ```

   `python3` is the program that runs Python, `-m venv` uses its module for creating environments and `.venv` is the name of the folder. On Windows it's `py -m venv .venv`.

   On Windows, from here on and throughout the practice, type `.venv\Scripts\python` instead of `.venv/bin/python`.
3. **With the library.** Install it inside that environment:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `pip install` downloads and installs. `--only-binary=:all:` accepts only ready-made installers: if there isn't one for your machine, it fails right away. The quotes stop the terminal from interpreting the `>`. The second command shows the version: write it down. `-c` runs the program between quotes, and `import` loads a library so it can be used.

**To pick up again:** keep the version. The `.venv` folder stays there; there's no need to install again.

### Optional: read the standards (25 min)

**This part is optional.** If you skip it, you don't read where the rules about nonces come from. The three readings already give them: go to part 2.

They're three short sections:

- [RFC 5116, §3.1](https://www.rfc-editor.org/rfc/rfc5116.html#section-3.1), and its [§5.1.1](https://www.rfc-editor.org/rfc/rfc5116.html#section-5.1.1);
- [NIST SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), §8.3, on page 21 of the document.

| In the standards | Means |
| --- | --- |
| *IV* | The nonce |
| *invocation* | Each time something is encrypted |
| *RBG-based construction* | Nonces chosen at random |
| *deterministic construction* | Nonces with a counter |
| *non-volatile memory* | What isn't erased when switching off |
| *inadvertent reuse* | Repeating by accident |

Answer with the sentence that supports it:

1. RFC, §3.1: do nonces always have to be distinct, or in which case?
2. RFC, §3.1: if several machines encrypt with a single key, what simple way does it give not to repeat?
3. RFC, §3.1: so that a restart doesn't repeat, what is saved and what is waited for before encrypting?
4. RFC, §5.1.1: which two protections are damaged by repeating, and which messages does each kind of damage reach?
5. RFC, §5.1.1: is it a problem to decrypt several times with the same nonce?
6. NIST, §8.3: what's the limit with random nonces? Is it counted per machine or among all of them?

**To pick up again:** keep your six answers.

## 2. Read a message without the key (37 min)

`capturas/repetido.txt` is what someone listening to the radio recorded: two encrypted messages, their nonces and the text of the first, which was published. The second is secret. The key isn't in any file.

1. Prepare a copy to work on:

   ```sh
   mkdir trabajo
   cp recuperar.py trabajo/
   ```

   `mkdir` creates a folder and `cp` copies a file.
2. Open `trabajo/recuperar.py` with a text editor. You don't need to understand every line. This is what you may not have seen before:

   | In the program | What it does |
   | --- | --- |
   | `import os` | Loads a library that already comes with Python |
   | `bytes` and `bytearray` | A list of numbers from 0 to 255. More can be added to the second one |
   | `^` | The XOR operation, between two numbers |
   | `bytes.fromhex("1e1b")` | Turns into bytes a text in **hexadecimal**, which writes each byte with two characters |
   | `.encode()` and `.decode()` | Turn a text into bytes, and bytes into a text |
   | `with open(ruta) as archivo:` | Opens a file, and closes it at the end |
   | `sys.argv` | The list of what you typed after `python` |
   | `if __name__ == "__main__":` | What follows runs only if you execute this file |

3. Run the copy without completing it:

   ```sh
   .venv/bin/python trabajo/recuperar.py capturas/repetido.txt
   ```

   Look at the “cifrados combinados” line. What do the `00`s at the start mean? What do you know about the secret message before recovering it?
4. **One letter by hand.** The first byte other than zero is `1e`, which in bits is `0001 1110`. In that position, the known message has a `p`, `0111 0000`. Do the calculation and find the letter:

   | Letter | Bits | Letter | Bits |
   | --- | --- | --- | --- |
   | d | `0110 0100` | n | `0110 1110` |
   | i | `0110 1001` | o | `0110 1111` |
   | l | `0110 1100` | p | `0111 0000` |

5. Complete the `recuperar` function: replace `return None`. You have `combinar`, which does that calculation with all the bytes. One line is enough. Run the program again. What does the message say?
6. Write down what you expect from the checker and run it:

   ```sh
   .venv/bin/python comprobar.py
   ```

   It tests your function with other messages. If it says “REVISAR”, it shows which test didn't pass.
7. **The prediction.** Something changes in each capture. Write down what you'll be able to read and only then run it:

   | Capture | What it has | Prediction | Result |
   | --- | --- | --- | --- |
   | `capturas/corto.txt` | The known message is shorter than the secret one | | |
   | `capturas/nuevo.txt` | Each message has its own nonce | | |
   | `capturas/gcm.txt` | AES-GCM, with the nonce repeated | | |

8. **With the library.** Run `.venv/bin/python avisos.py gcm`. The program also opens both messages, as the office would. What message does it show? Could the office find out that the nonce was repeated? By looking at what?

   Python only: the program's answer is “Quien tiene la clave abrió los dos avisos sin ningún error” (whoever has the key opened both messages without any error).

**To pick up again:** keep your copy, the table and your answers.

### Optional: repeat it with messages of your own (8 min)

**This part is optional.** If you skip it, you don't try the function with texts you chose. The checker has already tried it with other messages: go to part 4, or to part 3 if you want to do it.

**With the library.** Do it with two messages of your own. Change the texts and use made-up data:

```sh
.venv/bin/python avisos.py repetido "nothing new today" "the ladder is in the shed"
.venv/bin/python trabajo/recuperar.py
```

`avisos.py` encrypts both and leaves the capture in `trabajo/captura.txt`. Choose a known message that lets you read the whole secret, and another that doesn't.

## 3. Optional: count until the first repeat (25 min)

**This part is optional.** If you skip it, you don't see with your own numbers that a random nonce repeats sooner than it seems. The calculation is in the second reading, and that's enough for part 4.

`contar.py` chooses random nonces until a repeated one comes up. It encrypts nothing.

1. **The prediction.** With 16 bits there are 65,536 nonces. Without going back to the reading, write down at which message you expect the first repeat. Then do the calculation and write down both.
2. Run the experiment ten times:

   ```sh
   .venv/bin/python contar.py
   ```

   Which was the shortest run and which the longest? If you had done only one, what would you have concluded?
3. Run `.venv/bin/python contar.py 16 1000`, which does a thousand runs and shows the first ten. Compare the average with your calculation.
4. Predict the average with 24 bits and run `.venv/bin/python contar.py 24`. By how much was it multiplied? Why not by 256, if there are 256 times more nonces?
5. Now without a program, because nobody could wait for the result. Three stations share a key, use random 12-byte nonces and send 500 messages a day among them all. How many years do they take to reach the NIST limit? Is that limit the moment when a repeat is to be expected?

**To pick up again:** keep your two predictions, the outputs and the calculation.

## 4. Three designs on paper (30 min)

The group has three proposals for the stations. All of them use AES-GCM with 12-byte nonces, which travel in plain view.

- **Design A. Random.** Three stations share a key. For each message, the station asks the system for 12 random bytes. Among the three they send 500 messages a day.
- **Design B. Counter in a file.** A single station, with its key. For each message: it reads the number from the file, encrypts and sends with that number, and saves the next one.
- **Design C. Counter on two machines.** Two stations with the same key. Each has its own file, which starts at 1. For each message: it reads the number, saves the next one, waits for confirmation, encrypts and sends. The nonce is that number and nothing else.

A **restart** is a battery cut at any moment. A **restored copy** is the card's files as they were a week ago, including the key. It isn't a copy of the memory of the running machine.

1. Complete the table with “repeats” or “doesn't repeat”, and the reason:

   | Design | Running normally | After a restart | After restoring the copy |
   | --- | --- | --- | --- |
   | A | | | |
   | B | | | |
   | C | | | |

2. In each “repeats”, write an example with numbers: which messages go out with which one. For B and C you can make up a counter that is at 41 and a copy that says 30.
3. In B, change only the order of the steps so that it saves beforehand. Which boxes change and which don't?
4. In C, add the station number in the first 4 bytes. Which boxes change and which don't?
5. Write what a person has to do after restoring a card and before the station sends its first message, in each design.

**To pick up again:** keep the table and the fixes.

## 5. The cable car (25 min)

Both routes do this part the same way, on paper. Fictional case.

A cable car has four stations. Each one sends the control room, by radio, how many people get on and the state of the motor. The data belong to the case, written for the class; they aren't the output of a program.

| | What was looked at | What was found |
| --- | --- | --- |
| A | How it encrypts | AES-GCM, with a 12-byte nonce: 4 with the station number and 8 with the date and time in seconds, according to the station's clock |
| B | When it sends | One message every ten seconds. If the alarm button is pressed, another goes out at that instant, without waiting |
| C | The clock | When the station is switched on it starts at 1 January 2000, 00:00:00. A few minutes later it receives the correct time by radio |
| D | The key | A single one for the four stations, for the past two years. Each station has its number |
| E | The control room's log | Two messages from station 3, from 4 March and 9 June, with the same nonce: station 3, 2000-01-01 00:00:20. The ciphertexts are different. Both opened |

This is the report by Nora, who maintains the system:

1. “Stations 2 and 3 can send in the same second without repeating the nonce.”
2. “Time always moves forward, so a station can't repeat its own.”
3. “The two rows in the log aren't a problem: if they were, AES-GCM would have rejected them.”
4. “The nonce is in plain view, and seeing it doesn't let anyone read a message.”
5. “We fix the way the nonce is built, carry on with the same key and it's solved.”

Hand in:

- an assessment of each point: which piece of evidence supports or contradicts it;
- the two changes you'd make first and why those;
- for each change, a test that fails today and passes afterwards;
- what can be stated about the two messages in row E, and what can't.

**To finish:** keep your assessment before opening the solution. Then you can delete the `.venv` folder from the file manager. On Linux and Mac it may be hidden, because its name starts with a dot.

> **Source:** the optional readings in part 1 are §§3.1 and 5.1.1 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html) and §8.3 of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf). The modes and `AESGCM` are used as in the [cryptography](https://cryptography.io/en/stable/hazmat/primitives/aead/) documentation. Everything is linked, without copying it. The cases, the designs and the programs are our own.
