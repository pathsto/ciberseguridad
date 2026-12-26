---
original: 203c80bf9e69
---
# From the flaw to the test, at both doors

**Help allowed: documentation** in parts 1 to 5: the class texts, OWASP’s guides and the Flask and Python documentation. They are for looking up how something is written, not for getting the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 190 minutes in six parts. You can stop at the end of any of them and carry on another day.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then build a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/08-entrar-y-recuperar/inicial taller08
cd taller08
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` turns it on in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We did not test the practice on Windows or on a Mac: if something comes out differently, write it down. The minutes for each part do not include this setup.

The programs keep their names and messages in Spanish. Each file is explained here:

| File | What it is |
| --- | --- |
| `taller/cuenta.py` | Sign-in and recovery. The flaws are here. It is the only file of the application you need to change |
| `taller/esquema.sql` | The tables. Look at `restablecimientos` (resets) |
| `apoyo.py` | Builds a test workshop, with its own database, message file and simulated clock |
| `explorar.py` | Shows what someone trying with `ana` and with `nadie` sees |
| `pruebas/test_cuenta.py` | Three tests already written. Yours are missing |
| `servir.py` | Optional: opens the workshop in the browser |

The rest of `taller/` deals with sessions, permissions and repairs. It works and you do not need to read it. Each class brings its own copy of the workshop: do not move files from one to another.

The case, the accounts and the passwords are fictional. `ana`, `bruno`, `tomas` and `carla` have an account; `nadie` (nobody) does not. In the programs, `clave` is the password, `nombre` the name, `cuenta` the account and `enlace` the link.

In `cuenta.py` you will find these pieces. They are used as they are:

| Piece | What it does |
| --- | --- |
| `ahora()` | The seconds shown by the application’s clock. In the tests, the simulated one |
| `buscar_cuenta(nombre)` | That account’s row, or `None` |
| `abierta()` | The connection to the database. What you change is saved with `con.commit()` |
| `dar_sesion(id)` | Opens the session and sends you to the list of repairs |
| `cortar_sesiones(id)` | Closes that account’s sessions |
| `escribir(para, texto)` | Adds a message to the file, instead of sending an email |

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller08` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- `500` instead of the code you expected, or a test that says `ERROR`: the application broke off. The reason is in the last lines of the message.
- If `pip` cannot download, carry on with the saved outputs, as explained below.

**If you cannot install Flask,** read the programs, write the predictions, the tests and the fix anyway, and compare with the outputs in the solution. In your report write “read”, not “run”.

## 1. What someone trying sees (25 min)

Read “Authentication and Error Messages” and “Login Throttling” in [OWASP’s authentication guide](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), and “URL Tokens” in the one on [password recovery](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html). Answer in your own words:

1. Why does the first version of the pseudocode reveal something even though both branches give the same message?
2. What should the failure count be associated with, and why not with the IP address?
3. How should the link’s address be built?

If the pages do not open, answer with the three readings in this class and the table in part 3, and write down that you did not check it against them. That is enough to carry on.

Now read the whole of `taller/cuenta.py`. Then:

4. **Prediction.** `explorar.py` tries with `ana` and with `nadie`. For each one, write which code, which notice and how many hashes you expect on signing in with a wrong password and on requesting the link.
5. Run `python3 explorar.py` and compare.
6. In point 4 of the output, whose link was it and whose password did it change? Find the line in `cambiar_clave` that allows it.
7. Look at the token in the message. What is it made of? If you knew what time it was requested, how many would you have to try?

**To pick up later:** save your answers and the output.

## 2. Making sign-in the same (25 min)

1. Run the tests that are already there:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. One fails, and it is the one from reading 1. On which line does it stop?
2. Fix `entrar` so that both answers have the same code, `401`, the same page and the same number of hashes. You will need `import secrets` at the top.
3. **One at a time.** Do it in three steps and run the tests after each one: first the code, then the text, then the hash. Write down on which line it stops each time.
4. Why is `CLAVE_DE_NADIE` calculated only once, outside the function? What would the test count if it were calculated inside?

**To pick up later:** save `cuenta.py` and the three outputs.

## 3. The limit, with a simulated clock (50 min)

These are the rules:

| Situation | What the server does |
| --- | --- |
| The first three failures in a row | Answers `401` |
| After the third failure | A 30-second wait. Each further failure doubles it, up to a cap of 900 |
| An attempt during the wait | Answers `429`, also with the right password. It does not calculate a hash, does not add a failure and does not lengthen the wait |
| Exactly when the wait is over | You can try again |
| Someone signs in properly | Their failure count goes back to zero |
| The name has no account | Exactly the same: it counts by the name typed |

1. **The tests first.** In `pruebas/test_cuenta.py`, inside `Entrar`, write one for each row:

   | Test | What it does |
   | --- | --- |
   | The wait | Three failures by `ana`; the fourth attempt, with the **right** password, answers 429 |
   | Also the same later | Six attempts in a row with `ana` and with `nadie`; in each one, it compares what was seen |
   | It grows and it ends | After three failures and 30 seconds, another failure. After 30 seconds it still has to wait; after 60, `ana` gets in |
   | The others do not wait | `ana` has to wait and `bruno` gets in |

   `self.taller.entrar(nombre, clave)` returns what was seen; two of those results can be compared whole with `assertEqual`. `self.taller.reloj.avanzar(segundos)` moves the clock forward by that many seconds, and `CLAVES["ana"]` is the right password.
2. **Prediction.** Without the limit, which ones will fail and which will pass? Run the tests and save the output:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-limite.txt
   ```

   `unittest` writes to the error output. `2>` sends it to the file.
3. There are two that pass without there being a limit. Which ones, and what are they for, then?
4. Write the limit in `cuenta.py`. A dictionary is enough, holding for each name typed how many failures there have been and until which second it has to wait. `fallos.get(nombre, (0, 0))` returns those two values, or zeros if the name is not there. To keep the dictionary in the application, so that each test workshop has its own:

   ```python
   def fallos():
       return current_app.extensions.setdefault("fallos", {})
   ```

   `fallos` means failures.
5. Run the tests until they all pass and save the output in `despues-limite.txt`.
6. **Break it on purpose.** Make it count failures only if the account exists. Which test fails, and on which attempt? Put it back as it was.
7. Someone tries the password `taller2027` once with each of 500 accounts. How many times does your application answer 429? Write two measures that would help and what each one lets through.

**To pick up later:** save `cuenta.py`, `test_cuenta.py` and the two outputs.

## 4. The link (55 min)

| Situation | What the server does |
| --- | --- |
| Someone requests a link | Answers `200` and the same page, whether or not the account exists. Only if it exists, it saves a row and writes a message |
| The token | Comes from `secrets`, with 16 bytes or more. Its hash is what stays in the database: `huella(token)`, in `taller/ingreso.py`, calculates the SHA-256 |
| The address | Comes from `current_app.config["DIRECCION"]` |
| The link works | For 30 minutes and only once, for the account in the stored row, whatever the form says |
| The link does not work | Answers `400` and changes nothing. `enlace_malo()` (bad link) is already written |
| The new password is short | Answers `400` and the link keeps working |
| The password changes | That account’s other links stop working, its sessions are closed and its wait is cleared |

1. **The tests first**, inside `Recuperar`:

   | Test | What it checks |
   | --- | --- |
   | The same on requesting | `ana` and `nadie` see the same, and there is a single message, for `ana@correo.example` |
   | The address | With the header `{"Host": "otro.example"}`, the link starts the same as always |
   | In plain view | The link’s token is not in any row |
   | Used | The second time it does not change the password |
   | Expired | 31 minutes later it does not change the password |
   | From another account | With `ana`’s link and `bruno` in the form, `bruno`’s password is still his own |

   You have `pedir_enlace(nombre, cabeceras)`, which requests a link with those headers; `mensajes()`, which gives a list of dictionaries with `para` (to) and `texto` (text); `enlace()`, which gives the address in the last message; `restablecimientos()`, which gives the stored rows; and `restablecer(enlace, nombre, clave)`, which sends the new password. The new password can be `NUEVA`. You check that it did not change by **signing in**: the form’s code is what the application says it did.
2. **Prediction.** How many fail? Run them and save the output in `antes-enlace.txt`. You can stop here: save `test_cuenta.py` and the output, and carry on with the fix another day.
3. Fix `pedir_enlace`, `buscar_enlace` and `cambiar_clave`. If you prefer, one test at a time.
4. For it to work only once, the link has to be **used up** in the same operation that changes the password, before the `commit`. You can delete the row. `DELETE FROM restablecimientos WHERE huella = ?` returns a result with `rowcount`, the number of rows it deleted: if it is not 1, another request has just used it.
5. Run everything, save the output in `despues-enlace.txt` and run `explorar.py` again. Compare with the output from part 1.

**Optional.** `python3 servir.py` opens the workshop at `http://127.0.0.1:8018`, only for your machine, and shows a random password for each account. The links end up in `mensajes.jsonl`. Stop it with Ctrl and C. Notice that the terminal shows each address requested, with the token: that is why it should expire soon and work only once.

**To pick up later:** save `cuenta.py`, `test_cuenta.py` and the outputs.

## 5. The checker and what is missing (15 min)

1. Run it from `taller08`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/08-entrar-y-recuperar/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\08-entrar-y-recuperar\comprobar.py .`

   It works on a copy. First it sends requests of its own to your application. Then it makes fifteen changes to it, one at a time, and each change has to make one of your tests fail. Each line starts with `bien` (fine) or `FALLA` (failure). A «Todo bien» (all fine) does not say that your predictions and your explanations are right.
2. Write three things that your tests do **not** show about this workshop’s sign-in or recovery. At least one has to be about time.

**To pick up later:** save the output and your list.

## 6. No help: the chess club (20 min)

On paper. Fictional case. A club has its own application. `irene` is a member; `nadie` is not. `buscar` returns a member’s record or `None`; `comprobar` calculates a hash and says whether the password matches, and `huella` calculates the SHA-256. The tokens come from `secrets`.

```python
fallos = {}
enlaces = {}  # huella del token -> a quién pertenece y cuándo vence


def entrar(escrito, clave, ahora):
    cantidad, hasta = fallos.get(escrito, (0, 0))
    if ahora < hasta:
        return 429
    socia = buscar(escrito.strip().lower())
    guardada = socia["clave"] if socia else CLAVE_DE_NADIE
    coincide = comprobar(guardada, clave)
    if socia and coincide:
        fallos.pop(escrito, None)
        return 200
    cantidad += 1
    espera = min(60 * 2 ** (cantidad - 3), 1800) if cantidad >= 3 else 0
    fallos[escrito] = (cantidad, ahora + espera)
    return 401


def cambiar_clave(token, nueva, ahora):
    enlace = enlaces.get(huella(token))
    if enlace is None or ahora > enlace["vence"]:
        return 400
    if len(nueva) < 15:
        del enlaces[huella(token)]
        return 400
    enlace["socia"]["clave"] = hash_de(nueva)
    return 200
```

`escrito` is the name as typed, `ahora` the current second, `cantidad` the number of failures, `hasta` the second until which it has to wait, `socia` the member, `nueva` the new password and `vence` when it expires. The comment says that `enlaces` goes from the token’s hash to who it belongs to and when it expires. `.strip()` removes the spaces at the ends and `.lower()` turns everything into lower case. Each row starts from zero, the requests go one per second and the links have just been requested:

| | What is sent |
| --- | --- |
| A | Four wrong passwords with `irene` |
| B | Four wrong passwords with `nadie` |
| C | One wrong password with `irene`, another with `Irene`, another with `IRENE` and another with `irene` and a space at the end |
| D | Irene’s link with a 5-letter password and, afterwards, the same link with a 20-letter one |
| E | Irene’s link with a 20-letter password and, afterwards, the same link with another 20-letter one |

Whoever wrote it noted: “On signing in, a member and anyone else get the same codes, also after several failures. Nobody can try four passwords in a row against a member. And each link works only once, because it is deleted”.

Hand in:

- the codes each row returns;
- a verdict on each of the three sentences in the note, with the row that supports it or refutes it;
- the minimal change for each flaw, and the test that would show it;
- what you cannot know about recovery with what is here.

**To pick up later:** save your answer before opening the solution.
