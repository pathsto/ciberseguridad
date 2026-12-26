# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y Chrome sin ventana.

## 1. Leer y preparar

- Si nadie se ocupa, Flask contesta los errores en `text/html`. Una persona lee esa página; un programa que espera JSON no saca nada de ahí.
- 422 no está en la tabla de OWASP. Está en la norma, RFC 9110. Usarlo es una decisión de este contrato.
- El token no está en la base: `huella` calcula su SHA-256, y eso es lo que se guarda.
- `vera` ve los dos arreglos que cargó. `taller` ve los tres y, en el 2, el nombre y el contacto de quien lo pidió. Lo necesita para coordinar, y sale solo en la página.
- `controlar` contesta 403 a una ruta que no está en `RUTAS`, sea quien sea el que pide.

## 2. El contrato

| Operación | Recibe | Devuelve | Falla con |
| --- | --- | --- | --- |
| Listar | Nada | 200 y `{"arreglos": [...]}`, solo los que esa cuenta puede ver | 401 |
| Ver | El número, en la dirección | 200 y el arreglo | 401, 404 |
| Crear | `titulo`, `sector` y, si se quiere, `detalle` | 201 y el arreglo guardado | 400, 401, 403, 415, 422 |
| Cambiar el estado | El número, en la dirección, y `estado` | 200 y el arreglo ya cambiado | 400, 401, 403, 404, 415, 422 |

Los casos, con el código en la última columna y dos agregados:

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

Cambiar un arreglo ajeno, el caso 17, da 404 a quien vive ahí: con 403 se enteraría de que existe. También valen otros dos casos, si tu API contesta lo que escribiste.

**Antes de programar pasan tres: la 5, la 6 y la 17.** Esperan 404, y 404 es lo que Flask contesta a cualquier dirección que no tiene ruta. Pasan por otro motivo, así que no demuestran nada de tu API. Una prueba empieza a decir algo cuando la viste fallar.

## 3. Quién pide

En `cuentas.py`:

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

En `permisos.py`, un renglón más en `PERMISOS` y cuatro en `RUTAS`:

```python
    "agente": {"listar": "todos", "ver": "todos", "cargar": "todos"},
```

```python
    "api_listar": "listar",
    "api_ver": "ver",
    "api_cargar": "cargar",
    "api_cambiar": "cambiar_estado",
```

- Con `Basic`, o cualquier otra cosa, `quien_pide` devuelve `None` y la respuesta es 401. También se puede leer con `request.authorization`, si se comprueba el tipo antes de usar `.token`.
- **Un token falso con una cookie buena da 401.** Si la función probara después con la cookie, el pedido saldría a nombre de otra cuenta, y quien mandó el token no se enteraría de que está mal.
- Que el agente no puede cambiar estados no está escrito en ningún lado: `cambiar_estado` no figura en su rol, y `puede` niega lo que no figura.

## 4. Las cuatro operaciones

`api.py`, completo:

```python
from flask import abort, g, jsonify, request
from werkzeug.exceptions import HTTPException

from base import buscar_arreglo, cambiar_estado, guardar_arreglo
from permisos import pedir_arreglo, visibles
from reglas import ESTADOS, buscar_errores, limpiar

CAMPOS = ("id", "titulo", "detalle", "sector", "estado", "creado_en")


def publicar(arreglo):
    """Solo los campos del contrato."""
    return {campo: arreglo[campo] for campo in CAMPOS}


def leer_objeto():
    datos = request.get_json()  # 415 si no dice ser JSON; 400 si no se puede leer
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

- **Lo que no tiene que salir:** la consulta de `base.py` trae `nombre` y `contacto`, además de `creado_por`. Con `dict(arreglo)` salen los tres. También vale sacarlos uno por uno, pero la próxima columna saldría sola.
- **El caso 1 da 403** hasta que `api_listar` figura en `RUTAS`. No es el permiso del agente: es el control previo, que cierra la ruta que nadie anotó.
- **Con `201` alcanza.** OWASP recomienda sumar la cabecera `Location`, con la dirección de lo creado. También vale; el contrato no la pide.
- **`[]` da 422.** El contrato pide un objeto. Se leyó bien, así que 400 no corresponde.
- **La cabecera** va en `contestar_error` porque ahí pasan todos los 401. `error.get_response()` conserva además las que ya trae el error, como `Allow` en un 405.

En `reglas.py`, que también usan las páginas:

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

Un formulario manda siempre texto, y por eso `strip` nunca había fallado. Con `str(valor)`, el título 5 se guardaría como «5» y daría 201: el contrato pide 422.

Las tres pruebas, en `test_api.py`, adentro de la clase:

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

Para hacerlas fallar: devolver `dict(arreglo)`, borrar la línea de la cabecera y llamar a `cambiar_estado` antes que a `pedir_arreglo`. En el último caso, el código sigue siendo 403.

**Lo que esto no demuestra:** que no haya otra manera de pedir algo que no corresponde. Se probaron estos casos, con estas cuentas.

## 5. El botón

`static/estado.js`, completo:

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

| Situación | El aviso | El estado en la página |
| --- | --- | --- |
| Como venía | Listo. | `nuevo`: el servidor contestó 415 |
| Corregido | Listo. | `en_curso` |
| Después de salir en otra pestaña | No se cambió (401). Falta una sesión o un token válidos. | El que había |
| Con el servidor cerrado | No sabemos si se cambió. Recargá la página para ver cómo quedó. | El que había |

- Un 404 no hace fallar a `fetch`: hubo respuesta.
- El 415 salió porque faltaba `Content-Type`, y el navegador mandó el texto como `text/plain`.
- Con el servidor cerrado antes de apretar, el pedido no llegó. Pero la página no puede distinguirlo de un corte después de guardar: en los dos casos, no recibió respuesta.
- La API supo que era `taller` por la cookie. Con el token del agente en el JavaScript, cualquiera que abra la página podría copiarlo y cargar arreglos a nombre del agente.

## 6. El agente

En `agente.py`:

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

- Lee `id` y `titulo` de los arreglos; `error`, de una respuesta que falló.
- Sin el token se corta: `urlopen` convierte el 401 en un error. `fetch` seguía como si nada.
- Con el token y sin atrapar el error, muestra dos líneas, `listar 200` y `cargar 201`, y se corta con el 403.
- La segunda vez dice «ya estaba» porque la corrida anterior alcanzó a cargar el arreglo. La primera regla lo encuentra y no lo repite.
- El arreglo está a nombre de la cuenta del agente. Lo decidió el servidor, por el token: el pedido no lo dice, y si lo dijera se ignoraría.

| Cambio | El botón | El agente | `test_contrato` | `test_api` |
| --- | --- | --- | --- | --- |
| Se agrega `prioridad` | Sigue igual | Sigue igual | Pasa | Falla |
| `titulo` pasa a `nombre` | Sigue igual | Se corta: `KeyError: 'titulo'` | Pasa | Falla |
| `estado` pasa a `situacion` | Dice «Listo.» y el estado queda vacío | Sigue igual | Pasa | Falla |

El tercero es el peor: nada se queja, y la página miente. `test_contrato` mira códigos, y los tres cambios devuelven los mismos. Tu prueba de los campos falla también al agregar `prioridad`, aunque no rompe a estos clientes: avisa que el contrato cambió, y hay que decidirlo.

## 7. La sala de ensayo

1. **«La reserva 31 no se canceló»: el código la contradice.** `cancelar` corre y confirma antes de que se pregunte por el permiso. El 403 llegó después de cancelar.
2. **«La puerta recibió el teléfono»: se sostiene.** El `GET` dio 200, y `dict(reserva)` copia la fila entera, con `telefono`.
3. **«Un token nuevo de su misma cuenta»: el código la contradice.** El servidor ya supo quién era: si no, habría dado 401. `puede` mira la cuenta, y con otro token sería la misma.
4. **«La administración mandó un motivo»: no alcanza.** El registro no muestra el cuerpo del pedido. Con un motivo, sin él o con un cuerpo que no dice ser JSON, la respuesta es la misma: 200. Si en la base hay un texto, lo mandó; si está vacío, tampoco se sabe, porque `silent=True` pudo descartarlo.
5. **«La 90 no estaba»: se sostiene.** En este código, el 404 sale solo si `buscar_reserva` devuelve `None`. No hay ningún caso en que conteste 404 para esconder algo, como sí pasa en los arreglos.

Las dos funciones, corregidas:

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

Si `grupo` sale o no depende de para qué lo use la puerta; el teléfono, no. También vale que el motivo sea optativo, si el contrato lo dice.

**Después:** el `GET` de la 31 da 200, sin el teléfono; el `POST` de la puerta, 403, y no cancela; sin token, 401; la 90, 404. De la cancelación de la 32 no hay seguridad: 404 si esa reserva no estaba, porque el código de antes no lo preguntaba; si estaba, 200 con un cuerpo en JSON que traiga un motivo, y 415, 400 o 422 sin eso.

**La prueba de la frase 1:** con el token de la puerta, pedir la cancelación y después mirar la reserva en la base. Tiene que seguir sin cancelar. El 403 es el mismo antes y después del arreglo, así que comparar solo el código no muestra la diferencia.

> **Fuente:** `errorhandler` y los errores en JSON, de [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `Location` y los códigos de la tabla, de [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). `Content-Type` y `ok`, de [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). El código y los casos son propios.
