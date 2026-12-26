---
original: f1d838843a43
---
# A reference solution

There are many correct solutions. Compare what each request gets, not the lines. The outputs are from the lab’s test, run in CI on 26 December 2026 with Python 3.12.3, Flask 3.1.3 and Chrome without a window.

## 1. Read and prepare

- If nobody deals with them, Flask answers errors in `text/html`. A person reads that page; a program expecting JSON gets nothing out of it.
- 422 isn’t in OWASP’s table. It’s in the standard, RFC 9110. Using it is a decision of this contract.
- The token isn’t in the database: `huella` computes its SHA-256, and that’s what gets stored.
- `vera` sees the two repairs added from that account. `taller` sees all three and, in number 2, the name and contact details of whoever asked for it. Maintenance needs them to arrange the visit, and they only go out on the page.
- `controlar` answers 403 to a route that isn’t in `RUTAS`, whoever is asking.

## 2. The contract

| Operation | Receives | Returns | Fails with |
| --- | --- | --- | --- |
| List | Nothing | 200 and `{"arreglos": [...]}`, only the ones that account can view | 401 |
| View | The number, in the address | 200 and the repair | 401, 404 |
| Create | `titulo`, `sector` and, optionally, `detalle` | 201 and the stored repair | 400, 401, 403, 415, 422 |
| Change the status | The number, in the address, and `estado` | 200 and the repair already changed | 400, 401, 403, 404, 415, 422 |

The cases, with the code in the last column and two added:

```text
1 | agente | GET /api/arreglos | | | 200
2 | nadie | GET /api/arreglos | | | 401
3 | token-falso | GET /api/arreglos | | | 401
4 | mantenimiento | GET /api/arreglos/2 | | | 200
5 | vive | GET /api/arreglos/2 | | | 404
6 | agente | GET /api/arreglos/99 | | | 404
7 | agente | POST /api/arreglos | json | {"titulo": "Persiana trabada", "sector": "Lavadero"} | 201
8 | agente | POST /api/arreglos | json | {"titulo": "", "sector": "Lavadero"} | 422
9 | agente | POST /api/arreglos | json | {"titulo": 5, "sector": "Lavadero"} | 422
10 | agente | POST /api/arreglos | json | {"titulo": "Persiana | 400
11 | agente | POST /api/arreglos | texto | {"titulo": "Persiana trabada", "sector": "Lavadero"} | 415
12 | mantenimiento | POST /api/arreglos | json | {"titulo": "Persiana trabada", "sector": "Lavadero"} | 403
13 | mantenimiento | POST /api/arreglos/2/estado | json | {"estado": "en_curso"} | 200
14 | mantenimiento | POST /api/arreglos/2/estado | json | {"estado": "roto"} | 422
15 | agente | POST /api/arreglos/2/estado | json | {"estado": "cerrado"} | 403
16 | vive | POST /api/arreglos/1/estado | json | {"estado": "cerrado"} | 403
17 | vive | POST /api/arreglos/2/estado | json | {"estado": "cerrado"} | 404
18 | mantenimiento | POST /api/arreglos/2/estado | texto | {"estado": "cerrado"} | 415
```

Changing someone else’s repair, case 17, gives 404 to a resident: with 403 they would find out that it exists. Two other cases are also fine, if your API answers what you wrote.

**Before programming, three pass: 5, 6 and 17.** They expect 404, and 404 is what Flask answers to any address that has no route. They pass for another reason, so they prove nothing about your API. A test starts to say something once you’ve seen it fail.

## 3. Who is asking

In `cuentas.py`:

```python
def persona_del_token(token):
    return conexion().execute(
        "SELECT personas.* FROM tokens JOIN personas ON personas.id = tokens.persona_id WHERE hash_token = ?",
        (huella(token),),
    ).fetchone()


def quien_pide():
    if "Authorization" in request.headers:
        tipo, _, token = request.headers["Authorization"].partition(" ")
        return persona_del_token(token.strip()) if tipo.lower() == "bearer" else None
    return persona_de_la_sesion()
```

In `permisos.py`, one more line in `PERMISOS` and four in `RUTAS`:

```python
    "agente": {"listar": "todos", "ver": "todos", "cargar": "todos"},
```

```python
    "api_listar": "listar",
    "api_ver": "ver",
    "api_cargar": "cargar",
    "api_cambiar": "cambiar_estado",
```

- With `Basic`, or anything else, `quien_pide` returns `None` and the response is 401. It can also be read with `request.authorization`, if the type is checked before using `.token`.
- **A fake token with a good cookie gives 401.** If the function then tried the cookie, the request would go out under another account’s name, and whoever sent the token wouldn’t find out it’s wrong.
- That the agent can’t change statuses isn’t written anywhere: `cambiar_estado` isn’t listed in its role, and `puede` denies whatever isn’t listed.

## 4. The four operations

`api.py`, complete:

```python
from flask import abort, g, jsonify, request
from werkzeug.exceptions import HTTPException

from base import buscar_arreglo, cambiar_estado, guardar_arreglo
from permisos import pedir_arreglo, visibles
from reglas import ESTADOS, buscar_errores, limpiar

CAMPOS = ("id", "titulo", "detalle", "sector", "estado", "creado_en")


def publicar(arreglo):
    """Only the contract's fields."""
    return {campo: arreglo[campo] for campo in CAMPOS}


def leer_objeto():
    datos = request.get_json()  # 415 if it doesn't say it's JSON; 400 if it can't be read
    if not isinstance(datos, dict):
        abort(422, description="Se espera un objeto.")
    return datos


def agregar_api(app):
    @app.errorhandler(HTTPException)
    def contestar_error(error):
        if not request.path.startswith("/api/"):
            return error
        respuesta = error.get_response()
        respuesta.data = app.json.dumps({"error": error.description})
        respuesta.content_type = "application/json"
        if error.code == 401:
            respuesta.headers["WWW-Authenticate"] = 'Bearer realm="arreglos"'
        return respuesta

    @app.get("/api/arreglos")
    def api_listar():
        return jsonify(arreglos=[publicar(arreglo) for arreglo in visibles()])

    @app.get("/api/arreglos/<int:numero>")
    def api_ver(numero):
        return jsonify(publicar(pedir_arreglo(numero)))

    @app.post("/api/arreglos")
    def api_cargar():
        datos = limpiar(leer_objeto())
        errores = buscar_errores(datos)
        if errores:
            return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), 422
        numero = guardar_arreglo(datos, g.persona)
        return jsonify(publicar(buscar_arreglo(numero))), 201

    @app.post("/api/arreglos/<int:numero>/estado")
    def api_cambiar(numero):
        pedir_arreglo(numero, "cambiar_estado")
        estado = leer_objeto().get("estado")
        if estado not in ESTADOS:
            abort(422, description="Ese estado no existe.")
        cambiar_estado(numero, estado)
        return jsonify(publicar(buscar_arreglo(numero)))
```

- **What mustn’t go out:** the query in `base.py` brings `nombre` and `contacto`, as well as `creado_por`. With `dict(arreglo)` all three go out. Removing them one by one also works, but the next column would go out by itself.
- **Case 1 gives 403** until `api_listar` is listed in `RUTAS`. It isn’t the agent’s permission: it’s the earlier check, which closes any route nobody noted down.
- **`201` is enough.** OWASP recommends adding the `Location` header, with the address of what was created. That’s fine too; the contract doesn’t ask for it.
- **`[]` gives 422.** The contract asks for an object. It was read fine, so 400 doesn’t apply.
- **The header** goes in `contestar_error` because every 401 passes through there. `error.get_response()` also keeps the ones the error already brings, such as `Allow` in a 405.

In `reglas.py`, which the pages use too:

```python
def limpiar(datos):
    limpios = {}
    for campo in CAMPOS:
        valor = datos.get(campo, "")
        limpios[campo] = valor.strip() if isinstance(valor, str) else None
    return limpios


def buscar_errores(datos):
    errores = {campo: "Tiene que ser un texto." for campo in CAMPOS if datos[campo] is None}
    if "titulo" not in errores:
        if not datos["titulo"]:
            errores["titulo"] = "Escribí un título."
        elif len(datos["titulo"]) > 80:
            errores["titulo"] = "El título puede tener hasta 80 caracteres."
    if "sector" not in errores and datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
```

A form always sends text, which is why `strip` had never failed. With `str(valor)`, the title 5 would be stored as “5” and would give 201: the contract asks for 422.

The three tests, in `test_api.py`, inside the class:

```python
    def test_salen_los_campos_del_contrato(self):
        campos = {"id", "titulo", "detalle", "sector", "estado", "creado_en"}
        for arreglo in self.pedir("agente", "GET /api/arreglos").get_json()["arreglos"]:
            self.assertEqual(set(arreglo), campos)

    def test_el_401_dice_como_identificarse(self):
        respuesta = self.pedir("nadie", "GET /api/arreglos")
        self.assertEqual(respuesta.status_code, 401)
        self.assertIn("Bearer", respuesta.headers.get("WWW-Authenticate", ""))

    def test_el_403_no_cambia_nada(self):
        self.pedir("agente", "POST /api/arreglos/2/estado", "json", '{"estado": "cerrado"}')
        despues = self.pedir("mantenimiento", "GET /api/arreglos/2").get_json()
        self.assertEqual(despues["estado"], "nuevo")
```

To make them fail: return `dict(arreglo)`, delete the header’s line and call `cambiar_estado` before `pedir_arreglo`. In the last case, the code is still 403.

**What this doesn’t prove:** that there’s no other way of requesting something that isn’t allowed. These cases were tested, with these accounts.

## 5. The button

`static/estado.js`, complete:

```js
const boton = document.querySelector("#empezar");
const estado = document.querySelector("#estado");
const aviso = document.querySelector("#aviso");

async function empezar() {
  aviso.textContent = "Enviando…";
  try {
    const respuesta = await fetch("/api/arreglos/" + boton.dataset.numero + "/estado", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ estado: "en_curso" }),
    });
    const datos = await respuesta.json();
    if (respuesta.ok) {
      estado.textContent = datos.estado;
      aviso.textContent = "Listo.";
    } else {
      aviso.textContent = "No se cambió (" + respuesta.status + "). " + datos.error;
    }
  } catch (error) {
    aviso.textContent = "No sabemos si se cambió. Recargá la página para ver cómo quedó.";
  }
}

if (boton) {
  boton.addEventListener("click", empezar);
}
```

The messages mean: “Listo.”, done; “No se cambió (401). Falta una sesión o un token válidos.”, it wasn’t changed, a valid session or token is missing; “No sabemos si se cambió. Recargá la página para ver cómo quedó.”, we don’t know whether it was changed, reload the page to see how it ended up.

| Situation | The message | The status on the page |
| --- | --- | --- |
| As it came | Listo. | `nuevo`: the server answered 415 |
| Corrected | Listo. | `en_curso` |
| After signing out in another tab | No se cambió (401). Falta una sesión o un token válidos. | The one that was there |
| With the server closed | No sabemos si se cambió. Recargá la página para ver cómo quedó. | The one that was there |

- A 404 doesn’t make `fetch` fail: there was a response.
- The 415 came because `Content-Type` was missing, and the browser sent the text as `text/plain`.
- With the server closed before pressing, the request didn’t arrive. But the page can’t tell that from a cut after storing: in both cases, it received no response.
- The API knew it was `taller` from the cookie. With the agent’s token in the JavaScript, anyone who opens the page could copy it and add repairs under the agent’s name.

## 6. The agent

In `agente.py`:

```python
def pedir(metodo, ruta, datos=None):
    cabeceras = {"Authorization": "Bearer " + leer_token()}
    cuerpo = None
    if datos is not None:
        cabeceras["Content-Type"] = "application/json"
        cuerpo = json.dumps(datos).encode("utf-8")
    pedido = urllib.request.Request(SERVIDOR + ruta, cuerpo, cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(pedido, timeout=10) as respuesta:
            return respuesta.status, json.load(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)
```

- It reads `id` and `titulo` from the repairs; `error`, from a response that failed.
- Without the token it stops: `urlopen` turns the 401 into an error. `fetch` carried on as if nothing had happened.
- With the token and without catching the error, it shows two lines, `listar 200` and `cargar 201`, and stops with the 403.
- The second time it says “ya estaba” because the previous run got as far as adding the repair. The first rule finds it and doesn’t repeat it.
- The repair is under the name of the agent’s account. The server decided it, from the token: the request doesn’t say it, and if it did it would be ignored.

| Change | The button | The agent | `test_contrato` | `test_api` |
| --- | --- | --- | --- | --- |
| `prioridad` is added | Carries on the same | Carries on the same | Passes | Fails |
| `titulo` becomes `nombre` | Carries on the same | Stops: `KeyError: 'titulo'` | Passes | Fails |
| `estado` becomes `situacion` | Says “Listo.” and the status is left empty | Carries on the same | Passes | Fails |

The third is the worst: nothing complains, and the page lies. `test_contrato` looks at codes, and all three changes return the same ones. Your fields test also fails when `prioridad` is added, even though it doesn’t break these clients: it warns that the contract changed, and that has to be decided.

## 7. The rehearsal studio

1. **“Booking 31 wasn’t cancelled”: the code contradicts it.** `cancelar` runs and commits before the permission is asked about. The 403 came after cancelling.
2. **“The door received the phone number”: it’s supported.** The `GET` gave 200, and `dict(reserva)` copies the whole row, with `telefono`.
3. **“A new token for its same account”: the code contradicts it.** The server already knew who it was: otherwise, it would have given 401. `puede` looks at the account, and with another token it would be the same one.
4. **“The office sent a reason”: it isn’t enough.** The log doesn’t show the request’s body. With a reason, without one or with a body that doesn’t say it’s JSON, the response is the same: 200. If the database has a text, it was sent; if it’s empty, you still can’t tell, because `silent=True` may have discarded it.
5. **“Number 90 wasn’t there”: it’s supported.** In this code, the 404 only comes out if `buscar_reserva` returns `None`. There’s no case in which it answers 404 to hide something, as there is with the repairs.

The two functions, corrected:

```python
CAMPOS = ("id", "sala", "hora", "grupo")


@app.get("/api/reservas/<int:numero>")
def api_ver(numero):
    reserva = buscar_reserva(numero)
    if reserva is None:
        abort(404)
    return jsonify({campo: reserva[campo] for campo in CAMPOS})


@app.post("/api/reservas/<int:numero>/cancelar")
def api_cancelar(numero):
    if not puede(g.persona, "cancelar"):
        abort(403)
    if buscar_reserva(numero) is None:
        abort(404)
    datos = request.get_json()
    if not isinstance(datos, dict) or not isinstance(datos.get("motivo"), str):
        abort(422)
    cancelar(numero, datos["motivo"])
    return jsonify(estado="cancelada")
```

Whether `grupo` goes out or not depends on what the door uses it for; the phone number doesn’t. It’s also fine for the reason to be optional, if the contract says so.

**Afterwards:** the `GET` for 31 gives 200, without the phone number; the door’s `POST`, 403, and it doesn’t cancel; with no token, 401; number 90, 404. There’s no certainty about the cancellation of 32: 404 if that booking wasn’t there, because the earlier code didn’t ask; if it was, 200 with a JSON body that brings a reason, and 415, 400 or 422 without that.

**The test for sentence 1:** with the door’s token, request the cancellation and then look at the booking in the database. It must still not be cancelled. The 403 is the same before and after the fix, so comparing only the code doesn’t show the difference.

> **Source:** `errorhandler` and errors in JSON, from [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `Location` and the codes in the table, from [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). `Content-Type` and `ok`, from [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). The code and the cases are our own.
