# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 23 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y Chrome sin ventana.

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

## 3. Quién pide

En `cuentas.py`:

```python
def persona_del_token(token):
    return abrir().execute(
        "SELECT personas.* FROM tokens JOIN personas ON personas.id = tokens.persona_id WHERE hash_token = ?",
        (huella(token),),
    ).fetchone()


def quien_pide():
    if "Authorization" in request.headers:
        tipo, _, token = request.headers["Authorization"].partition(" ")
        return persona_del_token(token.strip()) if tipo.lower() == "bearer" else None
    return persona_de_la_sesion()
```

En `permisos.py`, un renglón más en `PERMISOS` y cuatro en `ACCIONES`:

```python
    "agente": {"listar": "todos", "ver": "todos", "cargar": "todos"},
```

```python
    "api_listar": "listar",
    "api_ver": "ver",
    "api_cargar": "cargar",
    "api_cambiar": "cambiar",
```

## 4. Las cuatro operaciones

`api.py`, completo:

```python
from flask import abort, g, jsonify, request, url_for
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
        cabeceras = {"Location": url_for("api_ver", numero=numero)}
        return jsonify(publicar(buscar_arreglo(numero))), 201, cabeceras

    @app.post("/api/arreglos/<int:numero>/estado")
    def api_cambiar(numero):
        pedir_arreglo(numero, "cambiar")
        estado = leer_objeto().get("estado")
        if estado not in ESTADOS:
            abort(422, description="Ese estado no existe.")
        cambiar_estado(numero, estado)
        return jsonify(publicar(buscar_arreglo(numero)))
```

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
