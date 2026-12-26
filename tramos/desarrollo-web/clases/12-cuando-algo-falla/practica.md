# Una falla que se explica y un reintento que no duplica

La práctica suma 195 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda lleva sus **arreglos**, es decir, las reparaciones. Quien vive ahí ve los suyos en una página. Un **agente simulado**, un programa sin ningún modelo, los ve todos y puede cargar uno por la **API**, las direcciones que contestan en JSON para otros programas. La página sabe quién sos por una **cookie**; el agente manda un **token** en la cabecera `Authorization`. Todo eso ya está hecho. **Un pedido** es siempre un pedido de HTTP.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalarlo, usá las **salidas guardadas** del final: escribí igual tu código y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla** y no es la falla que buscás, no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Leer y preparar (30 min)

Las tres lecturas están en inglés; no hay edición en español.

1. Leé «Unhandled Exceptions» en [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#unhandled-exceptions), de Flask. Anotá dónde queda el error original y qué cambia en modo debug.
2. Leé «Data to exclude» en la [hoja de OWASP sobre registros](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude). Marcá qué cosas de la primera lista pasan por una aplicación con cuentas y una API.
3. Leé el [§9.2.2 del RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2). Copiá las dos condiciones que permiten repetir un pedido que no es idempotente.
4. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/12-cuando-algo-falla`, armá tu copia y entrá en ella:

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

   Si abrís otra terminal, activalo también ahí. Instalá Flask 3.1.3 y los paquetes que necesita, con las versiones y los hashes de `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Creá la base y levantá el servidor. Dejá esa terminal a la vista:

   ```sh
   python -m flask --app app crear-base
   python servir.py
   ```

   El primer comando muestra las contraseñas de `vera` y de `taller`, que son inventadas y cambian cada vez: anotá la de `vera`. También guarda el token del agente en `token-agente.txt`. El segundo sirve solo a tu máquina, en `http://127.0.0.1:8121`, sin modo debug.

**Base nueva.** La vas a necesitar en las partes 3 y 4. Son cuatro pasos: cerrá el servidor con Ctrl-C, borrá `arreglos.db`, corré `crear-base` y volvé a levantar el servidor. Los datos son inventados; con datos de verdad no se hace así.

**Para retomar:** guardá tus notas. La próxima vez, entrá en `trabajo`, activá el entorno y corré `python servir.py`.

## 2. El aviso y el registro (45 min)

1. Entrá en `http://127.0.0.1:8121/entrar` con la cuenta `vera` y una contraseña equivocada, `prueba-123`. Después, con la correcta. Abrí los tres arreglos de la lista. ¿Cuál falla? Anotá qué ve Vera y qué aparece en la terminal del servidor.
2. En **otra terminal**, en `trabajo` y con el entorno activado, hacé que el agente cargue un arreglo:

   ```sh
   python agente.py
   ```

3. La aplicación ya anota dos sucesos: una entrada rechazada y un arreglo guardado. **Predecí** qué vas a encontrar en el registro y qué no tendría que estar. Miralo:

   ```sh
   python buscar.py
   ```

   Marcá dos secretos. No copies esos renglones en tus notas.
4. En `registro.py`, corregí `anotar`. Cada suceso lleva el método, la ruta sin lo que sigue al `?`, la cuenta (`usuario`) si se sabe, y lo que venga en `datos`. Nada más del pedido. La persona está en `g.persona`, pero puede faltar: `g.get("persona")` devuelve `None` en ese caso.
5. Cerrá el servidor y **borrá `registro.jsonl`**. ¿Por qué no alcanza con corregir la función? Si fuera una aplicación en uso, ¿qué más habría que cambiar?
6. En `fallas.py`, escribí adentro de `agregar_fallas` la función que atiende `InternalServerError`. Tiene que:
   - armar un `caso` distinto para cada falla, de al menos cuatro caracteres;
   - anotar **un** suceso con ese `caso` y la excepción original, con `anotar`;
   - contestar 500. En una página, con `falla.html`; si la ruta empieza con `/api/`, con JSON y dos campos, `error` y `caso`;
   - no mostrar ningún detalle interno.
7. En `templates/falla.html`, escribí el mensaje. Vera tiene que saber qué hacer ahora. No prometas nada que esa página no pueda saber.
8. Levantá el servidor, provocá la falla de nuevo y buscala por su número:

   ```sh
   python buscar.py NÚMERO
   ```

   Leé el traceback desde abajo. ¿Qué función se frenó y con qué dato?
9. Corregí esa función en `app.py`, no el dato: puede haber más filas así. Reiniciá el servidor y comprobá los tres arreglos.

Flask no se entera de los cambios en el código. **Después de tocar un `.py` o una plantilla, cerrá el servidor y volvé a levantarlo.**

**Para retomar:** guardá `registro.py`, `fallas.py`, `falla.html` y el suceso de la falla.

## 3. La respuesta que no llegó (25 min)

1. Prepará una **base nueva**, pero levantá el servidor con la opción de práctica:

   ```sh
   python servir.py --demora 4
   ```

   Así, después de guardar un arreglo cargado por la API, el servidor espera cuatro segundos antes de contestar. El agente espera dos.
2. Abrí `casos.txt` y completá «previsto» en los casos 1 y 2: cuántos arreglos «Revisar los matafuegos» va a haber.
3. Corré el agente una vez. Leé lo que dice. Después mirá la base y el registro:

   ```sh
   python agente.py
   python filas.py
   python buscar.py
   ```

   Completá lo observado en el caso 1. ¿Qué renglón explica lo que pasó? ¿Qué dice la terminal del servidor sobre ese pedido, y por qué eso no prueba que la respuesta haya llegado?
4. El agente no tiene respuesta, así que lo intenta otra vez. Corré `python agente.py` y completá el caso 2.
5. Sin mirar la lectura: ¿por qué no alcanza con que el agente pida la lista antes de repetir?

**Para retomar:** guardá `casos.txt` y los renglones del registro.

## 4. Una clave por operación (50 min)

Este es el contrato que vas a cumplir. La cabecera es optativa, porque ya hay programas que cargan sin ella:

| Llega | El servidor |
| --- | --- |
| Sin `Idempotency-Key` | Guarda siempre, como hasta ahora |
| Una clave que esa cuenta no usó | Guarda y contesta 201 |
| La misma cuenta, la misma clave y el mismo contenido | No guarda. Contesta 201 con el arreglo que ya estaba |
| La misma cuenta y la misma clave, con otro título, detalle o sector | No guarda. Contesta 422 |
| La misma clave desde otra cuenta | Guarda: es otra operación |

1. Completá «previsto» en los casos 3 y 4 de `casos.txt`.
2. En `esquema.sql`, agregá a `arreglos` la columna `clave_operacion`, de texto, que puede faltar, y la restricción UNIQUE sobre `creado_por` y `clave_operacion`.
3. En `base.py`, cambiá `guardar_arreglo` para que reciba la clave. Que **intente guardar** y, si la base lo rechaza, decida. El rechazo llega como `sqlite3.IntegrityError`. Puede venir de otra regla de la tabla: en ese caso, que la excepción siga su camino. Pensá cómo le avisa a quien la llamó de cada uno de los tres finales.
4. En `api.py`, leé la cabecera con `request.headers.get("Idempotency-Key")` y contestá según el contrato. Que el registro distinga un arreglo guardado de un reintento. La demora va solo cuando se guarda.
5. En `agente.py`, hacé que cada operación tenga su clave:
   - antes de mandar nada, guarda en `pendiente.json` una clave nueva, `str(uuid.uuid4())`, con los datos;
   - si al arrancar ese archivo ya está, usa esa clave y esos datos;
   - manda la clave en la cabecera;
   - si no llegó respuesta, o llegó un código de 500 en adelante, deja el archivo, avisa y termina con 1;
   - con cualquier otra respuesta, borra el archivo.
6. Prepará una **base nueva**, con `--demora 4`. ¿Por qué hace falta crearla otra vez para que aparezca la columna? Corré el agente, mirá `filas.py` y completá el caso 3. Corrélo otra vez y completá el 4. ¿Qué dice ahora el registro?

**Para retomar:** guardá los cuatro archivos, `casos.txt` y la salida de `buscar.py`.

## 5. Las pruebas del reintento (20 min)

1. Abrí `prueba.py` y `test_reintento.py`. Cada prueba usa una base nueva y pide sin servidor, con el cliente de prueba de Flask. `self.cargar(quien, clave, titulo)` carga un arreglo y devuelve la respuesta; `self.cuantos()` cuenta las filas. Para simular una respuesta perdida, alcanza con no usarla.
2. Escribí tres pruebas: el mismo pedido dos veces, la misma clave con otro título y la misma clave desde otra cuenta. En cada una mirá el código **y** la base.

   ```sh
   python -m unittest test_reintento
   ```

3. Quitá un momento la restricción UNIQUE de `esquema.sql`. Si era el último renglón de la tabla, quitá también la coma del anterior: si no, fallan las cuatro por un error de sintaxis. Predecí qué pruebas fallan, corrélas y volvé a ponerla.
4. **Antes de revisar**, anotá qué parte te da más dudas. Después corré:

   ```sh
   python ../laboratorio.py revisar
   ```

   Usa otra base y otras cuentas, en una carpeta temporal. También rompe tu servidor de cuatro maneras, para ver si tus pruebas avisan. Tarda menos de un minuto.

**Para retomar:** guardá `test_reintento.py` y la salida, y cerrá el servidor.

## 6. Los turnos de la huerta (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una huerta comunitaria reparte turnos de riego. Un programa los pide así; `pedir` devuelve `None` como código si no llegó una respuesta:

```python
def reservar(datos):
    for intento in range(3):
        clave = str(uuid.uuid4())
        codigo, turno = pedir("POST", "/api/turnos", datos, {"Idempotency-Key": clave})
        if codigo is not None:
            return codigo, turno
    return None, None
```

En el servidor, la tabla y la función que guarda. La cabecera es obligatoria: sin clave, la ruta contesta 400 antes de llegar acá.

```sql
CREATE TABLE turnos (
  id              INTEGER PRIMARY KEY,
  cantero         TEXT NOT NULL,
  dia             TEXT NOT NULL,
  creado_por      INTEGER NOT NULL REFERENCES personas (id),
  clave_operacion TEXT NOT NULL UNIQUE
);
```

```python
def guardar_turno(base, datos, persona, clave):
    anterior = base.execute("SELECT id FROM turnos WHERE clave_operacion = ?", (clave,)).fetchone()
    if anterior:
        return anterior["id"]
    numero = base.execute(
        "INSERT INTO turnos (cantero, dia, creado_por, clave_operacion) VALUES (?, ?, ?, ?)",
        (datos["cantero"], datos["dia"], persona["id"], clave),
    ).lastrowid
    base.commit()
    return numero
```

Y lo que pasa cuando algo falla. `anotar` agrega al registro el método, la ruta, la cuenta y lo que reciba; `falla.html` muestra el caso y el motivo:

```python
@app.errorhandler(InternalServerError)
def contestar_falla(error):
    original = error.original_exception or error
    caso = secrets.token_hex(4)
    anotar("falla", error=original, caso=caso, pedido=dict(request.headers))
    return render_template("falla.html", caso=caso, motivo=str(original)), 500
```

Bruno la mantiene y escribió seis frases:

1. «Si la respuesta del primer intento se pierde, el segundo no crea otro turno: viaja con una clave.»
2. «Si dos cuentas mandan la misma clave, cada una recibe su propio turno.»
3. «Dos pedidos con la misma clave que llegan a la vez no pueden dejar dos turnos en la base.»
4. «Con el número de caso que ve la persona se encuentra el error completo en el registro.»
5. «La persona nunca ve un detalle interno: la página solo tiene un mensaje.»
6. «El registro se puede mandar a otro equipo tal como está: no tiene nada que permita entrar.»

Entregá:

- cada frase, cierta o falsa, con la línea que lo decide; si es falsa, un ejemplo que lo muestre;
- los cambios que harías en el código, escritos;
- para la frase 3, qué ve cada uno de los dos pedidos;
- qué cambio harías primero y por qué.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 26 de diciembre de 2026 en Ubuntu 24.04. `[…]` marca lo que se recortó o cambia en cada corrida: horas, claves, números de caso. Miralas recién después de predecir.

**A. Parte 1, la base**, con `python -m flask --app app crear-base`:

```text
vera    […]
taller  […]
agente  token-agente.txt
```

**B. Parte 2, lo que recibe Vera** al abrir el arreglo 3, antes de tus cambios:

```text
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
```

**C. Parte 2, la terminal del servidor** en ese momento, solo los últimos renglones:

```text
ValueError: time data '2026-12-05 11:40' does not match format '%Y-%m-%d %H:%M:%S'
127.0.0.1 - - […] "GET /arreglos/3 HTTP/1.1" 500 -
```

**D. Parte 2, el agente**, con `python agente.py`:

```text
cargar 201 4
```

**E. Parte 2, el registro como viene**, con `python buscar.py`. El token real estaba entero; acá se tapó:

```text
[…] | INFO | entrada rechazada | metodo=POST | cabeceras={[…]} | formulario={'usuario': 'vera', 'clave': 'prueba-123'}
[…] | INFO | arreglo guardado | arreglo=4 | metodo=POST | cabeceras={[…] 'Authorization': 'Bearer […]', […]} | formulario={}
```

**F. Parte 2, el registro** con la solución, después de repetir los mismos pasos:

```text
[…] | INFO | entrada rechazada | metodo=POST | ruta=/entrar | cuenta=None
[…] | ERROR | falla | metodo=GET | ruta=/arreglos/3 | cuenta=vera | caso=[…]
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4
```

**G. Parte 2, el caso**, con `python buscar.py NÚMERO`:

```text
hora: […]
nivel: ERROR
suceso: falla
metodo: GET
ruta: /arreglos/3
cuenta: vera
caso: […]
error: Traceback (most recent call last):
[…]
  File "[…]app.py", line 22, in fecha_corta
    return datetime.strptime(creado_en, "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%Y")
[…]
ValueError: time data '2026-12-05 11:40' does not match format '%Y-%m-%d %H:%M:%S'
```

**H. Parte 3, el agente** con el servidor demorado:

```text
cargar: sin respuesta / no answer: timed out
```

**I. Parte 3, la base y el registro** después de esa corrida, con `python filas.py` y `python buscar.py`:

```text
1 | Luz quemada en la escalera | persona 1 | clave: sin columna / no column
2 | Canilla que gotea | persona 1 | clave: sin columna / no column
3 | Baldosa floja | persona 1 | clave: sin columna / no column
4 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
```

```text
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4
```

**J. Parte 3, la base** después de la segunda corrida:

```text
1 | Luz quemada en la escalera | persona 1 | clave: sin columna / no column
2 | Canilla que gotea | persona 1 | clave: sin columna / no column
3 | Baldosa floja | persona 1 | clave: sin columna / no column
4 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
5 | Revisar los matafuegos | persona 3 | clave: sin columna / no column
```

**K. Parte 3, la terminal del servidor**, después de las dos:

```text
127.0.0.1 - - […] "POST /api/arreglos HTTP/1.1" 201 -
127.0.0.1 - - […] "POST /api/arreglos HTTP/1.1" 201 -
```

**L. Parte 4, el agente con clave**, la primera vez y la segunda:

```text
cargar: queda pendiente / still pending: timed out
```

```text
cargar 201 4
```

**M. Parte 4, la base y el registro** después de las dos corridas:

```text
1 | Luz quemada en la escalera | persona 1 | clave: None
2 | Canilla que gotea | persona 1 | clave: None
3 | Baldosa floja | persona 1 | clave: None
4 | Revisar los matafuegos | persona 3 | clave: […]
```

```text
[…] | INFO | arreglo guardado | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4 | clave=[…]
[…] | INFO | reintento reconocido | metodo=POST | ruta=/api/arreglos | cuenta=agente | arreglo=4 | clave=[…]
```

**N. El agente con el servidor cerrado**, que también deja la operación pendiente. El número del error cambia según el sistema:

```text
cargar: queda pendiente / still pending: <urlopen error [Errno 111] Connection refused>
```

**O. Parte 5, sin la restricción UNIQUE:** fallan `test_mismo_pedido` y `test_otro_contenido`; las otras dos pasan.

> **Fuente:** se enlazan y se leen en la parte 1 [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); la [hoja de OWASP sobre registros](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y el [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), que solo se enlaza. El contrato de la parte 4 sigue a [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), con cambios. Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. El laboratorio y los casos son propios.
