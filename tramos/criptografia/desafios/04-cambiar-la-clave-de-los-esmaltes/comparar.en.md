---
original: 8d76f7588571
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

If you cannot run Python, follow each test and each version on paper.

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. What was exposed

| Recipe | Can it be read today with what was on the drive? | What is done |
| --- | --- | --- |
| `cobalto` | **Yes.** The private key of `m1` opens the envelope, and that data key opens the box. Both were in the copy | New data key and box, with a new envelope |
| `ambar` | **Yes.** Its data key was in the agent’s log, and its box in the copy. No master is needed | New data key and box, with a new envelope |
| `celadon` | **No.** They have box and envelope, and are missing the private key of `m2` | A new envelope is enough |
| `musgo` | **No.** They have the private key of `m1`, and are missing the envelope and the box, which came later | A new envelope is enough. It is needed: today’s opens with `m1` |
| `perla` | **Yes,** like `cobalto` | The record is taken from the office’s copy, checked to open and moved over with a new data key and box |

The fact that is most often missed is the one about `ambar`: its master was not on the drive, and it was exposed all the same. Giving `celadon` and `musgo` a new key and box as well is more work and is not wrong, if you said that today they cannot be read with what was on the drive.

**The order:**

1. Make `m3` and stop saving with `m1` and with `m2`.
2. Recover `perla` from the office’s copy, opening it with `m1`.
3. Move them all to `m3`, with `cobalto`, `ambar` and `perla` as exposed. This is done on a copy of the store and the keyring, because `cambiar` already takes the old masters off the keyring it receives.
4. Check that all five open and that no record names `m1` or `m2`.
5. Make a new backup copy. The old ones need the old masters.
6. Delete `m1`, and `m2` too.

If `perla` is not recovered first, `m1` stays until it is: without it, the office’s copy does not open.

**What cannot be fixed.** Whoever has the drive can read `cobalto`, `ambar` and `perla`. The stolen copy does not change because the folder changes. They have to be taken as read, and decisions made with that in mind.

**Objective 1 is “achieved”** if all five match with their reason, if `perla` is recovered before deleting `m1`, if `m1` is deleted last, once no record names it and all of them open with the new one, and if you said that the three are taken as read.

## 2. The algorithms

| Use | Decision | The fact |
| --- | --- | --- |
| A. RSA-2048 in the envelopes | **Replace now** | Pre-quantum public key, and the secret lasts until 2050 |
| B. AES-256-GCM in the boxes | **Note it and leave it** | It is not public key |
| C. ECDSA in the catalogue | **Plan** | Pre-quantum public key, and it keeps no secret: it signs |
| D. X25519MLKEM768 | **Note it and leave it** | It already combines the curve with a post-quantum algorithm |
| E. X25519 in the bookings | **Plan** | Pre-quantum public key, and the secret lasts a month |
| F. HMAC in the orders | **Note it and leave it** | It is not public key |
| G. The new kiln | **Find it out** | “Encrypted connection” does not say with what. Meanwhile, it is best not to send it recipes |

**Whoever talks about AES-256** is failing to see that each box’s key is in an RSA envelope. Whoever opens the envelope opens the box, and does not need to break AES.

**The envelopes on the stolen drive** are still RSA. Changing the ones in the store protects the copies made from now on. `celadon` cannot be read today, and that copy is kept, waiting for RSA to become breakable.

**Objective 2 is “achieved”** if all seven match, each one with its fact, and so do the two answers.

## 3. The program

The faults of the received one:

| Fault | Requirement | What is lost or left open |
| --- | --- | --- |
| It leaves the same data key in the exposed ones | 3 | Whoever already has it opens the box in the store, whatever the master |
| It puts the new master in the damaged record | 4 | The record lies: when the envelope is repaired, the wrong key is tried |
| It deletes all the old masters | 5 | What is damaged can never be recovered, even if there is a healthy copy |
| It always returns `[]`, and the `except` keeps quiet | 4 | No one finds out |
| It does not open the box | 4 | A damaged box passes as good |

The comment `la maestra nueva no la tiene nadie más` (“no one else has the new master”) is true and is not enough. Whoever has the data key does not need any master.

A function that meets the requirements. The `import` at the top adds `NoAbre`:

```python
def cambiar(deposito, llavero, nueva, expuestas):
    pendientes = []
    for nombre, ficha in deposito.items():
        try:
            clave = desenvolver(llavero[ficha["maestra"]], ficha["sobre"], nombre)
            texto = descifrar(clave, ficha["caja"], nombre)
        except (NoAbre, KeyError):
            pendientes.append(nombre)
            continue
        if nombre in expuestas:
            clave = nueva_clave()
            ficha["caja"] = cifrar(clave, texto, nombre)
        ficha["sobre"] = envolver(llavero[nueva], clave, nombre)
        ficha["maestra"] = nueva
    en_uso = {ficha["maestra"] for ficha in deposito.values()}
    for vieja in list(llavero):
        if vieja != nueva and vieja not in en_uso:
            del llavero[vieja]
    return pendientes
```

Renewing the data key of all of them also works. In a real store something is missing that this function does not do: writing the whole record at once, so that a power cut does not leave the new box with the old envelope.

**Objective 3 is “achieved”** if you named the first four faults, with what is lost or left open, and if your function passes the tests in part 4.

## 4. The tests

```python
def prueba_maestra_nueva():
    deposito, llavero = armar()
    vieja, sobre = llavero["m1"], deposito["teja"]["sobre"]
    assert not no_abre(desenvolver, vieja, sobre, "teja")
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == []
    assert no_abre(desenvolver, vieja, deposito["teja"]["sobre"], "teja")
    assert {ficha["maestra"] for ficha in deposito.values()} == {"m3"}
    assert list(llavero) == ["m3"]


def prueba_expuesta():
    deposito, llavero = armar()
    clave = desenvolver(llavero["m1"], deposito["teja"]["sobre"], "teja")
    assert not no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    cambiar.cambiar(deposito, llavero, "m3", {"teja"})
    assert no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"


def con_una_danada(parte):
    deposito, llavero = armar()
    sana = dict(deposito["teja"])
    deposito["teja"][parte] = sana[parte][:-6]
    danada = dict(deposito["teja"])
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == ["teja"]
    assert deposito["teja"] == danada
    assert set(llavero) == {"m1", "m3"}
    for nombre in ("arena", "humo"):
        assert deposito[nombre]["maestra"] == "m3"
        assert cambiar.abrir(deposito, llavero, nombre) == "Receta de " + nombre
    deposito["teja"] = sana
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == []
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"
    assert list(llavero) == ["m3"]


def prueba_sobre_danado():
    con_una_danada("sobre")


def prueba_caja_danada():
    con_una_danada("caja")


def prueba_sin_su_maestra():
    deposito, llavero = armar()
    del llavero["m2"]
    antes = dict(deposito["humo"])
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == ["humo"]
    assert deposito["humo"] == antes and deposito["arena"]["maestra"] == "m3"


def prueba_segunda_vez():
    deposito, llavero = armar()
    assert cambiar.cambiar(deposito, llavero, "m3", set()) == []
    clave = desenvolver(llavero["m3"], deposito["teja"]["sobre"], "teja")
    assert not no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    deposito["arena"]["caja"] = deposito["arena"]["caja"][:-6]
    assert cambiar.cambiar(deposito, llavero, "m3", {"teja"}) == ["arena"]
    assert no_abre(descifrar, clave, deposito["teja"]["caja"], "teja")
    assert cambiar.abrir(deposito, llavero, "teja") == "Receta de teja"
```

With the program you received, `prueba_maestra_nueva` and the one that was already there pass. The other five give `FALLA`, which means they fail. With the fixed one all seven pass.

**To test your tests,** make these changes one at a time in the function from part 3. With each one, at least one of your tests has to give `FALLA`. Go back to the correct function before the next one.

| Version | Change | Requirement | A test that uncovers it |
| --- | --- | --- | --- |
| 1 | Take out the block `if nombre in expuestas` | 3 | `prueba_expuesta` |
| 2 | Take out only the line `ficha["caja"] = …` | 1 | `prueba_expuesta` |
| 3 | In the `except`, add `ficha["maestra"] = nueva` | 4 | `prueba_sobre_danado` |
| 4 | In the `except`, `break` instead of `continue` | 4 | `prueba_sobre_danado` |
| 5 | At the end, `return []` | 4 | `prueba_sobre_danado` |
| 6 | Move the line `texto = …` down into the `if nombre in expuestas`, as its first line | 4 | `prueba_caja_danada` |
| 7 | Take out `and vieja not in en_uso` | 5 | `prueba_sobre_danado` |
| 8 | `pass` instead of `del llavero[vieja]` | 5 | `prueba_maestra_nueva` |

Version 1 deserves a pause: everything opens, the master is new and the old one was taken off. Only a test that keeps the data key from before and tries it afterwards notices.

**Objective 4 is “achieved”** when your tests pass with the correct function, fail with the received one and uncover all eight, and if each one that looks for something not to open also shows that before, or with the right thing, it did open.

## 5. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its store as a test and run it with both programs. What the six requirements say is what counts.
- **If you want to see it with real encryption,** change `simulador` to `biblioteca` in the `import` of `cambiar.py` and in the one of `pruebas.py`. It needs `cryptography`, 48.0.1 or later. The tests give the same.

> **Source:** the case, the programs, the versions and the tests are our own. The results come from running them with the simulator on Python 3.14, and with cryptography 51.0.1 and 48.0.1 on Python 3.12. What an exposed key is, and that using the old one to open what came before may be allowed within limits, from §5.5 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST).
