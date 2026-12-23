# Un texto ajeno en cinco lugares

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, la guía de XSS de OWASP y la documentación de Flask, Jinja, Python y MDN. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Una terminal, un editor de texto, un navegador y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/06-texto-ajeno-en-cinco-lugares/inicial taller06
cd taller06
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/templates/reparacion.html` | La página de una reparación. Tiene cuatro de los cinco lugares |
| `taller/static/pagina.js` | El programa de esa página. Tiene el quinto |
| `taller/reparaciones.py` | Las rutas. Vas a tocar `pagina` y `resumir` |
| `taller/templates/resumen.html` | El resumen del agente |
| `variantes.py` | El texto de prueba, con una variante para cada lugar |
| `explorar.py` | Muestra qué HTML sale con cada variante |
| `servir.py` | Abre el taller en tu navegador |
| `apoyo.py` | Para las pruebas: arma un taller con una base temporal y separa una página en elementos |
| `pruebas/test_modelo.py` | Dos pruebas hechas, para tomar de modelo |
| `pruebas/test_salida.py` | El control. Faltan tus pruebas |
| `borrar_no_alcanza.py` | Para la parte 5 |

El resto de `taller/` se ocupa de las cuentas, las sesiones y la base. Funciona y no hace falta leerlo. El caso, las cuentas y los datos son ficticios. El agente es simulado: no usa ningún modelo.

**Solo en tu máquina.** Esta copia tiene fallas a propósito. `servir.py` escucha en `127.0.0.1`, que es tu propia computadora, y no se publica en internet. Los textos de prueba cambian el título de una pestaña y nada más. No los cargues en páginas ajenas: probar un sistema de otro sin permiso escrito no es parte de esta clase.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller06`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `Address already in use` o «Port 8018 is in use»: ya hay un `servir.py` abierto en otra terminal. Cortalo ahí con Ctrl y C.
- `TemplateSyntaxError`: mirá la línea que indica. Suele faltar una llave o un `{% endif %}`.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, las pruebas y el arreglo, y compará con las salidas que trae la solución, que incluyen lo que se vio en dos navegadores. En tu informe anotá «leído», no «ejecutado».

## 1. Los cinco lugares, leídos (30 min)

Abrí la [guía de XSS de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), en inglés, y leé «Output Encoding» y «Safe Sinks». Podés saltear lo de CSS. Después leé «Cross-Site Scripting (XSS)» en [Security Considerations](https://flask.palletsprojects.com/en/stable/web-security/), de Flask, también en inglés. Contestá con tus palabras:

1. ¿Por qué hay varias formas de codificar una salida y no una sola?
2. Según la guía, ¿por qué las comillas de un atributo importan aunque el valor esté escapado?
3. ¿De qué dos casos dice Flask que el escape de Jinja no te protege?
4. ¿Qué tienen en común los destinos que la guía llama seguros?

Ahora leé `reparacion.html` y `pagina.js`, y buscá dónde cae cada texto. Armá la tabla que vas a completar durante toda la práctica:

| Texto | Dónde cae | ¿Funciona la variante? Predicción | Observado | Arreglo | Prueba |
| --- | --- | --- | --- | --- | --- |

Lleva seis renglones: `titulo`, `apellido`, `foto`, `equipo`, `comentario` y el resumen del agente.

Leé `variantes.py` y completá la **predicción** de cada renglón: si va a funcionar, y si hace falta que alguien haga algo, como un clic. Explicá con una frase qué parte de cada variante es la que rompe el lugar.

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá la tabla.

## 2. Lo que sale y lo que pasa (35 min)

1. Corré `python3 explorar.py`. Carga cada variante en una base temporal y muestra la línea de HTML que manda el servidor. No abre ningún navegador. Señalá en cada línea dónde termina lo que escribió el taller y dónde empieza lo ajeno.
2. Corré `python3 servir.py`. Muestra dos claves y cinco direcciones, una por lugar. Abrí `http://127.0.0.1:8018/ingresar` y entrá como `carla`, con su clave. Carla coordina y ve todas las reparaciones.
3. Abrí las cinco direcciones, de a una. Mirá el título de la pestaña: normalmente dice «Reparación» y el número. En `apellido`, tocá el campo. En `foto`, tocá el enlace. Anotá en la tabla lo **observado**.
4. Abrí `http://127.0.0.1:8018/resumen`. ¿Qué dice la pestaña? ¿Quién escribió el texto que lo hizo?
5. Abrí la reparación 2. A nombre de quién está, según el campo, y qué dice la base: el apellido está al final de `taller/base.py`. ¿Qué lugar explica la diferencia?
6. En esa misma reparación, cargá como comentario la variante del **título**: `<script>document.title = 'cambiado'</script>`. **Predicción** antes de apretar el botón. ¿Qué pasó? ¿Se puede decir que ese lugar es seguro?
7. ¿Alguna predicción no se cumplió? Explicá qué regla del navegador no habías tenido en cuenta.

Cortá el servidor con Ctrl y C. La base se borra, y la próxima vez empieza de nuevo con otras claves.

**Para retomar:** guardá la salida de `explorar.py` y la tabla.

## 3. Las pruebas, primero en rojo (30 min)

**Todavía no arregles nada.** Una prueba que falla antes del arreglo y pasa después muestra que nota la diferencia.

1. Leé `pruebas/test_modelo.py`. `Pagina`, en `apoyo.py`, separa el HTML en elementos: `buscar("h1")` devuelve una lista, y cada elemento tiene `"etiqueta"`, `"atributos"` y `"texto"`. `datos()` devuelve lo que la página deja en `REPARACION`. No ejecuta nada.

   Una `class` agrupa las pruebas de un tema, y `self` guarda lo que comparten. `setUp` corre antes de cada una y arma un taller nuevo. `self.assertEqual(a, b)` falla si no son iguales, y `self.assertIn(a, b)`, si `a` no está en `b`. En `test_salida.py`, `self.ver(titulo="...")` carga una reparación con ese dato y devuelve su página, ya separada en elementos.
2. Corré las pruebas que vienen:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` es el módulo de Python para pruebas. `discover -s pruebas` busca en esa carpeta los archivos que empiezan con `test` y corre las funciones que empiezan igual. Cada punto es una que pasó.
3. En `pruebas/test_salida.py` escribí una prueba para cada uno de estos cinco textos:
   - **título:** el `h1` muestra exactamente lo que se escribió;
   - **apellido:** `value` tiene el apellido entero y el campo no ganó atributos;
   - **foto:** ningún enlace lleva a una dirección con un esquema que no esté permitido. Probá la variante y dos más;
   - **equipo:** `datos()` trae el equipo tal como se escribió y no hay un script de más. Comprobá primero cuántos scripts hay;
   - **resumen del agente:** muestra como texto un título y un comentario ajenos, sin elementos nuevos.
4. Sumá una sexta con **textos comunes** que tienen signos, como `Cambiar <b>vidrio</b> & marco` o `D'Ávila de la Fuente`: se tienen que ver igual.
5. El comentario queda afuera de estas pruebas. Escribí por qué.
6. **Predicción.** ¿Cuáles van a decir `FAIL` y cuáles `ERROR`? `FAIL` es que la comparación no dio; `ERROR`, que la prueba se cortó antes de comparar.
7. Correlas y guardá la salida en `antes.txt`:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes.txt
   ```

   `unittest` escribe por la salida de errores. `2>` la manda al archivo.
8. Leé el motivo de cada falla. Si alguna dice `ERROR`, o falla por otra cosa, corregí la prueba. Si alguna pasa, buscá por qué: todavía no hay arreglo.

**Para retomar:** guardá `test_salida.py` y `antes.txt`.

## 4. Un arreglo por lugar (35 min)

Arreglá de a uno, y corré las pruebas después de cada uno: ¿dejó de fallar la que esperabas?

| Texto | Qué va |
| --- | --- |
| `titulo` | El escape de Jinja |
| `apellido` | Comillas, además del escape |
| `foto` | Una lista de esquemas permitidos, con `https` y `http`. Si no está en la lista, la página no pone el enlace |
| `equipo` | `tojson`. La página tiene que seguir dejando `const REPARACION = ...` con `numero` y `equipo`, porque `pagina.js` los usa |
| `comentario` | `textContent` |
| Resumen | Escape, sin que quede un `<br>` escrito a la vista |

1. Hacé los seis arreglos. Los textos se siguen guardando como se escribieron: el cuidado va en la salida. La lista de esquemas puede ir en `reparaciones.py` o en la plantilla.
2. Corré las pruebas y guardá la salida en `despues.txt`. Corré también `explorar.py` y compará con la salida de la parte 2.
3. Volvé a abrir `servir.py`: las plantillas se leen al arrancar, así que hay que cortarlo y correrlo otra vez. Repetí los pasos 2 a 5 de la parte 2. Anotá qué se ve ahora, además del título de la pestaña: ¿se lee entero lo que la persona escribió?
4. **Rompelo a propósito.** Volvé a poner `| safe` en el título y corré las pruebas. ¿Falla la que esperabas? Sacalo. Después volvé a poner `innerHTML` en `pagina.js`. ¿Alguna prueba se entera? Dejá `textContent`.
5. Corré el verificador desde `taller06`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/06-texto-ajeno-en-cinco-lugares/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\06-texto-ajeno-en-cinco-lugares\comprobar.py .`

El verificador trabaja sobre una copia. Le manda textos propios a tu aplicación y después le hace siete cambios, de a uno: cada cambio tiene que hacer fallar alguna de tus pruebas. A `pagina.js` solo lo lee; no lo ejecuta. Por eso el comentario se comprueba en el navegador. Un «Todo bien» no dice que tus predicciones y tus explicaciones estén bien.

**Para retomar:** guardá los archivos que cambiaste, `despues.txt`, la tabla y la salida del verificador.

## 5. Borrar no alcanza (12 min)

`borrar_no_alcanza.py` tiene una función que borra `<script` de un texto. Solo muestra textos en la terminal.

1. Correlo. Con la variante del título, parece andar.
2. Agregá a `EJEMPLOS` dos textos que intenten cambiar el título de la página y sigan enteros **después** de borrar:
   - uno que no lleve `<script`. Ya tenés varios;
   - uno que sí lo lleve, y en el que lo que queda, al juntarse, vuelva a armar la etiqueta.
3. **Predicción.** Escribí qué va a mostrar cada uno. Después correlo.
4. Escribí un comentario honesto que esta función arruina.
5. Alguien propone: «repetimos el borrado hasta que no quede ninguno, y sumamos `onerror` y `javascript:` a la lista». Contestale en tres frases: qué sigue sin cubrir, a quién perjudica y dónde va el arreglo.

**Para retomar:** guardá la salida y tu respuesta.

## 6. Sin ayuda: la cartelera del club (23 min)

En papel. Caso ficticio. Un club tiene una cartelera donde cualquiera publica un aviso. La página está hecha con Flask, y el autoescape de Jinja está activo. Esta es una función que usa la plantilla:

```python
def limpiar(direccion):
    return direccion.replace("javascript:", "")
```

Y estas son las salidas:

```html
<h2>{{ aviso.titulo }}</h2>
<img src="/tapa.png" alt={{ aviso.titulo }}>
<a href="{{ limpiar(aviso.sitio) }}">Más datos</a>
<a href="mailto:{{ aviso.correo }}">Escribir</a>
<script>const AVISO = "{{ aviso.titulo }}";</script>
<p>{{ sugerencia | safe }}</p>
```

En orden, son A, B, C, D, E y F. `sugerencia` la escribe el agente del club después de leer el aviso. En otro archivo hay una séptima, G:

```js
autor.textContent = "Publicado por " + AUTOR;
```

Quien lo hizo anotó: «Jinja escapa todo, y además borramos `javascript:` de los enlaces. Publiqué un aviso con el título `<b>hola</b>` y en el encabezado se lee `<b>hola</b>`, con los signos. Queda probado que en esta página ningún texto ajeno se ejecuta».

Entregá:

- para cada letra, si la salida es la que va en ese lugar. Si no lo es, qué texto lo muestra y qué pondrías;
- una letra en la que el problema se ve también con un aviso común, sin mala intención, y qué se vería;
- un dictamen de la nota: qué parte es cierta, qué muestra esa prueba y qué conclusión no se sigue;
- qué comprobarías con el cliente de prueba y qué en el navegador;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
