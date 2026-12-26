# Diez envíos para un formulario

La práctica suma 200 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: en una cooperativa de vivienda, quien vive ahí pide un **arreglo**, una reparación, con un formulario. Un **pedido** es siempre un pedido de HTTP; lo que mandás con el formulario, o con tu programa, es un **envío**. Los datos son inventados y todo pasa en tu máquina: mandale envíos solo a tu propia aplicación.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual tus envíos, tus reglas, tu ruta y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Podés cerrar y abrir el servidor cuando quieras.

## 1. Leer y levantar la aplicación (35 min)

1. Leé «El método POST» en [Envío de los datos de un formulario](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data), de MDN. La traducción es despareja; si algo no se entiende, está en [la edición en inglés](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data#the_post_method). ¿En qué parte del pedido van los datos?
2. Leé el comienzo de [Validación de formularios en el lado del cliente](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Form_validation), hasta «Diferentes tipos de validación». Copiá la frase que dice por qué no alcanza.
3. Leé «Input Validation Strategies» en la [hoja de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html#input-validation-strategies), en inglés: no hay edición en español. ¿Qué dice sobre los valores que vienen de una lista desplegable?
4. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/07-formularios-decide-el-servidor`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**
5. Creá un **entorno virtual**, una carpeta con su propio Python y sus propios paquetes, y activalo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   Desde ahora, **en esa terminal**, `python` es el del entorno. Si abrís otra, hay que activarlo también ahí. Instalá Flask, en la versión que dice la lista:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Creá la base y contá los arreglos que trae:

   ```sh
   python base.py crear
   python base.py contar
   ```

   La base es un solo archivo, `arreglos.db`. `crear` no borra nada si ya está.
7. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8057
   ```

   `--app app` dice que la aplicación está en `app.py`. Con `--host 127.0.0.1` solo se conecta tu máquina, y `--port` es el puerto. Tiene que decir `Debug mode: off`: el modo debug permite ejecutar código desde el navegador, y acá no se usa nunca.
8. Abrí `http://127.0.0.1:8057/arreglos` y entrá en «Pedir un arreglo». Pedí uno, el que quieras, y **recargá la página que quedó**. Si el navegador avisa que va a repetir el envío, aceptá. ¿Cuántos hay ahora en la lista? Mirá en la terminal del servidor qué pedidos llegaron.

Sin el modo debug, Flask no se entera de los cambios. **Después de tocar un archivo, cerrá el servidor con Ctrl-C y volvé a levantarlo.**

**Para retomar:** guardá los comandos de los pasos 5 y 7. La próxima vez, entrá en `trabajo` y activá el entorno; no hay que instalar ni crear la base de nuevo.

## 2. La aplicación sin reglas (40 min)

1. Abrí `app.py` y buscá la función `guardar`, con su `@app.post`. Hoy guarda lo que llegue. Después abrí `base.py` y leé la tabla `arreglos`: ¿qué cosas no deja entrar?
2. Completá `envios.py`. Son diez envíos, y cada comentario dice qué tiene de particular el suyo. El 1, el 4 y el 5 ya están. «Lo demás, bien» quiere decir que los otros campos podrían guardarse: si fallan dos cosas a la vez, no vas a saber cuál lo frenó. El 10 lo pensás vos.
3. Completá `mandar`, en `enviar.py`. Es el programa que manda un `POST` sin abrir la página. Necesitás tres cosas:
   - `urlencode(campos)` arma el texto `titulo=Timbre+sin+sonido&…`. Con `.encode("ascii")` se vuelve bytes, que es lo que viaja.
   - `CLIENTE.open(direccion, data=cuerpo, timeout=10)` hace el pedido; con `data`, es un `POST`. La respuesta tiene `.status`, `.headers.get("Location")` y `.read()`, que da bytes: `.decode("utf-8")` los vuelve texto.
   - Si el código no empieza con 2, `open` no devuelve la respuesta: **lanza** `urllib.error.HTTPError`. Con `try` y `except … as error` la atrapás, y `error` se usa igual que una respuesta.
4. `CLIENTE` ya viene hecho para **no seguir** un 303. Si lo siguiera, pediría la página siguiente por su cuenta y te mostraría el código de esa. Todavía no hay ningún 303: anotá para qué te va a servir.
5. **Antes de mandar,** completá «previsto» en las diez líneas `sin` de `envios.txt`, con `entra` o `no entra`, y cuántas filas nuevas esperás. Desde acá no los cambies.
6. En **otra terminal**, en `trabajo` y con el entorno activado:

   ```sh
   python base.py contar
   python enviar.py
   python base.py contar
   ```

   Muestra el número de envío, el código y, si hay, la dirección de `Location`. Si tenés que repetir la tanda, las filas se suman otra vez: restá antes y después.
7. Completá «código» y «frenó» en las líneas `sin`, y la cuenta de filas. Para saber si uno entró, mirá las filas, no solo el código:

   ```sh
   python base.py ver
   ```

8. Buscá en la terminal del servidor la última línea del error de los que dieron 500. ¿Qué regla de la tabla los frenó? Corré `python enviar.py 8`, que muestra también lo que llegó: ¿qué le dice esa página a quien se olvidó un campo?

**Para retomar:** guardá `envios.txt` y cerrá el servidor.

## 3. Las reglas, en su función (30 min)

1. En papel, armá la tabla de reglas con las columnas de la segunda lectura: campo, si es obligatorio, qué se acepta y qué se dice si no. Estas son las que pidió la cooperativa:
   - `titulo`: obligatorio, hasta 80 caracteres;
   - `detalle`: obligatorio, hasta 500;
   - `sector`: uno de los cinco de `SECTORES`.
2. Abrí `reglas.py`. `limpiar` ya está hecha: toma los tres campos, pone `""` si falta uno y saca los espacios de las puntas. También cambia `\r\n` por `\n`: un navegador manda cada salto de línea del detalle como dos caracteres, y al escribir se cuenta uno.
3. Escribí `revisar`. Recibe lo que devolvió `limpiar` y devuelve un diccionario con el motivo de **cada** campo que no cumple, o `{}`. Los motivos dicen qué hacer.
4. **Predecí** qué campos va a señalar en cada uno de tus diez envíos. Después comprobalo sin servidor:

   ```sh
   python reglas.py
   ```

   ¿Hay alguno que se rechace y tendría que entrar? Una función que rechaza todo también frena los malos.

**Para retomar:** guardá la tabla de reglas y `reglas.py`.

## 4. La respuesta (30 min)

1. Cambiá la función `guardar` de `app.py`. Tiene que limpiar, revisar y elegir:
   - si hay errores, devolver `nuevo.html` con `datos`, `errores` y `sectores=SECTORES`, y el código 422;
   - si no hay, guardar con `base.guardar(datos)` y contestar 303, a la lista o al arreglo recién guardado. `base.guardar` devuelve su número.
2. Abrí `templates/nuevo.html`. El campo `titulo` ya muestra lo escrito y su motivo. Hacé lo mismo con `detalle` y con `sector`. En el `<textarea>` el valor va entre las etiquetas; en el `<select>`, `selected` va en la opción que coincide: `{% if sector == datos.sector %}selected{% endif %}`.
3. No saques `required` ni `maxlength`. ¿Para qué sirven, si el servidor revisa igual?
4. **Predecí** qué vas a ver si mandás desde la página un título de tres espacios, un detalle bien escrito y un sector. Levantá el servidor y probalo. ¿Volvió el detalle? ¿El sector sigue elegido?

**Para retomar:** guardá `app.py` y `nuevo.html`, y cerrá el servidor.

## 5. Los diez, de dos modos (40 min)

1. Empezá con una base nueva y guardá la anterior. Con el servidor cerrado, cambiale el nombre a `arreglos.db` por `sin-reglas.db` y corré `python base.py crear`. Tus reglas nuevas, ¿arreglan lo que quedó en `sin-reglas.db`?
2. **Antes de mandar,** completá «previsto» en las diez líneas `con` de `envios.txt`, con el código, y las filas que esperás con el programa y con la pantalla.
3. **Con el programa.** Levantá el servidor, contá, corré `python enviar.py` una vez y volvé a contar. Completá «programa» y las filas contadas.
4. **Con el navegador.** Probá los diez en `http://127.0.0.1:8057/arreglos/nuevo`, copiando los valores de `envios.py`. Anotá el código, que se ve en la terminal del servidor: es el del `POST`. Escribí `no` si la página no te dejó armarlo o mandarlo **tal cual**. No cambies la página para lograrlo. Tres cuidados:
   - En el 4, contá qué quedó en el campo. Si quedó cortado, ya es otro envío: no lo mandes.
   - Hay envíos que la página no tiene cómo armar, porque no ofrece esa opción o ese campo. También es `no`.
   - Contá las filas antes y después.
5. Completá «frenó»: lo primero que lo paró **desde la pantalla**. Es `navegador`, `servidor`, `base` o `nada`. Si en «pantalla» pusiste `no`, va `navegador`, también cuando la página no tiene cómo armar ese envío: no salió de ahí.
6. Mandá el 1 desde la página y **recargá la que quedó**. ¿Se sumó otra fila? Compará con lo que pasó en el paso 8 de la parte 1 y mirá qué pedido se repitió. Hacelo después de contar, para que no entre en la cuenta.
7. Mirá con `python base.py ver` qué estado tiene el arreglo del envío 9. ¿Por qué?
8. **Antes de revisar**, anotá qué línea te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   No usa tu servidor ni tu base: manda tus envíos, y otros, a las dos versiones de la aplicación, con bases temporales. Lo de la pantalla lo deduce de los límites que tiene tu página. Haber previsto mal no es un error.

**Para retomar:** guardá `envios.txt` y cerrá el servidor.

## 6. Las reservas de la ludoteca (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una ludoteca presta juegos de mesa. Esta es la parte que atiende el formulario:

```python
@app.post("/reservas")
def reservar():
    nombre = request.form.get("nombre", "")
    juego = request.form.get("juego", "")
    dias = request.form["dias"]
    errores = {}
    if nombre == "":
        errores["nombre"] = "Escribí tu nombre."
    elif "'" in nombre:
        errores["nombre"] = "Escribí tu nombre sin signos."
    if not dias.isdecimal() or int(dias) > 14:
        errores["dias"] = "Se presta por 1 a 14 días."
    if errores:
        return render_template("reserva.html", datos=request.form, errores=errores)
    guardar(nombre, juego, int(dias))
    return redirect("/reservas", code=303)
```

`isdecimal()` dice si un texto tiene solo cifras. `guardar` hace un `INSERT` con parámetros en esta tabla:

```sql
CREATE TABLE reservas (
    id      INTEGER PRIMARY KEY,
    nombre  TEXT NOT NULL,
    juego   TEXT NOT NULL,
    dias    INTEGER NOT NULL CHECK (dias >= 1)
);
```

En la página, los tres campos tienen `required`; `dias` es `type="number"` con `min="1"` y `max="14"`, y `juego` es una lista desplegable con Damas, Dominó y Ludo. La ludoteca quiere prestar solo esos tres, de 1 a 14 días, y saber a nombre de quién. No escribió ninguna otra regla sobre los nombres.

Un programa manda estos seis envíos:

| | `nombre` | `juego` | `dias` |
| --- | --- | --- | --- |
| a | `Nora` | `Damas` | `3` |
| b | `Nora` | `Ajedrez` | `3` |
| c | `Tomás D'Amico` | `Ludo` | `7` |
| d | tres espacios | `Dominó` | `2` |
| e | `Nora` | `Damas` | `0` |
| f | `Nora` | `Damas` | no llega |

Entregá:

- para cada uno, qué código recibe el programa, si queda una fila y qué lo frenó;
- cuáles dejaría mandar la página, tal cual, y qué pasaría;
- los cambios que harías en el código, escritos, para que entre lo que tiene que entrar y lo demás reciba un motivo;
- después de tus cambios, qué daría cada uno;
- dos envíos más que probarías, uno que tenga que entrar y otro que no.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3, Flask 3.1.3 y el código de la solución. Del registro se sacaron los colores, la hoja de estilos, y la dirección y la fecha de cada línea.

**A. El servidor al arrancar.** `WARNING` avisa que este servidor es para desarrollo, que es como lo usamos:

```text
 * Serving Flask app 'app'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:8057
Press CTRL+C to quit
```

**B. Recargar en la versión sin reglas** (parte 1). El registro, después de guardar un arreglo desde Firefox 161 sin ventana y recargar, aceptando el aviso. Había tres arreglos y quedaron cinco:

```text
"GET /arreglos/nuevo HTTP/1.1" 200 -
"POST /arreglos HTTP/1.1" 200 -
"POST /arreglos HTTP/1.1" 200 -
```

**C. Los diez envíos, sin reglas** (parte 2): `contar`, `enviar.py` y otra vez `contar`. Miralos recién después de predecir:

```text
arreglos: 3
 1  200
 2  200
 3  200
 4  500
 5  200
 6  200
 7  200
 8  500
 9  200
10  200
arreglos: 11
```

Las filas, con `python base.py ver`:

```text
1 | 'Luz quemada en el pasillo' | Pasillo | cerrado | 1
2 | 'Canilla del patio que gotea' | Patio | en_curso | 1
3 | 'Baldosa floja en la entrada' | Entrada | nuevo | 1
4 | 'Timbre sin sonido' | Entrada | nuevo | 1
5 | '' | '' | nuevo | 1
6 | '   ' | Patio | nuevo | 1
7 | 'Botón del ascensor que hay que apretar varias veces para que pare en el piso dos' | Ascensor | nuevo | 1
8 | 'Barandas flojas' | Sótano | nuevo | 1
9 | 'Llave del patio' | Patio | nuevo | 1
10 | 'Espejo rajado' | Ascensor | nuevo | 1
11 | 'Humedad en la pared' | Pasillo | nuevo | 1
arreglos: 11
```

La última línea de cada error, en la terminal del servidor:

```text
sqlite3.IntegrityError: CHECK constraint failed: length(titulo) <= 80
sqlite3.IntegrityError: NOT NULL constraint failed: arreglos.sector
```

Lo que recibió el envío 8:

```text
 8  500
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

**D. Las reglas, sin servidor** (parte 3), con `python reglas.py`:

```text
1 {}
2 {'titulo': 'Escribí qué hay que arreglar.', 'detalle': 'Contá qué pasa y dónde.', 'sector': 'Elegí un sector de la lista.'}
3 {'titulo': 'Escribí qué hay que arreglar.'}
4 {'titulo': 'Usá 80 caracteres o menos. Ahora son 81.'}
5 {}
6 {'sector': 'Elegí un sector de la lista.'}
7 {}
8 {'sector': 'Elegí un sector de la lista.'}
9 {}
10 {'detalle': 'Usá 500 caracteres o menos. Ahora son 501.'}
```

**E. Los diez envíos, con reglas** (parte 5), con una base nueva:

```text
arreglos: 3
 1  303  /arreglos/4
 2  422
 3  422
 4  422
 5  303  /arreglos/5
 6  422
 7  303  /arreglos/6
 8  422
 9  303  /arreglos/7
10  422
arreglos: 7
```

El registro del servidor. No hay ningún `GET`, porque el programa no sigue el 303:

```text
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
"POST /arreglos HTTP/1.1" 303 -
"POST /arreglos HTTP/1.1" 422 -
```

Las filas:

```text
1 | 'Luz quemada en el pasillo' | Pasillo | cerrado | 1
2 | 'Canilla del patio que gotea' | Patio | en_curso | 1
3 | 'Baldosa floja en la entrada' | Entrada | nuevo | 1
4 | 'Timbre sin sonido' | Entrada | nuevo | 1
5 | 'Botón del ascensor que hay que apretar varias veces para que pare en el piso dos' | Ascensor | nuevo | 1
6 | 'Llave del patio' | Patio | nuevo | 1
7 | 'Espejo rajado' | Ascensor | nuevo | 1
arreglos: 7
```

**F. El formulario que vuelve** con el envío 3, con `python enviar.py 3`. Es la parte de los tres campos:

```text
        <p>
          <label for="titulo">Qué hay que arreglar</label>
          <input id="titulo" name="titulo" type="text" required maxlength="80" value=""
            aria-invalid="true" aria-describedby="error-titulo">
          <strong class="error" id="error-titulo">Escribí qué hay que arreglar.</strong>
        </p>
        <p>
          <label for="detalle">Detalle</label>
          <textarea id="detalle" name="detalle" rows="4" required maxlength="500"
            >Se cayó una maceta.</textarea>

        </p>
        <p>
          <label for="sector">Sector</label>
          <select id="sector" name="sector" required
            >
            <option value="">Elegí un sector</option>

            <option value="Ascensor" >Ascensor</option>

            <option value="Entrada" >Entrada</option>

            <option value="Garaje" >Garaje</option>

            <option value="Pasillo" >Pasillo</option>

            <option value="Patio" selected>Patio</option>

          </select>

        </p>
```

**G. Los mismos diez, desde la página** (parte 5). Chrome 158 y Firefox 161, sin ventana, dieron lo mismo. El 1, el 5 y el 7 recibieron 303, y el 3 recibió 422. El 2 no salió: el navegador pidió completar el título. En el 4 y en el 10 cortó lo escrito, y quedaron 80 y 500 caracteres. El 6, el 8 y el 9 no se pueden armar en la página. Había tres arreglos y quedaron seis. Al recargar después del 303 no preguntaron nada.

**H. Recargar después del 303.** Guardar, la página que sigue y la recarga. No se sumó ninguna fila:

```text
"POST /arreglos HTTP/1.1" 303 -
"GET /arreglos/7 HTTP/1.1" 200 -
"GET /arreglos/7 HTTP/1.1" 200 -
```

> **Fuente:** se enlazan [Envío de los datos de un formulario](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data) y [Validación de formularios en el lado del cliente](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Form_validation), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), y la [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cómo se manda un `POST` y qué pasa con un 303, de [urllib.request](https://docs.python.org/3/library/urllib.request.html), y qué cuenta `maxlength`, de [maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength), en inglés. El laboratorio y los casos son propios.
