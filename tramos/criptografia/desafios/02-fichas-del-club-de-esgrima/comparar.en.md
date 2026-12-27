---
original: a02db8c63e4c
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

If you do not have the library, follow each test and each fault on paper.

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. Why it is not protected

There are six faults:

| Promise | What shows it | What someone can do |
| --- | --- | --- |
| 1 | `nonce = numero.to_bytes(12, "big")`. In what is stored, record 8 has the same nonce on Monday and today | With both copies and one of the texts, read the other. With AES-GCM they may also manage to forge rows that open |
| 2 | `info=b"club/v1"`: the name of the table does not go into the calculation | With the key to `cuotas`, the accountant opens the records |
| 3 | The `None` in `encrypt` and in `decrypt` | Without any key, copy record 3 into the place of number 8. It opens with no warning |
| 4 | `HKDF(…).derive(frase.encode())` | With the file, try phrases at full speed: HKDF is fast |
| 4 | `hashlib.sha256(SALT + …)` in `alta` | The same with the passwords |
| 5 | A single `SALT` for all of them. `baltasar` and `profe-lidia` have the same result | Know who shares a password, and try each candidate against all the accounts at once |

The second makes the first worse: since the key is the same, record 8 and fee 8 also share key and nonce.

The program’s comment, `cada fila tiene su número, así no se repite` (“each row has its number, so it does not repeat”), is true between rows and false between two versions of the same row.

## 2. Record 8

Today it says: “Ficha 8. Jimena, florete. No combate hasta agosto: muñeca derecha.” In English: “Record 8. Jimena, foil. Not fencing until August: right wrist.”

```python
import json

with open("guardado.json", encoding="utf-8") as archivo:
    guardado = json.load(archivo)
sabido = "Ficha 8. Jimena, florete. Apta sin restricciones hasta diciembre de 2027.".encode()
lunes = bytes.fromhex(guardado["copia-del-lunes"]["fichas"]["8"]["cifrado"])[:-16]
hoy = bytes.fromhex(guardado["hoy"]["fichas"]["8"]["cifrado"])[:-16]
print(bytes(a ^ b ^ c for a, b, c in zip(lunes, sabido, hoy)).decode())
```

Two things made it possible: the nonce repeated with the same key, and knowing one of the two texts. The key never appeared.

**Objective 1 is “achieved”** if you found all six, each one with its line or its value, if the text matches and if you said which two things made it possible. The one about SHA-256 and the one about the single salt may come together, if you said both. Counting that both copies were there as one of the two things is valid too.

## 3. A program that keeps them

This changes in `archivo.py`. The `import os` goes with the others, and so does `from cryptography.hazmat.primitives.kdf.argon2 import Argon2id`. `SALT` is no longer used.

```python
def lenta(salt, texto):
    """Argon2id, con un mínimo de la guía de OWASP: 19 MiB, 2 pasadas, 1 carril."""
    return Argon2id(salt=salt, length=32, iterations=2, lanes=1, memory_cost=19 * 1024).derive(texto.encode())


def clave_para(datos, frase, tabla):
    if "salt" not in datos:
        datos["salt"] = os.urandom(16).hex()
    secreto = lenta(bytes.fromhex(datos["salt"]), frase)
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=f"club/v2/{tabla}".encode()).derive(secreto)


def guardar(datos, clave, tabla, numero, texto):
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), f"tabla={tabla};numero={numero}".encode())
    datos[tabla][str(numero)] = {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(datos, clave, tabla, numero):
    fila = datos[tabla][str(numero)]
    asociados = f"tabla={tabla};numero={numero}".encode()
    return AESGCM(clave).decrypt(bytes.fromhex(fila["nonce"]), bytes.fromhex(fila["cifrado"]), asociados).decode()


def alta(datos, usuario, contrasena):
    salt = os.urandom(16)
    datos["cuentas"][usuario] = {"salt": salt.hex(), "resultado": lenta(salt, contrasena).hex()}


def entra(datos, usuario, contrasena):
    if usuario not in datos["cuentas"]:
        return False
    cuenta = datos["cuentas"][usuario]
    return hmac.compare_digest(cuenta["resultado"], lenta(bytes.fromhex(cuenta["salt"]), contrasena).hex())
```

The phrase goes once through the slow function, and HKDF separates the tables. These also work: `hashlib.scrypt`, PBKDF2 or bcrypt with the guide’s values, one slow derivation per table with its own salt, or associated data with the number alone, because each table already has its key.

**These do not work,** even though data goes in and comes back out:

| Fix | Why not |
| --- | --- |
| `NONCE = os.urandom(12)` at the top of the program | It is drawn once per run: all that day’s rows share it |
| A random salt that is not stored | When the file is opened again a different key comes out, and nothing opens |
| HKDF with a random salt and no slow function | It is still fast: the salt travels in the same file |
| SHA-256 with a salt per account | It fixes promise 5 and not 4 |
| Storing the number inside the row and using that one when reading | The moved row brings its own number and opens |
| Associated data in `fichas` and not in `cuotas` | A moved fee opens: promise 3 covers both tables |

**Objective 2 is “achieved”** if your program passes the tests in part 4, the one for the moved row in `cuotas` too, if the phrase and the passwords go through a slow function with the guide’s values and if a saved file opens again with the same phrase.

Something is left uncovered: an old version of row 8, put back in the place of row 8, opens. None of the five promises asks for it.

## 4. The tests

```python
def prueba_guardar_otra_vez():
    datos = archivo.nuevo()
    clave = archivo.clave_para(datos, FRASE, "fichas")
    nonces = []
    for numero in (3, 8, 8, 8, 3):
        archivo.guardar(datos, clave, "fichas", numero, "algo")
        nonces.append(datos["fichas"][str(numero)]["nonce"])
    assert len(set(nonces)) == 5


def prueba_la_contadora_no_abre_fichas():
    datos = archivo.nuevo()
    fichas = archivo.clave_para(datos, FRASE, "fichas")
    cuotas = archivo.clave_para(datos, FRASE, "cuotas")
    archivo.guardar(datos, fichas, "fichas", 3, "tres")
    assert archivo.leer(datos, fichas, "fichas", 3) == "tres"
    assert se_rechaza(archivo.leer, datos, cuotas, "fichas", 3)


def prueba_fila_movida():
    datos = archivo.nuevo()
    clave = archivo.clave_para(datos, FRASE, "fichas")
    archivo.guardar(datos, clave, "fichas", 3, "tres")
    archivo.guardar(datos, clave, "fichas", 8, "ocho")
    assert archivo.leer(datos, clave, "fichas", 8) == "ocho"
    datos["fichas"]["8"] = datos["fichas"]["3"]
    assert se_rechaza(archivo.leer, datos, clave, "fichas", 8)


def prueba_contrasenas_iguales():
    datos = archivo.nuevo()
    archivo.alta(datos, "una", "la misma")
    archivo.alta(datos, "otra", "la misma")
    assert datos["cuentas"]["una"] != datos["cuentas"]["otra"]
    assert archivo.entra(datos, "una", "la misma") and not archivo.entra(datos, "una", "otra cosa")
```

With the program you received, the four of them give `FALLA` (it fails) with `AssertionError`, and the one that saves and reads passes. With the fixed one all five pass.

**Repeat `prueba_fila_movida` with `cuotas` instead of `fichas`,** because promise 3 covers both tables. With the program you received it also gives `FALLA`, and with the fixed one it passes. If your program protects only the records, this is the one that notices. It is for checking your program: you do not need to have written it yourself.

**To test your tests,** put one fault at a time back into your program. Each one has to make at least one fail:

| Fault | The one that notices it |
| --- | --- |
| The nonce is the row number | `prueba_guardar_otra_vez` |
| The nonce is drawn once, at the top of the program | `prueba_guardar_otra_vez` |
| The `info` does not carry the table | `prueba_la_contadora_no_abre_fichas` |
| The associated data is `None` | `prueba_fila_movida` |
| The accounts’ salt is fixed | `prueba_contrasenas_iguales` |

**Promise 4** does not show in a result: SHA-256 and Argon2id both return 32 bytes. It is read in the line that calls the slow function and compared with OWASP’s guide.

**Objective 3 is “achieved”** when your tests fail with the received program, pass with yours and notice all five, if each one that looks for a rejection also shows that without the defect it is accepted, and if you said which line keeps promise 4 and where the values come from.

## 5. What was already there

- **The rows.** They are opened with the old program and saved again with the fixed one. Then the old ones are deleted, in Monday’s copy too.
- **The accounts.** They cannot be moved over without the password. It is done when each person logs in, after checking it. Anyone who does not come back is asked to change it, or their old result is wrapped in the slow function. Asking everyone to change it is valid too.
- **The phrase.** It is best to change it. With an old copy it can be tried at full speed, and if it is the same one, it opens the new data too.
- **What does not come back.** Whoever took Monday’s copy still has it, with its old rows and accounts. The records that can be recovered like number 8 have to be taken as read, and people have to be asked to change their passwords, also on other sites where they use them.

**Objective 4 is “achieved”** if what you decided for the rows, the accounts and the phrase is one of these ways out and if you said that the copy someone took cannot be fixed. Not changing the phrase is valid only if you gave a reason that answers the one here.

## 6. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case as a test and run it with both programs. What it gives is what counts.

> **Source:** the case, the program and the tests are our own. The results come from running them with cryptography 51.0.1 and 48.0.1. The Argon2id values and the ways of moving old accounts over, adapted from [Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a repeated nonce in AES-GCM allows forgery, from §5.1.1 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), which is only linked.
