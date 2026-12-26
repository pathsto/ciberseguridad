---
original: 1472e674cfb8
---
# Six messages for an agent

The essential part of the practice is parts 1, 3, 4, 5 and 6, and adds up to 160 minutes. Part 2 is **optional** and adds 25. You can do the rest of the class in full without it. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python:** on Linux, macOS or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing anything:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction. The keys are for testing and the orders are made up: none of this connects to a sluice gate.

The programs’ names, texts and output are in Spanish. `PASA` is “passes”, `NO PASA` is “doesn’t pass”, `firma` is “signature” and `clave` is “key”.

## 1. Install it and make a signature (40 min)

The **terminal** is a window where you type a command, press Enter and read the answer. On macOS and Linux it’s called Terminal; on Windows, PowerShell.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the lab’s folder. `cd` changes folder. Type `cd`, a space and the path to `tramos/criptografia/labs/11-firmas`, or drag the folder onto the window so that it types it for you. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `primera_firma.py` has to be there.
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

   If something fails here, look at “If something fails” in the lab’s README. If it isn’t working after 15 minutes, switch to the route without installing: you learn the same.
5. Open `primera_firma.py` with a text editor and read it before running it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `from … import …` | Brings in a tool someone else wrote, from a library |
   | `b"Abrir…"` | The `b` asks for the bytes of the text, which are what gets signed |
   | `.decode()` | The way back: from bytes to text |
   | `privada.sign(orden)` | Signs |
   | `publica.verify(firma, texto)` | Verifies. If it doesn’t pass, it doesn’t return `False`: it raises an **exception** |
   | `try:` … `except InvalidSignature:` | Tries the first thing; if that exception appears, it does the second instead of stopping the program |

   An exception is Python’s way of telling you that something didn’t work. If nobody handles it, the program stops. Here that helps: whoever forgets to look at the result doesn’t carry on regardless.
6. **The prediction.** The program verifies three times and prints whether two signatures of the same order are equal. Write down the four answers.
7. Run it with `python primera_firma.py` and compare.
8. On the line that tests the 90-minute order, replace that text with `Abrir la Compuerta 3 durante 40 minutos`. It’s the same as the signed order, except for one capital letter. Predict and run it again.

Without installing: **output A**.

**To pick up later:** save your predictions and the output. Each time you open a new terminal, repeat the `cd` and the command that activates the environment.

## 2. Optional: two readings (25 min)

**This part is optional.** If you skip it, you don’t classify a record with the OWASP table. What a signature states and what it doesn’t is already in the first reading: go to part 3.

1. Open NIST’s [SP 800-175B](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) and read §4.2.3, pages 36 to 38 (44 to 46 in the PDF viewer). Answer:
   - What has to stay secret for all the rest to hold?
   - Figure 4 shows that the signature is verified with the **received** data, which it calls M2, and not M1. Why does it use two names?
   - The last paragraph says that it’s often important to know when something was signed. Does the signature alone say so?
   - The list of algorithms doesn’t name ML-DSA. Look at the document’s date on its cover. ML-DSA was standardized in August 2024.
2. Open the OWASP guide [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html). Read the introduction, with its table of three outcomes, and question 1, “Who could have written or altered it?”.
3. Apply it. **Fictional case.** `riego-norte` is run by a contractor. The agent signs a record: “I opened gate 3 at 10:05”. The consortium has a flow meter of its own, which the agent can’t touch and which recorded more water from 10:06 on. Classify each one with the OWASP table:
   - “The agent’s key signed that record”, verified with a public key that the consortium obtained on its own.
   - “The gate opened”, if all you have is the record.
   - “At 10:06 more water started going through the meter.”
   - “The agent didn’t open any other gate.” There are no meters on the others, and the record doesn’t name any other.

**To pick up later:** save your answers.

## 3. Six cases (30 min)

1. Run `python claves.py`. It creates three key pairs in `trabajo/claves/`: `irene`, `bruno` and `ajena` (“someone else’s”). The private ones go in one folder and the agent’s list in another. Which name is missing from the list?
2. Read `seis_casos.py`, up to where it builds the `casos` list. It uses functions from `firmas.py`; open it if you want to see what they do. `json.dumps` turns a dictionary into text, and `dict(intacta, texto=…)` makes a copy of a dictionary with one value changed.
3. **The prediction.** Copy the table and complete it before running anything. The third column is about what a good agent **should** do, one that has already carried out order 41 once, when message 1 arrived:

   | Message | Does the signature pass with the list? Why? | Should it be carried out? |
   | --- | --- | --- |
   | 1 intacta (intact) | | |
   | 2 alterada (altered) | | |
   | 3 otra clave (another key) | | |
   | 4 clave adjunta (attached key) | | |
   | 5 otro uso (another use) | | |
   | 6 repetida (repeated) | | |

4. Run `python seis_casos.py` and compare. In which row do the second and third columns disagree?
5. **An insecure demonstration.** With `--usar-adjunta`, the program verifies with the key the message brings, if it brings one. Predict which row changes and run:

   ```sh
   python seis_casos.py --usar-adjunta
   ```

   Messages 3 and 4 carry the same signature. Why do they give different results now? Who chose the key in each case?
6. Irene leaves the consortium. Predict what changes if she’s taken off the list and run `python seis_casos.py --sin-irene`. Did she have to return anything?
7. Add a case. In `seis_casos.py`, below the `casos` list, write this line, which takes one space out of the text and nothing else. Predict and run:

   ```python
   casos.append(("7 un espacio", dict(intacta, texto=texto.replace(": 41", ":41"))))
   ```

Without installing: **output B**.

**To pick up later:** save the table with your predictions and what each message gave.

## 4. Can whoever verifies forge? (15 min)

1. Read `mac_o_firma.py`. In the first half the office and the agent share a secret; in the second, the agent has only the public key. `hasattr(thing, "sign")` asks whether that thing knows how to do `sign`.
2. **The prediction.** The agent makes up “Abrir todas las compuertas” (open all the gates). Does it pass with the MAC? And with the signature? Run `python mac_o_firma.py`.
3. Irene says: “I never sent that order”. What can the agent show if the order arrived with a MAC? And if it arrived signed? In the second case, what possible explanation is left open?

Without installing: **output C**.

**To pick up later:** save your three answers.

## 5. Complete the agent (45 min)

`agente.py` is started. The `decidir` function already verifies the signature and then accepts everything. Three steps are missing.

1. Run `python check.py`, which sends eleven orders to your agent. It marks with `REVISAR` (review) the ones it answers wrongly. Using reading 3, explain why it fails on each one.
2. Write steps 2, 3 and 4, **one at a time**. After each one, predict how many marks are left and run `python check.py`. What you need:
   - `orden` is a dictionary: `orden["para"]` gives the addressee.
   - Times are written like `2026-12-10 09:30`, always with the same length. That’s why they can be compared as text with `<` and `>`: alphabetical order is also order in time. The order is good up to and including the minute in `vence` (expires).
   - `numero in lista` says whether it’s there, and `lista.append(numero)` adds it.
   - The answers have to be exactly `"destino"` (addressee), `"vencida"` (expired) and `"repetida"` (repeated).
3. When it says “Todo coincide” (everything matches), write down **a case your agent accepts that would still be a problem**. What data or what check would it take to stop it?
4. `usadas` (used) lives in the program’s memory. Which orders would pass again if the agent restarts? Until when?

`bash check.sh` does the same as `python check.py`.

Without installing: read `agente.py` and **output D**. Write the three steps on paper, follow the four marked orders with your finger and say what your version returns for each. Points 3 and 4 are answered the same way.

**To pick up later:** save your `agente.py` and both answers. When you finish the class, delete the `trabajo` folder: it holds the test keys and the virtual environment.

## 6. Saturday’s sheet music (30 min)

On paper and with **no help**. Fictional case.

An amateur orchestra has an agent that prints the sheet music and hands it out. Renata, who looks after the music archive, reviews each piece and signs an approval. All the times are from November 2026.

| | Record |
| --- | --- |
| A | The approval says: `{"aprobacion": 18, "para": "impresor", "archivo": "obertura.pdf", "copias": 60, "vence": "2026-11-20 18:00"}` (approval, for, file, copies, expires; `impresor` is the printing agent) |
| B | The approval’s signature passes with the `renata` key on the agent’s list, for the “approvals” use. The director keeps the list on another machine, and it hasn’t changed since March |
| C | Renata reviewed `obertura.pdf` and signed on Tuesday 17 at 10:00. She kept a copy of what she reviewed |
| D | `obertura.pdf` is in a folder where the four arrangers can write. Someone replaced it on Wednesday 18 at 21:10. Who did it wasn’t recorded |
| E | The agent printed the 60 copies on Thursday 19 at 9:00. It’s the first and only time it used approval 18 |
| F | The copies have twelve bars that aren’t in the copy Renata kept |

This is the report going around:

1. “Someone else has Renata’s private key.”
2. “The signature verification went wrong: it should have noticed the change.”
3. “What was printed isn’t what Renata reviewed.”
4. “Renata approved the twelve bars, because the approval was still in force on Thursday.”
5. “If approvals expire in an hour, the problem is solved.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any of them contradicts it, **unsupported** if none shows it or contradicts it;
- the cause, in one sentence;
- one change in what Renata signs and another in what the agent does, so that this gets noticed;
- what you’d check to know that the fix works, with one case that has to pass and one that doesn’t;
- what you can’t know from these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and cryptography 51.0.1.

**Output A.** `primera_firma.py`, as supplied. The first line gives the size of the order and of the signature; the fourth says whether the two signatures of the same order are equal:

```text
La orden mide 39 bytes. La firma mide 3309
PASA     Abrir la compuerta 3 durante 40 minutos
NO PASA  Abrir la compuerta 3 durante 90 minutos
Firmo otra vez la misma orden. Las dos firmas son iguales: False
PASA     Abrir la compuerta 3 durante 40 minutos
```

With the change in point 8, the third line:

```text
NO PASA  Abrir la Compuerta 3 durante 40 minutos
```

**Output B.** `seis_casos.py`, without the first line, which shows the signed text. First with the list, then with `--usar-adjunta` and then with `--sin-irene`:

```text
1 intacta        la firma PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma NO PASA
5 otro uso       la firma NO PASA
6 repetida       la firma PASA
```

```text
1 intacta        la firma PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma PASA
5 otro uso       la firma NO PASA
6 repetida       la firma PASA
```

```text
1 intacta        la firma NO PASA
2 alterada       la firma NO PASA
3 otra clave     la firma NO PASA
4 clave adjunta  la firma NO PASA
5 otro uso       la firma NO PASA
6 repetida       la firma NO PASA
```

With the line from point 7, at the end of the first one:

```text
7 un espacio     la firma NO PASA
```

**Output C.** `mac_o_firma.py`. In order: the agent makes up an order and calculates its MAC; the public key can verify; the public key can sign; the agent makes up an order and signs it with a key of its own:

```text
Con un MAC
  el agente inventa una orden y le calcula el MAC: PASA
Con una firma
  la clave pública sabe comprobar: True
  la clave pública sabe firmar: False
  el agente inventa una orden y la firma con una clave propia: NO PASA
```

**Output D.** `check.py`, with `agente.py` as supplied:

```text
bien     una orden nueva de Irene
REVISAR  la misma orden, que Irene firmó otra vez. Tu agente devolvió: acepta
bien     una orden inventada, con una clave que no está en la lista
bien     la orden verdadera que lleva ese mismo número
bien     una orden de Bruno
bien     una orden de Bruno que dice ser de Irene
REVISAR  una orden para otro agente. Tu agente devolvió: acepta
bien     un simulacro
REVISAR  una orden vencida hace una hora. Tu agente devolvió: acepta
REVISAR  una orden vencida ayer, a la tarde. Tu agente devolvió: acepta
bien     una orden que vence mañana a la mañana
Casos para revisar: 4 de 11
```

`bien` is “fine”, and `Tu agente devolvió: acepta` is “Your agent returned: accept”. The eleven cases, in order: a new order from Irene; the same order, which Irene signed again; a made-up order, with a key that isn’t on the list; the real order carrying that same number; an order from Bruno; an order from Bruno that claims to be from Irene; an order for another agent; a drill; an order that expired an hour ago; an order that expired yesterday afternoon; an order that expires tomorrow morning.

> **Source:** the two optional readings in part 2 are [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST, public domain in the United States, and [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). ML-DSA’s date, from [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf). `sign`, `verify` and the context, from the [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/) documentation. The virtual environment, from the [venv](https://docs.python.org/3/library/venv.html) documentation, and the MAC, from the [hmac](https://docs.python.org/3/library/hmac.html) one, both from Python. The last three are only linked. The lab and the cases are our own.
