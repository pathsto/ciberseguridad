Una hilandería recibe textos de talleres de afuera y los usa para buscar, imprimir rótulos y armar páginas. En algunos lugares, el texto termina mandando. Los encontrás, separás el dato de la orden y dejás pruebas que avisen si se vuelven a mezclar.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Hacé las partes 1, 2 y 3, que usan la clase 5. Las partes 4 y 5 usan las clases 6 y 7, para profundizar: podés saltearlas. La esencial lleva unos 80 minutos.
-->

- **Ayuda permitida: documentación.** Valen las clases 5 a 7 y la documentación de Python, de [sqlite3](https://docs.python.org/es/3/library/sqlite3.html), [subprocess](https://docs.python.org/es/3/library/subprocess.html) y [argparse](https://docs.python.org/es/3/library/argparse.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No hay que instalar nada más.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio, con datos inventados. Una hilandería vende lana teñida por partidas. Cada partida la carga la tintorera que la hizo, desde su propio taller: nombre, color, kilos, una nota y la dirección de su página. En la oficina buscan una partida, ordenan la lista, guardan un filtro por color, imprimen rótulos y miran la página de cada partida.

Las tintoreras son personas de afuera. La oficina quiere esto:

1. Lo que escribe una tintorera, o lo que se escribe en un buscador, **es un dato**. Nunca decide qué hace la aplicación.
2. **Cualquier texto vale** en el nombre, el color y la nota: con apóstrofos, comillas, guiones, `&` o `<`. Se guarda, se busca y se muestra como se escribió.
3. Una partida con `publica = 0` es una receta en prueba. No aparece en ninguna búsqueda, lista, filtro ni página. Su rótulo sí se puede imprimir.
4. La lista se ordena por `nombre` o por `kilos`, de menor a mayor.
5. La página del taller es una dirección que empieza con `https:` o `http:`. Si llega otra cosa, se muestra el texto, sin enlace.
6. Aunque un día alguien se olvide de cuidar un texto en una página, el navegador no ejecuta código ajeno.

## Los archivos

- [`hilanderia.py`](hilanderia.py): la aplicación, con las fallas puestas a propósito.
- [`rotulo.py`](rotulo.py): el programa que arma un rótulo. Es de otro equipo y no se toca.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae dos escritas y un lector de páginas.

Bajá los tres desde acá o desde «Archivos de trabajo», más arriba. Armá dos carpetas, `recibido` y `mio`, con una copia de los tres en cada una. En `recibido`, `hilanderia.py` no se toca. Abrí la terminal en una de ellas y corré `python3 pruebas.py`; en Windows, `py pruebas.py`. Tiene que terminar en `OK`.

La aplicación no usa Flask, así no hay que instalarlo, y no abre ningún puerto. La función `pedir` hace lo que hacía el cliente de prueba: devuelve el código, la respuesta y las cabeceras. Los datos van como texto.

```python
import hilanderia

con = hilanderia.nueva()
print(hilanderia.pedir(con, "GET", "/buscar", texto="Mus"))
```

Hay dos funciones ya escritas y sin fallas, que hacen lo que en las clases hacía Jinja: `escapar(texto)` y `para_script(dato)`, que es como `tojson`.

## Qué hay que hacer

**1. Los lugares.** Mirá las consultas y la llamada a `rotulo.py`: son las rutas `/partida` (`POST`), `/buscar`, `/lista`, `/filtro`, `/mi-filtro` y `/rotulo`. En varias, un texto ajeno se lee como parte de la orden. Encontralas todas. Para cada una escribí:

- quién escribió ese texto y cuándo;
- el pedido exacto, o los pedidos, y qué pasó que no tenía que pasar;
- el renglón donde el dato y la orden se mezclan. Si el texto entra por una ruta y se mezcla en otra, la falla está donde se mezcla.

En uno de los lugares, el dato puede mandar de **dos maneras distintas**. Buscá las dos. Probá solo con textos inofensivos, como `echo HOLA`.

**2. El arreglo.** En `mio`, corregí esas rutas.

- En las consultas, lo que llega de afuera viaja separado de la orden. Escapar a mano no vale, y borrar signos rompe la regla 2. Que `%` y `_` sirvan de comodines en el buscador no cuenta como falla.
- Para `/lista`, si llega un orden que no va, podés contestar `400` o usar el de siempre.
- El nombre llega a `rotulo.py` sin pasar por una shell, y el rótulo muestra el nombre entero, también si empieza con un guion.
- Dejá `nueva` y `pedir` con sus nombres y con lo que reciben, y seguí devolviendo lo mismo en los pedidos correctos.

**3. Las pruebas.** En `pruebas.py`, escribí pruebas para los lugares que encontraste.

- Cada falla la tiene que notar una prueba que **falla con el programa recibido y pasa con el tuyo**. Usá el mismo `pruebas.py` en las dos carpetas y anotá qué dio cada una.
- Comprobá también que los textos correctos siguen andando: por lo menos un apóstrofo en una búsqueda, los dos órdenes, un filtro guardado y un nombre que empieza con guion. Si no, pasaría un programa que rechaza todo lo raro.

**4. La página<!-- con-niveles  (para profundizar)-->.** `GET /partida` arma una página con textos de la tintorera. En algunos lugares se escapan bien; en **cuatro** no alcanza o falta. Encontralos, corregilos según el lugar y escribí una prueba para cada uno. `Lector`, que ya está en `pruebas.py`, lee la página como un navegador: te da las etiquetas con sus atributos, los textos y el dato que recibe el script.

**5. La segunda capa<!-- con-niveles  (para profundizar)-->.** Hay una política de contenido, y hoy no bloquea nada.

- Hacé que **todas** las respuestas lleven, también los `404` y los `500`: `Content-Security-Policy` con `script-src` y un nonce nuevo por respuesta, `object-src 'none'` y `base-uri 'none'`; y `X-Content-Type-Options: nosniff`. En una respuesta sin scripts, `script-src 'none'` también vale.
- El botón «Avisar» tiene que seguir andando con la política puesta.
- Escribí las pruebas.
- Contestá en una o dos frases: si mañana alguien se olvida de escapar la nota, ¿qué evita la política y qué no?

## Qué entregás

Un solo texto con las cinco partes<!-- con-niveles , o las tres primeras en la versión esencial-->: los lugares, `hilanderia.py` corregido, tus pruebas con lo que dieron en cada carpeta, y lo de las partes 4 y 5. El programa y las pruebas van una sola vez, con todo adentro.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los lugares, un programa que cumple, unas pruebas completas que podés correr contra el tuyo y las fallas para volver a poner.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un lugar:** volvé a hacer el pedido en `recibido`.
   - **Tu programa:** corré tus pruebas y las de la solución.
   - **Tus pruebas:** poné en tu programa una falla por vez y mirá si alguna la nota.
   - **La página:** mirala como texto, o guardala en un archivo y abrila en el navegador.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cinco objetivos quedan en «logrado»** y comprobaste un caso de cada uno.<!-- con-niveles  En la versión esencial cuentan los tres primeros.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cinco partes<!-- con-niveles , o las tres primeras si hiciste la esencial,--> en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que ejecutó algo sin haberlo hecho, o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el caso exacto. Escribilo como prueba y correlo.
- **Si dice que una prueba tuya no muestra nada,** preguntale qué programa malo la pasa igual. Hacé ese cambio en el tuyo y probá.
- **Si dice «logrado»,** comprobá un caso vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés si un lugar está mal.** Hacete las tres preguntas: quién lee, qué parte es ajena y si viaja separada. Volvé a la [lectura 1 de la clase 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-1.md).
- **El orden no acepta un `?`.** Es así: el nombre de una columna no es un valor. Volvé a la [lectura 2 de la clase 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-2.md).
- **Sacaste la shell y un nombre con guion sigue fallando.** `rotulo.py` lo lee como una opción suya. Volvé a la [lectura 3 de la clase 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-3.md).
- **Escapaste un texto y sigue saliéndose.** Mirá en qué lugar de la página cae: un atributo sin comillas, una dirección y un script se cuidan distinto. Volvé a la [lectura 2 de la clase 6](../../clases/06-texto-ajeno-en-la-pagina/lectura-2.md).
- **El botón deja de andar con la política.** Volvé a la [lectura 2 de la clase 7](../../clases/07-cabeceras-que-limitan/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los programas y las pruebas son propios. Separar el dato de la orden, de [Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html); la política de contenido como segunda capa, de [Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html); las dos de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés y solo como enlace.
