---
original: 8a20397512d1
---

You can read one part and fix yours before going on to the next. The program is in part 2 and the cases are in part 3, the other way round from the assignment: your cases are tried out with a program that follows the rules. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** part 4 does not count.
-->

If you cannot run Python, follow each case and each version on paper.

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. The five requests

| Request | Against whom | Key or reference | Tool | What is left uncovered, for example |
| --- | --- | --- | --- | --- |
| A. The notices | Whoever runs the repeater | The same key in the office and on the screens | **MAC** | Someone repeating a true notice, if no one looks at the number |
| B. The loans | Whoever gets into the rented drive | One key, only in the office | **Authenticated encryption** | Someone putting back an old list, which opens too |
| C. The river map | Whoever writes to the folder, and a download that is cut short | No key. The 64 characters, dictated over the phone | **Hash** | The published map having a mistake |
| D. The receipts | Anyone who wants to forge one | The private one, only in the office. The public one, in plain view | **Signature** | Someone stealing the private key |
| E. The river level | The captain’s mistake or deceit | Does not apply | **None** | Everything: none of them looks at the river. Another measurement is needed |

**What sets A apart from D.** In A the screens do the checking, and they are trusted. In D anyone checks: with a MAC, whoever checks could also forge.

**What makes C work.** The fingerprint arrives over the phone. If it were in the same folder, whoever changes the map would change the fingerprint too.

A signature in A also works. It asks for a key pair and adds something no one asked for: that a screen cannot forge notices. A MAC in C also works, if you said who has the key.

**Objective 1 is “achieved”** if all five tools match, or if you justified another one that works. Each one needs whom it protects against, who has the key or where the reference is kept, and something true that is left uncovered.

## 2. Your program

This one follows the five rules. It is `muelle.py` from `def marcar` on:

```python
def marcar(cuerpo, clave):
    return hmac.new(clave, cuerpo, hashlib.sha256).hexdigest()


def decidir(cuerpo, marca, clave, muelle, estado, ahora):
    if not hmac.compare_digest(marcar(cuerpo, clave), marca):
        return "marca"
    aviso = json.loads(cuerpo)
    if aviso["muelle"] != muelle:
        return "muelle"
    if ahora > aviso["hasta"]:
        return "vencido"
    if aviso["numero"] <= estado["ultimo"]:
        return "viejo"
    estado["ultimo"] = aviso["numero"]
    return "muestra"
```

**The program you received has three faults:**

| Fault | What it allows |
| --- | --- |
| The tag covers only the text | Taking yesterday’s notice, giving it another number and another time, and having it shown today |
| It looks at the number and records it before checking the tag | Sending a false notice with number 9999. It is rejected, but from then on all the true ones are “old” |
| It accepts the same number | The same notice being shown twice |

The cases for trying it out are in part 3. Paste them into your `casos.py`, add this one at the end and run it with your program:

```python
caso("not JSON", b"hola", MARCA_BUENA, 40, 202705141030, "marca", 40)
```

Rule 1 looks at the bytes exactly as they arrived, so the tag is checked before reading the JSON.

**Objective 3 is “achieved”** if they all match and the tag comes from the library. Comparing the tags with `==` is valid too: `compare_digest`, besides, gives no hints through the time it takes.

## 3. Your cases

These twelve, plus the one that was already there, uncover everything below. Yours do not have to be the same.

```python
MARCA_BUENA = marcar(BUENO, CLAVE)
caso("text changed", aviso(texto="It stops at 9"), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("number changed", aviso(numero=42), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("other spaces", BUENO.replace(b": ", b":"), MARCA_BUENA, 40, 202705141030, "marca", 40)
caso("another key", BUENO, marcar(BUENO, OTRA), 40, 202705141030, "marca", 40)
caso("false and old", aviso(numero=39), MARCA_BUENA, 40, 202705141030, "marca", 40)
JUNCO = aviso(muelle="junco", numero=900)
caso("another dock", JUNCO, marcar(JUNCO, CLAVE), 40, 202705141030, "muelle", 40)
caso("the exact minute", BUENO, MARCA_BUENA, 40, 202705141200, "muestra", 41)
TARDE = aviso(numero=900)
caso("one minute late", TARDE, marcar(TARDE, CLAVE), 40, 202705141201, "vencido", 40)
caso("the same one again", BUENO, MARCA_BUENA, 41, 202705141030, "viejo", 41)
caso("behind", BUENO, MARCA_BUENA, 45, 202705141030, "viejo", 45)
caso("expired and old", BUENO, MARCA_BUENA, 41, 202705141201, "vencido", 41)
caso("breaks three rules", JUNCO, marcar(JUNCO, CLAVE), 900, 202705141201, "muelle", 900)
```

**First run yours with the program from part 2.** If one does not match, what you expected is wrong: go back to the rules.

**Then make these changes one at a time** in that program. With each one, at least one of your cases has to print `NO COINCIDE`. Go back to the correct program before the next one.

| Version | Change | Rule | A case that uncovers it |
| --- | --- | --- | --- |
| 1 | In `marcar`, instead of `cuerpo`: `json.loads(cuerpo)["texto"].encode()` | 1 | Number changed |
| 2 | In `marcar`: `return hashlib.sha256(cuerpo).hexdigest()` | 1 | Another key |
| 3 | In `marcar`, instead of `cuerpo`: `json.dumps(json.loads(cuerpo)).encode()` | 1 | Other spaces |
| 4 | Take out the two lines that look at the dock | 2 | Another dock |
| 5 | Take out the two lines that look at `hasta` | 3 | One minute late |
| 6 | `ahora >= aviso["hasta"]` | 3 | The exact minute |
| 7 | `aviso["numero"] < estado["ultimo"]` | 4 | The same one again |
| 8 | Move `aviso = json.loads(cuerpo)` and the three lines about the number up to the start | 5 | False and old |
| 9 | Look at the number and record it between the tag and the dock | 5 | Another dock |
| 10 | Take out `estado["ultimo"] = aviso["numero"]` | 5 | Intact |

Version 2 deserves a pause. A hash with no key covers all the bytes and rejects any changed notice that carries the old tag. It fails when whoever changes the notice makes the tag again, and they need nothing for that.

**Objective 2 is “achieved”** when your cases match the correct program and uncover all ten.

## 4. The key

**How many.** 31 days × 24 hours × 60 minutes = 44,640. SHA-256 always gives 256 bits, but here it can only give one of 44,640 results. That is a little over 15 bits.

**Which one.** The one from `2027-05-19 16:42`, which starts with `23bfd6c2`. A program that finds it, with the `muelle.py` you received:

```python
import datetime

from clave_vieja import CUERPO, MARCA, clave_de
from muelle import marcar

momento = datetime.datetime(2027, 5, 1)
while momento.month == 5:
    clave = clave_de(momento.strftime("%Y-%m-%d %H:%M"))
    if marcar(CUERPO, clave) == MARCA:
        print(momento, clave.hex()[:8])
    momento += datetime.timedelta(minutes=1)
```

It takes a few seconds at most. With your fixed `marcar` nothing turns up: the notice was tagged with the other one.

**A key made properly:** `secrets.token_bytes(32)`. `os.urandom(32)` works too.

**The search not finding it** shows that it is not one of the 44,640. It does not show that no one can know it: it could be in plain view somewhere else. What makes it hard to guess is how it was generated.

**What to do.** Put a new key in the office and on each screen, by some route other than the radio, and stop using the old one. The notices received up to today cannot be taken as good because of their tag alone: whoever runs the repeater could have done the same search and tagged their own. Besides, the tag covered only the text.

**Objective 4 is “achieved”** if you have the calculation, that the 256 bits do not help, the minute with its 8 characters, a key of 16 bytes or more requested from the system’s random source and those three conclusions: what the search shows, what is done with the key and what happens with the earlier notices. If you could not run Python, having written the program is enough.

## 5. How to go on

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That means all four in the full version, and 1, 2 and 3 in the essential one.--> Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its notice as a `caso` and run it with both programs. What the five rules say is what counts.

> **Source:** the case, the programs, the versions and the cases are our own. The results come from running them with Python 3.14.
