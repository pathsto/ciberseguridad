---
original: bf6fe11c8a7a
---
# Notices for the bakehouse

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Python:** on Linux, macOS or Windows, with Python 3.9 or later. Nothing else is installed.
- **Without Python:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “run”.

Don’t open the saved output before writing your prediction. The keys are for testing and the notices are made up. The programs don’t use the network. You only need it to download the lab and open the pages in parts 1 and 2.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README. If it isn’t working after 15 minutes, use the saved output for that part.

The programs are in Spanish. The words you need are explained where they appear.

## 1. Two cases with a known answer (35 min)

The **terminal** is a window where you type a command, press Enter and read the response. On macOS and Linux it’s called Terminal; on Windows, PowerShell.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Go into the lab folder. `cd` changes folder: type `cd`, a space and the path to `tramos/criptografia/labs/04-mac`, or drag the folder onto the window so it types it for you. If the path has spaces, put it in quotes. `ls` shows the files: `primer_mac.py` has to be there.
3. Check your version with `python3 --version`. On Windows, type `py` instead of `python3` in every command.
4. Open `primer_mac.py` with a text editor and read it before running it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `import hmac` | Brings in a module: functions that come with Python, ready to use |
   | `b"Hi There"` | The `b` asks for the text’s bytes. The MAC is calculated from bytes, not letters |
   | `b"\x0b" * 20` | The byte written `0b` in hexadecimal, repeated 20 times |
   | `hmac.digest(clave, mensaje, "sha256")` | Calculates the HMAC-SHA-256: 32 bytes. `clave` is the key and `mensaje`, the message |
   | `.hex()` | Writes those bytes as 64 hexadecimal digits |
   | `.decode()` | From bytes to text |

5. Run `python3 primer_mac.py`. `coincide` means it matches. `dio` is what your program got and `esperado`, the expected value. Does it?
6. Code of your own can always give the same answer and be wrong. That’s why you compare it with a result published by someone else. Open [§4.3 of RFC 4231](https://www.rfc-editor.org/rfc/rfc4231.html#section-4.3), case 2. An RFC is a public document with rules that let programs understand each other.
7. Add that case to `primer_mac.py`, below the line that says `Agregá acá el caso 2` (add case 2 here). The RFC gives the key and the message in two ways, in hexadecimal and as text in quotes: use the text, with the `b` in front. The message is split over two lines, and so is the HMAC-SHA-256 result: join them. Copy the shape of case 1, with its parentheses and commas.
8. Run it. Both have to match. If one doesn’t, look for the difference in what you copied: a space counts.
9. **The prediction.** You’re going to change `Hi There` to `Hi there`, a single letter. How many digits of the result do you expect to change: one, a few or almost all? Change it, run it and then put it back as it was.

Without Python: **output A**. Write case 2 on paper.

**To pick up later:** save your prediction and the three outputs.

## 2. The OWASP guide (20 min)

Open [OWASP’s webhook guide](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html). Read “Signature Verification” and “Replay Attack Protection”. Remember that it calls the MAC a *signature*, the sender a *publisher* and the receiver a *subscriber*.

Answer in your own words:

1. It names several things that invalidate the code even if the notice says the same. Write down three. Which one is the “rewritten” notice from the first reading?
2. The first sentence of “Signature Verification” says that this lets the receiver confirm that the notice came from the right place. What has to be true about the key for that to hold?
3. How long does it ask you to keep the notice numbers if the margin is five minutes? Why aren’t five enough?
4. It says that at GitHub the code covers only the body, and that the delivery’s identifier travels in a separate field, `X-GitHub-Delivery`. Someone copied a delivery and doesn’t have the key. What can they change without it being noticed?

**To pick up later:** save your four answers.

## 3. Four notices (35 min)

1. Read `avisos.py`. It has two functions: `calcular`, which calculates the MAC, and `pasa`, which says whether it passes. Then read `cuatro_avisos.py`. `json.loads` turns a JSON text into a dictionary, and `json.dumps`, a dictionary into text. `sys.argv` is the list of what you typed in the terminal after `python3`.
2. **The prediction.** Copy the table and complete it before running anything. The last column is about what the bakehouse **should** do:

   | Notice | With the MAC, does it pass? Why? | With a hash without a key, does it pass? | Should they bake? |
   | --- | --- | --- | --- |
   | 1 `intacto`, intact | | | |
   | 2 `alterado`, altered, with the code redone by whoever altered it | | | |
   | 3 `reescrito`, rewritten with other spaces | | | |
   | 4 `repetido`, repeated | | | |

3. Run the program with the MAC and then with the hash. The second is an **insecure demonstration**. `PASA` is “it passes” and `NO PASA`, “it doesn’t”:

   ```sh
   python3 cuatro_avisos.py
   python3 cuatro_avisos.py --hash
   ```

   Which row changed? What did whoever altered the notice have that let them do it with the hash, and what were they missing with the MAC?
4. In which row do “it passes” and “they should bake” not match? What piece of data is the notice missing that would let the bakehouse realize?
5. With `--acomodar` (tidy up), the program reads the JSON and writes it again **before** verifying. Predict which rows change and run `python3 cuatro_avisos.py --acomodar`. Look at row 3: it arrived written just the way the program leaves it. Explain its result.
6. Add a case. In `cuatro_avisos.py`, below the list `casos`, write this line, with the same data in another order. Predict and run without options:

   ```python
   casos.append(("5 otro orden", b'{"pan":"figaza","sucursal":"puerto","bandejas":4}', bueno))
   ```
7. Now put a number and a time inside. Below the previous line, write these. The last notice is a copy whose number was changed by someone without the key. Predict and run without options:

   ```python
   con_numero = b'{"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}'
   su_mac = calcular(CLAVE_COMUN, con_numero)
   casos.append(("6 con numero", con_numero, su_mac))
   casos.append(("7 otro numero", con_numero.replace(b"101", b"102"), su_mac))
   ```

Without Python: **output B**.

**To pick up later:** save the table with your predictions and what each notice gave.

## 4. Which of them was it? (20 min)

1. Read `quien_fue.py`. In every line, the notice says it comes from the port. What changes is who writes it and with which key.
2. **The prediction.** Write down the eight results, four with a single key and four with one key per shop. Run `python3 quien_fue.py` and compare. `lo escribe` is “written by”: `puerto`, the port; `centro`, downtown; `la cuadra`, the bakehouse; `alguien más`, someone else. The first half uses a single key for both shops and the bakehouse; the second, one key per shop, and the bakehouse has both.
3. Cover the `lo escribe` column in the first half. With the results alone, can you say which is the port’s line?
4. The port says: “I never asked for nine trays”. With one key per shop, what can the bakehouse claim for itself? And what can it prove to the bakery’s owner? What are you assuming in each case?
5. Someone photographed the port’s key. Write down, in order, what the bakehouse does today and what the port does.

Without Python: **output C**.

**To pick up later:** save the predictions and your answers.

## 5. The receiver that remembers (35 min)

`receptor.py` is started. The function `decidir` (decide) already verifies the MAC and then accepts everything. Three steps are missing. The comments in the program say:

| In the program | What it says |
| --- | --- |
| `cuerpo`, `mac` | The notice’s bytes, just as they arrived, and the MAC that arrived next to them |
| `ahora` | The time on the bakehouse’s clock, in seconds |
| `aceptados` | The list with the numbers of the notices already accepted |
| `Paso 1` | The MAC, over the bytes that arrived. It’s already done. It returns `"mac"` if it doesn’t pass |
| `Paso 2` | If the notice’s time and the bakehouse’s differ by more than 300 seconds: `"fuera de hora"` (out of time) |
| `Paso 3` | If the number is already on the list: `"repetido"` (repeated) |
| `Paso 4` | Write the number down on the list, and accept: `"acepta"` |

1. Read `receptor.py`. Why does `json.loads` come after step 1?
2. Run `python3 check.py`, which sends your receiver fifteen notices in order of arrival. It marks with `REVISAR` (check) the ones it answers wrongly; `bien` is “fine”. Using the third reading, explain why it fails on each one. The notices, in order:

   | In the output | What it is |
   | --- | --- |
   | `el 101, nuevo` | 101, new |
   | `el mismo 101, copiado, un minuto después` | the same 101, copied, a minute later |
   | `un aviso alterado que dice ser el 102` | an altered notice that says it’s 102 |
   | `el 102 verdadero` | the real 102 |
   | `un reintento del 102, con hora nueva` | a retry of 102, with a new time |
   | `el 104, que llegó antes que el 103` | 104, which arrived before 103 |
   | `el 103, que llegó después` | 103, which arrived afterwards |
   | `el 105, demorado 301 segundos` | 105, delayed 301 seconds |
   | `un reintento del 105, con hora nueva` | a retry of 105, with a new time |
   | `el 106, demorado 300 segundos justos` | 106, delayed exactly 300 seconds |
   | `el 107, con la hora adelantada 301 segundos` | 107, with its time 301 seconds ahead |
   | `el 108, con la hora adelantada 300 segundos` | 108, with its time 300 seconds ahead |
   | `el 109, con el JSON reescrito con otros espacios` | 109, with the JSON rewritten with other spaces |
   | `el mismo 101 del principio, una hora después` | the same 101 from the beginning, an hour later |
   | `un reintento del 101, una hora después, con hora nueva` | a retry of 101, an hour later, with a new time |

3. Write steps 2, 3 and 4, **one at a time**. After each one predict how many marks are left and run `python3 check.py`. What you need:
   - `ahora` and `aviso["hora"]` are whole numbers, in seconds. `abs(x)` gives the distance without a sign: `abs(-3)` and `abs(3)` are both 3. At exactly 300 seconds, the notice still counts.
   - Use `ahora`, not your computer’s clock: the checker works with made-up times.
   - `numero in lista` says whether it’s there, and `lista.append(numero)` adds it. The list already exists and it’s called `aceptados`: add to that one, don’t create another.
   - The answers have to be exactly `"fuera de hora"` and `"repetido"`.

   If the number of marks doesn’t go down after one of them, explain why.
4. When it says `Todo coincide` (everything matches), write down **a notice your receiver accepts and that would still be a problem**. What control would be needed to stop it?
5. `aceptados` lives in the program’s memory. The bakehouse accepts 101 at 9:00, the program restarts at 9:02 and at 9:03 an exact copy arrives. What does it answer? And if the copy arrives at 9:10? What would you change?
6. Someone else suggests sending `numero` next to the notice, not covered by the MAC, “so we don’t have to open the JSON”. Write down the steps of someone who copied a notice and doesn’t have the key.

`bash check.sh` does the same as `python3 check.py`.

Without Python: read `receptor.py` and **output D**. Write the three steps on paper, follow the six marked notices with your finger and say what your version returns for each. Points 4 to 6 are answered the same way.

**To pick up later:** save your `receptor.py`, how many marks were left after each step and your answers.

## 6. The ten o’clock ferry (25 min)

On paper and **with no help**. Fictional case.

A cable ferry takes cars across a river. On each bank, north and south, a device sends notices to the cabin with the number of cars waiting. The cabin adds up the notices it accepts to decide how many trips to make. Everything happens on the same morning. In the notices, `orilla` is the bank, `norte` is north, `numero` is the number, `hora` is the time and `autos`, the cars.

| | Record |
| --- | --- |
| A | The north bank, the south bank and the cabin use the same key. The MAC covers the whole notice: bank, number, time and cars |
| B | At 10:05 the cabin accepted `{"orilla":"norte","numero":212,"hora":"10:05","autos":9}`. The MAC passed. There’s no record of which device it came from |
| C | The cabin rejects notices more than five minutes old and numbers already accepted. It keeps the numbers in the program’s memory |
| D | At 10:19 the cabin accepted notice 87 from the south bank, with time 10:19 and 7 cars. At 10:20 the cabin’s program restarted |
| E | At 10:22 the cabin accepted notice 87 again, with the same bytes and the same MAC. The south bank’s total came to 14 cars |
| F | Between the south bank and the cabin there’s a program that forwards. Its log says: “10:19, notice 87, no response. 10:22, notice 87, forwarded again unchanged” |

This is the report going around:

1. “Notice 212 was sent by the north bank.”
2. “Notice 212 was calculated by someone who had the key.”
3. “The second notice 87 was made by someone who got hold of the key.”
4. “The five-minute check went wrong: it should have stopped the second 87.”
5. “With one key for each bank, the second 87 wouldn’t have passed.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any of them contradicts it or if they show that the measure wouldn’t have prevented what happened, **unsupported** if none shows it or contradicts it;
- why the south bank’s total came to 14, in one sentence;
- one change so that a restart doesn’t cause this again and another to shorten the list of who could have sent 212;
- for the first change, a test with one notice that has to pass and another that doesn’t;
- what you can’t know from these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without Python

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3.

`caso` is case, `dio` is what your program got, `esperado` is the expected value, `coincide` means they match and `NO COINCIDE`, that they don’t. `PASA` is “it passes” and `NO PASA`, “it doesn’t”.

**Output A.** `primer_mac.py`, with case 2 added:

```text
caso 1 Hi There
  dio      b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  esperado b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  coincide
caso 2 what do ya want for nothing?
  dio      5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843
  esperado 5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843
  coincide
```

Case 1 with `Hi there`:

```text
caso 1 Hi there
  dio      b983359eb38e43cf34c69b633fd5d609b2fc3a7e93d9a054d05d1fed76db2894
  esperado b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7
  NO COINCIDE
```

**Output B.** `cuatro_avisos.py`, first without options, then with `--hash` and then with `--acomodar`. In order: intact, altered, rewritten, repeated:

```text
1 intacto    PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

```text
1 intacto    PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   PASA     {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

```text
1 intacto    NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":4}
2 alterado   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":40}
3 reescrito  NO PASA  {"sucursal": "puerto", "pan": "figaza", "bandejas": 4}
4 repetido   NO PASA  {"sucursal":"puerto","pan":"figaza","bandejas":4}
```

The line added in point 6, with the fields in another order:

```text
5 otro orden NO PASA  {"pan":"figaza","sucursal":"puerto","bandejas":4}
```

The two added in point 7, with a number and with another number:

```text
6 con numero PASA     {"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}
7 otro numero NO PASA  {"sucursal":"puerto","numero":102,"hora":1796893200,"pan":"figaza","bandejas":4}
```

**Output C.** `quien_fue.py`. The first half is a single key for both shops and the bakehouse; the second, one key per shop, and the bakehouse has both. `lo escribe` is “written by”, and `alguien más`, “someone else”:

```text
Una sola clave para las dos sucursales y la cuadra
  lo escribe puerto       PASA
  lo escribe centro       PASA
  lo escribe la cuadra    PASA
  lo escribe alguien más  NO PASA
Una clave para cada sucursal. La cuadra tiene las dos
  lo escribe puerto       PASA
  lo escribe centro       NO PASA
  lo escribe la cuadra    PASA
  lo escribe alguien más  NO PASA
```

**Output D.** `check.py`, with `receptor.py` as supplied:

```text
bien     el 101, nuevo
REVISAR  el mismo 101, copiado, un minuto después. Tu receptor devolvió: acepta
bien     un aviso alterado que dice ser el 102
bien     el 102 verdadero
REVISAR  un reintento del 102, con hora nueva. Tu receptor devolvió: acepta
bien     el 104, que llegó antes que el 103
bien     el 103, que llegó después
REVISAR  el 105, demorado 301 segundos. Tu receptor devolvió: acepta
bien     un reintento del 105, con hora nueva
bien     el 106, demorado 300 segundos justos
REVISAR  el 107, con la hora adelantada 301 segundos. Tu receptor devolvió: acepta
bien     el 108, con la hora adelantada 300 segundos
bien     el 109, con el JSON reescrito con otros espacios
REVISAR  el mismo 101 del principio, una hora después. Tu receptor devolvió: acepta
REVISAR  un reintento del 101, una hora después, con hora nueva. Tu receptor devolvió: acepta
Casos para revisar: 6 de 15
```

`bien` is “fine”, and `Tu receptor devolvió: acepta` is “Your receiver returned: accept”. `Casos para revisar: 6 de 15` is “cases to check: 6 of 15”. The table in part 5 says what each case is.

> **Source:** the reading in part 2 is [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The keys, messages and results of the two cases in part 1 are from [RFC 4231](https://www.rfc-editor.org/rfc/rfc4231.html), §§4.2 and 4.3. The functions are from the [hmac](https://docs.python.org/3/library/hmac.html) documentation, by Python. The last two are only linked. The lab and the cases are our own.
