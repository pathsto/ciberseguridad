# Una API para los arreglos

La práctica suma 220 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. El mejor lugar para dejarla para otro día es el final de la parte 4: ahí la API ya está entera y faltan los clientes.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda anota sus **arreglos**, las reparaciones. Quien vive ahí pide un arreglo y ve los suyos. Mantenimiento ve todos y cambia el estado. Las páginas ya están hechas, con cuentas, sesiones y permisos. Falta la API, para un botón de la página y para un **agente simulado**: un programa que decide con dos reglas escritas, sin ningún modelo. **Un pedido** es siempre un pedido de HTTP.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual el contrato, el código y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Leer y preparar (30 min)

1. Leé «Returning API Errors as JSON» en [la documentación de Flask](https://flask.palletsprojects.com/en/stable/errorhandling/#returning-api-errors-as-json), en inglés. ¿Qué llega si nadie se ocupa de los errores, y por qué no le sirve a un programa?
2. Leé «Validate content types» y la tabla de «HTTP Return Code» en [la hoja de OWASP sobre servicios REST](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), en inglés. Copiá qué dice de 400, 401, 403 y 415. ¿Qué código de esta clase no está en esa tabla?
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/11-una-api`, armá tu copia y el entorno virtual, la carpeta donde se instalan los paquetes de esta aplicación sin mezclarse con otros:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   En Windows, `py` en lugar de `python3`, y `.venv\Scripts\activate` para activar el entorno. **Desde acá, todo se corre en `trabajo`, con el entorno activado.**
4. Creá la base:

   ```sh
   python -m flask --app app crear-base
   ```

   Muestra tres cuentas inventadas con su contraseña, hecha al azar en tu máquina. **Anotalas: no se vuelven a mostrar.** El agente no tiene contraseña: su token quedó en `token-agente.txt`. Abrí ese archivo. ¿Está ese texto en la base? Buscá la respuesta en `huella`, en `cuentas.py`.
5. Levantá el servidor, solo para tu máquina y sin el modo debug, y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8111
   ```

   Abrí `http://127.0.0.1:8111/arreglos`, entrá con `vera` y después con `taller`. ¿Qué ve cada una? En el arreglo 2, ¿qué dato de otra persona ve `taller`?
6. Mirá `permisos.py`. Tiene la tabla `PERMISOS`, la función `puede`, que niega lo que no figura, y `pedir_arreglo`, que contesta 404 o 403. En `app.py`, `controlar` corre antes de cada pedido. ¿Qué hace con una ruta que no está en `ACCIONES`?

**Para retomar:** guardá las contraseñas y cerrá el servidor con Ctrl-C. La próxima vez, entrá en `trabajo` y activá el entorno; no hay que instalar ni crear la base de nuevo.

## 2. El contrato (30 min)

Todavía no se programa nada.

1. Abrí `contrato.txt`. Arriba está lo que ya se acordó. Completá las cuatro operaciones: qué recibe cada una, qué devuelve si sale bien y con qué códigos puede fallar.
2. Completá el código de los 16 casos. Decidí cada uno con las cuatro preguntas de la segunda lectura, en orden. El agente ve todos los arreglos y puede cargar uno, pero no cambia el estado de ninguno.
3. Agregá dos casos tuyos, el 17 y el 18, que no repitan un pedido de los anteriores. Elegí algo que te dé dudas.
4. El contrato se puede correr: `test_contrato.py` hace un pedido por renglón, cada uno con una base nueva, y compara el código. **Predecí** cuáles van a pasar ahora, que no hay API. Después:

   ```sh
   python -m unittest test_contrato
   ```

5. Algunas pasaron sin que escribieras una línea. ¿Cuáles? ¿Quién contestó, y qué demuestra entonces que una prueba pase antes de programar?

**Para retomar:** guardá `contrato.txt`. Desde acá no cambies un código para que una prueba pase: si cambiás de idea, anotá por qué.

## 3. Quién pide (25 min)

1. En `cuentas.py`, escribí `persona_del_token`. Es casi igual a `persona_de_la_sesion`, que está arriba: cambia la tabla, y el token llega como parámetro. En la tabla `tokens` está la huella, no el token.
2. Escribí `quien_pide`. Si el pedido trae la cabecera `Authorization`, decide el token; si no la trae, la cookie. `request.headers["Authorization"]` devuelve el texto completo, `Bearer` incluido. ¿Qué tiene que pasar si dice otra cosa, por ejemplo `Basic`?
3. Si llega un token falso junto con una cookie buena, ¿qué hace tu función? Escribí por qué no conviene probar con la cookie.
4. En `permisos.py`, agregá el rol `agente` a la tabla `PERMISOS`. Tres acciones, y sobre qué arreglos.
5. ¿Dónde queda escrito que el agente **no** puede cambiar un estado?

**Para retomar:** guardá los dos archivos.

## 4. Las cuatro operaciones (55 min)

En `api.py`, adentro de `agregar_api`, con la misma sangría que `contestar_error`. Usá las funciones que ya están importadas: son las de las páginas.

1. **Listar.** Escribí `GET /api/arreglos`, que devuelva `{"arreglos": [...]}` con lo que da `visibles()`. Antes, escribí la función que elige los campos que salen. ¿Qué dos datos de otra persona trae la consulta de `base.py`?
2. Corré `test_contrato`. El caso 1 da 403. ¿Por qué, si el agente puede listar? Arreglalo en `permisos.py`. Hacé lo mismo con cada ruta que agregues.
3. **El 401.** `contestar_error` ya arma los errores en JSON, pero le falta la cabecera que la norma pide en un 401. Agregala con `respuesta.headers["WWW-Authenticate"] = …`. Levantá el servidor y mirá las dos respuestas:

   ```sh
   python pedir.py GET /api/arreglos
   python pedir.py GET /api/arreglos --token
   ```

   `pedir.py` hace un pedido y muestra lo que llegó. `--token` manda el del agente. Buscá en lo que llegó algún dato de contacto: no tiene que haber.
4. **Ver.** Es una línea, con `pedir_arreglo`.
5. **Crear.** Con `request.get_json()`, `limpiar`, `buscar_errores` y `guardar_arreglo`. Devolvé el arreglo guardado, con 201. OWASP pide además la dirección de lo que se creó, en la cabecera `Location`: `url_for` la arma. Sumala.
6. Corré `test_contrato`. Con las reglas como vinieron, el caso 9 da 500. Leé la última línea del error. ¿Por qué nunca pasó con el formulario? Corregilo en `reglas.py`, que es de los dos: un campo que no es texto da 422, y la página tiene que seguir igual. Pasar todo a texto con `str()` no cumple el contrato. ¿Por qué?
7. ¿Y si el JSON se lee bien, pero no es un objeto, como `[]`? Decidilo con el contrato.
8. **Cambiar el estado.** Preguntá primero por el permiso y mirá el cuerpo después. Los estados válidos están en `ESTADOS`.
9. Los 18 casos tienen que pasar. Pero un código no dice todo. En `test_api.py` hay una prueba de ejemplo; escribí tres:
   - los campos de cada arreglo son los del contrato, y ninguno más;
   - el 401 trae `WWW-Authenticate`;
   - después del 403 del agente, el arreglo sigue como estaba.

   ```sh
   python -m unittest test_api
   ```

10. **Comprobá que avisan.** Para cada una, rompé la API a propósito, mirá que esa prueba falle y volvé a dejarla bien. Por ejemplo, devolvé `dict(arreglo)`.

**Para retomar:** guardá todo. Acá la API está terminada: es el mejor punto para seguir otro día.

## 5. El botón (30 min)

1. Leé «Comprobando que la petición es satisfactoria» en [Uso de Fetch](https://developer.mozilla.org/es/docs/Web/API/Fetch_API/Using_Fetch#comprobando_que_la_petici%C3%B3n_es_satisfactoria), de MDN. El ejemplo usa `.then(…)`: es otra manera de esperar el resultado, en lugar de `await`. ¿Un 404 hace fallar a `fetch`?
2. Levantá el servidor, entrá con `taller` y abrí el arreglo 2. Apretá «Marcar en curso». ¿Qué dice el aviso? ¿Qué dice el estado, y qué dice si recargás?
3. Mirá la terminal del servidor o el panel «Red» de las herramientas de desarrollo. ¿Qué código llegó? Buscá la causa en `static/estado.js` y corregila.
4. Poné en la página el estado que **devolvió** el servidor, con `textContent`, en lugar de suponerlo.
5. Ahora abrí la lista en otra pestaña y apretá «Salir». Volvé a la primera, sin recargar. **Predecí** qué va a decir el aviso y apretá el botón. Hacé que el aviso diga la verdad: si el pedido no salió bien, que muestre el código y el error que mandó la API.
6. Volvé a entrar, abrí el arreglo 2 y cerrá el servidor. Apretá el botón. ¿Qué puede afirmar la página sobre el cambio? Atrapá ese caso.
7. ¿Cómo supo la API que eras `taller`, si el JavaScript no manda ninguna credencial? ¿Qué podría hacer quien abra la página si pusieras ahí el token del agente?

El navegador puede guardar una copia de `estado.js`. Después de cambiarlo, recargá la página.

**Para retomar:** guardá `static/estado.js`.

## 6. El agente (30 min)

1. Leé `agente.py`. ¿Cuáles son sus dos reglas? ¿Qué campos lee de cada arreglo? La segunda regla intenta algo que no puede, a propósito.
2. Con el servidor abierto, corré `python agente.py`. ¿En qué se diferencia de lo que hizo `fetch` con un 401?
3. En `pedir`, agregá la cabecera con el token, que da `leer_token()`. **Predecí** cuántas líneas va a mostrar antes de cortarse, y corrélo.
4. Atrapá `HTTPError` para que `pedir` devuelva siempre el código y lo que llegó. Corrélo otra vez. ¿Por qué ahora dice «ya estaba»?
5. Abrí la lista con `taller` y buscá el arreglo del agente. ¿A nombre de quién está, y quién decidió eso?
6. **Tres cambios en la API.** Completá primero esta tabla, sin probar:

   | Cambio en lo que devuelve la API | ¿El botón? | ¿El agente? | ¿`test_contrato`? | ¿`test_api`? |
   | --- | --- | --- | --- | --- |
   | Se agrega `prioridad` | | | | |
   | `titulo` pasa a llamarse `nombre` | | | | |
   | `estado` pasa a llamarse `situacion` | | | | |

   Hacé cada cambio en la función que elige los campos, reiniciá el servidor, probá los dos clientes y las pruebas, y dejá todo como estaba. ¿Cuál de las fallas no da ningún error?
7. **Antes de revisar**, anotá qué parte te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   Usa otra base, con otras personas. También rompe tu API de cuatro maneras para ver si tus pruebas avisan. El botón solo lo lee: lo que hace se mira en el navegador.

**Para retomar:** guardá la tabla y cerrá el servidor.

## 7. La sala de ensayo (20 min)

En papel, sin ayuda. Caso ficticio: el código y el registro se escribieron para la clase.

Una sala de ensayo tiene una API con dos operaciones. La usan la **administración** y un programa que maneja la **puerta**. La tabla de permisos dice que la puerta puede ver reservas, y que la administración puede verlas y cancelarlas. Un control previo contesta 401 si no reconoce quién pide.

```python
@app.get("/api/reservas/<int:numero>")
def api_ver(numero):
    reserva = buscar_reserva(numero)
    if reserva is None:
        abort(404)
    return jsonify(dict(reserva))


@app.post("/api/reservas/<int:numero>/cancelar")
def api_cancelar(numero):
    datos = request.get_json(silent=True) or {}
    cancelar(numero, datos.get("motivo", ""))
    if not puede(g.persona, "cancelar"):
        abort(403)
    return jsonify(estado="cancelada")
```

- `buscar_reserva` devuelve la fila de la base, con `id`, `sala`, `hora`, `grupo` y `telefono`, o `None` si no está.
- `cancelar` marca la reserva como cancelada, guarda el motivo y confirma el cambio en la base.
- `silent=True` hace que `get_json` devuelva `None` en lugar de contestar 415 o 400.

El registro del día está completo:

```text
puerta          GET  /api/reservas/31           200
puerta          POST /api/reservas/31/cancelar  403
sin token       GET  /api/reservas/31           401
administracion  POST /api/reservas/32/cancelar  200
puerta          GET  /api/reservas/90           404
```

Renata mantiene la API y escribió:

1. «La reserva 31 no se canceló: el pedido de la puerta dio 403.»
2. «La puerta recibió el teléfono del grupo de la reserva 31.»
3. «Para que la puerta pueda cancelar, hay que darle un token nuevo de su misma cuenta.»
4. «Junto con la cancelación de la 32 quedó guardado un motivo.»
5. «La reserva 90 no estaba en la base cuando la puerta la pidió.»

Entregá:

- un dictamen de cada frase: qué línea la sostiene, la contradice o no alcanza;
- las dos funciones corregidas;
- qué contestaría cada pedido del registro después de tus cambios, y de cuál no podés estar seguro;
- la prueba que mostraría la falla de la frase 1, y por qué mirar el código no alcanza.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son para quien no puede instalar el laboratorio. Salieron de la prueba del CI, corrida el 26 de diciembre de 2026 en Ubuntu 24.04 con Python 3.12.3, Flask 3.1.3 y Chrome 158 sin ventana. No las mires antes de escribir tu predicción. `[…]` marca lo que cambia en cada corrida, como una contraseña o una hora, y los renglones que se sacaron.

**A. Parte 1. `crear-base`:**

```text
vera    […]
omar    […]
taller  […]
agente  token-agente.txt
```

**B. Parte 2. `test_contrato`, con los 18 casos de la solución y sin la API.** El último renglón:

```text
FAILED (failures=15)
```

**C. Parte 4. `pedir.py`, sin el token y con el token:**

```text
GET /api/arreglos -> 401 UNAUTHORIZED
Content-Type: application/json
WWW-Authenticate: Bearer realm="arreglos"

{"error": "Falta una sesión o un token válidos."}
```

```text
GET /api/arreglos -> 200 OK
Content-Type: application/json

{"arreglos":[{"id":3,"titulo":"Baldosa floja","detalle":"","sector":"Terraza","estado":"en_curso","creado_en":"2026-12-05 11:40:00"},{"id":2,"titulo":"Canilla que gotea","detalle":"La del fondo.","sector":"Patio","estado":"nuevo","creado_en":"2026-12-02 18:25:00"},{"id":1,"titulo":"Luz quemada en la escalera","detalle":"Entre el primer piso y el segundo.","sector":"Escalera","estado":"cerrado","creado_en":"2026-11-30 09:10:00"}]}
```

**D. Parte 4. El caso 9, con las reglas como vinieron.** La causa y lo que dice la prueba:

```text
AttributeError: 'int' object has no attribute 'strip'
AssertionError: '500' != '422'
```

**E. Parte 4. `python pedir.py POST /api/arreglos --token --json nuevo.json`, con la API terminada:**

```text
POST /api/arreglos -> 201 CREATED
Content-Type: application/json
Location: /api/arreglos/5

{"id":5,"titulo":"Persiana trabada","detalle":"","sector":"Lavadero","estado":"nuevo","creado_en":"[…]"}
```

**F. Parte 5. Lo que anotó el servidor al apretar el botón:** como venía, corregido, y después de salir en otra pestaña:

```text
"POST /api/arreglos/2/estado HTTP/1.1" 415 -
"POST /api/arreglos/2/estado HTTP/1.1" 200 -
"POST /api/arreglos/2/estado HTTP/1.1" 401 -
```

Con el botón como venía, el aviso dijo «Listo.» y el estado de la página siguió en `nuevo`.

**G. Parte 6. El agente como vino, contra la API terminada.** El último renglón:

```text
urllib.error.HTTPError: HTTP Error 401: UNAUTHORIZED
```

**H. Parte 6. El agente con el token, sin atrapar el error:**

```text
listar 200
cargar 201
[…]
urllib.error.HTTPError: HTTP Error 403: FORBIDDEN
```

**I. Parte 6. El agente terminado, corrido después del anterior:**

```text
listar 200
ya estaba: 4
cambiar 403 Tu cuenta no puede hacer eso.
```

**J. Lo que anotó el servidor en G, H e I:**

```text
"GET /api/arreglos HTTP/1.1" 401 -
"GET /api/arreglos HTTP/1.1" 200 -
"POST /api/arreglos HTTP/1.1" 201 -
"POST /api/arreglos/4/estado HTTP/1.1" 403 -
"GET /api/arreglos HTTP/1.1" 200 -
"POST /api/arreglos/4/estado HTTP/1.1" 403 -
```

**K. Parte 6. El último renglón del agente con cada cambio.** Se agrega `prioridad`:

```text
cambiar 403 Tu cuenta no puede hacer eso.
```

`titulo` pasa a llamarse `nombre`:

```text
KeyError: 'titulo'
```

`estado` pasa a llamarse `situacion`:

```text
cambiar 403 Tu cuenta no puede hacer eso.
```

Con los tres cambios, `test_contrato` terminó en `OK` y `test_api`, en `FAILED`. Con los dos cambios de nombre, el aviso del botón dijo «Listo.».

> **Fuente:** la documentación de [Flask](https://flask.palletsprojects.com/en/stable/errorhandling/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y [Uso de Fetch](https://developer.mozilla.org/es/docs/Web/API/Fetch_API/Using_Fetch), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), se enlazan. El laboratorio y los casos son propios.
