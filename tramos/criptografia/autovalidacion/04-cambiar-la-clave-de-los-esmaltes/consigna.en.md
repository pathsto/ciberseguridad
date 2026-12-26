---
original: 2f0e42a20428
---

# Challenge 4 · Change an exposed key and an old algorithm without losing the data

It covers classes 13 to 15 and is solved with what you have seen up to class 15.

**The whole challenge uses classes to go deeper:** 13, 14 and 15. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

A tile workshop lost a drive with one of its keys on it. While it is at it, it wants to leave behind an algorithm that is ageing. You decide what was exposed and which algorithms are changed, fix the program that makes the change and write the tests that show it loses nothing. You validate your work with an agent or with the solution for comparing. There is no need to wait for anyone.

- **Help allowed: documentation.** The readings of the classes and [OWASP’s guide to key management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html) are fine. The assistant only comes in to validate.
- **Where it is done.** On your computer, with Python 3.9 or later. Nothing else is installed. If you cannot run it, follow the program on paper and write “read” instead of “run”.
- **How long it takes.** About two and a half hours. This is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It does not block anything.** You can go on with class 16 or with another stage even if you have not finished it.

## The case

Fictional case. The workshop keeps its glaze recipes, which are secret, in a folder: the **store** (`deposito`). Each recipe has a **record** (`ficha`) with three things:

- the **box** (`caja`): the text, encrypted with AES-256-GCM and with a **data key** of its own;
- the **envelope** (`sobre`): that data key, encrypted for a **master**;
- the name of the master.

Each master is a key pair. Envelopes are made with the public one; they are opened with the private one. There are two, `m1` and `m2`, and both are RSA-2048. The private ones are kept apart, in the **keyring** (`llavero`).

**On Monday 1 November 2027 someone took an external drive from a car.** Today is Wednesday 3. There were three things on the drive, not encrypted:

- a copy of the store, made on Sunday 31 October;
- the private key of `m1`. That of `m2` was not there;
- the log of an agent that helps in the workshop. One line had the data key of `ambar` written in it.

The five recipes, today:

| Recipe | Master | Saved | How it is today |
| --- | --- | --- | --- |
| `cobalto` | `m1` | in March | It opens |
| `ambar` | `m2` | in March | It opens |
| `celadon` | `m2` | in April | It opens |
| `musgo` | `m1` | on Tuesday 2 November | It opens |
| `perla` | `m1` | in May | The envelope is damaged and does not open. At the office there is another copy from Sunday, and it is healthy there |

None of them changed after being saved. No one from outside touched the workshop’s folder or the office.

## The files

- [`cambiar.py`](cambiar.py): the program that saves, opens and changes the master.
- [`simulador.py`](simulador.py): it stands in for a library, so that you do not have to install one. **It does not encrypt:** it notes which key each thing was closed with and refuses to open it with another. It is for testing the order of the steps, not for protecting data.
- [`pruebas.py`](pruebas.py): for your tests. It comes with one written.
- [`biblioteca.py`](biblioteca.py), **optional**: the same as the simulator, with the `cryptography` library, version 48.0.1 or later.

Download the first three into the same folder, open the terminal there and run `python3 pruebas.py`. On Windows, `py pruebas.py`. It has to say `pasa`, which means it passes.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `deposito`, `ficha` | the store, the record of one recipe |
| `caja` | box: the encrypted text |
| `sobre` | envelope: the encrypted data key |
| `maestra`, `llavero` | master, keyring |
| `clave`, `nueva_clave` | data key, a new data key |
| `cifrar`, `descifrar` | encrypt, decrypt a box |
| `envolver`, `desenvolver` | make an envelope, open an envelope |
| `guardar`, `abrir`, `cambiar` | save, open, change |
| `nueva`, `expuestas` | the new master’s name, the exposed recipes |
| `etiqueta`, `NoAbre` | label, “it does not open” |

## What to do

**1. What was exposed.** For each recipe answer two things:

- with what was on the drive, can someone read it today? Say by which steps, or what they are missing;
- what do you do with it: is a new envelope enough, or does it also need a new data key and a new box? For `perla`, say as well how you recover it.

Then write:

- **the order** of what you do, from today until you delete `m1`, and what has to be true before you delete it;
- **what can no longer be fixed,** whatever you do in the folder.

**2. Which algorithms are changed.** The workshop noted down seven uses:

| Use | What it protects | Until when |
| --- | --- | --- |
| A. RSA-2048 encrypts each recipe’s data key | That they cannot be read | 2050 |
| B. AES-256-GCM encrypts each recipe’s text | That they cannot be read | 2050 |
| C. ECDSA P-256 signs the colour catalogue, which is public | That people know it is the workshop’s | One year |
| D. X25519MLKEM768 agrees the key with which the recipes travel to the other site | That they cannot be read | 2050 |
| E. X25519 agrees the key with which the visitors’ bookings travel | That they cannot be read | One month |
| F. HMAC-SHA-256 tags the clay orders | That it shows if someone changes them | Two months |
| G. The new kiln sends each recipe to its manufacturer. The leaflet says “encrypted connection” and nothing else | That they cannot be read | 2050 |

Decide each one with the rule from [class 14](../../clases/14-algoritmos-que-envejecen/lectura-1.en.md), and write the fact that decides it:

1. If it is pre-quantum public key and protects something that must stay secret after 2030: **replace now**.
2. If it is pre-quantum public key, for anything else: **plan**.
3. If it is something else: **note it and leave it**.

If a fact is missing to answer, **find it out**.

Then answer:

- Someone at the workshop says: “The recipes are under AES-256. There is no hurry with the envelopes”. What are they failing to see?
- When all the envelopes in the store are with the new master, what happens with the envelopes on the stolen drive?

**3. The fixed program.** The new master, `m3`, is version 2: it combines ML-KEM-768 with X25519. `cambiar(deposito, llavero, nueva, expuestas)` has to meet this:

1. Every recipe that opened still opens, with the same text.
2. Each recipe that moves over ends up with the new master: the record names it, and the old ones no longer open its envelope.
3. The ones in `expuestas` get a new data key. The old data key no longer opens their box.
4. If a recipe cannot be opened, its record stays **as it was**, its name comes back in the list and the rest move over all the same. It counts as not opening if the envelope is damaged, if the box is damaged or if its master is not in the keyring.
5. An old master is taken off the keyring when no record names it, and only then.
6. If the damaged record is repaired later and `cambiar` is run again, that recipe moves over too.

The function you received does not meet it: it has more than one fault. Say what they are and what is lost or left open with each one. Fix it, with the same name, what it receives and what it returns. `guardar` and `abrir` are fine: do not change them. Use only the functions that `simulador.py` gives.

**4. The tests.** In `pruebas.py`, write whatever tests are needed for the six requirements. Run them with the received program and with yours, and write down what each one gave.

- With the received one at least one has to fail. With yours they all pass.
- If a program breaks **a single** requirement and meets the rest, one of them has to fail.
- When a test looks for something not to open, it also shows that before, or with the right thing, it did open.

`armar()` gives a small store. To damage an envelope it is enough to take off its end: `deposito["teja"]["sobre"] = deposito["teja"]["sobre"][:-6]`. With a box it is the same.

## What you have to achieve

1. **You know what was exposed,** what is done with each recipe and what cannot be recovered (part 1).
2. **All seven uses are decided,** with the fact that decides each one (part 2).
3. **Your program meets the six requirements** with any store (part 3).
4. **Your tests uncover** a program that breaks any of the six (part 4).

## What you submit

A single text with the four parts. In part 3, the faults and the fixed `cambiar` function. In part 4, your tests and what they gave with both programs.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. **Do it once your work is finished:** the results are inside.
2. Paste it into the assistant you use. A free one will do. When it asks you for the work, paste your four parts, with no personal data or real keys.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can say it ran something it did not run, or approve too much. Do not believe it without looking:

- **If it says your program loses a recipe,** ask it for the store, step by step. Write it as a test and run it.
- **If it says a fault gets past you,** make that change in your fixed program and run your tests.
- **If it disputes a recipe or an algorithm,** ask it which fact in the table decides it.
- If it does not match what it said, what you checked is what counts. Show it to the agent and ask it to review.
- If it invents requirements, gives you the solution or is still confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the answers, a program that meets the requirements, the tests and faulty versions. It is enough to close the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one specific case of each. There is no average: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know whether a recipe was exposed.** Ask yourself two things: was the box on the drive? Can its data key be worked out with what was there? Go back to [reading 3 of class 13](../../clases/13-claves/lectura-3.en.md).
- **You do not see the difference between the envelope and the box.** Go back to [reading 1 of class 13](../../clases/13-claves/lectura-1.en.md).
- **Your test fails with `KeyError`.** Check whether the master the record names is still in the keyring. It may be exactly the fault you were looking for.
- **With one damaged recipe everything stops.** The errors you have to expect are `NoAbre` and `KeyError`. Whatever changes the record goes after having opened it, not before.
- **Your tests pass with the received program.** One is missing that looks at what changed, and not only at whether it opens. Go back to [reading 1 of class 15](../../clases/15-errores-que-pasan-las-pruebas/lectura-1.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case and the programs are our own. The rule is the one from class 14 and its year comes from [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), by NIST. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
