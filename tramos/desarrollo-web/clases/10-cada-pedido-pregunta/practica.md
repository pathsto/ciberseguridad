# Quién puede, en cada pedido

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den la tabla ni el código. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda anota los **arreglos**, las reparaciones que piden quienes viven ahí. **Un pedido** es siempre un pedido de HTTP. Las cuentas, los nombres y la contraseña son inventados.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, hacé igual la tabla, la función y las predicciones, compará con las **salidas guardadas** del final y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Una prueba en rojo, en las partes 3 a 5, no es una falla del laboratorio: es lo que vas a corregir.

## 1. La tabla, antes del código (30 min)

1. Leé, en inglés, «Deny by Default» y «Validate the Permissions on Every Request» en la [guía de autorización de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). ¿Qué tiene que hacer la aplicación si ninguna regla coincide? ¿Por qué la segunda prefiere una configuración para toda la aplicación?
2. Leé [§15.5.4 del RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), también en inglés, sobre el 403. ¿Qué puede contestar un servidor que no quiere mostrar que algo existe?
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/10-cada-pedido-pregunta`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**
4. Estas son las reglas de la cooperativa:

   > - Hay cuentas de tres roles: `vive`, `mantenimiento` y `agente`.
   > - Quien vive ahí ve la lista, pide arreglos nuevos y ve los suyos. No cambia el estado de ninguno.
   > - Mantenimiento ve la lista y todos los arreglos, y cambia el estado de cualquiera.
   > - Cualquiera que haya entrado puede salir.
   > - Nadie más puede nada. La cuenta `agente` es para un programa que todavía no se hizo. Hay un arreglo a su nombre, que quedó de una prueba.

   Y estos son los códigos:

   > - Sin haber entrado: 303, que manda a `/entrar`.
   > - Un arreglo que la cuenta no puede ver: 404, para cualquier acción sobre él.
   > - Un arreglo que ve y no puede cambiar: 403.
   > - Una acción que no es sobre un arreglo, como listar o pedir uno nuevo, y que la cuenta no puede hacer: 403. Que esas páginas existan no es un secreto.
   > - Si puede: 200 al mirar, y 303 después de guardar o de salir.

5. Abrí `tabla.py` y completá las 23 filas que faltan con `True` o `False` y el código. **Todavía no abras `permisos.py` ni `app.py`.**
6. Contá los sí y los no. ¿Qué dos filas te hicieron dudar, y qué regla las decide?

**Para retomar:** guardá `tabla.py`.

## 2. Un botón menos (30 min)

1. Creá un **entorno virtual**, una carpeta con su propio Python y sus paquetes, y activalo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows, `py -m venv .venv` y `.venv\Scripts\activate`. Activarlo vale para esa terminal: si abrís otra, repetí la línea que activa.
2. Instalá Flask y creá la base con las cuentas y los arreglos inventados:

   ```sh
   python -m pip install -r requirements.txt
   python crear_base.py
   ```

   `requirements.txt` dice qué versión instalar y trae el **hash** de cada archivo: si lo que llega no coincide, `pip` no lo instala.
3. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8101
   ```

   `--app app` dice que la aplicación está en `app.py`; `--host 127.0.0.1`, que solo tu máquina puede conectarse; `--port 8101`, en qué puerto. Tiene que decir `Debug mode: off`.
4. Abrí `http://127.0.0.1:8101/entrar`. Entrá con el usuario `rsolis` y la contraseña `solo-para-practicar`. Es la cuenta de Renata, que vive ahí. Abrí «Luz quemada en el pasillo», que es suyo. ¿Qué ve en esa página que, según tu tabla, no puede usar?
5. En `templates/detalle.html`, hacé que el formulario del estado aparezca solo para mantenimiento. `{% if … %}` y `{% endif %}` muestran lo que encierran solo si se cumple la condición; el rol está en `persona.rol`. Cerrá el servidor con Ctrl-C, volvé a levantarlo y recargá. Sin el modo debug, Flask no se entera de los cambios.
6. **Predecí** qué va a pasar si un programa, con la cuenta de Renata, manda lo mismo que mandaba el botón. ¿Qué código llega? ¿Cambia el estado?
7. Abrí **otra terminal** en `trabajo`, activá el entorno y probalo. `pedir.py` entra con esa cuenta, hace un pedido y muestra lo que llegó:

   ```sh
   python pedir.py rsolis POST /arreglos/7/estado estado=en_curso
   python pedir.py rsolis GET /arreglos/7
   ```

   Es tu aplicación, en tu máquina y con una cuenta inventada. ¿Para qué sirvió ocultar el formulario, y para qué no?

**Para retomar:** guardá las dos salidas y cerrá el servidor. `python crear_base.py --de-nuevo` deja la base como al principio.

## 3. Una sola función (25 min)

1. Abrí `permisos.py`. `puede` recibe una persona, una acción y un arreglo, y contesta `True` o `False`. Hoy deja pasar todo.
2. Primero, la prueba. Una **prueba** es una función que llama a tu código y avisa si el resultado no es el esperado. En `pruebas.py` hay una hecha, con `unittest`, que viene con Python. Escribí `test_funcion`: recorre `TABLA` y compara lo que contesta `puede` con la cuarta columna. Las ayudas de `apoyo.py` traen lo que necesita la función:

   ```python
   la_persona("vive")               # su diccionario: id, usuario, nombre, rol…
   el_arreglo("vive", "ajeno")      # un arreglo de otra persona
   ```

   Encerrá cada vuelta en `with self.subTest(quien=quien, accion=accion, cual=cual):`. Así, si una fila falla, las demás se prueban igual y el aviso dice cuál fue.
3. **Predecí** cuántas filas van a fallar con la función de hoy. Corré:

   ```sh
   python pruebas.py
   ```

   El último renglón dice cuántas, en `failures`. ¿Son las que dijiste?
4. Escribí `puede`. Dos cuidados: `persona` puede ser `None`, y el último renglón tiene que ser la respuesta para todo lo que no escribiste.
5. Corré las pruebas hasta que pasen. Después buscá en tu función la palabra `agente`. ¿Está? ¿Hace falta?

Las columnas de la tabla las escribiste a mano. ¿Qué probaría una prueba que las calculara llamando a `puede`?

**Para retomar:** guardá `permisos.py` y `pruebas.py`.

## 4. En cada pedido por un arreglo (40 min)

1. ¿Quién llama a `puede` en `app.py`? Buscalo antes de seguir.
2. Escribí `test_pedidos`. `hacer(quien, accion, cual)` arma una aplicación con su propia base, hace el pedido de esa fila y devuelve un `codigo` y `hecho`: si se hizo lo que se pedía, mirando la página o lo guardado. Compará los dos con tu tabla. ¿Por qué no alcanza con el código? Mirá la fila `nadie`, `cargar` y la fila `vive`, `cargar`.
3. Escribí `test_lista`: `lista("vive")` devuelve el conjunto de números que le muestra la lista a Renata. En `datos.py` está de quién es cada arreglo: `creado_por` es el `id` de la cuenta. Escribí a mano los números que esperás para `vive` y para `mantenimiento`.
4. **Predecí** qué filas fallan hoy, con la función bien escrita. Corré las pruebas y compará.
5. En `app.py`, cambiá `pedir_arreglo`, por donde pasan las dos rutas que trabajan con un arreglo. Tiene que preguntar **dos cosas, en orden**: si la persona puede ver ese arreglo y, después, si puede hacer lo que pidió. Un arreglo ajeno tiene que contestar **lo mismo, letra por letra,** que uno que no existe.
6. En `ver_lista`, dejá solo los arreglos que la persona puede ver, con la misma función.
7. Corré las pruebas. **Tienen que quedar tres filas en rojo.** ¿Cuáles, y qué tienen en común?
8. Levantá el servidor y repetí el pedido de la parte 2. Después compará estos dos:

   ```sh
   python pedir.py rsolis POST /arreglos/7/estado estado=en_curso
   python pedir.py rsolis GET /arreglos/13
   python pedir.py rsolis GET /arreglos/99
   ```

   Los arreglos llegan hasta el 16 y Renata ve los suyos con su número. ¿Qué puede suponer sobre el 13, aunque reciba un 404?

**Para retomar:** guardá los archivos y la lista de las tres filas.

## 5. La ruta que se olvidó de preguntar (35 min)

1. Sumá esta ruta en `app.py`, adentro de `create_app`. Es a propósito: ni pide sesión ni llama a `puede`.

   ```python
       @app.get("/contactos")
       def ver_contactos():
           return "\n".join(f"{p['nombre']}: {p['contacto']}" for p in base.filas("SELECT * FROM personas"))
   ```

2. **Predecí** qué contesta a `nadie`, a `rsolis` y a `taller`, que es mantenimiento. Corré las pruebas: además de las tres filas de antes, ¿avisa alguna? Volvé a levantar el servidor y pedila:

   ```sh
   python pedir.py nadie GET /contactos
   ```

3. Leé [`before_request`](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request) en la documentación de Flask, en inglés. ¿Qué pasa si esa función devuelve algo? ¿Y si devuelve `None`?
4. Completá `RUTAS` en `permisos.py`. La clave es el **endpoint**, el nombre con el que Flask conoce a cada ruta: si no se dice otro, es el de su función. Cada una va con su acción, la misma palabra que en tu tabla, o con `PUBLICA`. `ver_formulario`, la página para pedir un arreglo, no tiene fila propia: lleva la misma acción que `cargar_arreglo`, que lo guarda. Son públicas la entrada, `estado` y `static`, la ruta que Flask agrega sola para la carpeta de estilos. **`ver_contactos` no la agregues.**
5. Completá `controlar`, en `app.py`, que ya está registrada con `before_request`. En este orden:
   - si `request.endpoint` es `None`, ninguna ruta coincide: que siga, y Flask contesta 404 o 405;
   - si la ruta no figura en `RUTAS`, 403;
   - si es pública, que siga;
   - si la persona no entró, `sesiones.con_sesion()` corta y la manda a `/entrar`;
   - si la acción no está en `SOBRE_UN_ARREGLO`, preguntale a `puede`. Las de esa lista las pregunta la ruta, que sabe de qué arreglo se trata.
6. Escribí `test_ruta_que_no_figura`. `with aplicacion() as app:` te da una aplicación nueva; `app.add_url_rule("/olvidada", "olvidada", lambda: "hola")` le suma una ruta, y `pedir(app, "vive", "GET", "/olvidada")` la pide con esa cuenta. El código está en `.status_code`.
7. **Predecí** qué contestan ahora `/contactos`, `/no-existe` y `/static/estilos.css` a quien no entró. Corré las pruebas, levantá el servidor y comprobalo con `pedir.py`.
8. `/contactos` quedó cerrada también para mantenimiento. ¿Es un error? ¿Qué habría que decidir antes de abrirla? Después, borrá la ruta.
9. **Antes de revisar**, anotá qué parte te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   Revisa tu tabla, tu función, los pedidos y el control. Después corre tus pruebas sobre ocho copias, cada una con una falla distinta, para ver si avisan. No cambia tus archivos.

**Para retomar:** guardá la salida y cerrá el servidor.

## 6. Los informes de la academia (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una academia de idiomas publica un informe por estudiante. Sus reglas:

> - Cada estudiante ve su informe y no lo corrige.
> - Quien enseña ve y corrige los informes de sus estudiantes.
> - Dirección ve todos y no corrige ninguno.
> - Nadie más puede nada, ni se entera de que existe un informe que no puede ver.

```python
RUTAS = {
    "entrar": PUBLICA,
    "ver_informe": "ver",
    "imprimir_informe": "ver",
    "corregir_informe": "corregir",
}


def puede(persona, accion, informe):
    if persona["rol"] == "direccion":
        return True
    if persona["rol"] == "docente" and informe["docente_id"] == persona["id"]:
        return accion in ("ver", "corregir")
    if persona["rol"] == "estudiante" and informe["estudiante_id"] == persona["id"]:
        return accion == "ver"
    return False


@app.before_request
def controlar():
    if request.endpoint is None:
        return None
    if request.endpoint not in RUTAS:
        abort(403)
    if RUTAS[request.endpoint] != PUBLICA and persona_actual() is None:
        return redirect("/entrar", 303)
    return None


@app.get("/informes/<int:numero>")
def ver_informe(numero):
    informe = buscar(numero)
    if informe is None or not puede(persona_actual(), "ver", informe):
        abort(404)
    return render_template("informe.html", informe=informe)


@app.get("/informes/<int:numero>/imprimir")
def imprimir_informe(numero):
    informe = buscar(numero)
    if informe is None:
        abort(404)
    return render_template("imprimir.html", informe=informe)


@app.post("/informes/<int:numero>")
def corregir_informe(numero):
    informe = buscar(numero)
    if informe is None:
        abort(404)
    if not puede(persona_actual(), "corregir", informe):
        abort(403)
    guardar(informe, request.form)
    return redirect(f"/informes/{numero}", 303)


@app.get("/planilla")
def ver_planilla():
    return render_template("planilla.html", informes=todos())
```

`buscar` devuelve el informe, o `None` si no está. `guardar` guarda las correcciones. `persona_actual` devuelve quién entró, o `None`. No hay más rutas de la academia ni otro control, y las páginas no usan archivos de `static`. El informe 31 es de Tomás y el 32, de Lara; los dos son estudiantes de Ciro, que enseña. Berta es de dirección.

Olga mantiene la aplicación y dice: «Todas las rutas pasan por el control, así que nadie puede llegar al informe de otra persona».

Entregá:

- qué código da hoy cada uno de estos pedidos, y quién lo decide: Tomás, `GET /informes/31`, `GET /informes/32`, `GET /informes/32/imprimir`, `POST /informes/32` y `POST /informes/31`; Berta, `POST /informes/31` y `GET /planilla`; y sin haber entrado, `GET /informes/31`;
- qué no cumple las reglas, con el renglón que lo causa, y qué parece raro pero las cumple;
- los cambios, escritos, y qué daría cada pedido después;
- un dictamen de la frase de Olga;
- para cada cambio, la prueba que habría avisado.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y Flask 3.1.3. Miralas recién después de predecir. Cuántas filas fallan en cada parte está en la solución.

**A. El pedido sin el formulario a la vista**, en la parte 2:

```text
rsolis: POST /arreglos/7/estado -> 303 SEE OTHER
Location: /arreglos/7

rsolis: GET /arreglos/7 -> 200 OK
Luz quemada en el pasillo
La segunda desde el ascensor, en el primer piso.
Sector
Pasillo
Estado
en_curso
Volver a la lista
```

**B. Los tres pedidos de la parte 4**, con `pedir_arreglo` corregido:

```text
rsolis: POST /arreglos/7/estado -> 403 FORBIDDEN
Forbidden
Podés ver este arreglo, pero no cambiarlo.

rsolis: GET /arreglos/13 -> 404 NOT FOUND
Not Found
No hay un arreglo con ese número.

rsolis: GET /arreglos/99 -> 404 NOT FOUND
Not Found
No hay un arreglo con ese número.
```

**C. `/contactos` sin el control:**

```text
nadie: GET /contactos -> 200 OK
Renata Solís: rsolis@example.org
Mantenimiento: taller@example.org
Ismael Luna: iluna@example.org
Agente: agente@example.org
```

**D. Con el control**, a quien no entró y a mantenimiento, y una dirección que no existe:

```text
nadie: GET /contactos -> 403 FORBIDDEN
Forbidden
Esta ruta no tiene un permiso asignado.

taller: GET /contactos -> 403 FORBIDDEN
Forbidden
Esta ruta no tiene un permiso asignado.

nadie: GET /no-existe -> 404 NOT FOUND
Not Found
The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.
```

> **Fuente:** la [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); el [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), que solo se enlaza, y la [API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), de donde sale qué hace `before_request`. El laboratorio y los casos son propios.
