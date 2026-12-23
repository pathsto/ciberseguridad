---
original: f34687e2836c
---
# Two answers that should be the same

## Help that says too much

Fictional case, the same one throughout the class. A workshop repairs phones, and each customer signs in to see their repair with a name and a password. The page tries to help:

- If the name is not there, it says «Esa cuenta no existe» (that account does not exist).
- If it is there and the password does not match, it says «La clave no es correcta» (the password is not correct).

Whoever made a mistake knows what to correct. But anyone can type another person’s name, put anything as the password and read the answer. Without signing in, they find out **who has an account**. It is called **account enumeration**.

In a workshop that seems like little. Think of a doctor’s office or a support group: there, having an account is already private. And on any site it works as a first step: with a list of real accounts, someone who wants to guess passwords wastes no attempts.

## Three things that can be compared

For the answer not to say it, changing the sentence is not enough. There are three places where it can show:

1. **The code.** A `404` for the account that does not exist and a `401` for the wrong password can be told apart even if the pages say the same. The browser does not show it, and a program reads it.
2. **The text.** The whole page, not only the notice.
3. **The work.** This is the one that slips by most often. Look at the code:

```python
cuenta = buscar_cuenta(nombre)
if cuenta is None:
    return render_template("ingresar.html", aviso="Esa cuenta no existe."), 404
if not check_password_hash(cuenta["clave"], clave):
    return render_template("ingresar.html", aviso="La clave no es correcta."), 401
```

`cuenta` is the account, `nombre` the name and `clave` the password. The database does not store the password. It stores its **hash**, the result of a calculation that cannot be undone, made together with a random value per account, the **salt**. To check a password, `check_password_hash` repeats that calculation with what was typed and compares. And it is slow on purpose, so that someone who takes the database can try only a few passwords per second.

Now follow the two paths. If the account exists, a slow hash is calculated. If it does not, the function ends earlier and none is calculated. With the same page and the same code, one answer can take much longer than the other. The cause is leaving early: OWASP calls it a *quick exit*.

## The fix: do the same in both cases

If there is no account, compare against a hash that belongs to nobody. It is built only once, when the program starts, with a random value that is thrown away:

```python
CLAVE_DE_NADIE = generate_password_hash(secrets.token_urlsafe())
```

And on signing in:

```python
cuenta = buscar_cuenta(nombre)
guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
coincide = check_password_hash(guardada, clave)
if cuenta is None or not coincide:
    return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
```

1. **`guardada`** (stored) is the account’s hash or nobody’s.
2. **`check_password_hash`** is always called, before deciding.
3. **A single `return`** for both cases: the same code and the same text, “the name or the password do not match”.

Nobody’s hash has to come from the same function as the others. If it is made with a lighter calculation, the work is different again.

## The test that looks after it

How do you test that the two answers cost the same? Measuring times is a bad idea: they change with the machine and with whatever it is doing, and the test would fail some times and not others. It is better to **count** how many times the hash is calculated.

This test uses `unittest`, which comes with Python, and a **test client**: an object that hands requests to the application inside the same program, without opening a port.

```python
class Entrar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_una_clave_equivocada_se_ve_igual_exista_o_no_la_cuenta(self):
        ana = self.taller.entrar("ana", "no es esta")
        nadie = self.taller.entrar("nadie", "no es esta")
        self.assertEqual(ana.codigo, nadie.codigo)
        self.assertEqual(ana.pagina, nadie.pagina)
        self.assertEqual(ana.hashes, nadie.hashes)
```

- **`setUp`** runs before each test and builds a new workshop (`Taller`), with a database just created. `addCleanup` notes that it has to be deleted at the end.
- **`entrar`** (sign in) sends the form and returns what can be observed: `codigo` (code), `pagina` (page) and `hashes`.
- **`assertEqual`** compares. If they are not equal, the test fails on that line and goes no further.

The account `ana` exists and `nadie` (nobody) does not. The test does not say which code or which text there has to be: it says they have to be equal.

First you run it **without** the fix, and it has to fail for the reason you expect. A test that passes before and after does not show that the fix works.

**What it does not show:** that the two take exactly the same time. Looking up a row that exists and one that does not are also different amounts of work, though much smaller. The test looks after the big difference.

> **Source:** which answers reveal whether an account exists, the code as a difference and the quick exit, adapted from “Authentication and Error Messages” in the [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation, our own case and programs. That response time also counts, from 6.3.8 in [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x15-V6-Authentication.md), by OWASP, under the same licence.
