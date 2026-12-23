# Lo que pide la página de los arreglos

La práctica suma 160 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda tiene una página con los arreglos que piden sus vecinos. Acá **un arreglo** es una reparación, y **un pedido**, siempre, un pedido de HTTP.

Hacen falta Python 3.10 o posterior y un navegador. Los comandos dicen `python3`; en Windows, escribí `python`. Todo corre en tu máquina y nada sale a Internet. Si no podés correrlo, usá las **salidas guardadas** del final: escribí las mismas predicciones antes de mirarlas y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. El servidor se puede cerrar con Ctrl-C y volver a abrir cuando quieras.

## 1. Leer y preparar (25 min)

1. Leé «Arquitectura de los sistemas basados en HTTP» en [Generalidades del protocolo HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Overview), de MDN. Dice «petición» donde acá decimos «pedido». Copiá la frase que explica por qué abrir una página genera más de un pedido.
2. Leé «How to open the devtools in your browser» y «The Network inspector» en [What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools), en inglés: la edición en español no tiene la parte de Red. Abrí el panel en tu navegador, sin cargar nada todavía.
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en la carpeta `tramos/desarrollo-web/labs/01-que-pide-el-navegador` y armá tu copia. El 29 es el número de ronda que resuelve la clase:

   ```sh
   python3 laboratorio.py preparar 29
   ```

   Queda una carpeta `trabajo`, con el sitio en `trabajo/sitio` y dos tablas para completar.
4. Levantá el servidor y dejá esa terminal a la vista:

   ```sh
   python3 -m http.server 8021 --bind 127.0.0.1 --directory trabajo/sitio
   ```

   - `-m http.server` corre el servidor de archivos que trae Python: entrega lo que hay en una carpeta y nada más.
   - `8021` es el puerto.
   - `--bind 127.0.0.1` hace que solo tu máquina pueda conectarse. Sin eso, escucha en todas tus interfaces de red.
   - `--directory` dice qué carpeta entrega.

   Tiene que decir `Serving HTTP on 127.0.0.1 port 8021`. **No abras la página todavía.** Leé en [la documentación](https://docs.python.org/3/library/http.server.html), en inglés, la advertencia del comienzo y «Security considerations». ¿Por qué no se usa para publicar un sitio?

**Para retomar:** guardá la frase del paso 1 y el comando del paso 4.

## 2. Primero la lista, después la página (35 min)

1. Abrí `trabajo/sitio/index.html` con un editor de texto, no con el navegador. Hacé tu lista: qué rutas se van a pedir la primera vez, qué código esperás en cada una y qué línea te hace pensarlo. Anotá también qué nombre del HTML **no** se va a pedir, y por qué.
2. Copiá la lista en `trabajo/pedidos.txt`, una línea por ruta, con `si` en «previsto». Las instrucciones están en el archivo. Las columnas que faltan se completan después. Desde acá no cambies ningún «previsto».
3. Abrí una **ventana privada nueva**, para empezar sin copias guardadas. Abrí las herramientas de desarrollo y elegí el panel Red. Recién ahora entrá en `http://127.0.0.1:8021/`.
4. Copiá del panel cada pedido con su código y su tipo. El panel dice también quién lo inició: buscá la columna *Initiator* o «Iniciador».
5. Copiá las líneas que mostró la terminal y pegalas en `trabajo/registro.txt`.
6. Ahora sí, compará las tres listas: la prevista, la del panel y la del registro. Agregá en `pedidos.txt` lo que no habías previsto, con `no`, y completá los códigos. Para cada diferencia, buscá en qué archivo de `trabajo/sitio` está escrita esa dirección. Si no está en ninguno, ¿quién la pidió?
7. **Antes de revisar**, anotá qué línea te da más dudas. Después corré:

   ```sh
   python3 laboratorio.py revisar pedidos
   ```

   Haber previsto mal no es un error de la tabla: el programa revisa que los códigos coincidan con tu registro y que hayas encontrado dónde está escrita cada dirección.

Si usás Chrome puede aparecer `/.well-known/appspecific/com.chrome.devtools.json`. No es de la página: es donde sus herramientas de desarrollo buscan los datos de un proyecto. Va en la tabla como cualquier otra.

**Para retomar:** guardá `pedidos.txt` y `registro.txt`.

## 3. La segunda visita (20 min)

**Si cerraste la ventana privada,** abrí una nueva y entrá una vez en la página antes de seguir: esta parte necesita que el navegador ya tenga copias. **Si preparaste la carpeta otro día o hace varias horas,** antes cerrá el servidor, cambiale el nombre a `trabajo`, corré otra vez `python3 laboratorio.py preparar 29` y volvé a levantarlo, para que los archivos sean recientes. Tus tablas quedan en la carpeta que renombraste.

1. Dejá abierta la misma ventana privada. Predecí: si volvés a entrar en la página, ¿qué pedidos van a llegar al servidor y con qué código?
2. Hacé clic en la barra de direcciones y apretá Enter. No uses el botón de recargar. Compará el panel con las líneas nuevas de la terminal. Si no hay ninguna línea nueva, esperá unos minutos y repetilo: los archivos son muy recientes y el navegador puede usar sus copias por un rato. Si el panel y la terminal muestran códigos distintos para el mismo archivo, lo que contestó el servidor es lo de la terminal.
3. En el HTML sigue escrito `plano.svg`, y el plano se ve. ¿Lo pidió otra vez? Mirá las fechas de los archivos, con `ls -l trabajo/sitio` o con el explorador de archivos: `preparar` le puso al plano una fecha de hace un año. Explicá con eso lo que hizo tu navegador.
4. Escribí qué demuestra que un archivo **no** aparezca en el registro, y qué no.

Cada navegador decide a su manera: si el tuyo pidió el plano otra vez, anotalo así. Vale lo que observaste. Hay una excepción: si en la terminal todos dan 200, el navegador no tenía copias. Fijate que no hayas abierto otra ventana y que el uso de copias esté habilitado, y entrá otra vez.

**Para retomar:** guardá las líneas de la segunda visita.

## 4. Cambiarle el nombre a un archivo (25 min)

Si cerraste la ventana privada, abrí una nueva y entrá una vez en la página antes de cambiar nada: el paso 2 necesita que el navegador ya tenga una copia del plano.

1. **Predecí antes de tocar nada.** Vas a cambiarle el nombre a `trabajo/sitio/plano.svg`, sin cambiar el HTML. Al volver a entrar en la página, ¿qué se va a ver, qué código va a llegar y qué va a seguir andando?
2. Cambiale el nombre a `plano-viejo.svg`, con el explorador de archivos o con `mv trabajo/sitio/plano.svg trabajo/sitio/plano-viejo.svg` (en Windows, `ren trabajo\sitio\plano.svg plano-viejo.svg`). Entrá otra vez, con Enter en la barra de direcciones. ¿Se ve el plano? ¿De dónde salió?
3. Pedile al navegador que no use sus copias mientras las herramientas estén abiertas. En Chrome es la casilla *Disable cache* del panel Red; en Firefox, *Disable HTTP Cache*, en la configuración de las herramientas; en Safari, *Ignore Cache*, en el panel Red. Recargá y compará con tu predicción.
4. Devolvele el nombre al plano. Ahora predecí lo mismo para `estilos.css`: qué se ve, qué códigos llegan y **cuántos pedidos** va a haber, contando los que desaparecen. Cambiale el nombre a `estilos-viejo.css`, recargá y comprobalo.
5. Devolvele el nombre, recargá y mirá que todo vuelva a dar 200. Dejá las copias habilitadas otra vez.
6. Alguien te escribe: «no anda la página». Con lo que viste, ¿qué dos preguntas le harías?

**Para retomar:** guardá la predicción y el resultado de cada archivo.

## 5. ¿GET o POST? (35 min)

1. Leé «Safe, idempotent, and cacheable request methods» en [HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods), en inglés: la edición en español no trae esa tabla. Copiá las filas de `GET` y `POST` y explicá con tus palabras *Safe* e *Idempotent*. Hoy no usamos la columna *Cacheable*.
2. **Dos formularios.** En `index.html`, el de buscar dice `method="get"`. En `nuevo.html`, el de guardar dice `method="post"`. Predecí qué línea va a dejar cada uno en el registro y dónde va a ir lo que escribas. Después buscá «tanque» en la página, seguí el enlace «Cargar un arreglo nuevo» y guardá uno.
3. El segundo da error. Leé el código y el mensaje en la terminal. ¿Quedó guardado el arreglo? ¿Por qué este servidor no puede hacerlo? Si el navegador muestra una conexión cortada en vez del error, vale lo que dice la terminal.
4. **Las doce acciones.** Abrí `trabajo/metodos.txt`. La cooperativa va a tener una aplicación que hace esto:

   1. Pasar a la segunda página de la lista
   2. Cargar un arreglo nuevo: «Gotea el tanque»
   3. Abrir el formulario vacío para cargar un arreglo
   4. Ver el arreglo 7
   5. Salir: que el servidor deje de reconocer esta sesión
   6. Agregar «Falta el repuesto» al final del detalle del arreglo 7
   7. Pasar el arreglo 7 a «cerrado»
   8. Ver el arreglo 7, en un servidor que anota por su cuenta cada visita en su registro
   9. Buscar los arreglos que dicen «ascensor»
   10. Mandarle a mantenimiento un correo por el arreglo 7
   11. Copiar el arreglo 7 como un arreglo nuevo
   12. Borrar el arreglo 7, que se cargó por error

   Para cada una decidí el método, `GET` o `POST`, y qué deja repetir el mismo pedido enseguida: `igual`, si lo pedido queda como la primera vez, o `suma`, si pasa de nuevo y se nota. Suponé que la aplicación hace solo lo que dice la acción, y que nadie más la usa en ese momento. Una sesión es lo que el servidor recuerda para reconocerte de un pedido a otro. En papel, agregá el motivo.
5. **Antes de revisar**, marcá las dos que más dudas te dan. Después corré `python3 laboratorio.py revisar metodos`. Si algo no coincide, volvé a las dos preguntas de la lectura antes de cambiar la respuesta.

Si querés practicar con otras doce, cambiale el nombre a `trabajo` y corré `preparar` sin número.

Al terminar, cerrá el servidor con Ctrl-C.

**Para retomar:** guardá `metodos.txt` y tus motivos.

## 6. Las inscripciones que se borraron solas (20 min)

En papel, sin ayuda. Caso ficticio: los datos se escribieron para la clase y no son salidas de un programa.

Un comedor escolar tiene una página con las inscripciones de la semana. Está en la red interna de la escuela y no pide cuenta para entrar. Esta es una parte del HTML de `/`:

```html
<link rel="stylesheet" href="comedor.css">
<script src="menu.js" defer></script>
<img src="cocina.jpg" alt="La cocina">
<ul>
  <li>Inscripción 12 <a href="/inscripciones/12/borrar">Borrar</a></li>
  <li>Inscripción 13 <a href="/inscripciones/13/borrar">Borrar</a></li>
</ul>
```

El menú del día lo escribe `menu.js`. El servidor anota todos los pedidos que recibe, y el registro está completo. Cuando borra una inscripción, contesta 303, que manda al navegador a otra página:

```text
lunes 18:02:11  tablet    GET /                          200
lunes 18:02:11  tablet    GET /comedor.css               200
lunes 18:02:11  tablet    GET /menu.js                   404
lunes 18:02:11  tablet    GET /cocina.jpg                200
lunes 23:30:00  revisor   GET /                          200
lunes 23:30:01  revisor   GET /inscripciones/12/borrar   303
lunes 23:30:02  revisor   GET /inscripciones/13/borrar   303
martes 07:45:20 tablet    GET /                          200
martes 07:45:20 tablet    GET /menu.js                   404
```

`tablet` es la de la cocina, siempre con el mismo navegador. `revisor` es un programa de la escuela que busca enlaces rotos: el lunes corrió por primera vez, abre una página y visita todos los enlaces que encuentra, sin seguir las redirecciones. Su propio informe dice que a las 23:30 visitó esas tres direcciones.

El martes no hay inscripciones y nadie ve el menú. En la tablet, la página del martes muestra los colores y la foto. Bruno escribió:

1. «Alguien entró de noche a borrar a propósito.»
2. «El menú no se ve porque el servidor se cae.»
3. «El martes la tablet no pidió la foto, así que el archivo ya no está en el servidor.»
4. «El lunes a las 18:02 el servidor tenía la hoja de estilos y la entregó.»
5. «Con apagar el revisor queda resuelto.»

Entregá:

- un dictamen de cada frase: qué línea la sostiene, la contradice o no alcanza;
- qué borró las inscripciones, y qué parte de la aplicación lo permitió;
- qué cambiarías en la aplicación, y qué debería contestar después a un `GET /inscripciones/14/borrar`;
- qué archivo mirarías primero por el menú, y la prueba que harías por la foto;
- algo que este registro no permite saber.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido dos veces por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3. Los navegadores se usaron sin ventana: Chrome 158 y Firefox 161. La lista de Chrome sale de su protocolo de depuración, no del panel Red. Del registro se sacaron la dirección y la fecha de cada línea.

**A. Primera visita.** Lo que listó Chrome:

| Pedido | Código | Tipo | Lo inició |
| --- | --- | --- | --- |
| `GET /` | 200 | Document | el navegador |
| `GET /estilos.css` | 200 | Stylesheet | `/` |
| `GET /avisos.js` | 200 | Script | `/` |
| `GET /plano.svg` | 200 | Image | `/` |
| `GET /rayas.svg` | 200 | Image | `/estilos.css` |
| `GET /favicon.ico` | 404 | Other | el navegador |

El registro del servidor con Chrome. Con Firefox fue igual, sin las dos últimas líneas. Para revisar tu tabla, pegalo en `registro.txt`:

```text
"GET / HTTP/1.1" 200 -
"GET /estilos.css HTTP/1.1" 200 -
"GET /avisos.js HTTP/1.1" 200 -
"GET /plano.svg HTTP/1.1" 200 -
"GET /rayas.svg HTTP/1.1" 200 -
code 404, message File not found
"GET /favicon.ico HTTP/1.1" 404 -
```

**B. Segunda visita.** La lista de Chrome muestra también `/plano.svg`, sacado del disco, y le pone 200 a los cinco. Firefox, en la otra corrida, no hizo ningún pedido.

Chrome:

```text
"GET / HTTP/1.1" 304 -
"GET /estilos.css HTTP/1.1" 304 -
"GET /avisos.js HTTP/1.1" 304 -
"GET /rayas.svg HTTP/1.1" 304 -
```

Firefox, en una de las dos corridas:

```text
"GET / HTTP/1.1" 304 -
"GET /estilos.css HTTP/1.1" 304 -
"GET /avisos.js HTTP/1.1" 304 -
```

**C. Los cambios de nombre**, con Chrome. Sin `plano.svg` y en una visita común, el registro fue igual al de Chrome en B y el plano se vio. Sin usar copias, primero sin `plano.svg` y después sin `estilos.css`:

```text
"GET / HTTP/1.1" 200 -
"GET /estilos.css HTTP/1.1" 200 -
code 404, message File not found
"GET /avisos.js HTTP/1.1" 200 -
"GET /plano.svg HTTP/1.1" 404 -
"GET /rayas.svg HTTP/1.1" 200 -
```

```text
"GET / HTTP/1.1" 200 -
code 404, message File not found
"GET /estilos.css HTTP/1.1" 404 -
"GET /plano.svg HTTP/1.1" 200 -
"GET /avisos.js HTTP/1.1" 200 -
```

En los dos casos el script corrió y contó 3 arreglos. Sin la hoja de estilos, el título quedó sin color de fondo.

**D. Los formularios**, con Chrome. Al buscar «tanque» y al guardar «Gotea el tanque». Del primero se muestra solo el pedido de la página:

```text
"GET /?buscar=tanque HTTP/1.1" 200 -
```

```text
code 501, message Unsupported method ('POST')
"POST /arreglos HTTP/1.1" 501 -
```

> **Fuente:** las páginas de MDN que se leen, de sus colaboradores, con licencia [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), se enlazan. Las opciones de `http.server`, de su [documentación](https://docs.python.org/3/library/http.server.html), que solo se enlaza. Cómo dejar de usar copias, de la documentación de [Chrome](https://developer.chrome.com/docs/devtools/network/reference), de [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/settings/index.html) y de [Safari](https://webkit.org/web-inspector/network-tab/). Qué es `com.chrome.devtools.json`, de [la de Chrome](https://developer.chrome.com/docs/devtools/workspaces). El laboratorio y los casos son propios.
