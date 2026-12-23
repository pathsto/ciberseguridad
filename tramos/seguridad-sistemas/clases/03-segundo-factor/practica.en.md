---
original: f0bdbbb361b7
---
# Two checks for a panel

The practice adds up to 185 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account, and you don’t need a phone.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python:** on Linux, macOS or Windows, with Python 3.9.2 or later. You do everything. Parts 1 to 3 don’t need anything else installed.
- **Without installing anything:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction. The secrets and the keys are for testing: don’t use those of an account of yours.

The programs and their output are in Spanish. Each part translates the words you need.

## 1. Compute a code (35 min)

The **terminal** is a window where you type a command, press Enter and read the reply. On macOS and Linux it’s called Terminal; on Windows, PowerShell.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder. `cd` changes folder. Type `cd`, a space and the path to `tramos/seguridad-sistemas/labs/03-segundo-factor`, or drag the folder onto the window so it types the path for you. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `totp.py` has to be there.
3. Read [§4.2 of RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html#section-4.2), which takes up less than a page. An RFC is a public document that describes how an Internet method or protocol works. `X` is how long a step lasts and `T0`, the moment counting starts from: here, 30 seconds and zero. Which step does second 59 fall in? And 60?
4. Open `totp.py` with a text editor. The `codigo` function (code) is complete. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `paso.to_bytes(8, "big")` | Writes the step number in 8 bytes, which are numbers from 0 to 255 |
   | `hmac.digest(secreto, …, funcion)` | Computes the HMAC with the secret. It returns a row of bytes |
   | `resumen[-1] % 16` | Looks at the last byte and keeps a number from 0 to 15 |
   | `resumen[desde:desde + 4]` | Cuts out four bytes starting at that position |
   | `int.from_bytes(cuatro, "big") % 2**31` | Joins them into a single number and drops the first bit |
   | `numero % 10**digitos` | Keeps the last digits |
   | `.zfill(digitos)` | Adds zeros at the front if any are missing |

5. **Follow one by hand.** This command shows the HMAC for step 1, with each byte’s position. `python` runs a program; if your terminal can’t find it, try `python3` or, on Windows, `py`:

   ```sh
   python apendice_b.py --detalle
   ```

   Each byte is in hexadecimal: two signs, from 0 to 9 and from `a` (10) to `f` (15). The remainder of dividing by 16 is the second sign. Look at the last byte. At which position do the four that get cut out start? Which ones are they?
6. To finish the calculation, run this with your four bytes in place of `00000000`, all together:

   ```sh
   python -c "print(int('00000000', 16) % 2**31 % 10**8)"
   ```

   Look for the result in the first row of the [table in Appendix B](https://www.rfc-editor.org/rfc/rfc6238.html#appendix-B), where it says SHA1.
7. Now write the missing line in `paso_de` (step of). In Python, `//` divides and drops the decimals. `PERIODO` (period) is already 30.
8. **The prediction.** `apendice_b.py` compares your program with the RFC’s 18 values: six moments and three functions, SHA-1, SHA-256 and SHA-512. How many will match? Run `python apendice_b.py`. `coincide` means it matches. If any says `REVISAR` (review), look at the value of T first: if that’s wrong, `paso_de` is wrong.

Without installing: **output A**. Write the line on paper.

**To pick up later:** save your `totp.py` and the output.

## 2. Two readings (25 min)

1. Read [§5.2 of RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html#section-5.2). In these documents, `MUST NOT` is a ban and `RECOMMEND`, a piece of advice. Answer:
   - How many steps of delay does it advise accepting, at most?
   - If a third party sees the code before it’s used, what can they do and until when?
   - What is forbidden after a code has been accepted? Is it advice or an obligation?
2. Open OWASP’s passkey guide and read [“Verify the Authentication Response”](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html#verify-the-authentication-response). It’s a list of nine points.
3. Open `decidir.py` (decide) and the `atender` function (attend to), at the end of `passkeys.py`. Build a table with OWASP’s nine points and, for each one, where it’s looked at: in `decidir.py`, in `atender` or in neither. One point may have parts in different places. What is this lab missing to be a real site?

**To pick up later:** save your answers and the table.

## 3. Accept a code only once (30 min)

`codigos.py` is started: it accepts only the current step and remembers nothing.

1. Run `python check.py codigos`. It sends cases to your program and marks with `REVISAR` the ones it answers wrongly. `Se esperaba` is what was expected and `Tu programa devolvió`, what your program returned. Explain with reading 1 why each one fails.
2. **First** add the previous step, and nothing else. Before running, predict: will there be more marks, fewer or the same? Run and explain.
3. Now make it reject a code that has already been accepted. What you need:
   - `cuenta["usados"]` (account, used) is a list. `x in lista` says whether it’s there and `lista.append(x)` adds it.
   - Decide **what** to record and **at what moment**. A wrong code mustn’t use anything up.
4. When it says «Todo coincide» (everything matches), answer:
   - How long, at most, does a code that nobody has used work for?
   - `usados` lives in the program’s memory. What happens if the panel restarts 10 seconds after accepting a code?
   - What control is needed so that nobody tries codes at random? It isn’t in this program.

`bash check.sh codigos` does the same as `python check.py codigos`.

Without installing: read `codigos.py` and **output B**. Write the function on paper and follow the cases on the list with your finger.

**To pick up later:** save your `codigos.py` and the answers.

## 4. Ten passkey responses (20 min)

1. This part needs the `cryptography` library, because Python alone doesn’t verify ES384 signatures. Follow “Installing it” in the lab’s README. If it doesn’t work within 10 minutes, use the route without installing for the rest.
2. Run `python diez_respuestas.py` (ten responses). It changes the challenges and the keys on each run, and the ten situations are always the same. They all claim to be from Omar, who has two passkeys stored in his account. `-35` is ES384 and `-7` is ES256.

   On the screen, `tipo` is the type, `desafío` the challenge, `banderas` the flags, `origen` the origin, and `la firma pasa` or `NO pasa` says whether the signature passes. The first two lines say what the panel expects. What the screen shows as “RP ID” really arrives as a hash. The program recognises which of two names it is.
3. **The prediction.** Complete the table without running anything else:

   | Response | Accepted? | If not, which piece of data stops it? |
   | --- | --- | --- |
   | A | | |
   | … up to J | | |

4. In how many does the signature pass? How many would you accept? What does the difference tell you?

Without installing: **output C**.

**To pick up later:** save the table and the output you looked at.

## 5. Write the decision (35 min)

`decidir.py` already looks at the type and then accepts everything. Seven steps are missing: the challenge, the origin, the RP ID, presence, verification, the stored algorithm and the signature. Each one says, in quotes, what it has to return.

1. Run `python check.py passkeys` and note how many marks there are. It adds two cases to the ten from before.
2. Complete the challenge step, which is half written. Remove the `#` and the space after it on both lines: the `if` has to line up with the one above. What the panel expects is in `esperado["desafio"]` (expected, challenge).
3. Write the other six **one at a time**. After each one, predict how many marks are left and run again. What you need:
   - `datos` (data) brings `"origin"`, `"huella_rp_id"` (the RP ID’s hash) and `"banderas"` (flags). `credencial["algoritmo"]` is the algorithm that was stored when the passkey was registered.
   - `x not in lista` is the opposite of `x in lista`.
   - `huella(esperado["rp_id"])` computes the hash that should arrive.
   - `datos["banderas"] & PRESENCIA` keeps only that flag, presence: it gives zero if it’s set to “no”. With `VERIFICACION` it’s the same.
4. When it says «Todo coincide», run `python diez_respuestas.py --decidir` and compare with your table from part 4.
5. **Take a step out.** Put a `#` in front of the two origin lines. Predict how many marks appear, run `python check.py passkeys` and put it back as it was. Why doesn’t the signature stop those cases?
6. Read `atender` again. The same good response arrives twice in a row in the same sign-in. What happens the second time, and why?

Without installing: read `decidir.py` and **output D**. Write the seven steps on paper and say what your version returns for each response in output C.

**To pick up later:** save your `decidir.py` and the answers.

## 6. The same deception (15 min)

`sitio_falso.py` (fake site) uses your two programs. It’s a demonstration with function calls: it opens no page and connects to nothing.

1. Read it. The `navegador` function (browser) sums up the rule from reading 3.
2. **The prediction.** It will print five results: two with a code and three with a passkey. Write all five down and run `python sitio_falso.py`. `acepta` is accepts, `rechaza` is rejects and `se niega` is refuses.
3. Answer: which piece of data does the signature carry that the code doesn’t? If the panel offers “use a code” to anyone who can’t use their passkey, what will the fake page ask for?

Without installing: **output E**.

**To pick up later:** save your answers. If you installed an environment, delete the `trabajo` folder when you finish the class.

## 7. The map of the caves (25 min)

On paper and with **no help**. Fictional case.

A caving group keeps the map of its caves on a site. It isn’t public, so that nobody goes in unprepared. The site is `https://mapa.cuevas.example`. On Saturday, someone downloaded the map with Bruno’s account.

| | Record |
| --- | --- |
| A | Site log, Saturday: `21:03:11 bruno code accepted machine-1` and `21:03:24 bruno code rejected, already used machine-2`. Machine 2 is Bruno’s computer. Machine 1 is unknown |
| B | Bruno says: “I opened a link that came by email. The page said my passkey wasn’t available and to use a code. I typed it and got an error. I went to the usual site and sent the same code: it was still on the phone’s screen when I pressed Enter” |
| C | In Bruno’s history, at 21:02:50: `https://mapa-cuevas.example/ingreso` |
| D | The site lets you choose between a passkey and a code. It accepts the code for the current step and the one for the previous step. Its clock and the one on Bruno’s phone agree |
| E | On Friday they tested the passkey check with twelve cases, one of them with another origin. All twelve gave what was expected, and nothing has changed since |
| F | On Saturday there’s no sign-in with Bruno’s passkey. At 21:05 the session of machine 1 downloaded the map. It’s still open |

This is the report going round:

1. “Someone copied Bruno’s passkey.”
2. “The code check failed: it let two sign-ins through with the same code.”
3. “The code machine 1 used is the same one Bruno had on his phone.”
4. “If that page had asked him for the passkey, the same would have happened, because it was an identical copy.”
5. “The site would have stopped this sign-in if it accepted only the code for the current step.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any of them contradicts it, **unsupported** if none shows it or contradicts it;
- the cause, in one sentence;
- what you’d do right now and what you’d change on the site;
- how you’d check the change, with one case that has to pass and another that mustn’t;
- what you can’t know with these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and cryptography 51.0.1.

**Output A.** First `apendice_b.py --detalle`:

```text
HMAC-SHA-1 del paso 1, en hexadecimal, con la posición de cada byte:
   0  1  2  3  4  5  6  7  8  9
  75 a4 8a 19 d4 cb e1 00 64 4e
  10 11 12 13 14 15 16 17 18 19
  8a c1 39 7e ea 74 7a 2d 33 ab
```

Then `apendice_b.py`, with `paso_de` already written:

```text
59 segundos: T = 0000000000000001
  sha1    94287082  coincide
  sha256  46119246  coincide
  sha512  90693936  coincide
1111111109 segundos: T = 00000000023523EC
  sha1    07081804  coincide
  sha256  68084774  coincide
  sha512  25091201  coincide
1111111111 segundos: T = 00000000023523ED
  sha1    14050471  coincide
  sha256  67062674  coincide
  sha512  99943326  coincide
1234567890 segundos: T = 000000000273EF07
  sha1    89005924  coincide
  sha256  91819424  coincide
  sha512  93441116  coincide
2000000000 segundos: T = 0000000003F940AA
  sha1    69279037  coincide
  sha256  90698825  coincide
  sha512  38618901  coincide
20000000000 segundos: T = 0000000027BC86AA
  sha1    65353130  coincide
  sha256  77737706  coincide
  sha512  47863826  coincide
Coinciden 18 de 18
```

**Output B.** `check.py codigos`, with `codigos.py` as it comes:

```text
bien     el segundo 59 está en el paso 1
bien     el segundo 60 está en el paso 2
bien     un código equivocado
bien     el código del paso actual, después de equivocarse
REVISAR  el mismo código, 4 segundos después. Se esperaba: False · Tu programa devolvió: True
bien     el mismo código, cuando ya es el del paso anterior
bien     el código del paso siguiente, cuando llega su momento
bien     el primer código otra vez, después de aceptar el siguiente
REVISAR  el código del paso anterior, sin usar. Se esperaba: True · Tu programa devolvió: False
bien     ese mismo código, 10 segundos después
bien     el código de dos pasos atrás
bien     el código de un paso que todavía no empezó
bien     un código que empieza con cero
Casos para revisar: 2 de 13
```

In order, the cases are: second 59 is in step 1; second 60 is in step 2; a wrong code; the current step’s code, after a mistake; the same code, 4 seconds later; the same code, when it’s already the previous step’s; the next step’s code, when its time comes; the first code again, after accepting the next one; the previous step’s code, unused; that same code, 10 seconds later; the code from two steps back; the code for a step that hasn’t started yet; and a code that starts with zero.

With the previous step added and nothing else, four marks appear: «el mismo código, 4 segundos después», «el mismo código, cuando ya es el del paso anterior», «el primer código otra vez, después de aceptar el siguiente» and «ese mismo código, 10 segundos después».

**Output C.** `diez_respuestas.py`:

```text
El panel espera: desafío foRLvX… · origen https://panel.anillado.example · RP ID panel.anillado.example
                 algoritmo -35 · presencia (1) y verificación de la persona (4)

A  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
B  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://pruebas.panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
C  tipo webauthn.get · desafío foRLvX… · banderas 1
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
D  tipo webauthn.get · desafío iHX7HC… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
E  tipo webauthn.get · desafío foRLvX… · banderas 29
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
F  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID anillado.example
   algoritmo -35 · la firma pasa
G  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma NO pasa
H  tipo webauthn.create · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
I  tipo webauthn.get · desafío foRLvX… · banderas 5
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -7 · la firma pasa
J  tipo webauthn.get · desafío foRLvX… · banderas 4
   origen https://panel.anillado.example · RP ID panel.anillado.example
   algoritmo -35 · la firma pasa
```

**Output D.** `check.py passkeys`, with `decidir.py` as it comes. It says what was expected in each case: look at it after completing your table.

```text
bien     A, una respuesta correcta
REVISAR  B, hecha en otro origen con el mismo RP ID. Se esperaba: origen · Tu programa devolvió: acepta
REVISAR  C, sin verificación de la persona. Se esperaba: verificacion · Tu programa devolvió: acepta
REVISAR  D, con el desafío de ayer. Se esperaba: desafio · Tu programa devolvió: acepta
bien     E, correcta, de una passkey que tiene copia
REVISAR  F, con otro RP ID. Se esperaba: rpid · Tu programa devolvió: acepta
REVISAR  G, firmada con otra clave. Se esperaba: firma · Tu programa devolvió: acepta
bien     H, de registro, no de ingreso
REVISAR  I, con un algoritmo retirado. Se esperaba: algoritmo · Tu programa devolvió: acepta
REVISAR  J, sin presencia. Se esperaba: presencia · Tu programa devolvió: acepta
REVISAR  un origen que empieza igual y sigue. Se esperaba: origen · Tu programa devolvió: acepta
REVISAR  el mismo nombre en otro puerto. Se esperaba: origen · Tu programa devolvió: acepta
Casos para revisar: 9 de 12
```

In order, after the letters, the cases are: a correct response; made on another origin with the same RP ID; without user verification; with yesterday’s challenge; correct, from a passkey that has a copy; with another RP ID; signed with another key; a registration one, not a sign-in one; with a retired algorithm; without presence; an origin that starts the same and goes on; and the same name on another port.

**Output E.** `sitio_falso.py`, with both programs solved:

```text
Con un código
  Nadia escribe 987986 en https://panel-anillado.example
  8 segundos después, ese código llega al panel desde otra computadora: acepta
  2 segundos después, Nadia lo escribe en el panel verdadero: rechaza
Con una passkey
  La página falsa pide una firma para el panel. El navegador se niega: panel-anillado.example no puede pedir una firma para panel.anillado.example
  La página falsa la pide para su propio nombre. El navegador no tiene ninguna passkey para panel-anillado.example
  Si un navegador descompuesto firmara igual, el panel contesta: origen
```

In order: with a code, Nadia types it on the fake page; 8 seconds later that code reaches the panel from another computer, and it accepts; 2 seconds later Nadia types it on the real panel, and it rejects. With a passkey: the fake page asks for a signature for the panel, and the browser refuses; it asks for one for its own name, and there’s no passkey for it; if a faulty browser signed anyway, the panel answers `origen`.

> **Source:** the readings are [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), by M’Raihi, Machani, Pei and Rydell, which is only linked, and the [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). How the four bytes are cut out, from §5.3 of [RFC 4226](https://www.rfc-editor.org/rfc/rfc4226.html). `hmac.digest`, from Python’s [hmac](https://docs.python.org/3/library/hmac.html) documentation, and the ES384 verification, from that of [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/ec/). All three are only linked. The lab and the cases are our own.
