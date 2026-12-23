# Una política para el taller

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, las guías de OWASP, MDN y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den la política o las pruebas hechas. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Una terminal, un editor de texto, un navegador y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask.

**Los archivos.** Bajá el repositorio, copiá la carpeta inicial y armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/07-cabeceras-que-limitan/inicial taller07
cd taller07
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si abrís otra terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. La del ZIP se llama `ciberseguridad-main`: escribí ese nombre donde la práctica dice `ciberseguridad`. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/cabeceras.py` | Vacío. Acá van tu nonce y tus cabeceras |
| `taller/templates/reparacion.html` | La página de una reparación. Tiene la falla y tres scripts propios |
| `taller/templates/nueva.html` | El formulario para cargar una reparación. Tiene otro script propio |
| `taller/static/` | Los dos scripts que están en archivos |
| `taller/reparaciones.py` | Las rutas. Cerca del comienzo pone una cabecera |
| `recorrer.py` | Pide varias páginas y muestra qué cabeceras trae cada una. Le faltan dos |
| `pruebas/test_cabeceras.py` | Un control. Faltan tus pruebas |
| `servir.py` | Abre el taller en `http://127.0.0.1:8018` |
| `otra_pagina.py` | Una página tuya en el puerto 8019, que intenta mostrar el taller en un marco |

`apoyo.py` arma un taller de prueba con una base temporal. El resto de `taller/` se ocupa de las cuentas y la base. Funciona y no hace falta leerlo. El caso, las cuentas y los datos son ficticios. Todo corre en tu máquina: `127.0.0.1` es la dirección con la que un equipo se habla a sí mismo. No publiques esta copia, porque tiene una falla a propósito, y no pruebes estos textos en sitios ajenos.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller07`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `Address already in use`: ya hay un `servir.py` abierto. Cortalo con Ctrl y C en su terminal.
- **Cambiaste algo y la página sigue igual:** cortá `servir.py`, abrilo de nuevo y recargá.
- `'nonce' is undefined`: la plantilla lo usa y `cabeceras.py` todavía no se lo ofrece.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, la política y las pruebas, y compará con las salidas y los avisos que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. Qué limita hoy el taller (25 min)

Abrí la [guía de CSP de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) y leé «Strict CSP». Después, en la [de cabeceras HTTP](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), leé «X-Content-Type-Options» y «Referrer-Policy». Están en inglés. Contestá con tus palabras:

1. ¿Por qué no conviene un programa que le ponga el nonce a todas las etiquetas `<script>`?
2. La política con nonce de OWASP agrega `'strict-dynamic'`. ¿Qué permite? ¿Le hace falta al taller?
3. ¿Qué hay que cuidar en todo el sitio para que `nosniff` sirva?

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

Ahora el taller:

1. En `recorrer.py`, sumá a la función `respuestas` los dos pedidos que faltan: una dirección que no existe y una falla del servidor. `taller.romper()` borra una tabla de la base de prueba; después de eso, pedir `/reparaciones/1` falla.
2. **Predicción.** Leé las primeras líneas de `taller/reparaciones.py`, hasta `visibles`. ¿Qué respuestas del recorrido van a traer `nosniff`? Corré `python3 recorrer.py` y guardá la salida en `antes.txt`.
3. Abrí el taller con `python3 servir.py`. La primera vez muestra una clave al azar por cuenta: anotá la de `ana`. Entrá en `http://127.0.0.1:8018`, abrí su reparación y mirá el título de la pestaña, el paso, los caracteres que quedan y el botón «Mostrar u ocultar».
4. Dejá estos tres comentarios, de a uno. **Predicción:** ¿qué va a decir el título después de los tres? ¿Qué se va a ver en la lista?

   ```html
   Hola <script>document.title += " A"</script>
   ```

   ```html
   <img src="" onerror="document.title += ' B'">
   ```

   ```html
   <strong>El taller se mudó</strong>
   ```

   El segundo es una imagen sin dirección. No se puede cargar, y `onerror` dice qué ejecutar cuando eso pasa.
5. En otra terminal, con el entorno activado, corré `python3 otra_pagina.py` y abrí `http://127.0.0.1:8019` en el mismo navegador. ¿Qué se ve adentro del marco?

**Para retomar:** guardá `recorrer.py`, `antes.txt` y lo que viste.

## 2. La política, en solo aviso (30 min)

**Todavía no toques las plantillas ni saques `| safe`.**

1. En `taller/cabeceras.py`, escribí:
   - la función `nonce()` de la lectura 2, completa. Arriba de todo van `import secrets` y `from flask import g`: sin ellos, `servir.py` muestra `NameError`;
   - una función `agregar(respuesta)` que ponga `Content-Security-Policy-Report-Only` con `script-src` y el nonce, `object-src 'none'` y `base-uri 'none'`, y devuelva la respuesta;
   - en `instalar(app)`, dos líneas: `app.after_request(agregar)` y `app.jinja_env.globals["nonce"] = nonce`. La segunda deja usar `nonce()` en las plantillas.

   En `script-src` va **solo** el nonce. `'strict-dynamic'` es optativo.
2. **Predicción.** Leé `reparacion.html` y `nueva.html`. Completá esta tabla con cada script, propio o de un comentario:

   | Página | Qué script es | ¿Propio? | ¿Va a dar un aviso? |
   | --- | --- | --- | --- |

3. Cortá `servir.py` y abrilo de nuevo. Abrí las herramientas del navegador (F12 en muchos) y buscá la pestaña de la consola. Recargá la reparación, y después la página para cargar una nueva.
4. Compará los avisos con tu tabla. Las palabras cambian entre navegadores y versiones: buscá qué script nombra cada uno y qué directiva no cumple. Contá scripts, no renglones: el mismo puede aparecer más de una vez.
5. ¿Qué dice ahora el título? Explicá por qué.
6. Corré `recorrer.py`. ¿Qué respuestas traen el aviso? ¿Y `nosniff`?

Si la consola no muestra nada, mirá en la pestaña de red, en las cabeceras de la respuesta, que la política esté. Si está y no hay avisos, revisá que hayas recargado la página con la consola abierta.

**Para retomar:** guardá tu tabla, los avisos y `cabeceras.py`.

## 3. Adaptar lo propio y activar (35 min)

1. Adaptá los scripts propios de las dos plantillas. Los que están en una etiqueta llevan `nonce="{{ nonce() }}"`. El código del botón pasa a `static/reparacion.js`, con `addEventListener`.
2. **Predicción.** ¿De qué scripts van a quedar avisos, y de quién son? Reiniciá, recargá las dos páginas y comprobalo.
3. Si queda alguno por un script propio, volvé al punto 1. Si no, cambiá el nombre de la cabecera por `Content-Security-Policy`.
4. **Predicción.** Con la política activa, ¿qué va a pasar con cada uno de los tres comentarios, y con el paso, el contador, el botón y el costo de la página nueva? Reiniciá y completá:

   | Qué | Sin política | En solo aviso | Activa |
   | --- | --- | --- | --- |

5. Abrí el código de la página (en muchos navegadores, Ctrl y U). Buscá los comentarios. ¿Cómo llegaron? ¿Qué dice eso de la falla?
6. Recargá el código de la página dos veces y compará el nonce.

**Para retomar:** guardá las plantillas, `reparacion.js`, `cabeceras.py` y la tabla.

## 4. En todas las respuestas, con pruebas (35 min)

**Primero las pruebas.** En `pruebas/test_cabeceras.py`, escribí tres. `respuestas(self.taller)` te da el nombre y la respuesta de cada pedido del recorrido.

Una prueba es una función cuyo nombre empieza con `test_`, adentro de la clase `Cabeceras`; recibe `self`, que trae el taller de prueba. `self.assertEqual(a, b)` falla si los dos valores son distintos, y `self.assertIn(a, b)`, si el texto `a` no está en `b`. `respuesta.headers.get("X-Content-Type-Options")` da el valor de una cabecera, o `None` si no está.

1. **Todas las respuestas** traen `X-Content-Type-Options: nosniff`, la `Referrer-Policy` que elijas y una CSP **activa** con las tres directivas que ya tenés y `frame-ancestors 'none'`. `with self.subTest(nombre):` hace que, si falla una, se sigan mirando las demás.
2. **El nonce cambia** en cada respuesta.
3. **Los scripts de la página llevan el nonce de su propia cabecera**, en `/reparaciones/1` y en `/reparaciones/nueva`.

Para `Referrer-Policy`, elegí un valor que no le mande a otro sitio la ruta de la página, y escribí por qué ese.

4. **Predicción.** ¿Cuáles van a fallar? Corré y guardá la salida en `rojo.txt`. `unittest` escribe por la salida de errores, y `2>` la manda al archivo:

   ```sh
   python3 -m unittest discover -s pruebas 2> rojo.txt
   ```

   Si alguna dice `ERROR`, la prueba se cortó antes de comparar. Corregila.
5. Completá `agregar` hasta que pasen. Sacá de `reparaciones.py` la función `no_adivinar`, que ya no hace falta.
6. Corré `recorrer.py` y comparalo con `antes.txt`.
7. **Rompelo a propósito.** Hacé que `nonce()` devuelva siempre el mismo texto y corré las pruebas. ¿Cuál falla? ¿Se nota mirando la página? Volvé atrás.
8. **Predicción.** ¿Qué se va a ver ahora en `http://127.0.0.1:8019`? Reiniciá `servir.py`, recargá esa página y mirá su consola.

**Para retomar:** guardá las pruebas, `rojo.txt`, `cabeceras.py` y la salida de `recorrer.py`.

## 5. La causa (15 min)

La política frena los scripts, y el taller sigue pegando texto ajeno.

1. Escribí una cuarta prueba: dejá el primer comentario de la parte 1 y comprobá que en la página salga como texto, no como etiqueta. Mirala fallar.
2. En `reparacion.html`, sacá `| safe`. Le decía a Jinja, el programa que arma las páginas, que ese texto no necesitaba escape.
3. Corré las pruebas y recargá la página. ¿Cómo se ven ahora los tres comentarios?
4. Corré el verificador desde `taller07`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/07-cabeceras-que-limitan/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\07-cabeceras-que-limitan\comprobar.py .`
5. Completá la tabla, un renglón por cabecera: `Content-Security-Policy` (`script-src`), `Content-Security-Policy` (`frame-ancestors`), `X-Content-Type-Options` y `Referrer-Policy`.

   | Cabecera | Qué limita | Qué no | Cómo lo comprobaste |
   | --- | --- | --- | --- |

   En la última columna separá lo que probó un programa, lo que viste en el navegador y lo que solo leíste.

El verificador trabaja sobre una copia. Le hace pedidos a tu aplicación y después le hace ocho cambios, de a uno: cada cambio tiene que hacer fallar alguna de tus pruebas. No abre un navegador. Un «Todo bien» no dice que tus botones anden, ni que tu tabla esté bien.

**Para retomar:** guardá la tabla y la salida del verificador.

## 6. HSTS, en papel (15 min)

Caso ficticio. El taller va a tener una dirección pública, `taller.example`, con HTTPS y un certificado que se renueva cada 90 días. El inventario de repuestos está en `stock.taller.example`, que por ahora anda solo por HTTP y lo usa el personal desde sus teléfonos. Alguien copió esta línea de una guía:

```text
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
```

`preload` pide que el nombre entre en una lista que los navegadores traen incorporada.

1. ¿Qué pasaría si `servir.py` mandara esa cabecera hoy, en `http://127.0.0.1:8018`?
2. ¿Qué le pasaría a quien usa el inventario y además entra a `https://taller.example`? ¿Durante cuánto tiempo?
3. Al día siguiente sacan la línea. ¿Se arregla?
4. Escribí el valor con el que empezarías y qué tendría que pasar antes de cada aumento.
5. Un día falla la renovación del certificado. ¿Qué cambia para los clientes por tener HSTS?

## 7. Sin ayuda: la huerta (25 min)

En papel. Caso ficticio. Una huerta comunitaria tiene una página con avisos que escribe cualquier integrante, y otra con pedidos de semillas:

```python
NONCE = secrets.token_urlsafe(16)


@app.get("/")
def inicio():
    respuesta = make_response(render_template("inicio.html", nonce=NONCE, avisos=leer_avisos()))
    respuesta.headers["Content-Security-Policy"] = (
        f"script-src 'nonce-{NONCE}'; object-src 'none'; base-uri 'none'")
    return respuesta


@app.get("/pedidos")
def pedidos():
    return render_template("pedidos.html", pedidos=leer_pedidos())


@app.after_request
def limitar(respuesta):
    respuesta.headers["Content-Security-Policy-Report-Only"] = "frame-ancestors 'none'"
    if respuesta.status_code == 200:
        respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta
```

Esta es `inicio.html`:

```html
<title>Huerta</title>
<ul>{% for aviso in avisos %}<li>{{ aviso | safe }}</li>{% endfor %}</ul>
<button id="regar" onclick="this.textContent = 'Anotado'">Hoy riego yo</button>
<p id="fecha"></p>
<script nonce="{{ nonce }}">document.getElementById("fecha").textContent = "Turno de hoy";</script>
```

Y esta, `pedidos.html`:

```html
<title>Pedidos</title>
<ul>{% for pedido in pedidos %}<li>{{ pedido | safe }}</li>{% endfor %}</ul>
```

El programa se reinicia una vez por semana. Pasan estas cosas:

- **A.** Alguien deja un aviso con `<script>document.title = "A"</script>`.
- **B.** Alguien mira el código de la página, copia el nonce y deja un aviso con `<script nonce="…">document.title = "B"</script>`, con ese valor.
- **C.** Alguien deja un pedido con `<script>document.title = "C"</script>`.
- **D.** Alguien deja un aviso con `<h2>Hoy no se riega</h2>`.
- **E.** Alguien aprieta «Hoy riego yo».
- **F.** Una página de otro sitio muestra el inicio de la huerta en un marco.
- **G.** Alguien pide una dirección que no existe.

Quien lo escribió anotó: «Los avisos ya no pueden ejecutar nada, porque hay una política con nonce. Nadie nos puede poner en un marco, y nosniff sale siempre. Lo probé: abrí el inicio, el título estaba bien y la fecha aparecía».

Entregá:

- qué pasa en cada caso, de la A a la G. En la G, decí qué cabeceras trae la respuesta;
- un dictamen de la nota: qué parte es cierta y qué parte no se sigue de lo que probó;
- los cambios que harías, ordenados: primero el que arregla la causa;
- las pruebas mínimas que lo habrían mostrado;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
