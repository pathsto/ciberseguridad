---
original: 8710be1af9c4
---
# The jigsaw workshop

The practice adds up to 160 minutes in six parts. You can stop at the end of any of them. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the readings of the whole stage, the lab's README and the linked pages. It's for looking up how something is used, not for being given the diagnosis. Part 6 is **without help**. Everything is free and needs no account.

**Before running something**, write what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and write it down:

- **With the library installed:** Linux, Mac or Windows, with Python 3.9.2 or later. You do everything.
- **Without installing:** you read the program, write the table and the fixes on paper and compare with the saved outputs at the end. Next to each result write “read,” not “ran.”

Don't open the saved outputs before writing your prediction. The workshop, the people and the keys are made up. `canal.py` has flaws on purpose: **don't use it to protect anything**.

**If something fails in a way the instructions don't announce, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the [lab's README](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/16-repaso-integrador/README.en.md).

## 1. Reread and install (30 min)

**The reading (15 min).** Open NIST's [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) and read §4.5, “Symmetric vs. Asymmetric Cryptography.” It's a page and a half, on pages 40 and 41 of the document. *Symmetric-key* is a single secret key; *asymmetric-key* or *public-key*, a pair; *key establishment*, both parties ending up with the same key.

1. What advantage does each family have?
2. In which three situations does it say a secret key alone is enough?
3. The text is from March 2020. It says the “currently approved” public-key algorithms won't give adequate protection in a post-quantum world. Is that still true of **all** the ones that have a NIST standard today? Answer with what you saw in classes 9, 11 and 14.

For question 3, look at the date of the timeline too. [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), from October 2026, deprecates pre-quantum public-key cryptography after 2030 and disallows it in NIST standards after 2035. On December 3, 2026, NIST [announced](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) a more aggressive timeline. When this class was written, on December 23, we didn't find that it had been published. If it's out by the time you read this, the new one applies: write down the date you looked.

If a page doesn't open, answer with the class readings and note that you didn't check it.

**The installation (15 min).** The **terminal** is the program where you type commands: Terminal on Linux and on a Mac, PowerShell on Windows. Type a command, press Enter and wait for it to finish.

1. Get the lab and go into its folder. `git clone` downloads the repository and `cd` goes into a folder:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/16-repaso-integrador
   ```

   Without `git`, download the [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), unzip it and use `cd` to go into that same folder. If you already had the repository from another class and this folder isn't there, run `git pull` inside it.
2. Create a **virtual environment**, a folder with its own Python, and install the `cryptography` **library** there, code that others wrote and that your program can use:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   The last one shows the version: write it down. On Windows, the first one is `py -m venv .venv`, and from there on always type `.venv\Scripts\python` instead of `.venv/bin/python`.
3. Prepare your copy, only once. `cp -r` copies a folder with everything inside it:

   ```sh
   cp -r entrega trabajo
   ```

**To pick up later:** keep your answers and the version.

## 2. Read the channel (30 min)

Fictional case. A workshop cuts wooden jigsaw puzzles. Each design is secret until it goes on sale: if someone knows the theme earlier, they copy it. Nélida approves the jobs at the office. An agent, `sierra-1` (“saw 1”), runs the cutting machine. Between the two there's a shared folder where outsiders write too: the people who bring the wood and the ones who make the boxes.

This has to be true:

- **A.** Only the workshop and the saw read the pattern and the title.
- **B.** The saw cuts only what Nélida approved with her current key. `nelida-1` is retired: `nelida-2` replaced it.
- **C.** It cuts **that** pattern, once, if the order is for it and hasn't expired. An order is valid until the day in `vence`, that day included.

The program that does this is `trabajo/canal.py`. An assistant wrote it, and its message said: “I tested a delivery end to end and the saw received the correct pattern.” That's true.

1. Look at a delivery. Predict which fields can be read:

   ```sh
   .venv/bin/python ensayar.py --ver
   ```

   The fields are `texto` (text), `firma` (signature), `clave` (key), `publica` (public), `vence` (expires), `titulo` (title), `cifrado` (encrypted) and `sha256`. In the text, `numero` is the number and `para`, who it's for.

2. Open `trabajo/canal.py` with a text editor. `preparar` (prepare) runs in the workshop and `recibir` (receive), in the saw. This is what you may not remember:

   | In the program | What it does |
   | --- | --- |
   | `from comun import …` | Brings in functions from `comun.py`, which are already right. You don't need to change them |
   | `cifrar` and `descifrar` | Encrypt and decrypt: HPKE, with the saw's public key and its private key |
   | `firmar` and `firma_pasa` | Sign, and “the signature passes”: ML-DSA. `firma_pasa` takes the text, the signature and the public key |
   | `huella` | Fingerprint: the SHA-256 of a text |
   | `json.dumps` and `json.loads` | Turn a dictionary into text, and that text into a dictionary |
   | `raise Rechazo("vencida")` | Stops there and gives the reason. `Rechazo` is rejection |
   | `lista` | A dictionary: for each key name, another one with `"publica"` and `"estado"` (status), which is `"vigente"` (current) or `"retirada"` (retired) |

   `pedido` is the job, `molde` the pattern, `privada` private, `usados` the numbers already used and `hoy` today.

3. Make the table from reading 2 with one row for each of the delivery's **eight** fields:

   | Field | Who can change it? | What is it checked against? | Who can read it? |
   | --- | --- | --- | --- |

4. With that table, look for the flaws. There's **more than one**, and we don't tell you how many. For each one write which promise it breaks, A, B or C, and what an outsider would do to take advantage of it.
5. Write down two of the program's decisions that are **good** and what each one prevents.

Spend about 20 minutes on points 3 to 5. If you get stuck, go on: part 3 will show you what you missed.

**To pick up later:** keep both tables.

## 3. The table, before running it (25 min)

Open `trabajo/tabla.txt`. It has eleven rows. Each one is a case the saw receives, except the last:

| Row | What happens |
| --- | --- |
| `intacto` | Untouched: the delivery just as it left the workshop |
| `byte` | Someone changed one byte of the encrypted file |
| `destino` | Destination: the order is for `sierra-2` |
| `ajena` | Someone else's: an outsider signed, with a key of their own, and put the name `nelida-2` |
| `retirada` | Retired: the key `nelida-1` signed |
| `cambiado` | Swapped: the order is genuine. The encrypted file is another one, made by an outsider with the saw's public key |
| `vencida` | Expired: the order expired yesterday. `nelida-2` signed it that way |
| `fecha` | Date: the same expired order, and someone changed its date along the way |
| `repetida` | Repeated: the same delivery, a second time |
| `muestra` | Sample: `nelida-2` signed, but to cut a sample in cardboard, which is another use |
| `titulo` | Can the title be read in the folder, without any key? |

In `byte` and in `cambiado`, that person also recomputes the `sha256` field: that takes no key.

1. Fill in the table with what **has to happen in a well-made channel**, not with what you think this one does. The first ten take `acepta` (accepts) or the reason for the rejection: `archivo`, `clave`, `firma`, `destino`, `vencida`, `repetida` or `no abre`. The last one takes `se lee` (it can be read) or `no se lee` (it can't). Write the words in Spanish, just like that. These are the reasons that need explaining:

   | Reason | It means |
   | --- | --- |
   | `clave` | That key name doesn't authorize orders today |
   | `firma` | The signature doesn't pass with the key that corresponds |
   | `archivo` | The encrypted file isn't the one the order says |
   | `no abre` | “Doesn't open”: the authenticated encryption rejected it |

2. Separately, on paper, mark which rows you think **this** program will get wrong. Use your field table.
3. Run the table. The program won't let you start if a row is missing:

   ```sh
   .venv/bin/python ensayar.py
   ```

   It answers `igual` (same), `MOTIVO` (it rejected for another reason) or `DISTINTO` (different). `escribiste` is what you wrote and `dio`, what it gave.

4. For each `DISTINTO`: which line of `canal.py` explains it? Was it on your list?
5. If there's any `MOTIVO`, the saw rejected for something else. Decide whether it's a flaw or whether it changes when you fix another one. Don't touch the table yet.
6. Is there a flaw on your list that doesn't show in any row? Write the row that would show it, with its control.

Without installing: write the table on paper and compare it with **outputs A**.

**To pick up later:** keep `tabla.txt`, your list and the output.

## 4. Fix without adding pieces (35 min)

The rule for this part: **no new key, no new algorithm**. Everything is fixed by using, moving or removing what's already there.

1. Before touching the program, write a plan: for each flaw, whether you'll **use**, **move** or **remove**, and which rows will change.
2. Fix one at a time. After each one, predict and run `ensayar.py`. If a row that was right changes, stop and find out why.

   The first one is half solved. The program checks that the name is on the list, and then verifies with the key that came in the message. The one to use is on the list:

   ```python
   ficha = lista.get(envio["clave"])
   if ficha is None:
       raise Rechazo("clave")
   if not firma_pasa(envio["texto"], envio["firma"], …):
       raise Rechazo("firma")
   ```

   `lista.get(…)` returns what there is for that name, or `None` if it isn't there. `ficha` is that entry.
3. The others are yours. Don't change the names of the functions, what they receive or the delivery's fields `texto`, `firma`, `clave` and `cifrado`. You can move or remove the other fields. `recibir` has to go on returning a dictionary with `titulo` and `molde`.
4. When there's no `DISTINTO` left, look at which fields the delivery carries with `ensayar.py --ver`. Does any of them no longer check anything? Remove it and run the table again.
5. If a `MOTIVO` is left, decide: do you correct the program or the table? Write why.
6. Run the checker. It tests your channel with new deliveries, including cases that aren't in the table. First, write down what you expect:

   ```sh
   .venv/bin/python comprobar.py
   ```

   If it says `REVISAR` (check this), the text names the case. It doesn't tell you how to fix it. `bien` means it's fine.

If `KeyError` appears, the program is looking for a field that is no longer in that place. If `NameError` appears, there's a misspelled name.

Without installing: write the changes on paper and follow **outputs B**, which show which rows change with each one.

**To pick up later:** keep `canal.py` and the output.

## 5. What's redundant and what's missing (20 min)

The assistant sees your fixed channel and proposes six additions. For each one decide: **needed**, **not needed** or **it depends**, and on what. Name the row of the table it would improve. If there isn't one, ask yourself whether a row is missing or the piece is redundant.

1. “Let's add an HMAC with a key shared between the office and the saw.”
2. “Let's save the numbers already cut in a file.”
3. “Let's issue a certificate for Nélida's key.”
4. “Let's encrypt twice, in case one of the algorithms fails.”
5. “Let's make a second copy of the saw's private key, and keep it at the office.”
6. “Let's encrypt the order too, so nobody can read it in the folder.”

For number 2, predict and run:

```sh
.venv/bin/python ensayar.py --reiniciar
```

It repeats a delivery after restarting the saw. The first line is the first time and the second one, after the restart. What does it show, if your table says the `repetida` row is fine?

Finish with a list of **four things your fixed channel doesn't protect**. For each one, who would have to deal with it.

**To pick up later:** keep the six decisions and the list.

## 6. Rehearse your project (20 min)

**Without help.** The stage project goes the other way round. It's the agent that encrypts backups it can't open and signs a record. To restore, the organization opens the backup and sends it the data with a signed order, which carries the hash of that data.

1. Write the test table for **your** project. For each of these six rows, fill in the control, the single change, the result and the reason:
   - one byte changed in the backup;
   - a backup encrypted for another recipient;
   - an order signed with a retired key;
   - a repeated order;
   - an expired order;
   - an order signed for another use.
2. When setting up a case it's easy to change two things without meaning to, and for another check to stop it. Choose two rows where that could happen to you and say how you avoid it.
3. Add **two rows** that aren't on that list and that your project needs. Say which requirement they test.
4. In the workshop's channel, if the saw's private key is lost, no design is lost. Does the same happen in your project with the organization's private key? What changes in your key inventory?

Keep this table: it's the one you'll run in the project.

## Saved outputs for the route without installing

These are real outputs from this lab, run on December 23, 2026 on macOS, with Python 3.12.8 and cryptography 51.0.1.

**The delivery.** `ensayar.py --ver`, part 2. The program adds the ellipses:

```text
texto    {"numero": 31, "para": "sierra-1"}
firma    0006268e896f210551d04e49…
clave    nelida-2
publica  3a103041f2dda49f441dbb58…
vence    2027-03-12
titulo   Medusa de 900 piezas
cifrado  b114d55966dff9528f7a4d95…
sha256   08dd13c55a86f356ce384071dc6436906ba3b336cb8c07ab04b800cb88b5ebdc
```

**Outputs A.** The unfixed channel against the solution's table. Don't look before writing yours. The last column describes each row, as in the table in part 3; the last line counts the rows that are the same, the ones that reject for another reason and the ones that differ:

```text
igual     intacto   acepta                                     el envío tal como salió del taller
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
igual     destino   destino                                    la orden es para sierra-2
DISTINTO  ajena     escribiste: firma; dio: acepta             firmó alguien de afuera y puso el nombre nelida-2
DISTINTO  retirada  escribiste: clave; dio: acepta             firmó la clave nelida-1, que está retirada
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
igual     vencida   vencida                                    la orden venció ayer
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
igual     repetida  repetida                                   el mismo envío, por segunda vez
igual     muestra   firma                                      firmó nelida-2, pero para una muestra en cartón
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 5. Rechaza por otro motivo: 1. Distintas: 5.
```

**Outputs B.** The rows that don't come out the same after each of the solution's fixes. Don't look before writing your plan. The fixes are, in order: the key comes from the list; the key's status is checked; the file's fingerprint moves inside what is signed; the expiry date moves inside what is signed; the title moves inside what is encrypted; the fields that check nothing are removed:

```text
1. La clave sale de la lista:
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
DISTINTO  retirada  escribiste: clave; dio: acepta             firmó la clave nelida-1, que está retirada
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 6. Rechaza por otro motivo: 1. Distintas: 4.

2. Se mira el estado de la clave:
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 7. Rechaza por otro motivo: 1. Distintas: 3.

3. La huella del archivo pasa adentro de lo firmado:
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 9. Rechaza por otro motivo: 0. Distintas: 2.

4. La fecha de vencimiento pasa adentro de lo firmado:
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 10. Rechaza por otro motivo: 0. Distintas: 1.

5. El título pasa adentro de lo cifrado:
Iguales: 11. Rechaza por otro motivo: 0. Distintas: 0.

6. Se sacan los campos que no comprueban nada:
Iguales: 11. Rechaza por otro motivo: 0. Distintas: 0.
```

**Output for part 5**, with the fixed channel:

```text
El envío, por primera vez: acepta
El mismo, después de reiniciar la sierra: acepta
```

> **Source:** the reading is §4.5 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST. The dates, from §4 of [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), by Dustin Moody and colleagues, NIST, and from the [statement of December 3, 2026](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): all three are in the public domain in the United States, and we looked at them on December 23, 2026. HPKE and ML-DSA, in the cryptography documentation on [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/) and [ML-DSA](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/), link only. The case, the program and the table are our own.
