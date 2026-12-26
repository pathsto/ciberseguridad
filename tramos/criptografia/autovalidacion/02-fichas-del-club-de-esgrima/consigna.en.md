---
original: 804977c16819
---

# Challenge 2 · Find out why some stored data is not protected and fix it

It covers classes 5 to 8 and is solved with what you have seen up to class 8.

**The whole challenge uses classes to go deeper:** 5, 6, 7 and 8. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

A club stores its data with AES-256-GCM, and its tests pass. You find out why the data is not protected all the same, read a record without having the key, fix the program and write the tests that were missing. You validate your work with an agent or with the solution for comparing. There is no need to wait for anyone.

- **Help allowed: documentation.** The readings of the classes, [OWASP’s guide to passwords](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) and the cryptography library’s manual on [authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/) and [key derivation](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/) are fine. The assistant only comes in to validate.
- **Where it is done.** On your computer. Part 2 uses only Python. Parts 3 and 4 use the `cryptography` library, version 48.0.1 or later, the same one as in the classes. If you did not manage to install it, write the program and the tests all the same, follow them on paper and write “read” instead of “run”.
- **How long it takes.** About three hours. This is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It does not block anything.** You can go on with class 9 or with another stage even if you have not finished it.

## The case

Fictional case. A fencing club keeps three tables in a file: the medical **records** (`fichas`), the **fees** (`cuotas`) and the **accounts** (`cuentas`) for logging in to its website. The file is on a rented drive, which people from outside the club can get into. Every Monday a copy is made on the same drive.

The club’s secretary chose a phrase, and the keys come from it. This is what the club believes it has:

1. Whoever does not have the key cannot read any row, even with copies from several days and knowing what an old row said.
2. The accountant receives the key to `cuotas` and nothing else. With that key the records cannot be read.
3. A row of `fichas` or `cuotas` that was changed, or put in the place of another, is rejected when it is read.
4. For whoever takes the file, each phrase and each password they try costs work.
5. If two people chose the same password, it does not show by looking at the table.

The program also promises that data goes in and comes back out correctly. That one it keeps.

## The files

- [`archivo.py`](archivo.py): the club’s program. When you run it, it says `Las pruebas pasan`: the tests pass.
- [`guardado.json`](guardado.json): what that program stored, in Monday’s copy and today.
- [`pruebas.py`](pruebas.py): for your tests. It comes with one written.

Download all three into the same folder and open the terminal there. The installation is in the [practice of class 5](../../clases/05-cifrado-autenticado/practica.en.md). With the environment from that class, run `python pruebas.py`: it has to say `pasa`, which means it passes.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `fichas`, `cuotas`, `cuentas` | the three tables: records, fees, accounts |
| `datos`, `tabla`, `numero`, `texto` | data, table, number, text |
| `frase`, `clave`, `contrasena` | phrase, key, password |
| `cifrado` | the encrypted text with its tag |
| `nuevo`, `clave_para` | an empty file, the key for a table |
| `guardar`, `leer` | save, read |
| `alta`, `entra` | create an account, log in |
| `se_rechaza` | it is rejected |
| `copia-del-lunes`, `hoy` | Monday’s copy, today |

## What to do

**1. Why it is not protected.** Read `archivo.py` and look at `guardado.json`. There is more than one fault. For each one write:

- which promise it breaks, from 1 to 5;
- the line of the program or the stored value that shows it;
- what someone could do, and what they need to have to do it.

**2. Show it.** On Monday, record 8 was printed on the notice board, in plain view of everyone. It said this, on a single line:

```text
Ficha 8. Jimena, florete. Apta sin restricciones hasta diciembre de 2027.
```

In English: “Record 8. Jimena, foil. Fit with no restrictions until December 2027.” Use the Spanish text, exactly as it is.

Since yesterday it says something else. With `guardado.json` and that text, without the phrase or any key, recover what it says today. Submit the text, the program you used and which two things about what is stored made it possible. In `cifrado`, the last 16 bytes are the tag: they are not text.

**3. The fixed program.** Fix `archivo.py` so that it keeps all five promises.

- Keep the functions, their names and what they receive: `nuevo`, `clave_para`, `guardar`, `leer`, `alta` and `entra`. That way your tests run the same with both programs.
- Whatever has to be stored besides the tables goes inside `datos`.
- Use functions from the library or from Python. Do not write an algorithm of your own.

**4. The tests that were missing.** In `pruebas.py`, write tests that **fail with the program you received and pass with yours**, for promises 1, 2, 3 and 5. Run them with both and write down what each one gave.

- When a test looks for a rejection, it also has to show that the same thing, without the defect, is accepted.
- Promise 4 does not show in any result. Say which line of yours keeps it and where you got the values from.

**5. What was already there.** The new program does not fix what is stored by itself. Decide what you do with the rows, with the accounts and with the phrase, and what can no longer be fixed if someone took Monday’s copy.

## What you have to achieve

1. **You found the faults,** with the line or the value that shows each one, and you read record 8 (parts 1 and 2).
2. **Your program keeps the five promises** and data still goes in and comes back out (part 3).
3. **Your tests separate** the bad program from the good one (part 4).
4. **You know what to do with what is stored** and what cannot be recovered (part 5).

## What you submit

A single text with the five parts: the table of faults, the recovered text with its program, `archivo.py` fixed, your tests with what they gave and your decisions.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. **Do it once your work is finished:** the results are inside.
2. Paste it into the assistant you use. A free one will do. When it asks you for the work, paste your five parts, with no personal data or real passwords.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can say it ran something without having the library, or approve too much. Do not believe it without looking:

- **If it says your program fails,** ask it for the case, step by step. Write it as a test and run it.
- **If it says a test of yours does not show anything,** ask it which bad program passes it all the same. Make that change in yours and try.
- **If it disputes a value,** such as the cost of a slow function, look it up in the guide.
- If it does not match what it said, what you checked is what counts. Show it to the agent and ask it to review.
- If it invents rules, gives you the solution or is still confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the faults, the recovered text, a program that keeps the promises, the tests and faulty versions. It is enough to close the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one specific case of each. There is no average: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You see nothing odd in what is stored.** Compare the nonces of the two tables and of the two days. Then look at the table of accounts. Go back to [reading 1 of class 6](../../clases/06-nonces/lectura-1.en.md).
- **What you recover is unreadable.** You combine bytes, not letters: convert the hexadecimals with `bytes.fromhex` and the text with `.encode()`. Check that both rows are number 8, one from Monday and the other from today.
- **`InvalidTag` with a healthy row.** When reading you have to pass the same associated data as when saving, byte for byte, and derive the same key. If there is a random salt, it has to be stored.
- **You do not know which function goes with the phrase.** Ask yourself who chose it. Go back to [reading 3 of class 8](../../clases/08-derivar-claves/lectura-3.en.md).
- **Your test passes with both programs.** It does not show the fault you were looking for. Write first what the person taking advantage of it would do.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the program and the data are our own. What is stored was written by the same program, on 23 December 2026. The phrase and the passwords were chosen at random and not kept. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
