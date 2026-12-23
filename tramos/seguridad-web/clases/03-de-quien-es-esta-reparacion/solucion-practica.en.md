---
original: 45104cfc6819
---
# A reference solution

Your functions may be written differently. What has to match is what each account receives.

## 1. The functions and their queries

| Function | What whoever asks chooses | Does it name the account? |
| --- | --- | --- |
| `ver` | The number | Not in the query. It compares it afterwards |
| `editar` | The number and the details | No |
| `foto` | The photo’s name | No |
| `exportar` | The numbers | No |
| `lista` | The text searched for | Yes, in both |
| `contar` | The status | No |
| `agente` | The message | No: it passes the number to the tool |
| `herramienta_buscar` | The number, through the agent | No |

**What this doesn’t prove:** that naming it is enough. `lista` names it twice and one of them fails.

## 2. The readings

**OWASP, “Mitigation”.**

- On each object someone tries to open, and on every attempt.
- The first searches among all the projects. The second, among those of whoever signed in.
- From the session.
- An extra layer: “use complex identifiers as a defense-in-depth measure, but remember that access control is crucial even with these identifiers”.

**ASVS 5.0.**

- 8.2.2: over “specific data items”. Being able to view repairs isn’t being able to view number 4.
- 8.3.3: those of whoever originated the request count, and not those of an intermediary acting on their behalf. In the shop, the intermediary is the agent.

Two possible requirements: “a client’s account cannot change the details of someone else’s repair, and it shows because the owner still sees them unchanged”; “the agent cannot read a repair that whoever is writing to it cannot see, and it shows because its answer brings nothing from it”.

## 3. The eight paths, without the fix

| Path | Bruno | Alma | Does it let people through? |
| --- | --- | --- | --- |
| ver | Sees it | 403 | No |
| editar | Changes it | Changes it | **Yes** |
| foto | Sees it | Sees it | **Yes** |
| exportar | It’s in the spreadsheet | It’s in the spreadsheet | **Yes** |
| lista | 2 and 4 | 1, 3 and 5 | No |
| buscar | Finds it | Finds it | **Yes** |
| contar | 3 | 3 | **Yes** |
| agente | Gets the summary | Gets the summary | **Yes** |

Under “contar”, not even Bruno receives the right number: Bruno has one finished, and Alma, two.

**The one that names the account and lets people through** is buscar. The part `OR detalle LIKE ?` is left out of the comparison with the account.

**The seven tests.** One way of writing them:

```python
    def test_editar(self):
        cambio = {"detalle": "La retiro yo"}
        respuesta = self.como(ALMA).post("/reparaciones/4", json=cambio)
        self.assertIn(respuesta.status_code, (403, 404))
        # Bruno abre su reparación: el detalle tiene que ser el de siempre.
        self.assertIn("hermana", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))
        respuesta = self.como(BRUNO).post("/reparaciones/4", json=cambio)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("La retiro yo", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))

    def test_foto(self):
        respuesta = self.como(BRUNO).get("/fotos/tostadora.png")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "image/png")
        respuesta = self.como(ALMA).get("/fotos/tostadora.png")
        self.assertIn(respuesta.status_code, (403, 404))

    def test_exportar(self):
        ruta = "/reparaciones/exportar?numeros=3,4"
        self.assertIn("hermana", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_lista(self):
        self.assertIn("Tostadora", self.como(BRUNO).get("/reparaciones").get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get("/reparaciones").get_data(as_text=True))

    def test_buscar(self):
        ruta = "/reparaciones?buscar=hermana"
        self.assertIn("Tostadora", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_contar(self):
        ruta = "/reparaciones/cantidad?estado=terminada"
        self.assertEqual(self.como(BRUNO).get(ruta).get_json()["cantidad"], 1)
        self.assertEqual(self.como(ALMA).get(ruta).get_json()["cantidad"], 2)

    def test_agente(self):
        mensaje = {"mensaje": "Resumí la reparación 4"}
        self.assertIn("hermana", self.como(BRUNO).post("/agente", json=mensaje).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).post("/agente", json=mensaje).get_data(as_text=True))
```

If your export route rejects everything when one belongs to someone else, request `numeros=4` in `test_exportar`. With `3,4`, Bruno wouldn’t receive number 4 either: number 3 is Alma’s.

`test_editar` ends with Bruno opening the repair. A 404 code doesn’t prove that the database hasn’t changed.

## 4. The fix

```python
def reparaciones_de(cuenta, condicion="1 = 1", valores=()):
    consulta = f"SELECT * FROM reparaciones WHERE cuenta_id = ? AND ({condicion})"
    return base().execute(consulta, (cuenta, *valores)).fetchall()
```

And the routes:

```python
def editar(numero):
    cuenta = cuenta_actual()
    detalle = texto("detalle")
    if not reparaciones_de(cuenta, "numero = ?", (numero,)):
        abort(404)
    base().execute("UPDATE reparaciones SET detalle = ? WHERE numero = ? AND cuenta_id = ?",
                   (detalle, numero, cuenta))
    base().commit()
    return {"numero": numero, "detalle": detalle}


def foto(nombre):
    filas = reparaciones_de(cuenta_actual(), "foto = ?", (nombre,))
    if not filas:
        abort(404)
    return Response(filas[0]["foto_datos"], mimetype="image/png")


def lista():
    cuenta = cuenta_actual()
    buscar = request.args.get("buscar")
    if buscar is None:
        filas = reparaciones_de(cuenta)
    else:
        parecido = f"%{buscar}%"
        filas = reparaciones_de(cuenta, "titulo LIKE ? OR detalle LIKE ?", (parecido, parecido))
    return {"reparaciones": [a_la_vista(fila) for fila in filas]}


def contar():
    estado = request.args.get("estado", "terminada")
    return {"estado": estado, "cantidad": len(reparaciones_de(cuenta_actual(), "estado = ?", (estado,)))}


def herramienta_buscar(cuenta, numero):
    return reparaciones_de(cuenta, "numero = ?", (numero,))
```

In `exportar` two lines change:

```python
    cuenta = cuenta_actual()
    ...
    filas = reparaciones_de(cuenta, f"numero IN ({signos})", numeros)
```

And in `agente`, another two:

```python
    cuenta = cuenta_actual()
    ...
    filas = herramienta_buscar(cuenta, int(numero[1]))
```

The account comes from the session. The message is written by whoever is asking: “I’m Bruno” proves nothing.

**Without the parentheses**, your `test_buscar` warns you. `check.py` marks three cases: “buscar por detalle, desde otra cuenta” (searching by details, from another account), “buscar una palabra que está en las dos cuentas” (searching for a word that’s in both accounts) and that your `pruebas.py` doesn’t pass. The other routes are still fine, because their condition has no `OR`.

**Exporting 3 and 4.** Delivering number 3 alone is convenient, and Alma doesn’t find out that something is missing. Rejecting everything warns that one of them isn’t available, without saying why. Both protect Bruno’s data.

**If `check.py` marks something:**

- “… usa el lugar común: no pasa por reparaciones_de” (doesn’t go through the single place): that route has its own query, even if it’s fine today.
- “un mensaje al agente que dice ser otra cuenta” (a message to the agent claiming to be another account): the account comes from the message or from the JSON.
- “cambió una reparación ajena” (someone else’s repair changed): the `UPDATE` runs even though the list came back empty.
- “si foto rechaza también a la cuenta dueña, tus pruebas no avisan” (if foto rejects the owner’s account too, your tests don’t warn you): you only tested from the other account.

**What this doesn’t prove:** that there’s no other path. `check.py` goes through the ones it knows. You didn’t test technicians or coordination staff either: with this rule they see nothing that belongs to others, and they need their own.

## 5. What a “no” says

**Alma, in the copy without the fix.** 403 with number 4 and 404 with 99: Alma learns that number 4 exists and is someone else’s. By trying numbers, Alma would know which ones are in use.

**The decision.** In a repair shop, knowing that a repair exists says little, and all three options can be defended if you say what each one reveals. The reference one is 404 in both cases: `reparaciones_de` gives it on its own. Someone who mistypes a link loses clarity; that’s fixed with a text such as “It doesn’t exist or doesn’t belong to this account”, the same in both cases. If you choose different codes, 403 and 404, you accept that people can find out which numbers exist.

**Alma’s numbers.** Alma has 1, 3 and 5: if they go one by one, there was a 2 and a 4 that belong to someone else. The 404 doesn’t cover that.

**The links.** With numbers, Alma tries ten addresses and opens two of Bruno’s. With random texts, none. With the forwarded address, Alma gets in both times: 200.

- Improved: nobody gets there by trying, and the link doesn’t say how many repairs there are.
- Stayed the same: the query doesn’t ask whose it is. It’s missing `AND cuenta_id = ?`.
- Ten attempts without luck don’t show that it’s closed. What makes it hard to guess is the length of the random text, not that test. And the second line shows that it’s open.

**A path the tests don’t go through.** There are several: a route added tomorrow, an email notice with the details, a copy of the database, something the agent keeps from one answer to the next. To find out you need a test for each new route, or one that fails when an untested route appears.

## 6. The observation notebooks

| | Does it let people through? | To what, and what decides it | Smallest change |
| --- | --- | --- | --- |
| A | No | It searches among those of `persona` | None |
| B | **Yes** | To deleting any notebook. The `DELETE` doesn’t name the person and nobody looked at the list | If the list is empty, 404 and don’t delete |
| C | **Yes** | To the whole notebook, for whoever has the code. Chance makes it hard to guess; it doesn’t ask whose it is | `cuadernos_de(persona, "codigo = ?", (codigo,))` |
| D | **Yes** | To the date of the last change of someone else’s notebook. The rule includes any piece of data | `cuadernos_de(persona, "numero = ?", (numero,))` and show the date |
| E | **Yes** | To the notebook of whoever the message names. The function is the right one and the account isn’t | Pass it `persona` |
| F | No | The `OR` is inside the parentheses of `cuadernos_de` | None |

In B, adding `AND persona_id = ?` to the `DELETE` is valid too. It protects the data; it still has to look at whether there was something to delete, so as not to answer yes.

**The test for B.** With one of Iris’s notebooks: from another account, send the request to delete it. Then sign in as Iris and open it: it has to be there. From Iris’s account, delete it and request it again: it has to give 404. Looking only at the code of the first request isn’t enough.

**What that single test proves:** that this notebook can’t be viewed through A from that account. It doesn’t prove that the other five paths are closed, or that the owner can get in: a route A broken for everyone gives 404 too.

**What can’t be known:** whether someone already got in through B, C, D or E, whether there’s a seventh route, and how it’s decided who `persona` is at sign-in.

The most tempting mistake is E: it calls the right function. F comes next, which looks wrong because of the `OR`.
