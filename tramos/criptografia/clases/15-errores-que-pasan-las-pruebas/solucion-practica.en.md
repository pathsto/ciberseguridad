---
original: ab3c094a36eb
---
# A reference solution

The output is from the lab, run on macOS with Python 3.12.8 and cryptography 51.0.1. If yours says something else, yours counts: write it down and look for the cause.

## 1. Read

1. The useful ones are those about old or weak algorithms, keys (default, weak, reused, never changed), keys in the repository, initialization vectors and authenticated encryption, passwords as keys, randomness that isn't meant for security, old hashes, error messages that help an attacker and whether the algorithm can be bypassed. The ones about browser headers and the server's certificate are left out, because they're about data that travels. If you left out some other one with a reason, that's fine.
2. Not directly. There's one about error messages that are useful to an attacker, and that's something else: here the problem is that there's no message at all. The closest is the last one, whether the algorithm can be *bypassed*.
3. For those who develop cryptography libraries. They're still useful to you: your program can also ruin what the library does well.
4. With the expected result that comes with each case.

## 2. The only test passes

With the altered backup, the program says “Cuaderno restaurado. Renglones: 0” (notebook restored, lines: 0) and leaves the notebook empty. Nobody needed the key.

| Line | Which promise it breaks | OWASP question | How it shows |
| --- | --- | --- | --- |
| `NONCE = b"campanas-001"` | That it can't be read or forged | *initialization vectors … reused* | In the result |
| `except Exception:` and `return ""` | That a change gets noticed | None names it | In the result, with an altered backup |
| `random.choice(…)` | That the code can't be guessed | *randomness … not designed to meet cryptographic requirements* | By setting up the situation |
| `frase.encode().ljust(…)` | That trying phrases is expensive | *passwords … used as cryptographic keys* | By setting up the situation |
| `bytes.fromhex("5f0c…")` | That only those who should have the key have it | *crypto keys checked into source code repositories* | By reading |

The one missing from OWASP's list is the ignored error. A list helps you look and doesn't replace the question “what does it do if I give it something bad?”

**Decided well:** the date goes in as associated data, so one day's backup doesn't open as if it were from another day. AES-GCM instead of encryption that doesn't detect changes, or 12 bytes for the nonce, are also good answers.

## 3. The tests first

```python
def prueba_copia_alterada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert copias.abrir(CLAVE, copia, FECHA) == "colada 41"
    cifrado = bytearray.fromhex(copia["cifrado"])
    cifrado[0] ^= 1
    copia["cifrado"] = cifrado.hex()
    assert se_rechaza(copias.abrir, CLAVE, copia, FECHA)


def prueba_codigo_sin_semilla():
    random.seed(7)
    uno = copias.nuevo_codigo()
    random.seed(7)
    otro = copias.nuevo_codigo()
    assert uno != otro


def prueba_frase_completada():
    copia = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    assert copias.abrir_con_frase("bronce viejo", copia, FECHA) == "colada 41"
    assert se_rechaza(copias.abrir_con_frase, "bronce nuevo", copia, FECHA)
    completada = b"bronce viejo".ljust(32, b"0")
    assert se_rechaza(copias.abrir, completada, copia, FECHA)
```

All four fail today. There are other good ones. For the phrase, it also works to check that two backups made with the same one have a different `salt`, or that two phrases with the same first 32 characters don't open each other.

**It isn't enough** to ask for a thousand codes and see that they're different: with `random` they are too.

**The key.** Comparing what comes out doesn't show it: with that key or another, it encrypts and opens. The line `return bytes.fromhex("5f0c…")` gives it away. For someone to see it, it's enough to receive the program. A test that looks at where the key comes from is also a good answer: without any key file, the program should refuse to encrypt, and today it encrypts. If `clave.txt` exists, the test has to move it aside while it runs:

```python
def prueba_sin_archivo_de_clave():
    ruta = os.path.join(copias.CARPETA, "clave.txt")
    if os.path.exists(ruta):
        os.rename(ruta, ruta + ".x")
    try:
        assert se_rechaza(copias.leer_clave)
    finally:
        if os.path.exists(ruta + ".x"):
            os.rename(ruta + ".x", ruta)
```

**Point 6.** No. Today `abrir` never rejects: with a wrong key it returns an empty text, and `se_rechaza` gives `False`. The phrase test would fail even if the phrase were handled well. Only after fixing `abrir`, if it still fails, is the phrase the cause. That's why it's a good idea to start there.

## 4. Fix and repeat

1. Your program accepts all 81 and the library rejects every one. The check was made; the program threw the result away. The controls open in both cases.
2. Removing the `try` and the `except` is enough:

   ```python
   def abrir(clave, copia, fecha):
       nonce = bytes.fromhex(copia["nonce"])
       cifrado = bytes.fromhex(copia["cifrado"])
       return AESGCM(clave).decrypt(nonce, cifrado, fecha.encode()).decode()
   ```

   Catching the error and raising a clearer one of your own also works. Returning `None` depends on nobody forgetting to look at it. Now all 81 are rejected, and the other four flaws are still there: those cases say nothing about them.
3. In `cifrar`: `nonce = os.urandom(12)`, and use that variable in the two lines that follow.
4. `return secrets.token_hex(16)`.
5. The missing part:

   ```python
   def cifrar_con_frase(frase, texto, fecha):
       salt = os.urandom(16)
       copia = cifrar(clave_de_frase(frase, salt), texto, fecha)
       copia["salt"] = salt.hex()
       return copia


   def abrir_con_frase(frase, copia, fecha):
       return abrir(clave_de_frase(frase, bytes.fromhex(copia["salt"])), copia, fecha)
   ```

6. The November 2 backup is rejected with `InvalidTag`. Nobody altered it: it was encrypted with the old key. `InvalidTag` says that something doesn't match, not what. The notebook stays as it was, because the error stops the program before it writes.
7. The old key has already been seen. Moving it somewhere else doesn't change who has it. A new one is needed, and the old backups are opened with the previous one on one of the workshop's computers, encrypted again and deleted. Whoever already took an old backup and the key can read it: that can't be undone. Besides, with the repeated nonce, an old backup opening doesn't prove that the workshop made it.
8. “Todo pasa.” (everything passes)
9. They aren't wrong. They show that the phrase on its own doesn't open it, and with SHA-256 it doesn't either. What changes is how much each attempt costs. On the machine where the class was tested, SHA-256 did some 3,400,000 computations per second and Argon2id, some 70. The line that converts the phrase gives it away: `hashlib.sha256(…)`. You can measure the time, and that's what the checker does with your program, but a threshold like that depends on the machine.
10. For example: delete a backup, ruin it so that it doesn't open or put in an earlier version from **the same date**, which is still authentic. Against the first, another backup helps, in a place where that person can't write.

**What this doesn't prove:** that the program is secure. It shows that it doesn't have these five flaws, seen in this way.

## 5. The stamp inventory

1. **Unsupported.** Test 2 ended in an error because a piece of data was missing, not because of the alteration (B). Test 4 tested the library and not `abrir` (E). No row says what `abrir` does with an altered inventory: it may be fine. If you put “wrong” because the tests don't show what the report says, your reason is the same.
2. **Wrong.** Within one run it doesn't repeat (C). But the counter goes back to 1 each time the program is opened (D), it's opened every Thursday (G) and the key is always the same (F). The second Thursday, it repeats.
3. **Wrong.** It isn't in the code and it's right beside it, in the same folder that gets published (F).
4. **Wrong.** It doesn't show that it's protected, but it does show something: the 500 healthy inventories open and come back the same (A). It's the only one that does. Without it, a program that always gives an error would look secure, and test 2 shows how easily that happens.
5. **Correct.** It's what E shows, no more and no less.

**The tests:**

| For | Control | Case | Today |
| --- | --- | --- | --- |
| 1 | `abrir`, with all its data, opens the intact inventory | The same request, with one byte changed: it has to be rejected | Not known |
| 2 | Two encryptions in the same run have different nonces | Encrypt one, close the program, open it and encrypt another: the nonces have to be different | Fails: both use 1 |

**The key first.** Every member has it, and with it the inventories can be read without taking advantage of any other flaw. A new one is needed, outside the repository. Removing the file isn't enough: they've already seen it, and the repository keeps the earlier versions. It's a good idea to fix the nonce in the same step, so that the new key doesn't start repeating. Starting with the nonce is also defensible, if you make clear that the key has to be changed anyway.

**Not known:** what `abrir` does with an altered inventory, whether someone has already copied the key or whether they've used it.
