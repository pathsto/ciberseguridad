# Entrar y salir

La práctica suma 200 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda muestra en una página los **arreglos** que hay que hacer, es decir, las reparaciones. **Un pedido** es siempre un pedido de HTTP. La aplicación ya anda, con los datos en una base SQLite, y le contesta a cualquiera. Vas a hacer que pregunte quién es.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual tu código y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Los datos son inventados: si la base queda en mal estado, cerrá el servidor, borrá `arreglos.db` y repetí desde la parte 2, paso 3.

## 1. Leer y preparar (35 min)

1. Leé «Cookies Secure y HttpOnly» en [HTTP cookies](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Cookies), de MDN. ¿Por qué dice que una cookie de sesión tendría que llevar `HttpOnly`? Esa edición es más vieja que la que está en inglés: no menciona la excepción para `localhost`.
2. Leé «Server-Side Session Token Storage» y «Logout Button» en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, en inglés: no hay edición en español. Copiá la frase que dice contra qué **no** protege guardar el hash, y la que dice dónde hay que anular la sesión al salir. La hoja describe también un token en dos partes; en esta práctica va uno solo.
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/09-sesiones`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**
4. Creá un **entorno virtual**, una carpeta con su propio Python y sus propios paquetes, y activalo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   Si abrís otra terminal, activalo también ahí. Instalá Flask 3.1.3 y los paquetes que necesita, con las versiones y los hashes que figuran en `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

5. Abrí `app.py`, `cuentas.py` y `sesiones.py`. Buscá lo que dice «falta» o «Parte» y anotá qué función vas a escribir en cada archivo. Leé `comprobar`, que ya está hecha: ¿contra qué compara la contraseña cuando la cuenta no existe, y para qué?
6. Abrí `casos.txt`. **Antes de seguir**, completá «previsto» en las nueve líneas. Pensá en la aplicación terminada: una página sin sesión válida responde 303 y manda a `/entrar`; un formulario que no cumple, 422. Desde acá no cambies ningún «previsto».

**Para retomar:** guardá las dos frases y `casos.txt`. La próxima vez, entrá en `trabajo` y activá el entorno.

## 2. Dos cuentas (25 min)

1. En `cuentas.py`, terminá `crear_cuenta`. Ya pide la contraseña dos veces sin mostrarla. Tiene que:
   - guardar una fila en `personas` con `usuario`, `nombre`, `rol` y el hash de la contraseña en `hash_clave`, hecho con `generate_password_hash`;
   - confirmar el cambio. `with conexion() as con:` confirma al terminar el bloque, y si algo falla vuelve atrás;
   - no pisar una cuenta que ya está. `usuario` es único en la tabla: SQLite frena el segundo `INSERT` con `sqlite3.IntegrityError`. Decidí qué se muestra.

   Sacá el `raise NotImplementedError`, que estaba para avisar que faltaba.
2. ¿Por qué el comando pregunta la contraseña, en lugar de recibirla escrita al lado del nombre? Pensá qué guarda tu terminal de cada comando.
3. Creá la base, las dos cuentas y tres arreglos de ejemplo. Inventá las contraseñas ahora: **no uses ninguna que uses en otro lado**.

   ```sh
   python -m flask --app app crear-base
   python -m flask --app app crear-cuenta rsolis "Renata Solís"
   python -m flask --app app crear-cuenta taller "Mantenimiento" --rol mantenimiento
   python cargar.py
   ```

   `--app app` dice que la aplicación está en `app.py`. Mientras escribís la contraseña no se ve nada, ni asteriscos.
4. `python mirar.py` muestra las cuentas y las sesiones de tu base. ¿Qué método de hash aparece? ¿Qué cuenta no tiene ninguno? **Predecí** qué va a pasar si alguien intenta entrar con ella.

**Para retomar:** guardá `cuentas.py` y la salida de `mirar.py`.

## 3. Entrar (40 min)

1. En `sesiones.py`, escribí `abrir`. Genera un token nuevo con `secrets.token_urlsafe()`, guarda en `sesiones` su hash, la persona y el vencimiento, y devuelve el token. `hash_de` y `momento` ya están. No te olvides de confirmar.
2. En `app.py`, escribí `POST /entrar`:
   - lee los campos `usuario` y `clave` con `request.form.get`, y le pregunta a `cuentas.comprobar`;
   - si no coincide, vuelve a mostrar `entrar.html` con `error=AVISO` y código 422;
   - si coincide, abre la sesión con los minutos que están en `app.config["MINUTOS_DE_SESION"]`, y responde 303 a `/arreglos` con una cookie que se llama **`sesion`**, con `HttpOnly` y `SameSite=Lax`. No le pongas `Secure`: hoy no hay HTTPS.
3. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8091
   ```

   Tiene que decir `Debug mode: off`. Sin el modo debug, Flask no se entera de los cambios en el código: **después de tocar un archivo `.py`, cerrá el servidor con Ctrl-C y volvé a levantarlo.**
4. En **otra terminal**, en `trabajo` y con el entorno activado, probá los casos 2 y 3. `pedir.py` pregunta la contraseña y muestra el código, las cabeceras y la página:

   ```sh
   python pedir.py POST /entrar rsolis
   python pedir.py POST /entrar nadie
   python mirar.py
   ```

   Escribí las dos veces una contraseña que no sea la de `rsolis`. ¿En qué se diferencian las dos respuestas? Completá los casos 2, 3 y 4.
5. Ahora entrá con la contraseña correcta. Copiá el token, que es lo que está entre `sesion=` y el primer `;`, y corré `mirar.py`. ¿Está ese token en la base? ¿Qué hay en su lugar?
6. Entrá otra vez con la misma cuenta. **Predecí** antes: ¿es el mismo token?, ¿cuántas filas quedan?

**Para retomar:** guardá `sesiones.py`, `app.py` y `casos.txt`, y cerrá el servidor. El token se puede volver a pedir.

## 4. Preguntar quién es, y salir (40 min)

1. En `sesiones.py`, escribí `quien`. Devuelve la persona (`id`, `usuario`, `nombre` y `rol`) solo si vino un token, hay una fila con su hash y no venció. Si no, `None`. Las dos primeras partes se parecen a lo que completaste en la lectura.
2. En `app.py`, hacé que `/arreglos` y `/arreglos/<id>` pregunten primero. El token está en `request.cookies.get("sesion")`. Sin una persona, responden 303 a `/entrar` y no muestran nada más. Con una, le pasan `persona=persona` a la plantilla, que ya sabe mostrar el nombre y el botón «Salir».
3. En `sesiones.py`, escribí `cerrar`. **La cooperativa pidió que salir corte esa sesión y ninguna otra**, ni siquiera de la misma persona. Si no vino ningún token, no hace nada.
4. En `app.py`, escribí `POST /salir`: cierra la sesión, le pide al navegador que borre la cookie con `delete_cookie("sesion")` y responde 303 a `/entrar`.
5. Reiniciá el servidor y completá los casos que faltan. Reemplazá `TOKEN` por el tuyo; si no lo tenés, entrá de nuevo:

   ```sh
   python pedir.py GET /arreglos
   python pedir.py GET /arreglos --token TOKEN
   ```

   El primero es el caso 1, y el segundo, el 5. Para el 6, cambiá una letra del token. Para el 7, salí y pedí la lista **con el mismo token de antes**:

   ```sh
   python pedir.py POST /salir --token TOKEN
   python pedir.py GET /arreglos --token TOKEN
   ```

   Para el 8, entrá de nuevo, copiá el token nuevo y adelantá el vencimiento de todas las sesiones con `python mirar.py vencer`. Después pedí la lista con ese token. El 9 es `python pedir.py GET /salir`.
6. Mirá lo mismo en el navegador. Abrí `http://127.0.0.1:8091/arreglos`, entrá y abrí las herramientas de desarrollo: en Firefox, la pestaña «Almacenamiento»; en Chrome, «Aplicación». Buscá la cookie y sus columnas `HttpOnly` y `SameSite`. En la consola, escribí `document.cookie`: ¿aparece `sesion`? Después usá el botón «Salir».
7. Tocá «Atrás». Si ves la lista, ¿es un pedido nuevo o una página que el navegador tenía guardada? Miralo en la terminal del servidor y recargá.

**Para retomar:** guardá los tres archivos y `casos.txt`, y cerrá el servidor.

## 5. La prueba que tiene que fallar (35 min)

1. Abrí `test_sesiones.py`. `setUp` arma, antes de cada prueba, una base temporal con una cuenta, «prueba». Leé las dos pruebas que ya están y los métodos que las ayudan. ¿Por qué el cliente se crea con `use_cookies=False`?
2. Escribí `test_salir`: entra, comprueba que ese token entra, sale con él y comprueba que **el mismo token** ya no entra.
3. Corré las pruebas. Las otras dos van a fallar, porque faltan:

   ```sh
   python -m unittest -v test_sesiones
   ```

4. ¿Tu prueba avisa? **Predecí** en qué línea va a fallar. Después cambiá por `pass` la línea de `cerrar` que borra la fila, y corréla otra vez. Tiene que fallar `test_salir`. Si pasa, está mirando otra cosa: fijate qué token manda el último pedido.
5. **Volvé a poner la línea** y corré las pruebas de nuevo: `test_salir` tiene que pasar.
6. Escribí `test_vencida`: entra, pone en el pasado el `vence_en` de esa sesión con `self.cambiar_base(…)` y comprueba que el token no entra.
7. Escribí `test_mismo_mensaje`: compara lo que contesta un intento con la cuenta «prueba» y otra contraseña con lo que contesta uno con una cuenta que no existe. Compará el código y también el texto, `respuesta.text`.
8. **Antes de revisar**, anotá qué parte te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   No usa el servidor ni tu `arreglos.db`. Prueba tu aplicación con otras cuentas y corre tus pruebas cuatro veces: con tu aplicación como está y con tres partes rotas a propósito. Haber previsto mal un caso no es un error.
9. Creá `pendientes.txt` y anotá qué falta antes de que otras personas usen esta aplicación. Por lo menos dos cosas: **HTTPS**, con `Secure` en la cookie, y **una defensa completa contra CSRF**. Al lado de cada una, qué podría pasar mientras falte. Sumá otra que hayas notado vos.

**Para retomar:** guardá `test_sesiones.py`, `casos.txt` y `pendientes.txt`.

## 6. Las herramientas de la huerta (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una huerta comunitaria presta herramientas y lleva los préstamos con una aplicación en Flask. Esta es la parte de las sesiones:

```python
@app.post("/entrar")
def entrar():
    socia = comprobar(request.form.get("cuenta", ""), request.form.get("clave", ""))
    if socia is None:
        return render_template("entrar.html", error="No coinciden."), 422
    token = secrets.token_urlsafe()
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (token, socia_id, vence_en) VALUES (?, ?, ?)",
            (token, socia["id"], momento(480)),
        )
    respuesta = redirect("/herramientas", 303)
    respuesta.set_cookie("huerta", token, max_age=480 * 60, httponly=True, samesite="Lax")
    return respuesta


def quien(token):
    return conexion().execute(
        "SELECT s.id, s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.token = ?",
        (token,),
    ).fetchone()


@app.get("/herramientas")
def ver_herramientas():
    socia = quien(request.cookies.get("huerta"))
    if socia is None:
        return redirect("/entrar", 303)
    return render_template("herramientas.html", socia=socia)


@app.post("/salir")
def salir():
    socia = quien(request.cookies.get("huerta"))
    if socia is not None:
        with conexion() as con:
            con.execute("DELETE FROM sesiones WHERE socia_id = ?", (socia["id"],))
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("huerta")
    return respuesta
```

`comprobar` guarda y compara hashes de contraseñas, como la tuya. `momento(480)` da la hora UTC dentro de ocho horas, y `conexion()` es igual a la de tu aplicación. No hay otro código que toque las sesiones: nada borra filas por su cuenta.

Benicio la mantiene y escribió seis frases:

1. «Una sesión que nadie cierra deja de servir a las ocho horas, venga de donde venga el pedido.»
2. «Después de salir, el token con el que se salió no vuelve a entrar.»
3. «Si alguien se lleva una copia de la base de hoy, no puede usar las sesiones que estén abiertas: lo que se guarda es un hash.»
4. «Si una socia entró en su teléfono y en la computadora, al salir en uno se corta también la sesión del otro.»
5. «La cookie sale con un atributo que le pide al navegador no mostrársela al JavaScript de la página.»
6. «Tenemos una prueba con `app.test_client()` que entra, sale, pide `/herramientas` y espera un 303. Si alguien cambia por error la línea del `DELETE` por `pass`, esa prueba falla.»

Entregá:

- cada frase, cierta o falsa, con la línea que lo decide; si es falsa, un pedido o una situación que lo muestre;
- los cambios que harías en el código y en la prueba, escritos;
- qué cambio harías primero y por qué;
- si la frase 4 describe una falla o una decisión, y qué le preguntarías a la huerta.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con la aplicación de la solución. Lo que está entre corchetes, como `[token]`, cambia en cada corrida. Miralas recién después de predecir.

**A. La base y las cuentas**, con `crear-base`, `crear-cuenta rsolis "Renata Solís"` y `cargar.py`:

```text
Listo. / Done.
```

```text
Contraseña:
Repeat for confirmation:
Lista la cuenta rsolis.
```

```text
arreglos / repairs: 3
```

Si `rsolis` ya está:

```text
Error: La cuenta rsolis ya existe. No se cambió nada.
```

**B. Lo que quedó guardado**, con `python mirar.py`. El programa muestra solo el comienzo de cada hash:

```text
personas (usuario | nombre | rol | hash_clave)
  rsolis | Renata Solís | vive | scrypt:32768:8:1$[salt]…
  taller | Mantenimiento | mantenimiento | scrypt:32768:8:1$[salt]…
  cuaderno | Anotado en el cuaderno | vive | -
sesiones (hash_token | usuario | vence_en)
  total: 0
```

**C. Un intento que no coincide.** Salió igual con `rsolis` y otra contraseña, con `nadie` y con `cuaderno`. `mirar.py` siguió diciendo `total: 0`:

```text
POST /entrar -> 422 UNPROCESSABLE ENTITY

<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Entrar</title>
    <link rel="stylesheet" href="/static/estilos.css">
  </head>
  <body>
    <main>
      <h1>Entrar</h1>
      <p role="alert">La cuenta o la contraseña no coinciden.</p>
      <form method="post" action="/entrar">
        <p><label for="usuario">Cuenta</label> <input id="usuario" name="usuario" autocomplete="username" required></p>
        <p><label for="clave">Contraseña</label> <input id="clave" name="clave" type="password" autocomplete="current-password" required></p>
        <p><button>Entrar</button></p>
      </form>
    </main>
  </body>
</html>
```

**D. La entrada**, con `python pedir.py POST /entrar rsolis` y la contraseña correcta:

```text
POST /entrar -> 303 SEE OTHER
Location: /arreglos
Set-Cookie: sesion=[token]; HttpOnly; Path=/; SameSite=Lax
```

Después de entrar dos veces, los dos tokens eran distintos, y en la tabla había dos filas:

```text
  [SHA-256 del token] | rsolis | [vencimiento]
  [SHA-256 del token] | rsolis | [vencimiento]
  total: 2
```

**E. Pedir la lista** sin cookie. Llegó lo mismo con una letra cambiada, con una sesión vencida y con el token después de salir:

```text
GET /arreglos -> 303 SEE OTHER
Location: /entrar
```

Con el token:

```text
GET /arreglos -> 200 OK

<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Arreglos de la cooperativa</title>
    <link rel="stylesheet" href="/static/estilos.css">
  </head>
  <body>
    <header>
      <p>Entraste como Renata Solís.</p>
      <form method="post" action="/salir"><button>Salir</button></form>
    </header>
    <main>
      <h1>Arreglos</h1>
      <ul>
        <li><a href="/arreglos/13">Portero eléctrico que no suena</a> (nuevo)</li>
        <li><a href="/arreglos/9">Canilla del patio que gotea</a> (en_curso)</li>
        <li><a href="/arreglos/7">Luz quemada en el pasillo</a> (cerrado)</li>
      </ul>
    </main>
  </body>
</html>
```

**F. Salir**, primero con `GET /salir` y después con `POST /salir`. La otra sesión de `rsolis` siguió entrando. En `Allow`, el orden puede cambiar:

```text
GET /salir -> 405 METHOD NOT ALLOWED
Allow: POST, OPTIONS
```

```text
POST /salir -> 303 SEE OTHER
Location: /entrar
Set-Cookie: sesion=; Expires=Thu, 01 Jan 1970 00:00:00 GMT; Max-Age=0; Path=/
```

**G. Las pruebas**, con las tres de la solución:

```text
test_con_el_token (test_sesiones.Sesiones.test_con_el_token) ... ok
test_mismo_mensaje (test_sesiones.Sesiones.test_mismo_mensaje) ... ok
test_salir (test_sesiones.Sesiones.test_salir) ... ok
test_sin_cookie (test_sesiones.Sesiones.test_sin_cookie) ... ok
test_vencida (test_sesiones.Sesiones.test_vencida) ... ok

----------------------------------------------------------------------
Ran 5 tests in [segundos]s

OK
```

Con `pass` en lugar de la línea que borra la fila falló una sola, `test_salir`. Así termina:

```text
AssertionError: 200 != 303

----------------------------------------------------------------------
Ran 5 tests in [segundos]s

FAILED (failures=1)
```

**H. En el navegador**, con Chrome sin ventana: la cookie figuró con `HttpOnly` y `SameSite=Lax`, `document.cookie` devolvió un texto vacío y el botón «Salir» llevó a `/entrar`. «Atrás» volvió a mostrar la lista sin que al servidor le llegara ningún pedido, y al recargar llevó a `/entrar`. No se probó en Firefox ni en Safari.

> **Fuente:** [HTTP cookies](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Cookies), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), y [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), se enlazan y se leen en la parte 1. Las herramientas del navegador, de [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies). Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. El laboratorio y los casos son propios.
