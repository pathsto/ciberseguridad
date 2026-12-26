---
original: 90c918ec2f80
---
# Agree on a secret, recover it and catch the relay

The essential part of the practice adds up to 138 minutes in five parts. There are also two **optional** sections, at the end of parts 1 and 2, which add 37. You can do the rest of the class in full without them. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 3, before going back to the small numbers.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 5, **no help**. Everything is free and needs no account.

**Before running something**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

**Choose a route** and write it down:

- **Complete:** Linux, Mac or Windows, with Python 3.9.2 or later. In part 3 a library gets installed.
- **With Python and without installing anything:** you do parts 1, 2 and 4 the same way. In part 3 you read the program and use the saved output at the end.
- **Without Python:** you write the same predictions and compare them with the saved output. Next to each result write “read,” not “run.”

Don't open the saved output before writing your prediction.

The boat, the base and the relay are made up, and all three are inside your programs: nobody's radio or network is touched. **Diffie–Hellman with small numbers is only a demonstration**: don't use it to protect anything.

**If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/09-secreto-a-la-vista/README.en.md).

**A short glossary.** There's a single lab for both languages, so its files and messages stay in Spanish. These are the ones you'll need to read:

| In the lab | Meaning |
| --- | --- |
| `numeros.py`, `adivinar.py`, `encapsular.py` | numbers, guess, encapsulate |
| `camino.py`, `comprobar.py`, `trabajo` | the way (what happens on the way), check, work |
| `la base`, `el barco`, `la repetidora` | the base, the boat, the relay |
| `clave publica`, `privada`, `huella`, `secreto` | public key, private, fingerprint, secret |
| `A la vista`, `manda`, `calcula`, `le llega` | in plain view, sends, calculates, receives |
| `Cada parte, con su número guardado` | each party, with its kept number |
| `Valores por probar, como mucho` | values to try, at most |
| `apareció en el intento … en … segundos` | turned up on attempt … in … seconds |
| `Secreto que calcula quien miraba` | secret calculated by whoever was watching |
| `alterar`, `cambio`, `LUGAR`, `cortado` | alter, change, place, shortened |
| `En el camino lo alteran. Llegan … bytes` | it's altered on the way; … bytes arrive |
| `¿Son iguales?` | are they the same? |
| `La base abre el primer mensaje: dos ballenas al norte` | the base opens the first message: two whales to the north |
| `La base no puede abrir el primer mensaje` | the base can't open the first message |
| `el encapsulado no mide lo que tiene que medir. No hay secreto` | the encapsulated secret isn't the size it has to be; there's no secret |
| `acordar`, `misma_clave` | agree, same key |
| `mi_numero`, `recibida`, `dictada` | my number, received, dictated |
| `NUMERO_BASE`, `NUMERO_BARCO`, `NUMERO_REPETIDORA` | the base's, the boat's and the relay's number |
| `Para completar`, `Para cambiar`, `Falta completar acordar` | to complete, to change, `acordar` still has to be completed |
| `¿La base y el barco tienen el mismo secreto?` | do the base and the boat have the same secret? |
| `¿La repetidora puede calcular el de la base?` | can the relay calculate the base's? |
| `Por teléfono, la base dicta la huella de su clave` | by phone, the base dictates its key's fingerprint |
| `huella de la clave que le llegó al barco` | fingerprint of the key the boat received |

And these are the checker's:

| In the checker | Meaning |
| --- | --- |
| `bien`, `REVISAR`, `Todo pasa` | fine, look again, everything passes |
| `acordar calcula el secreto con la clave que llegó` | `acordar` calculates the secret with the key that arrived |
| `Es la misma cuenta que hiciste a mano…` | it's the same calculation you did by hand: the key that arrived, raised to your number, and the remainder on dividing by P |
| `camino sustituye las dos claves` | `camino` replaces both keys |
| `Las claves llegan sin cambios…` | the keys arrive unchanged; leave the replacement in place and run it again |
| `En los dos sentidos tiene que llegar…` | in both directions, the public key that belongs to NUMERO_REPETIDORA has to arrive |
| `misma_clave acepta la huella que corresponde` | `misma_clave` accepts the right fingerprint |
| `Con la huella de la misma clave tiene que devolver True` | with the same key's fingerprint it has to return True |
| `misma_clave rechaza una huella distinta` | `misma_clave` rejects a different fingerprint |
| `Tiene que devolver False aunque la diferencia…` | it has to return False even if the difference is in a single character; does it compare the full fingerprint? |
| `La función se cortó con …` | the function stopped with this error |

## 1. Do the calculation by hand (25 min)

With pencil and paper; an ordinary calculator will do. Use p = 37 and g = 2.

1. The base keeps 7 and the boat keeps 10. Calculate what each one sends.
2. Calculate the secret twice: as the base and as the boat. For a large power, multiply a little at a time and take the remainder at each step. For example, 25² = 625, and 625 mod 37 = 33.
3. Do they match? If not, find the step where they part ways before going on.
4. Now **you're the one listening**. In another exchange, also with p = 37 and g = 2, the base sent 31 and the boat sent 23. Make a list of the remainders of 2¹, 2², 2³… until you find a kept number, and use it to calculate the secret.
5. How many values did you try? How many would you have had to try in the worst case?

**To pick up later:** keep the two secrets and the list.

### Optional: read about Diffie-Hellman (15 min)

**This part is optional.** If you skip it, you don't compare the class's explanation with another one. The first and third readings already cover what you need: go to part 2.

In Wikipedia's [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange), read “General overview,” “Cryptographic explanation” and the start of “Security and practical considerations,” up to where “Denial-of-service attack” begins. The formulas in “Cryptographic explanation” are the same calculation as in the first reading. In the third section, the paragraphs on groups and generators can be skipped: go to the ones about Mallory. Answer:

1. Which numbers travel in view and which are never sent?
2. What would someone who only listens have to find out to calculate the secret?
3. What can someone who gets in the middle do, and what is the exchange missing to prevent it?
4. The Spanish edition of the page says p has to have “200 or more digits.” The English page asks for at least 600, or 2048 bits, which is more or less the same. Another page, [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), says under “Integers modulo p” that in December 2019 a case with a 240-digit prime was solved. Which of the two sizes wouldn't you use, and what fact do you justify it with? The pages may change: if one of them now says something else, answer with the sizes given here, which are those of December 23, 2026.

**To pick up later:** keep your four answers.

## 2. Get the lab (8 min)

**Get the lab.** The **terminal** is the program where you type commands: it's called Terminal on Linux and Mac, and PowerShell on Windows. Type a command, press Enter and wait for it to finish. With `git`:

```sh
git clone --depth 1 https://github.com/pathsto/ciberseguridad
cd ciberseguridad/tramos/criptografia/labs/09-secreto-a-la-vista
```

`git clone` downloads the repository and `cd` goes into a folder. Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and use `cd` to go into that same lab folder.

In the practice, `python3` is the program that runs Python. On Windows, type `py` instead.

**To pick up later:** write down the path of that folder.

### Optional: let the computer try (22 min)

**This part is optional.** If you skip it, you don't measure how long your machine takes to try all the values. In part 1 you already tried them by hand, and the first reading says what that test shows and what it doesn't: go to part 3.

1. **Check your calculation.** After `python3` come the file and four numbers: p, g, the one the base keeps and the one the boat keeps.

   ```sh
   python3 numeros.py 37 2 7 10
   ```

   Repeat it with the two numbers of the exchange you listened to: the one you found and the one that's missing. How do you get the missing one? It's in your list, if you continue it a little further.
2. Open `numeros.py` with a text editor. `pow(g, numero, p)` raises g to that number and takes the remainder on dividing by p. `sys.argv` is the list of what you typed after `python3`, and `import` loads a module, which is code already written that your program can use.
3. **The prediction.** `adivinar.py` sets up a random exchange and does what you did with the list. Look at the function `buscar`: what data does it receive? Is either of the kept numbers there? Before running it, write how many values will have to be tried, at most, if p has 4, 6 and 8 digits.

   ```sh
   python3 adivinar.py 4
   python3 adivinar.py 6
   python3 adivinar.py 8
   ```

   Run the last one three times. Why does the attempt on which it turns up change so much?
4. Divide attempts by seconds in the 8-digit run: that's your speed. At that speed, how long would it take to go through all the values if p had 30 digits? A 1 followed by 30 zeros is a good approximation.
5. Someone reads your calculation and says: “Done, we'll use 30 digits.” What do you answer?

Without Python: **output A**.

**To pick up later:** keep your predictions, your speed and the 30-digit calculation.

## 3. A secret with ML-KEM-768 (40 min)

**The installation (15 min).** If it isn't working after 15 minutes, go on with **output B** and note it down: the rest of the class doesn't need the library.

1. Create a **virtual environment**: a folder with its own Python, where libraries are installed without touching the rest of the system. A **library** is code that other people wrote and your program can use.

   ```sh
   python3 -m venv .venv
   ```

   `-m venv` uses the module that creates environments and `.venv` is the name of the folder. On Windows it's `py -m venv .venv`.
2. Install the library inside it:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   | Part | What it does |
   | --- | --- |
   | `.venv/bin/python` | Uses the environment's Python, not the system's |
   | `-m pip install` | `pip` downloads and installs libraries |
   | `--only-binary=:all:` | Accepts only ready-made installers. If there isn't one for your machine, it fails right away instead of trying to compile |
   | `"cryptography>=48.0.1"` | That version or a later one. The quotes keep the terminal from interpreting the `>` |

   On Windows, in this part, type `.venv\Scripts\python` instead of `.venv/bin/python`.

**The exchange (25 min).**

1. Open `encapsular.py`. This is what you may not have seen before:

   | In the program | What it does |
   | --- | --- |
   | `from … import …` | Brings in one part of a library |
   | `secreto.hex()` | Writes the bytes with two characters each, so they can be compared at a glance |
   | `bytearray(encapsulado)` | Makes a copy of the bytes that can be modified |
   | `copia[lugar] ^= 1` | Changes one bit of the byte in that place |
   | `try:` and `except ValueError:` | Tries the first; if that error appears, runs the second instead of stopping |
   | `nonce = os.urandom(12)` | Chooses 12 random bytes. Authenticated encryption needs a different value for each message with the same key; it can travel in plain view |

   Find what the base does, what the boat does and what `alterar` receives. Who creates the secret? How many public keys are there?
2. Run the exchange without touching anything:

   ```sh
   .venv/bin/python encapsular.py
   ```

   Run it again. What changes and what stays the same?
3. **The prediction.** Now someone changes a byte of the encapsulated secret. Write whether you expect an error, which secret each party will have and what will happen with the first message.

   ```sh
   .venv/bin/python encapsular.py 0
   .venv/bin/python encapsular.py 1087
   ```

   Did the boat's secret change, the base's or both? Look at the step in which each one gets its own.
4. Predict and run `.venv/bin/python encapsular.py cortado`. Why is there an error here?
5. A program calls `decapsulate`, gets no error and notes “secret agreed.” What should it do before noting that?

Without installing: **output B**.

**To pick up later:** keep the three outputs and your answers. This is the best point for splitting the class in two.

## 4. The relay in the middle (40 min)

You go back to the small numbers, because they let you see each party's calculation. This part doesn't need the library.

1. Make a copy to work on:

   ```sh
   mkdir trabajo
   cp camino.py trabajo/
   ```

   `mkdir` creates a folder and `cp` copies a file. Open `trabajo/camino.py` with a text editor. You'll touch only the three marked functions. What's inside a function starts with four spaces.
2. **`acordar`.** Replace `return None` with the calculation you did by hand: the secret, from your own number and the key that arrived. `P` is the prime. In Python, `pow(a, b, P)` raises a to the power b and takes the remainder on dividing by P. Predict what the three questions in the second block will say and run:

   ```sh
   python3 trabajo/camino.py
   ```

3. **`camino`.** Today it delivers the key just as it left. Change it so that, in both directions, the relay's public key arrives, the one that belongs to `NUMERO_REPETIDORA`. Before running it, predict the same three answers. Then explain whom each party agreed with and whether either could notice by looking at its own secret.
4. **`misma_clave`.** Look at the last block. The fingerprints look different and the program answers `True`. Why? Replace that `return True` with a comparison: `dictada` is the fingerprint heard over the phone and `recibida`, the public key that arrived. The function `huella` is already written.
5. **Test it in both cases.** With the replacement in place, what does it answer? Put `return clave` back in `camino`, predict and run it again. A check that always says the same thing checks nothing. At the end, leave the replacement in place.
6. Write down what you expect from the checker and run it:

   ```sh
   python3 comprobar.py
   ```

   It tests your three functions with other numbers. If it says “REVISAR,” it shows which test didn't pass.
7. Suppose the fingerprint isn't dictated by phone but over the same radio. What would the relay do and what would `misma_clave` answer?
8. In `encapsular.py` there's only one public key. If you added fingerprints, who compares whose, and what is the base left not knowing?

Without Python: **output C**. Write the three lines on paper and answer everything just the same.

**To pick up later:** keep your copy, the output with and without the replacement and your answers.

**To finish with the computer:** delete the `.venv` folder from the file manager. On Linux and Mac it may be hidden, because its name starts with a dot.

## 5. The oyster farm (25 min)

All three routes do this part the same way, on paper. Fictional case.

An oyster farm put out buoys that measure the water temperature. When it switches on, each buoy asks for the main office's public key, an ML-KEM-768 one, encapsulates a secret and sends the readings with authenticated encryption. The signal goes through an antenna run by another company. The data is part of the case, written for the class; it isn't output from a program.

| | What was looked at | What was found |
| --- | --- | --- |
| A | How the key reaches buoy 6 | Through the antenna, with no signature or certificate. The buoy uses the first one it receives |
| B | The fingerprint of the key buoy 6 used and that of the main office's key. Amparo looked at both screens, on the same day and with no key having changed | On the buoy it starts with `7c1e 90ab` and ends with `42d5 f003`. At the main office it starts with `7c1e 90ab` and ends with `42d5 f0e3` |
| C | Buoy 6's log | It sent 40 readings. None gave an error |
| D | The main office's log | It received 40 readings from buoy 6. All 40 opened. Amparo compared 4 with the buoy's memory: the time and the temperature match, to two decimals |
| E | The installation sheet | “Buoy 6: fingerprint verified, the beginning matches” |

This is the installation report:

1. “Buoy 6 encapsulated for the main office's key: the fingerprint is verified.”
2. “The 40 readings opened at the main office, so nobody read them on the way.”
3. “The one who got in the middle was the company that runs the antenna.”
4. “With ML-KEM-1024, which is bigger, this wouldn't have happened.”
5. “If the buoy had required the main office's full fingerprint, loaded before going out on the water, it wouldn't have used this key.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any of them contradicts it, **unsupported** if none shows it or contradicts it;
- what you'd do with the 40 readings already sent;
- the two changes you'd make first and, for each one, a test that fails today and passes afterwards;
- what the main office would still not know even if the buoy checks the fingerprint properly.

**To pick up later:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on December 23, 2026 on macOS 26.4, with Python 3.12.16 and cryptography 51.0.1. `adivinar.py` and `encapsular.py` choose random numbers: if you run them, the values and the times are different, and what has to be compared is the same.

**Output A.** `numeros.py 37 2 7 10`:

```text
A la vista de todos:
  p = 37, g = 2
  la base manda  17
  el barco manda 25
Cada parte, con su número guardado:
  la base calcula  28
  el barco calcula 28
```

`adivinar.py` with 4, 6 and 8:

```text
A la vista: p = 9011, g = 2, la base manda 757, el barco manda 6141
Valores por probar, como mucho: 9010
El número de la base apareció en el intento 548, en 0.0000 segundos
Secreto que calcula quien miraba: 1205
Secreto que calcula el barco:     1205

A la vista: p = 700067, g = 2, la base manda 251479, el barco manda 445024
Valores por probar, como mucho: 700066
El número de la base apareció en el intento 119837, en 0.0033 segundos
Secreto que calcula quien miraba: 526202
Secreto que calcula el barco:     526202

A la vista: p = 70000037, g = 2, la base manda 20693540, el barco manda 65716266
Valores por probar, como mucho: 70000036
El número de la base apareció en el intento 26482805, en 0.7384 segundos
Secreto que calcula quien miraba: 46373124
Secreto que calcula el barco:     46373124
```

The other two 8-digit runs gave attempt 28865644, in 0.8054 seconds, and 63376933, in 1.7901 seconds.

**Output B.** `encapsular.py`, without touching anything:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
Secreto del barco:   3f5a6470041660da558f9f458a28a678d8a2775f5398c3cb8ba5c65d20161f1b
Secreto de la base:  3f5a6470041660da558f9f458a28a678d8a2775f5398c3cb8ba5c65d20161f1b
¿Son iguales?        True
La base abre el primer mensaje: dos ballenas al norte
```

With `0` and with `1087`:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1088 bytes
Secreto del barco:   ba8c87fe10f4db011c6c9dc2d8e03971f5535118b502b6c8e8f30ecfa23fba7f
Secreto de la base:  3bd4e99d0cfd3de538221ff51391d6066d96f31d5fbe46f46f056612e31e5733
¿Son iguales?        False
La base no puede abrir el primer mensaje: InvalidTag

La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1088 bytes
Secreto del barco:   7feadf6b718168df070828201522edacc912220964e72a8b6651e5e93695a1cf
Secreto de la base:  ab2a9f95de6d0bdb6753ab177070f9e0a53025c3f01ba87950dbcd7d4bd66fee
¿Son iguales?        False
La base no puede abrir el primer mensaje: InvalidTag
```

With `cortado`:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1087 bytes
ERROR: el encapsulado no mide lo que tiene que medir. No hay secreto.
```

**Output C.** `camino.py` with `acordar` completed and without the replacement:

```text
La base manda  368612  y al barco le llega  368612
El barco manda 101834  y a la base le llega 101834

Secreto de la base:  445067
Secreto del barco:   445067
¿La base y el barco tienen el mismo secreto? True
¿La repetidora puede calcular el de la base?  False
¿La repetidora puede calcular el del barco?   False

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         b6a0 cb4f 76c7 5fea
  ¿misma clave? True
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        3d45 8bec e7f7 e861
  ¿misma clave? True
```

With the replacement and `misma_clave` not yet completed:

```text
La base manda  368612  y al barco le llega  289190
El barco manda 101834  y a la base le llega 289190

Secreto de la base:  86537
Secreto del barco:   421462
¿La base y el barco tienen el mismo secreto? False
¿La repetidora puede calcular el de la base?  True
¿La repetidora puede calcular el del barco?   True

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         93e4 98b9 1aae 6193
  ¿misma clave? True
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        93e4 98b9 1aae 6193
  ¿misma clave? True
```

With all three functions completed:

```text
La base manda  368612  y al barco le llega  289190
El barco manda 101834  y a la base le llega 289190

Secreto de la base:  86537
Secreto del barco:   421462
¿La base y el barco tienen el mismo secreto? False
¿La repetidora puede calcular el de la base?  True
¿La repetidora puede calcular el del barco?   True

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         93e4 98b9 1aae 6193
  ¿misma clave? False
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        93e4 98b9 1aae 6193
  ¿misma clave? False
```

> **Source:** the questions in the optional reading in part 1 are answered with [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange), [Intercambio de claves de Diffie-Hellman](https://es.wikipedia.org/wiki/Diffie-Hellman), in Spanish, and [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The use of ML-KEM in Python, from [ML-KEM key encapsulation](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/), in the cryptography library's documentation, which is link only. The lab and the cases are our own.
