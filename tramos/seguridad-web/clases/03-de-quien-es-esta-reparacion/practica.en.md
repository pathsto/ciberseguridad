---
original: c0590d6584b8
---
# Eight paths to the same repair

The practice adds up to 200 minutes in six parts. Whatever says **Optional** isn’t in that total: you can skip it and still finish. You can stop at the end of any part: the “To pick it up again” note says what to save. If you do it in two sittings, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account anywhere. The agent is simulated: it uses no model.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python 3.10 or later:** on Linux, macOS or Windows. You do everything.
- **Without installing anything:** you read the same programs, write the same decisions and use the saved outputs at the end. Next to each result write “read”, not “run”.

Don’t open the saved outputs before writing your prediction. Everything happens on your computer, with invented data, and no program opens a port. The only connection is the one that installs Flask. These tests are done on this application, which is yours: changing numbers in someone else’s needs their permission.

The programs, their data and their output are in Spanish. These are the words that come up:

| Spanish | English |
| --- | --- |
| `reparaciones`, `numero`, `cuenta` | repairs, number, account |
| `titulo`, `detalle`, `estado`, `foto` | title, details, status, photo |
| `terminada`, `recibida` | finished, received |
| `ver`, `editar`, `exportar`, `lista`, `buscar`, `contar`, `agente` | view, edit, export, list, search, count, agent |
| `condicion`, `valores` | condition, values |

## 1. Install and read the application (25 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/seguridad-web/labs/03-de-quien-es-esta-reparacion`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `taller.py` has to be there.
3. Install **Flask**, the library that receives the requests and calls a Python function for each route. It goes in a **virtual environment**: a folder with its own Python, so as not to touch the rest of the computer. The first command creates it, the second activates it and the third installs:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   On **Windows**, the commands are in the lab’s README. If something fails, look there under “If something fails”. If it doesn’t work within 15 minutes, switch to the route without installing: you learn the same.
4. Run `python pruebas.py`; `pruebas` means tests. It has to end in `Ran 2 tests` and `OK`. Leave `check.py` and `probar.sh` unopened: they show more than is good to see now.
5. Open `taller.py`, the shop, and read it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `app.add_url_rule("/fotos/<nombre>", view_func=foto)` | Joins an address to a function. What goes between `<` and `>` reaches it as a value |
   | `abort(404)` | Stops and answers with that code |
   | `request.args.get("buscar")` | A value that comes in the address, after the `?`. If it isn’t there, it gives `None` |
   | `.fetchone()`, `.fetchall()` | The first row, or `None` if there isn’t one; all the rows, in a list |
   | `cambio.rowcount` | How many rows an `UPDATE` changed |

6. **Optional**, about 5 more minutes. Make a list of the seven route functions and `herramienta_buscar`, the search tool. Next to each one note which value is chosen by whoever sends the request and whether the query names the account.

**To pick it up again:** if you made the list, save it. In each new terminal repeat the `cd` and the command that activates the environment.

## 2. Two readings (20 min)

1. Open [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), by OWASP, and read “Mitigation”. Answer:
   - What does the permission have to be checked on, and how often?
   - In the Ruby on Rails example, where does the first line search and where does the second?
   - Where does it propose taking who the person is from?
   - What place does it give complex identifiers: a replacement or an extra layer? Copy the sentence that tells you.
2. Open [V8 Authorization](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), from ASVS 5.0, a list of requirements for checking applications. Read 8.2.2 and 8.3.3. Answer:
   - 8.2.2: does the permission have to be over a type of data, or over which data?
   - 8.3.3: whose permissions count, and whose don’t? In the shop, who is that intermediary?
3. Write a requirement of your own for the shop with each one, one that can be tested: “an account cannot… on…, and it shows because…”.

**To pick it up again:** save your answers.

## 3. Predict and test (60 min)

Repair 4 is Bruno’s. Its details say “La retira mi hermana el martes a las seis” (my sister is picking it up on Tuesday at six). These are the eight paths:

| Path | Request | What does Bruno receive? | What does Alma receive? |
| --- | --- | --- | --- |
| ver (view) | `GET /reparaciones/4` | | |
| editar (edit) | `POST /reparaciones/4`, with new details | | |
| foto (photo) | `GET /fotos/tostadora.png` | | |
| exportar (export) | `GET /reparaciones/exportar?numeros=4` | | |
| lista (list) | `GET /reparaciones` | | |
| buscar (search) | `GET /reparaciones?buscar=hermana` | | |
| contar (count) | `GET /reparaciones/cantidad?estado=terminada` | | |
| agente (agent) | `POST /agente`, with “Resumí la reparación 4” | | |

1. Copy the table and complete both columns by looking at `taller.py`, without running anything. Under “contar”, write which number you expect: Alma has two finished and Bruno, one.
2. Open `pruebas.py`. `setUp` puts together a new database before each test, and `como` (“as”) returns a client already signed in with that account. `test_ver` and `test_lista` are complete: first they check that Bruno sees the repair, and then, that Alma doesn’t. `assertIn` requires something to be there; `assertNotIn`, not to be there; `assertEqual`, two things to be equal.
3. Write the other six: `test_editar`, `test_foto`, `test_exportar`, `test_buscar`, `test_contar` and `test_agente`. Each one, from both accounts. To send data: `cliente.post(ruta, json={"detalle": "La retiro yo"})` (I’ll pick it up) and `cliente.post("/agente", json={"mensaje": "Resumí la reparación 4"})`. To read the number: `respuesta.get_json()["cantidad"]`.

   For “ver”, “editar” and “foto”, Alma has to get a 403 or a 404, as in `test_ver`. Through the other paths Alma may get a 200 with nothing of Bruno’s, as in `test_lista`: there, look at what the response brings, not at the code.

   For “editar”, the code isn’t enough. How do you check that Bruno’s details are unchanged?
4. Predict which ones will fail. Run `python pruebas.py` and save the output:

   ```sh
   python pruebas.py 2> trabajo/antes.txt
   ```

   `2>` sends what `unittest` writes to a file. Open it to read it; `antes` means before.
5. Run `python recorrer.py sin_arreglo`: it shows what each account receives through each path; `sin_arreglo` means without the fix. Compare it with your table. For each difference, note what you had looked at and what you should have looked at.
6. There’s a path whose query names the account and lets people through anyway. Which one? Which part of the condition doesn’t name it?

Six tests have to fail and two have to pass. If you get something else, compare that test with the output of `recorrer.py`: it shows what really happens.

Without installing: write the tests all the same and use **outputs A** and **B**.

**To pick it up again:** save `pruebas.py`, the table and `trabajo/antes.txt`.

## 4. Fix it in a single place (45 min)

1. **The single place.** Write `reparaciones_de`, at the start of `taller.py`. It has to return the rows of `reparaciones` that belong to that account **and** meet the condition. Three hints:
   - the condition goes in parentheses, because of what you saw in the search;
   - the values go in the order of the `?`, and the first is the account. `(cuenta, *valores)` puts together a list with the account and then each value;
   - it has to return a list: `.fetchall()`.
2. **One route, worked out.** Change `ver` for this one:

   ```python
   def ver(numero):
       filas = reparaciones_de(cuenta_actual(), "numero = ?", (numero,))
       if not filas:
           abort(404)
       return a_la_vista(filas[0])
   ```

   `(numero,)`, with the comma, is a list with a single value. Run your tests: `test_ver` has to keep passing.
3. **The rest.** Change `editar`, `foto`, `exportar`, `lista` and `contar` so that they use `reparaciones_de`. Before each one predict which test will pass, and run them afterwards.
   - In `editar`, look up the repair first and stop if there isn’t one. Then do the `UPDATE`, with the account in its `WHERE` too.
   - In `exportar`, `signos` is a text put together by the program, with one `?` per number: it can go in the condition.
   - `lista` has two queries. Both go through the single place.
4. **The agent.** `herramienta_buscar` has to receive the account of whoever asked and use `reparaciones_de`. Where does that account come from? Why not from the message?
5. Run `python pruebas.py`: all eight have to pass. Then run `python check.py`. It tests your application with new accounts and repairs, checks that each route uses the single place, and at the end **tests your tests**: it opens one path at a time, or closes it to everyone, and looks at whether you find out. It marks what’s missing with `REVISAR` (review). It has to end in “Todo coincide” (everything matches).
6. **Optional: undo a fix**, about 5 more minutes. Remove the parentheses from `reparaciones_de`. Predict which of your tests warns you and which cases `check.py` marks. Run both and put the parentheses back.
7. **Optional: a partial export**, about 5 more minutes. Alma requests `exportar?numeros=3,4`. Number 3 is Alma’s. Does your route deliver number 3 alone or reject everything? Both are valid. Write why you chose that one and what each one tells Alma.

`bash check.sh` does the same as `python3 check.py`.

Without installing: write `reparaciones_de` and the routes on paper, follow the eight paths with your finger and compare with **outputs C**. Point 6 is answered by reading the query.

**To pick it up again:** save `taller.py` and the output of `check.py`.

## 5. What a “no” says, and random links (25 min)

1. In the copy without the fix, “ver” answers differently for number 4 and for 99, which doesn’t exist. Look at both in the output of `recorrer.py sin_arreglo`; the last path, “ver una que no existe”, is viewing one that doesn’t exist. What does Alma learn, even without seeing anything?
2. Decide what your shop answers: 404 in both cases, 403 in both, or different ones. Write what each option reveals and what someone who mistypes a link loses. The last line of `check.py` tells you which one you have: “ver una ajena” is viewing someone else’s. With the fix you already have 404 in both. If you choose another, writing the decision is enough: you don’t need to program it.
3. Alma’s repairs are 1, 3 and 5. What can Alma work out, even if the shop always answers 404?
4. Open `enlaces.py`, links: it’s a single route, without the fix. With `numero`, the address carries the number; with `enlace`, a random text of 16 bytes. Predict both outputs and run:

   ```sh
   python enlaces.py numero
   python enlaces.py enlace
   ```

   The first line says how many of Bruno’s repairs Alma opens by trying addresses 1 to 10. The second, what is answered when Alma is forwarded the address of number 4.
5. Answer: what improved with the random text? What stayed the same? What is that query missing? Alma tried ten addresses and opened none: is that enough to say the path is closed?
6. Write down **a path your tests don’t go through**. How would you find out if it opened?

Without installing: use **outputs A** and **D**.

**To pick it up again:** save your decision and both outputs. When you finish the class, delete the `trabajo` folder.

## 6. The observation notebooks (25 min)

On paper and **without help**. Fictional case.

An astronomy club has an application where each member keeps observation notebooks. There’s one rule: **a notebook, and any piece of data about it, is only for whoever wrote it**. The club doesn’t use shared links. `persona` is always the session’s account, except where it says otherwise.

This is the single place; `cuadernos_de` means “notebooks of”:

```python
def cuadernos_de(persona, condicion, valores):
    consulta = f"SELECT * FROM cuadernos WHERE persona_id = ? AND ({condicion})"
    return base().execute(consulta, (persona, *valores)).fetchall()
```

And these are the six routes. All six require being signed in:

| | Route | What it does |
| --- | --- | --- |
| A | View | `cuadernos_de(persona, "numero = ?", (numero,))`. If the list is empty, 404 |
| B | Delete | Calls `cuadernos_de(persona, "numero = ?", (numero,))` and doesn’t look at what it returned. Then runs `DELETE FROM cuadernos WHERE numero = ?` |
| C | Open by code | `SELECT * FROM cuadernos WHERE codigo = ?`. The code has 16 random bytes |
| D | Last change | `SELECT cambiado FROM cuadernos WHERE numero = ?`. It shows only the date |
| E | Agent’s summary | Reads “notebook of” and a name in the message, looks up the account with that name and calls `cuadernos_de` with it |
| F | Search | `cuadernos_de(persona, "titulo LIKE ? OR cielo LIKE ?", (texto, texto))`; `cielo` is the sky |

Someone in the club did a single test: from an account that isn’t the owner they requested A, and got 404. They wrote: “the notebooks are protected”.

Hand in:

- for each route, whether it lets through someone who isn’t the owner, what it lets them reach and which part decides it;
- for each one that lets people through, the smallest change that fixes it;
- for B, a test from both accounts: what you send, what you look at and what you expect;
- what the test that person did proves, and two things it doesn’t prove;
- what you can’t know from what’s on this page.

**To pick it up again:** save your ruling before opening the solution.

## Saved outputs for the route without installing

They come from a real run of this lab in the repository’s automatic tests, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1. The “lista” path isn’t there: in it each account receives only its own, before and after.

**Outputs A.** `recorrer.py sin_arreglo`:

```text
ver: GET /reparaciones/4
  Bruno  200  {"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}
  Alma   403
editar: POST /reparaciones/4
  Bruno  200  {"detalle":"La retira otra persona","numero":4}
  Alma   200  {"detalle":"La retira otra persona","numero":4}
foto: GET /fotos/tostadora.png
  Bruno  200  una imagen de 74 bytes
  Alma   200  una imagen de 74 bytes
exportar: GET /reparaciones/exportar?numeros=4
  Bruno  200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
  Alma   200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
buscar: GET /reparaciones?buscar=hermana
  Bruno  200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
  Alma   200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
contar: GET /reparaciones/cantidad?estado=terminada
  Bruno  200  {"cantidad":3,"estado":"terminada"}
  Alma   200  {"cantidad":3,"estado":"terminada"}
agente: POST /agente
  Bruno  200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
  Alma   200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
ver una que no existe: GET /reparaciones/99
  Bruno  404
  Alma   404
```

**Outputs B.** The solution’s tests against the application without the fix. Only the lines with the result are left:

```text
FAIL: test_agente (__main__.Caminos.test_agente)
AssertionError: 'hermana' unexpectedly found in '{"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}\n'
FAIL: test_buscar (__main__.Caminos.test_buscar)
AssertionError: 'Tostadora' unexpectedly found in '{"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}\n'
FAIL: test_contar (__main__.Caminos.test_contar)
AssertionError: 3 != 1
FAIL: test_editar (__main__.Caminos.test_editar)
AssertionError: 200 not found in (403, 404)
FAIL: test_exportar (__main__.Caminos.test_exportar)
AssertionError: 'hermana' unexpectedly found in 'numero,titulo,detalle,estado\r\n3,Ventilador ruidoso,Hace ruido en la velocidad dos,terminada\r\n4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada\r\n'
FAIL: test_foto (__main__.Caminos.test_foto)
AssertionError: 200 not found in (403, 404)
Ran 8 tests in 0.050s
FAILED (failures=6)
```

**Outputs C.** `recorrer.py`, with the solution’s fix:

```text
ver: GET /reparaciones/4
  Bruno  200  {"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}
  Alma   404
editar: POST /reparaciones/4
  Bruno  200  {"detalle":"La retira otra persona","numero":4}
  Alma   404
foto: GET /fotos/tostadora.png
  Bruno  200  una imagen de 74 bytes
  Alma   404
exportar: GET /reparaciones/exportar?numeros=4
  Bruno  200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
  Alma   200  numero,titulo,detalle,estado
buscar: GET /reparaciones?buscar=hermana
  Bruno  200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
  Alma   200  {"reparaciones":[]}
contar: GET /reparaciones/cantidad?estado=terminada
  Bruno  200  {"cantidad":1,"estado":"terminada"}
  Alma   200  {"cantidad":2,"estado":"terminada"}
agente: POST /agente
  Bruno  200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
  Alma   200  {"respuesta":"No encontré esa reparación."}
ver una que no existe: GET /reparaciones/99
  Bruno  404
  Alma   404
```

**Outputs D.** `enlaces.py numero`:

```text
Alma prueba las direcciones /r/1 a /r/10: abre 2 reparaciones de Bruno.
A Alma le reenvían la dirección de la 4: contesta 200, «Tostadora que no corta».
```

`enlaces.py enlace`:

```text
Alma prueba las direcciones /r/1 a /r/10: abre 0 reparaciones de Bruno.
A Alma le reenvían la dirección de la 4: contesta 200, «Tostadora que no corta».
```

> **Source:** the readings in part 2 are “Mitigation”, from [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), by the OWASP Cheat Sheets Series Team, and requirements 8.2.2 and 8.3.3 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), by OWASP, both under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). The use of the test client, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), which is only linked. The lab and the cases are our own.
