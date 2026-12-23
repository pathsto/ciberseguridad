# Los arreglos, guardados

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda muestra en una página los **arreglos** que hay que hacer, es decir, las reparaciones. **Un pedido** es siempre un pedido de HTTP. La aplicación ya anda, con los datos en una lista de Python. La vas a pasar a una base.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual tu código y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Los datos son inventados y se vuelven a cargar con un comando: si la base queda en mal estado, cerrá el servidor, borrá `arreglos.db` y repetí desde la parte 2, paso 5.

## 1. Leer y preparar (30 min)

1. Leé «Connect to the Database» en [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), del tutorial de Flask, en inglés: no hay edición en español. Copiá la frase que dice a qué está atada la conexión en una aplicación web.
2. Leé «Create the Tables» en la misma página. Buscá qué líneas de `schema.sql` harían perder datos si el comando se corre dos veces. ¿Qué otra frase del código avisa que eso va a pasar? Anotalo: en la parte 4 decidís qué hacer en su lugar.
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/06-de-la-base-a-la-pagina`, armá tu copia y entrá en ella:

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

   En esa terminal, `python` pasa a ser el del entorno. Si abrís otra, activalo también ahí. Instalá Flask 3.1.3 y los paquetes que necesita, con las versiones y las huellas que figuran en `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

5. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8061
   ```

   `--app app` dice que la aplicación está en `app.py`; `--host 127.0.0.1`, que solo tu máquina puede conectarse; `--port 8061` es el puerto. Tiene que decir `Debug mode: off`.
6. En **otra terminal**, en `trabajo` y con el entorno activado, pedí la lista. `pedir.py` hace un pedido y muestra el código y el HTML que llegó:

   ```sh
   python pedir.py GET /arreglos
   ```

   Anotá los números de los cinco arreglos, en el orden en que salen: están en los enlaces. Cuando termines la parte 3, la página tiene que quedar igual. Cerrá el servidor con Ctrl-C.

**Para retomar:** guardá tus notas y la lista de números. La próxima vez, entrá en `trabajo` y activá el entorno.

## 2. Una conexión por pedido (35 min)

1. Abrí `base.py`. Ya tiene un comando, `crear-base`, que corre lo que dice `esquema.sql`, y una función, `registrar`, que `app.py` llama al arrancar. Faltan tres cosas, y las vas a escribir vos. ¿Cuáles son?
2. Escribí `conexion()`. Tiene que:
   - devolver la misma conexión si ya se abrió una en este pedido, y si no, abrirla con la ruta que está en `current_app.config["DATABASE"]`;
   - dejar que las filas se lean por nombre de columna;
   - activar las claves foráneas.

   Sacá el `raise`, que estaba para avisar que faltaba.
3. Escribí `cerrar()` y agregá en `registrar` la línea que hace que Flask la llame al terminar. Un pedido que nunca abrió la base no se tiene que romper al cerrarla.
4. Abrí `esquema.sql` y leelo sin cambiarlo. Son tres tablas: `personas`, `arreglos` y `sesiones`. En esta clase `sesiones` queda vacía, y no hay contraseñas. ¿Qué dos columnas son claves foráneas y a qué tabla apuntan?
5. Creá la base:

   ```sh
   python -m flask --app app crear-base
   ```

   Tiene que contestar `Listo.` y dejar un archivo nuevo, `arreglos.db`. Si se frena con un error, leé la última línea: suele nombrar `conexion`.
6. **Predecí** las seis líneas que va a mostrar `conexiones.py`: abrilo, seguilo y anotá qué esperás en cada una. Después corrélo. No guarda nada en la base:

   ```sh
   python conexiones.py
   ```

7. ¿Por qué las dos primeras líneas son distintas, si es el mismo archivo?

**Para retomar:** guardá `base.py` y la salida de `conexiones.py`.

## 3. La lista y el detalle (35 min)

1. Abrí `casos.txt`. **Antes de seguir**, completá «previsto» en las seis líneas. El caso 5 lo vas a probar en la parte 4, y el 2, el 3 y el 4, en la 5. En el 3, otro programa cambia el arreglo 9 a `cerrado`: el 3a es antes de que confirme, y el 3b, después. Desde acá no cambies ningún «previsto».
2. `create_app` es la función que arma la aplicación y la devuelve; Flask la busca por ese nombre, y las rutas van adentro. En `app.py`, cambiá la función de la lista para que lea de la base. La cooperativa pidió este orden: **primero la fecha más nueva; si dos tienen la misma, primero la de número más alto.** El orden va en la consulta. Pensá qué columnas usa la plantilla y pedí solo esas.
3. Hacé lo mismo con el detalle. El número va como parámetro. Si no hay ningún arreglo con ese número, contestá 404 con tu mensaje.
4. Sacá la línea `from datos import ARREGLOS`. Si algo todavía usa la lista, se va a notar.
5. En `templates/lista.html`, agregá un aviso para cuando no hay arreglos.
6. La base está vacía, y es el caso 1. Levantá el servidor, pedí `/arreglos` con `pedir.py` y abrí `http://127.0.0.1:8061/arreglos` en el navegador. Completá «observado».
7. Sin cerrar el servidor, cargá los datos de ejemplo desde la otra terminal:

   ```sh
   python cargar.py
   ```

   Recargá la página. ¿Hizo falta reiniciar?
8. Compará el orden con el que anotaste en la parte 1. Si no coincide, mirá qué arreglo está fuera de lugar: el 15 se cargó después, con una fecha anterior, y el 12 y el 13 tienen la misma. Entrá también en dos o tres detalles.

Sin el modo debug, Flask no se entera de los cambios en el código. **Después de tocar `app.py`, `base.py` o una plantilla, cerrá el servidor y volvé a levantarlo.** Con los datos no hace falta, y la diferencia entre las dos cosas es el tema de hoy.

**Para retomar:** guardá `app.py`, `lista.html` y `casos.txt`, y cerrá el servidor.

## 4. Crear sin borrar (25 min)

1. Tu base tiene cinco arreglos. **Predecí** qué va a pasar si corrés `crear-base` otra vez, con `esquema.sql` como está. Corrélo y leé la última línea. ¿Se perdió algo? Levantá el servidor y comprobalo en la página, no en el mensaje.
2. Con papel: si `esquema.sql` empezara con las líneas que encontraste en el tutorial, una para `sesiones`, otra para `arreglos` y la última para `personas`, ¿qué mostraría el comando la segunda vez? ¿Y la página? **No lo pruebes sobre `arreglos.db`.**
3. Decidí qué tiene que hacer tu comando la segunda vez. Hay más de una respuesta buena. Estas son las condiciones:
   - la primera vez crea las tres tablas, aunque `arreglos.db` ya exista y esté vacío: queda así si alguien abre la página antes de tiempo;
   - nunca borra ni cambia lo que hay.

   Escribí tu decisión en una frase, con lo que gana y lo que no resuelve. Después, el cambio, si tu decisión lo necesita: dejar que falle también cumple.
4. Cerrá el servidor, corré `crear-base` otra vez, volvé a levantarlo y contá las filas de la lista. Completá el caso 5.

**Para retomar:** guardá `esquema.sql`, `base.py` y tu frase, y cerrá el servidor.

## 5. Los casos que faltan (25 min)

1. **Caso 2.** Levantá el servidor y pedí `python pedir.py GET /arreglos/99`. ¿El texto es el tuyo o el de Flask?
2. **Caso 3.** Un programa que no es tu aplicación va a cambiar el estado del arreglo 9. Primero miralo con `python pedir.py GET /arreglos/9`. Después, en una **tercera terminal**, con el entorno activado:

   ```sh
   python cambiar.py 9 cerrado
   ```

   El programa hace el cambio y espera, sin confirmar. **No aprietes Enter.** Volvé a pedir `/arreglos/9` y completá el 3a. Ahora apretá Enter, pedilo otra vez y completá el 3b. Si querés repetirlo, primero volvé atrás con `python cambiar.py 9 en_curso`.
3. **Caso 4.** Contá las filas de la lista. Cerrá el servidor con Ctrl-C, volvé a levantarlo y contalas de nuevo. ¿Cómo está ahora el arreglo 9? Compará con lo que habría pasado con la lista de Python.
4. **Antes de revisar**, anotá qué parte te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   No usa el servidor ni tu `arreglos.db`: crea bases nuevas en una carpeta temporal, con otros arreglos, y le hace los pedidos directamente a tu aplicación. Haber previsto mal no es un error.

**Para retomar:** guardá `casos.txt` y cerrá los servidores.

## 6. Los préstamos de la ludoteca (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una ludoteca presta juegos y lleva los préstamos con esta aplicación. `esquema.sql`:

```sql
CREATE TABLE IF NOT EXISTS juegos (
  id     INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL
);

DROP TABLE IF EXISTS prestamos;
CREATE TABLE prestamos (
  id       INTEGER PRIMARY KEY,
  juego_id INTEGER NOT NULL REFERENCES juegos (id),
  salio_en TEXT NOT NULL
);
```

De `base.py` y `app.py`, la parte que importa:

```python
def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
    return g.base


@app.get("/prestamos")
def ver_prestamos():
    filas = conexion().execute("SELECT id, salio_en FROM prestamos").fetchall()
    return render_template("prestamos.html", prestamos=filas)


@app.get("/prestamos/<int:numero>")
def ver_prestamo(numero):
    fila = conexion().execute(
        "SELECT id, salio_en FROM prestamos WHERE id = ?", (numero,)
    ).fetchone()
    return render_template("prestamo.html", prestamo=fila)
```

Lo demás está completo y es igual a lo de tu aplicación: el comando `crear-base` corre todo `esquema.sql`, y `cerrar` está registrada. Las plantillas muestran las filas en el orden en que llegan y escriben los datos con `{{ … }}`. En esa computadora, una conexión nueva contesta 0 a `PRAGMA foreign_keys`.

Olivia la mantiene y escribió seis frases. Cada una habla de **cualquier base creada con ese esquema**, no de la que hay hoy:

1. «Se puede correr `crear-base` con préstamos cargados sin perder ninguno: el esquema dice `IF NOT EXISTS`.»
2. «`/prestamos` muestra siempre primero el préstamo más reciente.»
3. «Si el préstamo 80 no está, `/prestamos/80` contesta 404.»
4. «Un préstamo que otro programa agrega y confirma aparece al recargar `/prestamos`, sin reiniciar el servidor.»
5. «Por la conexión que da `conexion()` no puede entrar un préstamo de un juego que no existe: el esquema dice `REFERENCES`.»
6. «El número de la dirección llega a la base aparte del texto de la consulta.»

Entregá:

- cada frase, cierta o falsa, con la línea que lo decide; si es falsa, un ejemplo de base o de pedido que lo muestre;
- los cambios que harías en el código, escritos;
- qué cambio harías primero y por qué;
- cómo comprobarías la frase 1 sin arriesgar los préstamos de la ludoteca.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con la aplicación de la solución. De las páginas se muestra solo una parte; `[…]` marca lo que falta. Miralas recién después de predecir.

**A. La primera vez**, con `python -m flask --app app crear-base`:

```text
Listo.
```

**B. Las conexiones**, con `python conexiones.py`:

```text
foreign_keys, conexión suelta / plain connection: 0
foreign_keys, tu aplicación / your application: 1
mismo pedido, misma conexión / same request, same connection: True
arreglo de la persona 999 / repair by person 999: FOREIGN KEY constraint failed
al terminar / at the end: cerrada / closed
otro pedido, misma conexión / another request, same connection: False
```

**C. La lista con la base vacía**, con `python pedir.py GET /arreglos`:

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td colspan="4">Todavía no hay arreglos cargados.</td>
          </tr>

        </tbody>
[…]
```

**D. La carga**, con `python cargar.py`, y la lista después, sin reiniciar:

```text
personas: 3, arreglos: 5
```

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td><a href="/arreglos/13">Portero eléctrico que no suena</a></td>
            <td>Entrada</td>
            <td>nuevo</td>
            <td>2027-03-14 18:20</td>
          </tr>

          <tr>
            <td><a href="/arreglos/12">Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</a></td>
            <td>Garaje</td>
            <td>nuevo</td>
            <td>2027-03-14 18:20</td>
          </tr>

          <tr>
            <td><a href="/arreglos/9">Canilla del patio que gotea</a></td>
            <td>Patio</td>
            <td>en_curso</td>
            <td>2027-03-10 09:05</td>
          </tr>

          <tr>
            <td><a href="/arreglos/15">Baranda floja en la escalera</a></td>
            <td>Escalera</td>
            <td>nuevo</td>
            <td>2027-03-05 11:30</td>
          </tr>

          <tr>
            <td><a href="/arreglos/7">Luz quemada en el pasillo</a></td>
            <td>Pasillo</td>
            <td>cerrado</td>
            <td>2027-03-02 20:40</td>
          </tr>

        </tbody>
[…]
```

**E. La segunda vez**, con `esquema.sql` como viene. Es la última línea del error; la lista siguió mostrando las cinco filas:

```text
sqlite3.OperationalError: table personas already exists
```

Con el cambio de la solución, el comando contestó `Listo.` y las filas siguieron siendo cinco.

**F. Un arreglo que no está**, con `python pedir.py GET /arreglos/99`:

```text
GET /arreglos/99 -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>Ese arreglo no está en la base.</p>
```

**G. El cambio desde otra conexión.** Lo que muestra `python cambiar.py 9 cerrado`:

```text
9: en_curso -> cerrado. Sin confirmar / Not committed yet.
Enter para confirmar / Enter to commit:
Confirmado / Committed.
```

La página del 9 mientras el programa esperaba:

```text
GET /arreglos/9 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
      <dl>
        <dt>Sector</dt>
        <dd>Patio</dd>
        <dt>Estado</dt>
        <dd>en_curso</dd>
        <dt>Fecha</dt>
        <dd>2027-03-10 09:05</dd>
      </dl>
[…]
```

Y después del Enter:

```text
GET /arreglos/9 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
      <dl>
        <dt>Sector</dt>
        <dd>Patio</dd>
        <dt>Estado</dt>
        <dd>cerrado</dd>
        <dt>Fecha</dt>
        <dd>2027-03-10 09:05</dd>
      </dl>
[…]
```

**H. Después de reiniciar el servidor**, la lista mostró cinco filas y la página del 9 siguió diciendo `cerrado`.

**I. Si alguien abre la página antes de crear las tablas.** Llega esto, y en la terminal del servidor la última línea del error es la de abajo. Quedó un `arreglos.db` de 0 bytes:

```text
GET /arreglos -> 500 INTERNAL SERVER ERROR
Content-Type: text/html; charset=utf-8
```

```text
sqlite3.OperationalError: no such table: arreglos
```

> **Fuente:** [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), se enlaza y se lee en la parte 1; de ahí sale la forma de `base.py`. Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. El laboratorio y los casos son propios.
