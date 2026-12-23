# Las dos páginas de los arreglos

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda quiere que cada **arreglo**, una reparación, tenga su página. **Un pedido** es siempre un pedido de HTTP.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual tus dos rutas y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Podés cerrar y abrir el servidor cuando quieras.

## 1. Leer e instalar (30 min)

1. Leé «Routing», «Rendering Templates» y «HTML Escaping» en el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) de Flask, en inglés: no hay edición en español. Copiá la frase que dice qué métodos acepta una ruta si no se aclara nada.
2. Leé §12.2, «Creando entornos virtuales», en [el tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html). Un **entorno virtual** (*virtual environment*) es una carpeta con su propio Python y sus propios paquetes: lo que instales ahí no se mezcla con otros programas. ¿Qué problema resuelve si dos aplicaciones necesitan versiones distintas?
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/05-un-servidor-que-arma-la-respuesta`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**
4. Creá el entorno en una carpeta `.venv` y activalo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   `-m venv` corre el módulo de Python que crea entornos. Activarlo hace que, **en esa terminal**, `python` sea el del entorno. El comienzo de la línea cambia y muestra `(.venv)`. Si abrís otra terminal, hay que activarlo también ahí.
5. Abrí `requirements.txt`. Dice qué paquetes instalar y en qué versión: **Flask 3.1.3** y seis más. Debajo de cada uno hay **hashes**, huellas de los archivos publicados. Si lo que se descarga no coincide con ninguna, `pip`, el instalador de Python, se niega a instalarlo. Pediste Flask: ¿para qué creés que está Jinja2 en la lista?
6. Instalá y mirá qué quedó:

   ```sh
   python -m pip install -r requirements.txt
   python -m pip list
   ```

   `-r` quiere decir «lo que diga este archivo». Buscá en [«Dependencies»](https://flask.palletsprojects.com/en/stable/installation/#dependencies), en inglés, para qué está cada paquete, y corregí tu respuesta sobre Jinja2.

**Para retomar:** guardá la frase del paso 1 y la lista del paso 6. La próxima vez, entrá en `trabajo` y activá el entorno; no hay que instalar de nuevo.

## 2. Un servidor en tu máquina (20 min)

1. Abrí `app.py` con un editor de texto. `create_app` es una función que crea la aplicación y la devuelve; Flask la busca por ese nombre. Los datos están en `datos.py`, en la lista `ARREGLOS`. Ya hay una ruta escrita. ¿Qué dirección atiende, y qué hace si el número no está?
2. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8051
   ```

   - `--app app` dice que la aplicación está en `app.py`.
   - `--host 127.0.0.1` hace que solo tu máquina pueda conectarse.
   - `--port 8051` es el puerto. Sin eso usa el 5000, que en macOS suele estar ocupado.
3. Leé lo que muestra. Tiene que decir `Debug mode: off` y `Running on http://127.0.0.1:8051`. El **modo debug** muestra los errores en el navegador y, desde ahí, permite ejecutar código de Python en tu máquina. Leé la advertencia en [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/), en inglés. ¿Por qué no alcanza con el PIN? En esta clase no se usa nunca.
4. Abrí **otra terminal** en `trabajo` y activá el entorno. Pedí la ruta que ya está con `pedir.py`, un programa que hace un pedido y muestra el código y el HTML tal como llegó:

   ```sh
   python pedir.py GET /pegado/7
   ```

   ¿En qué línea de `app.py` se armó lo que ves? ¿Qué línea nueva apareció en la terminal del servidor?
5. Cerrá el servidor con Ctrl-C y repetí el pedido. ¿Llega un código? ¿Por qué?

**Para retomar:** guardá el comando del paso 2.

## 3. La lista (30 min)

1. El HTML ya está hecho: `templates/lista.html` tiene una fila de ejemplo, escrita a mano. Es una tabla: `<tr>` es una fila, `<td>` una celda y `<a href="…">` un enlace. Señalá, sin cambiar nada todavía, qué partes son iguales para todos los arreglos y cuáles salen de los datos. Hay cuatro que cambian, y una está dentro del enlace.
2. En `app.py`, donde está el comentario, escribí la ruta `GET /arreglos`. La función tiene que devolver la plantilla `lista.html` y pasarle la lista. Va **adentro** de `create_app`, con la misma sangría que la ruta que ya está.
3. Convertí la fila de ejemplo en un `for` que arme una por arreglo. El enlace de cada una va a `/arreglos/` y su número.
4. **Predecí** cuántas filas van a salir y qué se va a ver en el título del arreglo 12. Levantá el servidor y abrí `http://127.0.0.1:8051/arreglos` en el navegador.
5. Los enlaces todavía no llevan a nada. ¿Qué código da uno, y quién lo contesta?

Sin el modo debug, Flask no se entera de los cambios. **Después de tocar un archivo, cerrá el servidor con Ctrl-C y volvé a levantarlo.** Si la página no cambió, empezá por ahí.

**Para retomar:** guardá los archivos y cerrá el servidor.

## 4. El detalle (30 min)

1. Escribí la ruta del detalle: `GET /arreglos/` y un número, con el convertidor `int`. La función busca en `ARREGLOS` el que tiene ese `id` y devuelve `detalle.html` con ese arreglo.
2. Si no está, contestá 404 con `abort` y un `description` tuyo, por ejemplo «Ese arreglo no está en la lista.». Te va a servir para saber quién contestó.
3. Convertí `templates/detalle.html`: hay cuatro datos para reemplazar, y en este caso no se repite nada.
4. **Predecí** qué pasaría si, en lugar de buscar, escribieras `ARREGLOS[numero]` y pidieras el arreglo 7. No hace falta probarlo: mirá cuántos hay en la lista.
5. Levantá el servidor, entrá en la lista y seguí los tres enlaces.

**Para retomar:** guardá `app.py` y las dos plantillas.

## 5. Seis pedidos (35 min)

1. Abrí `pedidos.txt`. **Antes de probar**, completá «previsto» en las seis líneas. En papel, agregá qué va a decir el contenido. Son una dirección que existe, una que no, un arreglo que no está, algo que no es un número, un método que la ruta no acepta y un título con `<b>`. Desde acá no cambies ningún «previsto».
2. Hacé los seis pedidos con `pedir.py` y completá «observado»:

   ```sh
   python pedir.py GET /arreglos
   python pedir.py GET /arreglo
   python pedir.py GET /arreglos/99
   python pedir.py GET /arreglos/siete
   python pedir.py POST /arreglos/7
   python pedir.py GET /arreglos/12
   ```

3. Completá «contestó»: `funcion` si corrió una función tuya, `flask` si Flask contestó sin llamarla. Hay tres 404. ¿Cuál es de tu función, y en qué se nota? En el 405, ¿qué dice la línea `Allow`?
4. **El mismo título, dos páginas.** Predecí qué se va a ver en el navegador en `/arreglos/12` y en `/pegado/12`. Abrí las dos. ¿En cuál se leen los signos `<b>`? ¿En cuál la palabra SALIDA se ve distinta del resto de la frase?
5. Ahora mirá el HTML que llegó: `python pedir.py GET /pegado/12`, y compará con el del último pedido. También podés usar «Ver código fuente de la página» del navegador (en Firefox, Ctrl-U o, en Mac, Cmd-U). Completá las dos últimas líneas de `pedidos.txt`.
6. Quien cargó el arreglo 12 escribió los signos. ¿Cuál de las dos páginas muestra lo que escribió? ¿Qué línea de `app.py` hace la diferencia?
7. **Antes de revisar**, anotá qué línea te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   No usa el servidor: le hace los pedidos directamente a tu aplicación, primero con otros arreglos, para comprobar que las páginas salgan de los datos. Haber previsto mal no es un error.

**Para retomar:** guardá `pedidos.txt` y cerrá el servidor.

## 6. Los turnos de la veterinaria (25 min)

En papel, sin ayuda. Caso ficticio: el código y el registro se escribieron para la clase.

Una veterinaria muestra sus turnos con esta aplicación. Estas son todas sus rutas, en `turnos.py`:

```python
@app.get("/turnos/<int:numero>")
def ver_turno(numero):
    for turno in TURNOS:
        if turno["numero"] == numero:
            return render_template("turno.html", turno=turno)
    return render_template("no-esta.html")


@app.get("/turnos/<dia>")
def ver_dia(dia):
    elegidos = [turno for turno in TURNOS if turno["dia"] == dia]
    return "<h1>Turnos del " + dia + "</h1>" + render_template("dia.html", turnos=elegidos)
```

`<dia>`, sin convertidor, acepta cualquier texto que no tenga una barra. Las tres plantillas escriben los datos con `{{ … }}` y no usan `|safe`. No tenés la lista `TURNOS`. El registro del servidor está completo:

```text
"GET /turnos/7 HTTP/1.1" 200 -
"GET /turnos/70 HTTP/1.1" 200 -
"GET /turnos/martes HTTP/1.1" 200 -
"GET /turno/7 HTTP/1.1" 404 -
"POST /turnos/7 HTTP/1.1" 405 -
```

Nadia mantiene la aplicación y escribió:

1. «El turno 70 está cargado: contestó 200.»
2. «`/turno/7` dio 404 porque el turno 7 no está cargado.»
3. «A `/turnos/martes` lo atendió `ver_dia`.»
4. «El POST llegó a `ver_turno`, y la función lo rechazó.»
5. «Todo pasa por plantillas, así que un texto con `<` llega siempre como texto.»

Entregá:

- un dictamen de cada frase: qué línea la sostiene, la contradice o no alcanza;
- los dos cambios que harías en el código, escritos;
- después de tus cambios, qué código daría cada pedido del registro, y de cuál no podés estar seguro sin ver `TURNOS`;
- qué pedido harías para comprobar el segundo cambio, y qué mirarías en lo que llega.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y la aplicación de la solución. Del registro se sacaron los colores, y la dirección y la fecha de cada línea.

**A. Los paquetes**, con `python -m pip list`:

```text
Package      Version
------------ -------
blinker      1.9.0
click        8.5.1
Flask        3.1.3
itsdangerous 2.2.0
Jinja2       3.1.6
MarkupSafe   3.0.4
pip          24.0
Werkzeug     3.1.9
```

**B. El servidor al arrancar.** `WARNING` avisa que este servidor es para desarrollo, que es como lo usamos:

```text
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:8051
Press CTRL+C to quit
```

**C. La ruta dada**, con `python pedir.py GET /pegado/7`:

```text
GET /pegado/7 -> 200 OK
Content-Type: text/html; charset=utf-8

<!doctype html>
<p>Luz quemada en el pasillo</p>
```

**D. Los seis pedidos**, con la aplicación de la solución. Miralos recién después de predecir. De la lista y del detalle se muestra solo una parte; `[…]` marca lo que falta. En `Allow`, el orden de los métodos puede cambiar de una vez a otra:

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td><a href="/arreglos/12">Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</a></td>
            <td>Garaje</td>
            <td>nuevo</td>
          </tr>

          <tr>
            <td><a href="/arreglos/9">Canilla del patio que gotea</a></td>
            <td>Patio</td>
            <td>en_curso</td>
          </tr>

          <tr>
            <td><a href="/arreglos/7">Luz quemada en el pasillo</a></td>
            <td>Pasillo</td>
            <td>cerrado</td>
          </tr>

        </tbody>
[…]
```

```text
GET /arreglo -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```

```text
GET /arreglos/99 -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>Ese arreglo no está en la lista.</p>
```

```text
GET /arreglos/siete -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```

```text
POST /arreglos/7 -> 405 METHOD NOT ALLOWED
Content-Type: text/html; charset=utf-8
Allow: GET, HEAD, OPTIONS

<!doctype html>
<html lang=en>
<title>405 Method Not Allowed</title>
<h1>Method Not Allowed</h1>
<p>The method is not allowed for the requested URL.</p>
```

```text
GET /arreglos/12 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
    <main>
      <h1>Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</h1>
      <p>Tiene que decir SALIDA en letras gruesas, como el anterior.</p>
      <dl>
        <dt>Sector</dt>
        <dd>Garaje</dd>
        <dt>Estado</dt>
        <dd>nuevo</dd>
      </dl>
      <p><a href="/arreglos">Volver a la lista</a></p>
    </main>
[…]
```

**E. El título del arreglo 12 en la ruta dada**, con `python pedir.py GET /pegado/12`. En Chrome se ve «Cambiar el cartel SALIDA del garaje», con SALIDA en negrita. En la página del detalle se ven los signos:

```text
GET /pegado/12 -> 200 OK
Content-Type: text/html; charset=utf-8

<!doctype html>
<p>Cambiar el cartel <b>SALIDA</b> del garaje</p>
```

**F. El registro del servidor** para los seis pedidos de D:

```text
"GET /arreglos HTTP/1.1" 200 -
"GET /arreglo HTTP/1.1" 404 -
"GET /arreglos/99 HTTP/1.1" 404 -
"GET /arreglos/siete HTTP/1.1" 404 -
"POST /arreglos/7 HTTP/1.1" 405 -
"GET /arreglos/12 HTTP/1.1" 200 -
```

> **Fuente:** el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), [Installation](https://flask.palletsprojects.com/en/stable/installation/) y [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), se enlazan; de ahí salen el comando para levantar el servidor y la advertencia sobre el modo debug. Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. Cómo ver el código fuente, de [la documentación de Firefox](https://firefox-source-docs.mozilla.org/devtools-user/view_source/index.html). El laboratorio y los casos son propios.
