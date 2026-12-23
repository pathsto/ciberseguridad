---
original: 4f52d56a70dc
---
# What a test tells apart

## The workshop's program

Fictional case. A workshop that casts bells writes each job down in a notebook: who it's for and how much it weighs. Some commissions are confidential. The workshop asked an AI assistant for a program that keeps encrypted backups of that notebook.

The program arrived with one test and a message: “Done. It uses AES-256-GCM and the tests pass.” That's true. The test encrypts a text, opens it and compares. It's called a **round trip**:

```python
copia = copias.cifrar(CLAVE, "colada 41; 78 kg", FECHA)
assert copias.abrir(CLAVE, copia, FECHA) == "colada 41; 78 kg"
```

`cifrar` means encrypt; `abrir`, open; `clave`, key; `copia`, backup, and `fecha`, date. `assert` means “this has to be true.” If it isn't, it stops with an error, and the test **fails**. A **pour** (`colada`) is each time the metal is poured out.

## What a test is for

A test is useful if it tells a good program from a bad one. Imagine four programs and give them all the same one:

| The program | Does it pass the round trip? | Does it protect? |
| --- | --- | --- |
| Uses authenticated encryption properly | Yes | Yes |
| Doesn't encrypt: writes the text in another form that anyone can reverse | Yes | No |
| Encrypts, and doesn't say if the backup was altered | Yes | No |
| Encrypts with a key everyone knows | Yes | No |

All four pass. So when you see “pass,” you don't know which of the four you have.

The round trip isn't useless: a program that loses lines doesn't pass it. It shows that **whoever has the key gets the text back**. About whoever doesn't have it, it says nothing.

## Giving it something it has to reject

What's missing is a **negative test**: you give the program something bad and check that it doesn't accept it. You test a lock with its key and also with another one.

Two words get mixed up:

- **Rejecting** is what the program does. Faced with something bad, it's the right thing.
- **Failing** is what happens to the test, when the program didn't do what it had to do.

In a negative test, if the program rejects, the test **passes**.

## A worked case

What does the workshop's program do with an altered backup?

1. **What does it promise?** AES-GCM checks the backup with the key. If something changed, the `cryptography` library stops with an error, `InvalidTag`, and hands over no text.
2. **What do I give it?** A healthy backup, with a single bit changed. That doesn't take the key.
3. **Prediction:** an error, and the notebook as it was.
4. **What happened?** This is real output from the lab. It says: first encrypted byte, before and after; notebook restored, lines: 0:

```text
primer byte cifrado, antes:   1b
primer byte cifrado, después: 1a
Cuaderno restaurado. Renglones: 0
```

There was no error. The program said “restored” and left the notebook **empty**.

**Check:** AES-GCM didn't fail. It detected the change and said so. What failed was the program, which received the warning and threw it away:

```python
    except Exception:
        # Así una copia dañada no corta el programa.
        return ""
```

`except` says what to do when an error appears. Here, return an empty text and carry on. The comment, “this way a damaged backup doesn't stop the program,” sounds reasonable, and that's why it's hard to see.

## The idea

The algorithm is hardly ever what breaks. It gets misused, and the misuse doesn't bother whoever uses it well: the data goes and comes back. It matters when someone else turns up. That's why you have to test as if you were that other person, with your own data.

> **Source:** that AES-GCM warns with `InvalidTag` and doesn't return the text, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation; link only. That cryptography problems include misusing it or not using it, and not only weak algorithms, from [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), paraphrased. The case, the table and the program are our own. The output is from this class's lab, run on macOS with Python 3.12.8 and cryptography 51.0.1.
