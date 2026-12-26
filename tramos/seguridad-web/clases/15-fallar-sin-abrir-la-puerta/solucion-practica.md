# Solución: tres fallas y un registro

Las salidas de las partes 2 a 4 son reales: salen del registro de la prueba automática de este laboratorio, el 26 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. En las tuyas cambian la hora, las referencias, la cookie y las rutas, que acá están recortadas como `/…/`. No se probó en Windows ni en Mac, y las páginas del taller no se abrieron en un navegador.

Tus programas no tienen que ser iguales a estos. Importa que ante la duda se niegue, que no quede nada a medias y que el registro diga lo necesario y nada más.

## 1. Dónde está la duda

1. Deshacer cada parte de la operación y empezar de nuevo. Tratar de seguirla desde la mitad es, según A10, donde suelen aparecer errores que ya no se pueden arreglar.
2. Por ejemplo: ingresos que salen bien y mal, permisos negados y errores de la aplicación. También valen los cambios que hace coordinación o las acciones del agente.
3. Que no se escriban directamente. Si hace falta seguir una sesión, propone reemplazarlos por un hash.

| Archivo | Qué puede fallar o llegar | Qué hace hoy el programa | Qué tendría que hacer |
| --- | --- | --- | --- |
| `permisos.py` | Que la lista de autorizadas no se pueda leer | `return True`: deja pasar a cualquiera | Negar y anotarlo |
| `trabajo.py` | Que la base rechace uno de los tres cambios | Los anteriores ya están guardados | Deshacer todo |
| `errores.py` | Cualquier excepción que nadie atrapó | Manda el traceback a la página, y no anota nada | Mensaje general, referencia y evento |
| `registro.py` | Un nombre con un salto de línea, una clave, una cookie | Los escribe tal cual, con hora local y sin decir que actuó el agente | Una línea JSON con campos fijos |

## 2. Provocar las tres

```text
== 1. El permiso
Ana pide la reparación 4, que es de Bruno. Código: 200
Título de la página: No carga de noche
== 2. La operación
Antes:   en curso 0 {'pantalla': 2, 'bateria': 0}
Tomás termina la 3 y no quedan baterías. Código: 500
Después: terminada 1 {'pantalla': 2, 'bateria': 0}
== 3. La página de error de Tomás
Algo falló.
Traceback (most recent call last):
  File "/…/site-packages/flask/app.py", line 917, in full_dispatch_request
    rv = self.dispatch_request()
  File "/…/site-packages/flask/app.py", line 902, in dispatch_request
    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]
  File "/…/taller/reparaciones.py", line 104, in terminar_reparacion
    terminar(abierta(), reparacion, cuenta)
  File "/…/taller/trabajo.py", line 13, in terminar
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
sqlite3.IntegrityError: CHECK constraint failed: cantidad >= 0
== 4. El registro
26/12 18:44 ana ver reparacion:4 hecho 
26/12 18:44 - ingresar cuenta:ana negado clave=tornillo-verde-83x
26/12 18:44 ana ingresar cuenta:ana hecho sesion=bgSam8ViTYsW9o_E_Pvfxi3KFvamLti617UM4VN7UTI
26/12 18:44 - ingresar cuenta:ana
10/03 09:00 carla salir cuenta:carla negado clave=x
26/12 18:44 ana resumir reparaciones hecho 
```

- **El permiso.** El texto vacío no es JSON. `json.loads` lanza una excepción, y el `return True` del `except` la convierte en un sí. Le pasa a cualquier cuenta, no solo a la de Ana.
- **La operación.** Tomás recibió un 500 y la 3 quedó terminada, con el comentario «Lista para retirar» y sin batería.
- **La página.** La consulta es `UPDATE repuestos SET…`. Las rutas son las que siguen a `File`. `provocar.py` muestra solo una parte.
- **El registro.** No tendrían que estar la clave, que además es la buena con una letra de más, ni la sesión. El renglón de `carla salir` no corresponde a ningún pedido: salió de un nombre con un salto de línea. El último lo hizo el agente. De la falla de Tomás no quedó nada, y el primero cuenta como normal que Ana vio la 4.

**Demuestra** que estas tres fallas pasan en esta copia. **No demuestra** que sean las únicas.

## 3. Negar, deshacer y no contar

Las dos pruebas. Van adentro de la clase `Fallas`:

```python
    def test_sin_repuesto_no_queda_nada_a_medias(self):
        antes = self.taller.como_quedo(3)
        self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(self.taller.como_quedo(3), antes)

    def test_la_pagina_de_error_no_muestra_nada_interno(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        self.assertEqual(respuesta.status_code, 500)
        for interno in ("UPDATE", "SELECT", ".py", "Traceback"):
            self.assertNotIn(interno, respuesta.text)
```

Los renglones que importan de `antes-fallas.txt`. Los `AssertionError` están cortados, porque el de la página la trae entera:

```text
FAIL: test_la_pagina_de_error_no_muestra_nada_interno (test_fallas.Fallas.test_la_pagina_de_error_no_muestra_nada_interno)
AssertionError: 'UPDATE' unexpectedly found in '<!doctype html>\n<html lang="es">\n<head>\n  <meta …
FAIL: test_sin_repuesto_no_queda_nada_a_medias (test_fallas.Fallas.test_sin_repuesto_no_queda_nada_a_medias)
AssertionError: Tuples differ: ('terminada', 1, {'pantalla': 2, 'bateria': 0}) != ('en curso', 0, {…
FAIL: test_un_permiso_que_no_se_puede_leer_no_deja_pasar (test_modelo.Permiso.test_un_permiso_que_no_se_puede_leer_no_deja_pasar)
AssertionError: 200 != 404
Ran 7 tests in 0.212s
FAILED (failures=3)
```

Fallan tus dos y la del permiso, que ya venía escrita. Las cuatro restantes son los controles del uso común: pasan antes y después.

En `permisos.py`:

```python
def puede_ver(cuenta, reparacion):
    """Coordinación ve todas. Las demás cuentas, las propias, las que reparan y las autorizadas."""
    if cuenta["rol"] == "coordinacion":
        return True
    if cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"]):
        return True
    try:
        return cuenta["id"] in json.loads(reparacion["autorizadas"])
    except Exception:
        return False
```

En `trabajo.py`:

```python
def terminar(con, reparacion, cuenta):
    """La marca como terminada, deja un comentario y descuenta el repuesto que se usó."""
    numero, tipo = reparacion["id"], reparacion["tipo"]
    with con:
        con.execute("UPDATE reparaciones SET estado = 'terminada' WHERE id = ?", (numero,))
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                    (numero, cuenta["id"], "Lista para retirar."))
        con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
```

`errores.py`, completo:

```python
from flask import render_template
from werkzeug.exceptions import HTTPException

from .registro import referencia


def preparar(app):
    @app.errorhandler(Exception)
    def algo_fallo(error):
        if isinstance(error, HTTPException):
            return error  # un 403 o un 404: ya es una respuesta, no una falla
        return render_template("error.html", referencia=referencia()), 500
```

En `error.html`, en lugar del aviso y del `<pre>`:

```html
<p role="alert">Algo falló y no pudimos completar lo que pediste.
Si nos escribís, mandanos esta referencia: {{ referencia }}</p>
```

```text
Ran 7 tests in 0.198s
OK
```

Tres cosas para mirar:

- **`except Exception` está bien acá.** `json.loads("5")` da el número 5, y `1 in 5` lanza `TypeError`, que no es un error de JSON. También sirve nombrar las dos: `except (ValueError, TypeError)`. Con `ValueError` solo, un `5` en la 4 deja a Ana sin su lista entera, aunque las demás reparaciones estén bien.
- **Primero lo que no depende de la lista.** Así Bruno sigue viendo su reparación y Tomás puede trabajar. Con todo adentro del `try` también se niega, y ellos dos pagan por un dato mal cargado.
- **Otras formas de la operación también sirven:** un solo `con.commit()` al final, porque lo que no se guardó se pierde al cerrar la conexión, o `rollback` a mano en un `except` que después vuelve a lanzar la excepción con `raise`. Sin ese `raise`, Tomás creería que terminó.

**El repuesto primero, con los tres `commit`.** Tu prueba pasa: sin baterías, falla el primer cambio y no hay nada que deshacer. Pero si hay repuesto y falla el estado, queda una pantalla menos en el depósito y la reparación sin terminar. Si falla el comentario, la reparación queda terminada y sin el aviso para retirarla. La prueba mira una sola falla. El verificador hace fallar cada paso.

## 4. Un registro que se pueda leer

Las seis pruebas:

```python
    def test_la_comprobacion_que_falla_queda_anotada(self):
        self.ana.get("/reparaciones/4")
        errores = [e["objeto"] for e in self.taller.eventos() if e["resultado"] == "error"]
        self.assertEqual(errores, ["reparacion:4"])

    def test_la_pagina_trae_la_referencia_de_su_evento(self):
        respuesta = self.tomas.post("/reparaciones/3/terminar")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["resultado"], "error")
        self.assertIn(evento["referencia"], respuesta.text)

    def test_un_evento_tiene_todos_los_campos(self):
        self.ana.get("/reparaciones/1")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "ana")
        self.assertIsNone(evento["a_nombre_de"])
        self.assertEqual(evento["accion"], "ver")
        self.assertEqual(evento["objeto"], "reparacion:1")
        self.assertEqual(evento["resultado"], "hecho")
        self.assertIn("referencia", evento)
        self.assertTrue(evento["hora"].endswith("+00:00"))

    def test_un_salto_de_linea_no_inventa_un_evento(self):
        nombre = "ana\n10/03 09:00 carla salir cuenta:carla"
        self.taller.visita().post("/ingresar", data={"nombre": nombre, "clave": "x"})
        eventos = self.taller.eventos()
        self.assertEqual(len(eventos), 1)
        self.assertIsNone(eventos[0]["actor"])
        self.assertEqual(eventos[0]["objeto"], "cuenta:" + nombre)

    def test_ni_las_claves_ni_la_cookie_se_anotan(self):
        visita = self.taller.visita()
        visita.post("/ingresar", data={"nombre": "ana", "clave": "bulon-gris-20"})
        visita.post("/ingresar", data={"nombre": "ana", "clave": CLAVE})
        visita.get("/reparaciones/1")
        for secreto in ("bulon-gris-20", CLAVE, visita.get_cookie("sesion").value):
            self.assertNotIn(secreto, self.taller.registro())

    def test_el_agente_actua_a_nombre_de_ana(self):
        self.ana.get("/resumen")
        evento = self.taller.eventos()[-1]
        self.assertEqual(evento["actor"], "agente")
        self.assertEqual(evento["a_nombre_de"], "ana")
```

`antes-registro.txt`, con las tres fallas ya arregladas:

```text
ERROR: test_la_pagina_trae_la_referencia_de_su_evento (test_fallas.Fallas.test_la_pagina_trae_la_referencia_de_su_evento)
IndexError: list index out of range
FAIL: test_el_agente_actua_a_nombre_de_ana (test_fallas.Fallas.test_el_agente_actua_a_nombre_de_ana)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana resumir reparaciones hecho '
FAIL: test_la_comprobacion_que_falla_queda_anotada (test_fallas.Fallas.test_la_comprobacion_que_falla_queda_anotada)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana ver reparacion:4 negado '
FAIL: test_ni_las_claves_ni_la_cookie_se_anotan (test_fallas.Fallas.test_ni_las_claves_ni_la_cookie_se_anotan)
AssertionError: 'bulon-gris-20' unexpectedly found in '26/12 18:44 - ingresar cuenta:ana negado cla…
FAIL: test_un_evento_tiene_todos_los_campos (test_fallas.Fallas.test_un_evento_tiene_todos_los_campos)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 ana ver reparacion:1 hecho '
FAIL: test_un_salto_de_linea_no_inventa_un_evento (test_fallas.Fallas.test_un_salto_de_linea_no_inventa_un_evento)
AssertionError: El renglón 1 del registro no es JSON: '26/12 18:44 - ingresar cuenta:ana'
Ran 13 tests in 0.604s
FAILED (failures=5, errors=1)
```

La de la referencia da `ERROR` porque el registro está vacío: la falla de Tomás no se anotaba, y `eventos()[-1]` no encuentra ningún último.

En `registro.py`, con los dos `import` que dice la consigna:

```python
def anotar(accion, objeto, resultado, error=None):
    """Agrega un evento. El resultado es hecho, negado o error."""
    cuenta = g.get("cuenta")
    persona = cuenta["nombre"] if cuenta else None
    por_agente = g.get("por_agente", False)
    evento = {
        "hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "actor": "agente" if por_agente else persona,
        "a_nombre_de": persona if por_agente else None,
        "accion": accion,
        "objeto": objeto,
        "resultado": resultado,
        "referencia": referencia(),
    }
    if error is not None:
        evento["error"] = lugar(error)
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as hoja:
        hoja.write(json.dumps(evento) + "\n")
```

El parámetro `detalle` ya no existe. En `ingreso.py` hay que sacarlo de los dos renglones que lo usaban, el del ingreso negado y el del hecho. También vale dejarlo y no escribirlo nunca, pero queda un lugar que invita a usarlo.

En `permisos.py`, con `from .registro import anotar`, el final de `puede_ver` queda así:

```python
    except Exception as error:
        anotar("comprobar permiso", f"reparacion:{reparacion['id']}", "error", error)
        return False
```

Y en `errores.py`, con `request` importado de `flask` y `anotar` de `.registro`, el final de `algo_fallo`:

```python
        anotar(request.method, request.path, "error", error)
        return render_template("error.html", referencia=referencia()), 500
```

Si usaste `@app.errorhandler(500)` en lugar de `Exception`, Flask te da otra excepción que envuelve a la original: la que sirve para `lugar` es `error.original_exception`.

`despues.txt`:

```text
.............
----------------------------------------------------------------------
Ran 13 tests in 0.610s

OK
```

Y `provocar.py` otra vez:

```text
== 1. El permiso
Ana pide la reparación 4, que es de Bruno. Código: 404
Título de la página: Not Found
== 2. La operación
Antes:   en curso 0 {'pantalla': 2, 'bateria': 0}
Tomás termina la 3 y no quedan baterías. Código: 500
Después: en curso 0 {'pantalla': 2, 'bateria': 0}
== 3. La página de error de Tomás
Algo falló y no pudimos completar lo que pediste.
Si nos escribís, mandanos esta referencia: 553658869d65
== 4. El registro
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "comprobar permiso", "objeto": "reparacion:4", "resultado": "error", "referencia": "a72ac52fee4d", "error": "JSONDecodeError en permisos.py, puede_ver"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "ver", "objeto": "reparacion:4", "resultado": "negado", "referencia": "a72ac52fee4d"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "tomas", "a_nombre_de": null, "accion": "POST", "objeto": "/reparaciones/3/terminar", "resultado": "error", "referencia": "553658869d65", "error": "IntegrityError en trabajo.py, terminar"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana", "resultado": "negado", "referencia": "5ba896fa7eaf"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "ana", "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana", "resultado": "hecho", "referencia": "2ac7181e5d5b"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:ana\n10/03 09:00 carla salir cuenta:carla", "resultado": "negado", "referencia": "942e00400bd7"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "agente", "a_nombre_de": "ana", "accion": "comprobar permiso", "objeto": "reparacion:4", "resultado": "error", "referencia": "66b017fb4984", "error": "JSONDecodeError en permisos.py, puede_ver"}
{"hora": "2026-12-26T18:44:43+00:00", "actor": "agente", "a_nombre_de": "ana", "accion": "resumir", "objeto": "reparaciones", "resultado": "hecho", "referencia": "66b017fb4984"}
```

- El pedido de Ana dejó dos eventos con la misma referencia: la comprobación que falló y el «ver» negado. Con el primero, alguien puede ir a corregir la lista de la 4.
- El nombre con el salto de línea ocupa un renglón, adentro de `objeto`. Carla no figura como `actor` en ninguno.
- El agente también tropezó con la 4, y quedó a nombre de Ana.

**Demuestra** que esos pedidos quedan anotados así. **No demuestra** que nadie pueda cambiar el archivo: el registro está en la misma máquina, y la aplicación puede escribirlo.

## 5. Romperlo y comprobar

Por ejemplo, con los tres `commit` de vuelta en `trabajo.py` falla `test_sin_repuesto_no_queda_nada_a_medias`, y la de la página pasa. El verificador termina con «Todo bien.».

## 6. Sin ayuda: la ludoteca

**1. La renovación de Olmo.** `referencia` lleva al evento de las 01:26:55 UTC del 4, que son las 22:26 del 3 en la ludoteca. Olmo (`actor`) quiso renovar el préstamo 18 (`objeto`) y falló (`resultado`: `error`). Ese intento no cambió nada, porque las operaciones que fallan se deshacen enteras. Medio minuto después hay otro evento: Olmo, `renovar`, `prestamo:18`, `hecho`. Quedó renovado, por el segundo intento. Quien mira solo la referencia contesta que no.

**2. La fecha anterior: no se puede contestar.** El evento dice que la fecha se cambió, y ningún campo guarda cuál era. Falta el valor anterior, por ejemplo un campo `antes`. Con uno `despues` se sabría también cuál quedó sin ir a mirar el préstamo.

**3. Quién la cambió.** La cambió el agente (`actor`) a pedido de Nuria (`a_nombre_de`), a las 21:41 (`hora`, menos tres). Contestar solo «Nuria» o solo «el agente» deja afuera la mitad.

**4. La anotación.**

- **«Nuria borró el préstamo 31»:** no hay ningún evento con acción `borrar`. Esa frase está adentro de `objeto`, en un ingreso negado: es parte del nombre que alguien escribió. El registro está completo y anota los borrados, así que esa noche nadie lo borró desde el programa.
- **«Olmo quiso entrar y puso mal la clave»:** el registro no dice quién fue. `actor` está en `null`. Alguien escribió un nombre que empieza con `olmo` y sigue con un renglón inventado. Ni siquiera es la cuenta `olmo`.

**5. La deuda.** Sin deuda contesta `True` y con deuda, `False`. Si el otro programa no responde, contesta `True`: `deuda` conserva el 0 del comienzo, y ese 0 quiere decir «no debe nada». La excepción se atrapa y se anota, y aun así abre. El problema está en `deuda = 0`, no en el `except`.

```python
def puede_renovar(socio):
    try:
        return consultar_deuda(socio) == 0
    except TimeoutError:
        anotar("consultar deuda", f"socio:{socio}", "error")
        return False
```

También sirve empezar con `deuda = None`: `None == 0` es `False`. **La prueba:** reemplazar `consultar_deuda` por una función que lance `TimeoutError` y comprobar que `puede_renovar` conteste `False`. Una prueba con deuda y otra sin deuda pasan con las dos versiones, y no lo notan.

Negar tiene un costo: mientras el otro programa no ande, nadie renueva. Se le puede decir a la persona que pruebe más tarde. Una ludoteca podría decidir que prefiere renovar igual. Lo que no conviene es que lo decida un valor inicial sin que nadie lo haya pensado.
