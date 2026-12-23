---
original: e298a2ee5a04
---
# Solution: three accounts to book the kiln

The outputs are real. They were obtained on 23 December 2026 on a computer with macOS and an M4 Pro processor, which was doing other work at the time, with Python 3.12.8 and `cryptography` 50.0.2. In the tables, the eight characters of the salt and of the result change on every run: yours will be different.

## 1. What the guide says

1. It forces attacking one hash at a time, makes earlier calculations useless and hides whether two people have the same password.
2. Because each sign-in pays for it too: the application becomes slow and someone can exhaust the server with many attempts. As a general rule, less than one second per calculation.
3. The 7 MiB one. In exchange it asks for 5 passes.
4. When the person signs in again. The record of someone who doesn’t come back may never be updated; depending on the case, it’s best to delete it and ask for a new password.
5. On 23 December 2026 they matched: 19 MiB, 2 passes and 1 lane.

## 2. Measure

Three runs on route A:

```text
control: 32ca1f2411258461
sha256: 1948068 por segundo
argon2id: 46.6 por segundo

control: 32ca1f2411258461
sha256: 2258610 por segundo
argon2id: 58.2 por segundo

control: 32ca1f2411258461
sha256: 2649646 por segundo
argon2id: 56.3 por segundo
```

One on route B, on the same machine:

```text
control: 6751890f9a82faac
sha256: 3227858 por segundo
scrypt: 4.8 por segundo
```

The numbers change between runs because the machine shares its time with other programs. The control never changes.

One Argon2id calculation took 1 ÷ 56.3 = 0.018 seconds. One of scrypt, 0.21. Both meet the rule.

**A result we didn’t expect.** On the same machine, with `cryptography` 50.0.1 instead of 50.0.2, the program gave 9.0 per second: about six times fewer, with the same control. We didn’t investigate the cause. It’s a good example that your measurement is about **your program**, not about what the calculation costs someone else.

**What it shows:** how many times more expensive one function is than another, here. **What it doesn’t:** how fast an attacker works.

## 3. How long the list takes

With the middle values, 2,258,610 and 56.3 per second:

| Task | How many calculations | SHA-256 | Argon2id |
| --- | --- | --- | --- |
| Ten million against one account | 10,000,000 | 4.4 seconds | 177,620 seconds, about 49 hours |
| Against three accounts, each with its own salt | 30,000,000 | 13.3 seconds | about 148 hours |
| Against three accounts without a salt | 10,000,000 | 4.4 seconds | about 49 hours |
| The one in position 500, against one account | 500 | 0.0002 seconds | 8.9 seconds |

With scrypt at 4.8 per second, the first row gives about 24 days and the last, 104 seconds.

1. The salt changes the second row: it multiplies by the number of accounts. The slow function changes the whole column.
2. To change it. With any reasonable slow function, it falls in seconds or minutes.
3. For example: “a program like this one, on this machine and one calculation at a time, would take this long to go through the whole list”. An attacker can have more machines and better programs, and doesn’t need to go through all of it.

## 4. Sign-up and sign-in

The complete `cuentas.py`, with the change from part 5 included. In part 4 it’s the same, without the two lines that begin at `if registro["costo"] != costo_actual`.

```python
# cuentas.py
import hmac
import secrets

from lenta import FUNCION, calcular


def mostrar(tabla):
    for usuario in tabla:
        registro = tabla[usuario]
        print(usuario, registro["costo"], registro["salt"][:8], registro["resultado"][:8])


def alta(tabla, usuario, contrasena, costo):
    salt = secrets.token_bytes(16)
    resultado = calcular(contrasena, salt, costo)
    tabla[usuario] = {"funcion": FUNCION, "costo": costo,
                      "salt": salt.hex(), "resultado": resultado.hex()}


def ingresar(tabla, usuario, contrasena, costo_actual):
    if usuario not in tabla:
        return False
    registro = tabla[usuario]
    salt = bytes.fromhex(registro["salt"])
    resultado = calcular(contrasena, salt, registro["costo"])
    if not hmac.compare_digest(resultado.hex(), registro["resultado"]):
        return False
    if registro["costo"] != costo_actual:
        alta(tabla, usuario, contrasena, costo_actual)
    return True
```

`python taller.py`, on route A:

```text
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} aaae6113 8a70dbc4
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 9aae9f4d b2f8dd7c
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 1c2c0578 8ce4acb6
irma, la correcta: True
irma, una errada: False
irma, la de tobias: False
sin cuenta: False
```

Between `irma` and `lena` only the cost matches. In another run all the salts and results change, and the four sign-ins give the same.

**With `salt = bytes(16)`** the four sign-ins also give the same. But `irma` and `lena` end up with the same result: you can see they share the password, and a single calculation tries both accounts. Every run gives the same.

The corrected sentence: “the sign-ins work, so the program recognizes each person; to know whether the passwords are stored properly you have to look at the table”. That flaw doesn’t show up in any sign-in test.

## 5. Raise the cost

`python subir.py`, on route A:

```text
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 02931735 57dab568
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, una errada: False
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 02931735 57dab568
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, la correcta: True
irma {'memoria': 19456, 'pasadas': 2, 'carriles': 1} cc70a7ea 142ca822
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, otra vez la correcta: True
irma, otra vez una errada: False
irma {'memoria': 19456, 'pasadas': 2, 'carriles': 1} cc70a7ea 142ca822
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
```

The second table is the same as the first: the wrong one touches nothing. In the third, the cost, the salt and the result of `irma` change, and nobody else’s. The fourth is the same as the third.

If you put the change **before** comparing, `irma, una errada` gives `True`: anyone gets into an old account with any password, and replaces it as well. It’s the most dangerous mistake in the class, and you don’t notice it if you only try the correct one.

`tobias` still has the old cost. If his record is deleted, next time he’ll have to recover the account. If it’s wrapped, he won’t notice anything. Either works if you said what he notices.

**What this program doesn’t solve:** `alta` replaces an account that already exists without asking, there’s no limit on attempts, and an account that doesn’t exist answers faster than one that does. A real system needs all three.

## 6. The watchmaker’s shop

**1. Account by account**

- **abril: not properly stored.** The function decides: SHA-256 is fast, even though the salt is only theirs. It moves to Argon2id at the next sign-in, or it’s wrapped right now.
- **bruno and carla: not properly stored.** The function and the cost are fine. The repeated salt decides: with the same result, you can see they have the same password. The sign-up, which is repeating salts, has to be corrected, and each of them given a new salt when they sign in.
- **dario: not properly stored.** With 9216 KiB, the guide asks for 4 passes and it has 2. And he hasn’t signed in for two years: waiting for the next sign-in may mean waiting forever. The record is deleted and he’s asked to recover the account if he comes back, or it’s wrapped.
- **elsa: fine.** A single pass looks like little, but with 47104 KiB (46 MiB) it’s one of the guide’s combinations.

**2. The list.** Against `abril`: 10,000,000 ÷ 2,000,000 = 5 seconds. Against `bruno` and `carla` together: 10,000,000 ÷ 50 = 200,000 seconds, about 56 hours. Since they share the salt, each calculation tries both. With different salts it would be 111.

**3. The owner’s note is wrong.** The new record protects today’s table. The copy is from 1 May, and there `abril` still has SHA-256: whoever has it tries the list in seconds. What cuts it off is **changing the password**, and not using the old one anywhere again.

I’d ask all five, because all five records are in the copy and a high cost gives time, not a guarantee. [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) (§3.1.1.2) requires forcing the change when there’s evidence that a password has been compromised. `abril` goes first. Then `dario`, `bruno` and `carla`: one has a cost below the minimum, and the other two share a password. Last, `elsa`. Another order after `abril` is also fine if you justified it with a piece of data from the table. For `dario`, who doesn’t sign in, the record is cancelled and he’s told. And the copy has to be taken out of that folder, although that doesn’t recover the ones already downloaded.

**4. What isn’t known.** Who downloaded the copy and how many times, whether anyone found a password, whether they’re common passwords, whether they’re reused on other sites and whether there are other copies.
