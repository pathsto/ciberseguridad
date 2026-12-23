---
original: 90f5757a4905
---
# The inventory and the records

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3: that’s where the inventory ends and the program begins.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** for parts 4 and 5 and note it down:

- **With Python:** on Linux, macOS or Windows, with Python 3.9.2 or later.
- **Without installing anything:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction.

The programs’ names, texts and output are in Spanish. `ficha` is “record”, `firma` is “signature”, `PASA` is “passes”, `NO PASA` is “doesn’t pass” and `acepta` is “accept”.

## 1. Have the dates changed? (35 min)

Four terms to keep in mind: *deprecated*, *disallowed*, *key establishment*, which is agreeing on keys, and *downgrade attack*.

1. **Start with what may have changed.** Read [NIST’s statement of December 3, 2026](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), which takes up half a page. Which two things does it ask for? What does it announce? Does it give any dates?
2. Open the [news of NIST’s post-quantum project](https://csrc.nist.gov/projects/post-quantum-cryptography/news) and look for a timeline later than that day. On December 23, 2026, the latest on the timeline was IR 8547, of October 27. Note down the date on which you looked and what you found.

   If there’s a new one, use it: write down the new dates and, in the rule, change 2030 to the first year in which it deprecates. If it varies by algorithm, use each line’s own year. The solution uses 2030; where it doesn’t match, explain why. If the page doesn’t open, note that down and carry on with 2030.
3. Open [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf). Read the four definitions on page 14 (21 in the PDF viewer) and tables 2 and 4 with the text around them, pages 15 to 17 (22 to 24 in the viewer). Answer:
   - Who decides whether a deprecated algorithm carries on being used?
   - P-384 and 4096-bit RSA are bigger than P-256 and 2048-bit RSA. Do they have other dates? Look at the *Parameters* column.
   - Are there systems with earlier deadlines than those in the tables? Which ones?
   - Does AES appear in table 2 or in table 4?
4. Open [NIST’s CSWP 39](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf) and read the first two paragraphs of §3.2.3, pages 11 and 12 (16 and 17 in the viewer). A *cipher suite* is the set of algorithms chosen for a connection. What has to be protected besides the data? What does an attacker achieve if it isn’t protected?

**To pick up later:** save the answers and the date on which you looked.

## 2. The inventory (40 min)

**Fictional case.** Today is December 23, 2026. Besides the coordinates archive, which you’ve already seen solved, the team gathered these uses. Delfina looks after the data; Ramiro, the camp; Ona, the website. The field season starts in February.

| | What it is | What’s known |
| --- | --- | --- |
| A | Connection from the camp to the base | Every night it sends the day’s coordinates. The key is agreed with X25519 and the data goes with AES-256-GCM. Ramiro runs it |
| B | Backup disk | The coordinates, encrypted with AES-256-GCM. The key is on a piece of paper, in the base’s safe, and never travels. Delfina looks after it |
| C | Records of the finds | They’re signed with Ed25519 and are public. Twenty years from now someone will want to verify them. They’re Delfina’s |
| D | Visit bookings, on the website | The key is agreed with `X25519MLKEM768`. Bookings are deleted after 30 days. It’s Ona’s |
| E | Updates to the tablets’ program | They’re signed with ECDSA P-256. The key to verify them is burned into each tablet and can only be changed with a cable, at the base. Ramiro looks after them |
| F | Logistics messages | Shifts and shopping. The key is agreed with ECDH P-256. They stop mattering when the field season ends, in April 2027. They’re Ramiro’s |
| G | Humidity station | Each reading carries an HMAC-MD5. It’s old equipment, and they won’t buy another one like it. Ramiro watches it |
| H | 3D scans | Next to each one its SHA-256 is saved, to notice whether it was damaged when copied. They’re Delfina’s |
| I | Photo tablet | “It encrypts the photos, which show the exact place of each find, before sending them.” Nobody knows with what. Ramiro uses it |

1. Apply the rule from reading 1 to each line. Write the **decision** (replace now, plan, note and leave, or find out) and **the fact that decides it**.
2. Give whatever is replaced or planned a **date** and an **owner**. You choose the date; explain what it depends on.
3. Two lines use AES-256 with the same coordinates and don’t end up the same. Which are they and what separates them?
4. For what’s replaced now, write what the change does **not** fix.
5. For what’s noted and left, write when you’d look at it again.

**To pick up later:** save your table.

## 3. Who says it (25 min)

1. Read these four parts and nothing else:
   - action 1 of the [NSA advisory](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf), on page 1: it’s a copy published by a hospital association;
   - the three points of the summary, at the start of [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), by Filippo Valsorda;
   - the first three paragraphs of “Stage 2” in [OWASP’s post-quantum guide](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html);
   - the [joint statement from Anthropic and OpenAI](https://www.anthropic.com/news/joint-statement-cryptography), of December 5.
2. Classify each sentence by what the source it names does: it **states** it, **infers** it, **recommends** it or **doesn’t say it**. Copy the words that show it.
   1. “NIST is going to publish a more aggressive timeline”, according to NIST.
   2. “The P-256 curve is broken”, according to the NSA.
   3. “256-bit elliptic curves are broken or quite a bit weaker than was thought”, according to Valsorda.
   4. “P-256 has to be retired now”, according to OWASP.
   5. “We found weaknesses in some of the cryptography that protects the internet”, according to Anthropic and OpenAI.
   6. “The weakness is in 256-bit elliptic curves”, according to Anthropic and OpenAI.
3. Go back to your inventory. On the lines that use P-256, Ed25519 or X25519 on its own, add **who asks for a shorter deadline** and **whom it binds**. Would you bring any date forward?
4. Write two sentences for the team about P-256: one with what’s known and another with what isn’t. They should neither alarm nor reassure more than they ought to.

**The first part ends here. To pick up later:** save the complete inventory and the two sentences.

## 4. The receiver decides (30 min)

It’s line C’s turn. The team has already chosen version 2 of the records’ format, which signs with ML-DSA-65.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the **terminal**, the window where commands are typed (on Windows, PowerShell), and go into the folder: type `cd`, a space and the path to `tramos/criptografia/labs/14-algoritmos-que-envejecen`.
2. Create a **virtual environment**, a folder with its own Python, activate it and install the library there. One command per line. On Linux and macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   On Windows:

   ```powershell
   py -m venv trabajo\entorno
   trabajo\entorno\Scripts\Activate.ps1
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   If something fails, look at “If something fails” in the lab’s README. If it isn’t working after 10 minutes, switch to the route without installing.
3. Run `python crear_fichas.py`. It creates the test keys and five records in version 1. They’re **JSON** files: text with names and values, like a dictionary. Open one with a text editor, in `trabajo/archivo-v1`, and look for the three pieces of data it has.
4. Open `recibir.py` (“receive”) and read it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `from formato import …` | Brings in functions that are in `formato.py`, in the same folder |
   | `{1, 2}` | A **set**: values with no order and no repeats |
   | `3 in {1, 2}` and `3 not in {1, 2}` | They ask whether 3 is there or isn’t: `False` and `True` |
   | `firma_pasa(ficha, publicas)` | Verifies the signature with the algorithm of the version the record says |
   | `dict(falsa, version=2)` | A copy of the record, with the version changed |

   `permitidas` is the set of allowed versions. The six messages are: 1, a new record in version 2; 2, one from the old tablet, in version 1; 3, a false one, in version 1; 4, the false one labelled version 2; 5, the new one labelled version 1; 6, the new one labelled version 3. Message 3 is an **insecure demonstration**: we pretend that an outsider can already forge version 1 signatures, and the test key is used to show it.
5. **The prediction.** `recibir` is missing a step: today it verifies the signature and nothing else. For each of the six messages, write whether it accepts it. Run `python recibir.py` and compare. When it rejects, it says why: `firma` or `version`.
6. Predict what changes if only version 2 is allowed, with the program as it is. Run `python recibir.py --solo-2` (“only 2”). Why does it give that?
7. Write step 1 in `recibir.py`: if the record’s version isn’t in `permitidas`, return `"version"`. It’s two lines. Predict the six results with both lists and run both commands.
8. Messages 2 and 3 always get the same answer. Could the program accept one and reject the other by looking only at the signature? What’s lost on the day version 1 is removed, and what has to be done first?

Without installing: **output A**. Write step 1 on paper and follow with your finger what it returns for each message.

**To pick up later:** save `recibir.py` and your answers. Each time you open a new terminal, repeat the `cd` and the command that activates the environment.

## 5. Moving the old archive (25 min)

1. Read `convertir.py` (“convert”). It reads each record in `trabajo/archivo-v1`, passes it through the `convertir` function and saves the result in `trabajo/archivo-v2`. It doesn’t touch the originals. `None` is the value Python uses to say “nothing”.
2. **The prediction.** One of the five records was changed after it was signed. With the program as it is, what will version 1 of that record say? And version 2? Run `python convertir.py`.
3. Explain what happened to that record. What would someone who looks only at the new archive see?
4. Write step 1 of `convertir`: if the record’s signature doesn’t pass, return `None`. Predict and run it again.
5. Run `python check.py`, which tests your two programs with new records. It has to end with “Todo coincide” (everything matches). If it marks a case with `REVISAR` (“review”), read which one it is, explain why your program gives that answer and fix it.
6. What would you do with the record that wasn’t converted?
7. The program trusts that a version 1 signature that passes is good. Until when can this conversion be done? If it were done later, what other evidence would be needed?

`bash check.sh` does the same as `python check.py`.

Without installing: **output B**. Write step 1 on paper; points 3, 6 and 7 are answered the same way.

**To pick up later:** save `convertir.py` and your answers. When you finish the class, delete the `trabajo` folder: it has the test keys and the virtual environment.

## 6. The perfumery’s formulas (30 min)

On paper and with **no help**. Fictional case. Today is December 23, 2026.

A small perfumery in Mendoza sends its formulas to a laboratory that makes the blends. Violeta runs the systems. No law or contract requires them to follow United States standards.

| | Record |
| --- | --- |
| A | The formulas have to stay secret at least until 2040. Each file is encrypted with AES-256-GCM. In **version 1**, its key travels with it, encrypted with 4096-bit RSA |
| B | In **version 2**, each file’s key is protected with ML-KEM-768 combined with X25519. The data stays with AES-256-GCM |
| C | On December 1 Violeta updated the program on the office computer. It wasn’t installed on the workshop laptop: the log for December 20 says “version 1” |
| D | The laboratory’s log, from December 1 to 20: 14 formulas in version 2 and 3 in version 1. It accepted all 17. The three came from the workshop laptop |
| E | In the laboratory’s program, the allowed versions are `{1, 2}` |
| F | The orders for bottles aren’t secret. They’re signed with ECDSA P-256, and each one is verified on the day it arrives |
| G | The storeroom’s temperature sensors are old. They protect their readings with HMAC-MD5 |

This is the report going around:

1. “4096-bit RSA is twice the usual size: that’s why, according to the rule, the version 1 formulas can wait.”
2. “Since December 1, every formula travels in version 2.”
3. “Someone kept a copy of the three formulas that went out in version 1.”
4. “If the laboratory removes the 1 from its list, the next formula the laptop sends will no longer travel protected with RSA.”
5. “According to the rule, the sensors’ readings are noted and left.”
6. “NIST obliges the perfumery to drop P-256 in its orders after 2035.”

Hand in:

- a verdict on each point and which record it rests on: **correct** if the records or the rule support it, **wrong** if they contradict it, **unsupported** if nothing shows it or contradicts it;
- the first thing that has to be changed, where, and why there;
- the order of the steps until version 1 is closed;
- what you’d check to know it’s closed, with one case that has to pass and one that doesn’t;
- what you can’t know from these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and cryptography 51.0.1.

**Output A.** `recibir.py` as supplied. First with no options and then with `--solo-2`. The first line gives the allowed versions, and the six messages are in the order of part 4:

```text
Versiones permitidas: [1, 2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   firma
```

```text
Versiones permitidas: [2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   firma
```

With step 1 written, in the same order:

```text
Versiones permitidas: [1, 2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma
6 la nueva, marcada como versión 3   version
```

```text
Versiones permitidas: [2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   version
3 falsa, en versión 1                version
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   version
6 la nueva, marcada como versión 3   version
```

**Output B.** `convertir.py` as supplied and, after that, with step 1 written. `no se convirtió` is “it wasn’t converted”:

```text
ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  versión 2: PASA
ficha-5.json  versión 1: PASA     versión 2: PASA
```

```text
ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  no se convirtió
ficha-5.json  versión 1: PASA     versión 2: PASA
```

> **Source:** the readings in part 1 are the [statement of December 3](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) and [CSWP 39-upd1](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf), by NIST, public domain in the United States. Those in part 3 are the NSA’s advisory PP-26-4956, public domain in the United States; [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), by Filippo Valsorda, and the [joint statement](https://www.anthropic.com/news/joint-statement-cryptography) from Anthropic and OpenAI, which are only linked; and [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Ed25519 and ML-DSA are used with the [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/) library. The inventory, the records’ format and the cases are our own.
