---
original: ec3781502b30
---
# A reference solution

There are many correct solutions. Compare what each request answers and what gets logged, not the lines. The code and the output are from the lab’s test, run in CI on 26 December 2026 with Python 3.12.3 and Flask 3.1.3.

## 1. Read and prepare

- The original error is left in `e.original_exception`. In debug mode, Flask doesn’t use the function that handles the 500: it shows its debugger.
- From OWASP’s list, session identifiers, access tokens and passwords pass through this application.
- You can repeat if the client knows that the request is idempotent even though the method isn’t, or if it can detect that the first one was never applied. Part 4 builds the first.

## 2. The message and the log

- Number 3 fails. Vera sees a page in English that says “Internal Server Error”, with nothing to pass on to whoever helps. In the terminal there’s the traceback, which Flask writes on its own, without a case number or an account.
- The secrets: `prueba-123` in `formulario`, and the agent’s token in `cabeceras`. If the failure had been logged with that function, Vera’s cookie would be there too. A wrong password matters as well: it’s often the one for another site.
- In `registro.py`:

  ```python
  def anotar(suceso, error=None, **datos):
      """Agrega un renglón. `error` es la excepción, si la hay. / Adds a line. `error` is the exception, if any."""
      persona = g.get("persona")
      campos = {"metodo": request.method, "ruta": request.path,
                "cuenta": persona["usuario"] if persona else None, **datos}
      registro.log(logging.ERROR if error else logging.INFO, suceso, exc_info=error, extra={"datos": campos})
  ```

- The file is deleted because what was written doesn’t change with the code. In an application in use you’d also have to change the token and tell that person, and look for the copies.
- In `fallas.py`:

  ```python
  def agregar_fallas(app):
      @app.errorhandler(InternalServerError)
      def contestar_falla(error):
          caso = secrets.token_hex(4)
          anotar("falla", error=error.original_exception or error, caso=caso)
          if request.path.startswith("/api/"):
              return jsonify(error="No pudimos terminar el pedido. No sabemos si una parte se hizo.", caso=caso), 500
          return render_template("falla.html", caso=caso), 500
  ```

- In `falla.html`, after the number:

  ```html
      <p>No pudimos terminar lo que pediste. Antes de repetirlo, mirá en <a href="/arreglos">la lista</a> si ya está hecho.</p>
      <p>Si vuelve a pasar, avisale a mantenimiento y pasale el número de caso.</p>
  ```

  It says: “We couldn’t finish what you asked for. Before repeating it, look at the list to see whether it’s already done. If it happens again, tell maintenance and give them the case number”. “Nothing was stored” would be a promise: this function doesn’t know at which line the program stopped.
- The function is `fecha_corta`, and the value, `2026-12-05 11:40`: it lacks the seconds the format asks for. `fromisoformat` reads both forms:

  ```python
  def fecha_corta(creado_en):
      """2026-12-02 18:25:00 -> 02/12/2026"""
      return datetime.fromisoformat(creado_en).strftime("%d/%m/%Y")
  ```

**What this doesn’t prove:** that there are no other failures. The log tells of the ones that happened.

## 3. The response that didn’t arrive

| Case | Observed | Why |
| --- | --- | --- |
| 1. No key, a timeout | 1 | The server stored before the delay |
| 2. No key, again | 2 | For the server they’re two different requests |
| 3. With a key, a timeout | 1 | Same as 1: the key doesn’t prevent the timeout |
| 4. With a key, again | 1 | The database rejected the second row and the first was the answer |

- The line that explains it is `arreglo guardado`, with `arreglo=4`, `ruta=/api/arreglos` and `cuenta=agente`. The agent said “no answer” and the repair was there.
- The server’s terminal shows a 201 for that request. It says what the server answered. Nobody was waiting any more on the other side.
- Asking for the list before repeating isn’t enough because the first request may be stored after you looked. And an identical one may belong to another operation.

## 4. One key per operation

In `esquema.sql`, the two new lines go at the end of the `arreglos` table, with a comma after `CURRENT_TIMESTAMP`:

```sql
    clave_operacion TEXT,
    UNIQUE (creado_por, clave_operacion)
```

The database is created again because `esquema.sql` is only read on creating it: changing the file doesn’t change a table that already exists.

In `base.py`:

```python
def guardar_arreglo(datos, persona, clave=None):
    """Devuelve el número y si es nuevo. El número es None si esa clave ya se usó con otro contenido.
    Returns the number and whether it's new. The number is None if that key was used with other content."""
    base = abrir()
    try:
        numero = base.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por, clave_operacion) VALUES (?, ?, ?, ?, ?)",
            (datos["titulo"], datos["detalle"], datos["sector"], persona["id"], clave),
        ).lastrowid
        base.commit()
        return numero, True
    except sqlite3.IntegrityError:
        base.rollback()
        anterior = base.execute(
            "SELECT * FROM arreglos WHERE creado_por = ? AND clave_operacion = ?", (persona["id"], clave)
        ).fetchone()
        if anterior is None:
            raise  # lo rechazó otra regla / another rule rejected it
        if any(anterior[campo] != valor for campo, valor in datos.items()):
            return None, False
        return anterior["id"], False
```

- The three fields the client sent are compared, and not the status: maintenance may change it between one attempt and another. It works because in this application nobody edits the title, the detail or the area. If they could be edited, you’d have to store separately a hash of what arrived with the key.
- Looking first and storing afterwards is also valid, if you handle the database’s rejection as well.

In `api.py`, the whole route:

```python
    @app.post("/api/arreglos")
    def api_cargar():
        datos = request.get_json()  # 415 si no dice ser JSON, 400 si está mal / 415 if not JSON, 400 if malformed
        if not isinstance(datos, dict):
            abort(422, description="Mandá un objeto.")
        datos = limpiar(datos)
        errores = buscar_errores(datos)
        if errores:
            return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), 422
        clave = request.headers.get("Idempotency-Key") or None
        numero, nuevo = guardar_arreglo(datos, g.persona, clave)
        if numero is None:
            anotar("clave usada con otro contenido", clave=clave)
            abort(422, description="Esa clave ya se usó con otro contenido.")
        anotar("arreglo guardado" if nuevo else "reintento reconocido", arreglo=numero, clave=clave)
        if nuevo:
            time.sleep(current_app.config["DEMORA"])  # la opción de práctica / the practice option
        return jsonify(publicar(buscar_arreglo(numero))), 201
```

- `or None` treats an empty header as if it weren’t there. If the empty text were stored, two unrelated operations would share a key.
- Answering 200 to the retry can also be defended. Here it’s 201 because the contract says so, and MDN asks to respond as though it had been done.
- The key in the log joins what the agent saw with what the server did. It isn’t a secret: on its own it doesn’t let anyone in.

In `agente.py`:

```python
def operacion_pendiente():
    """La que quedó sin respuesta o, si no hay, una nueva. / The one left with no answer or, if none, a new one."""
    if PENDIENTE.exists():
        return json.loads(PENDIENTE.read_text(encoding="utf-8"))
    operacion = {"clave": str(uuid.uuid4()), "datos": NUEVO}
    PENDIENTE.write_text(json.dumps(operacion), encoding="utf-8")
    return operacion


def main():
    operacion = operacion_pendiente()
    codigo, datos = pedir("POST", "/api/arreglos", operacion["datos"], {"Idempotency-Key": operacion["clave"]})
    if codigo is None or codigo >= 500:
        print("cargar: queda pendiente / still pending:", datos["error"])
        return 1
    PENDIENTE.unlink()
    print("cargar", codigo, datos.get("id", datos.get("error")))
    return 0 if codigo < 400 else 1
```

A 422 closes the operation: repeating the same would give the same. A 500 doesn’t close it, because the program may have stopped after storing.

## 5. The tests of the retry

```python
    def test_mismo_pedido(self):
        primera = self.cargar(clave="una")
        segunda = self.cargar(clave="una")
        self.assertEqual((primera.status_code, segunda.status_code), (201, 201))
        self.assertEqual(primera.get_json()["id"], segunda.get_json()["id"])
        self.assertEqual(self.cuantos(), 1)

    def test_otro_contenido(self):
        self.cargar(clave="una")
        self.assertEqual(self.cargar(clave="una", titulo="Otra persiana").status_code, 422)
        self.assertEqual(self.cuantos(), 1)

    def test_otra_cuenta(self):
        del_agente = self.cargar(clave="una").get_json()["id"]
        de_vera = self.cargar("vera", clave="una").get_json()["id"]
        self.assertNotEqual(del_agente, de_vera)
        self.assertEqual(self.cuantos(), 2)
```

Without the constraint the first two fail: nothing rejects the second row. `test_otra_cuenta` and `test_sin_clave` pass, because two are expected there.

With a version that looks before storing, and without the constraint, all four pass. These tests send one request after the other and don’t see the gap. The checker does test it, in “two at once”.

## 6. The garden’s turns

1. **False.** `clave = str(uuid.uuid4())` is inside the `for`: each attempt carries another one. If the first was stored, the second creates another turn.
2. **False.** The `SELECT` looks by key and doesn’t look at the account. Example: Ana sends the key `k1` and gets turn 5; if Luis sends `k1`, they get number 5, which is Ana’s. Changing only the `SELECT` isn’t enough: the `UNIQUE` doesn’t look at the account either and would give them an error.
3. **True.** `UNIQUE` decides it. One of the two is stored and gets its turn. The other may arrive later and get the same one, or fall into the gap between the `SELECT` and the `INSERT`: the database rejects it and, since nobody handles that rejection, it gets a 500. The database is fine either way.
4. **True.** The same `caso` goes to the page and to `anotar`, together with the exception.
5. **False.** `motivo=str(original)` takes the error’s text to the page. Example: `UNIQUE constraint failed: turnos.clave_operacion`, which tells what the table and the column are called.
6. **False.** `pedido=dict(request.headers)` stores `Cookie` and `Authorization`. Whoever reads the file can make requests as that person or that program.

**The changes:** the key, before the `for`; `UNIQUE (creado_por, clave_operacion)` in the table; remove `pedido=…` and `motivo=…`, and the reason from the template. `guardar_turno` ends up like your `guardar_arreglo`. That way the same key with another plot or another day is rejected too; today it returns the old turn without saying so.

**First,** remove `pedido=…`: each new failure adds secrets to the file. And delete the ones already there. Starting with the key in the `for` can also be defended, if your reason compares which harm grows in the meantime.

> **Source:** the use of the header and the codes, from [Idempotency-Key header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: translation and summary. The function that handles the 500, adapted from [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The rest of the code and the cases are our own.
