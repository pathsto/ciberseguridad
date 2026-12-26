# Diez archivos para el taller

La práctica suma 205 minutos en seis partes. Lo que dice **Optativo** no está en esa cuenta: podés saltearlo y terminar igual. Podés cortar al terminar cualquier parte: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4, entre recibir y devolver.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta en ningún lado.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python 3.10 o posterior:** en Linux, macOS o Windows. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas decisiones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Los archivos los genera un programa, son inofensivos y no salen de tu computadora. Estas pruebas se hacen sobre esta aplicación, que es tuya: subir archivos así a la de otra persona necesita su permiso.

## 1. Instalar y leer (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/seguridad-web/labs/11-archivos-que-suben-otras-personas`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `taller.py`.
3. Prepará un **entorno virtual**, una carpeta con su propia copia de Python, e instalá Flask ahí. En Linux o en macOS, un comando por renglón. El primero crea el entorno, el segundo lo activa y el tercero instala:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   En **Windows**, los comandos están en el README del laboratorio. Si algo falla, mirá ahí «Si algo falla». Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
4. Generá los archivos y mirá la tabla:

   ```sh
   python generar.py
   ```

   Cada renglón muestra el nombre con el que se manda, el tipo que dice ser, cuántos bytes tiene y con qué empieza. Quedan en `trabajo/archivos`: abrí `foto.png` y `texto.png` con el programa que uses para ver fotos. ¿Qué pasa con cada uno?
5. Abrí `taller.py` y leelo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `request.files.get("archivo")` | El archivo que vino en el pedido, o `None` si no vino |
   | `archivo.filename`, `archivo.mimetype` | El nombre y el tipo que declaró quien lo manda |
   | `archivo.read()` | Su contenido, en bytes |
   | `lugar(ruta)` | La ruta completa dentro de la carpeta de la aplicación |
   | `.write_bytes(contenido)` | Escribe esos bytes en el disco. Si el archivo existe, lo reemplaza |
   | `send_file(ruta, mimetype=…)` | Contesta con un archivo y con ese tipo |
   | `abort(404)` | Corta y contesta ese código |

6. Seguí la función `subir` y marcá cada dato que elige quien manda el pedido. Hacé lo mismo con `devolver`: ¿qué dato de la base lo escribió otra persona?

Sin instalar: usá las **salidas A** en lugar del punto 4.

**Para retomar:** en cada terminal nueva repetí el `cd` y el comando que activa el entorno.

## 2. Dos lecturas en inglés (20 min)

1. Abrí [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), de OWASP, y buscá «File Upload Protection». Leé el primer párrafo, «Content-Type Validation», «File Signature Validation» y «File Storage Location». Contestá:
   - ¿Alcanza con una sola técnica? Copiá la frase que te lo dice.
   - ¿Para qué sirve mirar el tipo declarado, si no se puede confiar en él?
   - ¿Qué advierte sobre usar la firma sola?
   - De los tres lugares para guardar, ¿cuál usa hoy el taller? ¿Cuál vas a usar vos?
2. Abrí [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html) y leé «Validate the Resolved Path» hasta el ejemplo de Python. Los otros lenguajes podés saltearlos. Contestá:
   - ¿Qué se compara: el texto que llegó o la ruta resuelta?
   - ¿Por qué `/srv/uploads-old` es un problema?
   - Nombrá dos motivos para no borrar `../` del texto.

**Para retomar:** guardá tus respuestas.

## 3. Predecir y mirar (35 min)

1. Copiá esta tabla. Completá las columnas mirando `taller.py`, sin correr nada. Alma sube todos, menos `igual-2`, que lo sube Bruno.

   | Archivo | Se manda como | Qué tiene de particular | ¿Dónde queda? | ¿Con qué tipo vuelve? | ¿Quién más lo recibe? |
   | --- | --- | --- | --- | --- | --- |
   | foto | `radio.png` | Nada: es la foto legítima | | | |
   | texto | `notas.png` | Es un texto | | | |
   | puntos | `../logo.png` | El nombre trae `../` | | | |
   | pagina | `frente.png` | Es una página HTML y dice ser `text/html` | | | |
   | igual-1 | `pantalla.png` | La foto de Alma | | | |
   | igual-2 | `pantalla.png` | La de Bruno, con el mismo nombre | | | |
   | grande | `enorme.png` | Pesa unos 3 millones de bytes | | | |
   | presupuesto | `presupuesto.pdf` | Un PDF legítimo | | | |
   | ajena | `otra.png` | Alma la sube a la reparación de Bruno | | | |
   | mezcla | `tapa.png` | Una foto con un texto pegado detrás | | | |

2. Corré la copia sin arreglar y comparala con tu tabla:

   ```sh
   python recorrer.py sin_arreglo
   ```

   «Al subir» muestra el código y qué cambió en el disco. «Al devolver», qué recibe cada cuenta. Para cada diferencia con tu tabla, anotá qué habías mirado y qué había que mirar.
3. ¿Dónde cae un nombre? Antes de correr `python rutas.py`, predecí estos seis: `radio.png`, `../logo.png`, `2026/../radio.png`, `../fotos-viejas/radio.png`, `/otra/radio.png` y `....//logo.png`. «Mismas letras» dice si la ruta empieza con el mismo texto que la carpeta. «Adentro», si de verdad está ahí. ¿En cuál se contradicen? ¿Qué muestra el último renglón?
4. Miralo en tu navegador:

   ```sh
   python mirar.py sin_arreglo
   ```

   Abrí `http://127.0.0.1:8018`, que es tu propia computadora. Mirá el logo. Predecí qué va a mostrar `texto` y qué va a mostrar `pagina`, y abrilos. `pagina` trae un script inofensivo que cambia el título de la pestaña a «cambiado». ¿Corrió? ¿De qué sitio es esa página, para el navegador? Cortá con Ctrl+C en la terminal.

Sin instalar: usá las **salidas B**, **C** y la primera mitad de **D**.

**Para retomar:** guardá la tabla.

## 4. Recibir y guardar (65 min)

**Primero, las pruebas** (25 min).

1. Abrí `pruebas.py`. `setUp` arma una carpeta y una base nuevas antes de cada prueba. `subir` manda un archivo, `pedir` lo pide y `en_disco` devuelve todo lo que hay en la carpeta. `test_foto` y `test_permiso` están completas. Corré `python pruebas.py`: `test_foto` pasa y `test_permiso` falla. Está bien que falle, porque el taller todavía deja subir a una reparación ajena.
2. Escribí estas cinco donde dice «Parte 4»:

   | Prueba | Qué comprueba |
   | --- | --- |
   | `test_texto` | Un texto y una página llamados `notas.png` reciben 415, y el disco queda igual |
   | `test_puntos` | Después de subir `../logo.png`, el logo es el de siempre: `self.en_disco()["publica/logo.png"]` es igual a `datos.LOGO` |
   | `test_iguales` | Alma y Bruno suben `pantalla.png` con fotos distintas, y cada cuenta recibe la suya |
   | `test_grande` | Un archivo de más de 2.000.000 de bytes recibe 413, y el disco queda igual |
   | `test_cupo` | Después de 10 archivos, el siguiente de Alma recibe 409, y Bruno todavía puede subir |

   `datos.imagen(60, 160, 80)` arma otra foto; los tres números son el color. `datos.imagen(1, 2, 3, lado=1000, nivel=0)` arma una enorme. Para repetir algo diez veces: `for _ in range(10):`.

   Para empezar, copiá `test_permiso` con su sangría, cambiale el nombre y lo que sube. `self.assertEqual(a, b)` falla si `a` y `b` son distintos; `self.assertIn(a, (403, 404))`, si `a` no está en la lista. `PAGINA` y `FOTO` ya son contenidos listos para subir.
3. Predecí cuáles van a fallar y corré `python pruebas.py`. Tienen que fallar las cinco nuevas y `test_permiso`. Si una pasa sin el arreglo, no está probando lo que dice.

**Después, el arreglo** (40 min). Cambiá `subir` por partes y corré las pruebas después de cada una.

4. **Permiso.** Antes de tocar `request.files`, buscá la reparación con `reparacion_de(cuenta, numero)`. Si da `None`, `abort(404)`.
5. **Tamaño.** En `create_app`, al lado de `SESSION_COOKIE_SAMESITE="Lax"`, agregá `MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO`. Flask contesta 413 solo.
6. **Tipo.** Escribí `tipo_permitido`. `pathlib.PurePath(nombre).suffix` da la extensión, con el punto; `.lower()` la pasa a minúsculas; `contenido.startswith(…)` compara los primeros bytes. Tiene que devolver el tipo **de la lista**, o `None`. En `subir`, si da `None`, `abort(415)`.
7. **Cupo.** `usado_por(cuenta)` devuelve `["archivos"]` y `["bytes"]`. Si con este archivo se pasaría de alguno de los dos límites, `abort(409)`. ¿Con cuántos archivos ya subidos hay que cortar?
8. **Nombre y lugar.** Guardá en `"archivos/"` más `secrets.token_hex(16)`. La carpeta `archivos` ya existe y está fuera de `publica`. En `anotar`, mandá el tipo que devolvió `tipo_permitido`.
9. Corré `python pruebas.py`: tienen que pasar las siete. Mirá el orden de tu función: ¿hay algún camino que guarde y después conteste que no?
10. Con tu arreglo, `../logo.png` ¿entra o se rechaza? Las dos respuestas son válidas. Escribí cuál elegiste y por qué no pone en riesgo el logo. Si lo rechazás, sacá de `test_puntos` la parte que pide el archivo.

Sin instalar: escribí las pruebas, `tipo_permitido` y `subir` en papel. Seguí con el dedo los diez archivos por tu función y compará con las **salidas E** y con «Al subir» de **F**.

**Para retomar:** guardá `taller.py` y `pruebas.py`. Es el mejor corte: el taller ya recibe bien, y todavía le devuelve cualquier archivo a cualquier cuenta.

## 5. Devolver, y qué queda sin resolver (35 min)

1. Escribí las tres pruebas que faltan:

   | Prueba | Qué comprueba |
   | --- | --- |
   | `test_ajena` | Alma sube una foto. Bruno la pide y recibe 403 o 404 |
   | `test_tipo` | Una foto de verdad que dice ser `text/html` vuelve como `image/png`, con `nosniff`, y se muestra |
   | `test_presupuesto` | El PDF vuelve entero y con `Content-Disposition` que empieza con `attachment` |

   Las cabeceras se leen con `respuesta.headers.get("X-Content-Type-Options")`. El PDF es `pdf()`, y el tipo declarado va al final: `tipo="application/pdf"`. Tienen que fallar las tres.
2. Arreglá `devolver`:
   - buscá la fila y después la reparación, con `reparacion_de(cuenta, fila["reparacion"])`. Si no hay una u otra, 404;
   - a `send_file` pasale `mimetype=fila["tipo"]`, que ahora lo decidió el servidor, y `as_attachment=fila["tipo"] not in IMAGENES`;
   - para que la descarga tenga un nombre útil, sumá `download_name=f"archivo-{numero}" + TERMINACION.get(fila["tipo"], "")`;
   - guardá la respuesta en una variable, agregale `respuesta.headers["X-Content-Type-Options"] = "nosniff"` y devolvela.
3. Corré `python pruebas.py`: tienen que pasar las diez. Después corré `python check.py`. Sube archivos nuevos a tu aplicación y al final **prueba tus pruebas**: le pone una falla por vez y mira si te enterás. Marca con `REVISAR` lo que falta. Tiene que terminar en «Todo coincide». `bash check.sh` hace lo mismo que `python3 check.py`.
4. Corré `python recorrer.py` y completá tu tabla con dos columnas: lo observado después del arreglo y **la regla que decidió**. La foto legítima tiene que seguir igual. En el navegador, `python mirar.py` muestra lo mismo: `presupuesto` se descarga e `igual-2` da 404, porque es de Bruno y ahí entraste como Alma.
5. `mezcla` pasó todas las reglas. Contestá: ¿qué miró la regla del tipo y qué no? ¿Qué podés afirmar de ese archivo? Elegí una capa de la lectura 3 que ayudaría y decí qué no garantiza.
6. El taller tiene archivos de **antes** del arreglo, en `publica/fotos` y con el tipo declarado. Escribí en tres pasos qué harías con ellos, sin perder las fotos legítimas.
7. **Optativo: deshacer un arreglo**, unos 5 minutos más. Sacá `.lower()` de `tipo_permitido`. Predecí si avisan tus pruebas y si avisa `check.py`. Corré las dos cosas, y volvé a ponerlo. ¿Qué prueba agregarías?

Sin instalar: escribí `devolver` en papel y compará con las **salidas F** y la segunda mitad de **D**.

**Para retomar:** guardá la tabla, `taller.py`, `pruebas.py` y la salida de `check.py`. Al terminar la clase, borrá la carpeta `trabajo`.

## 6. El archivo del coro (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un coro tiene una aplicación donde cada integrante guarda partituras y fotos. Las reglas son cuatro:

1. Entran solo PDF y JPG. La extensión y los primeros bytes tienen que coincidir.
2. Un archivo, y cualquier copia de él, es solo de quien lo subió.
3. Vuelve con el tipo que decidió el servidor y con `nosniff`. Las fotos se muestran; lo demás se descarga.
4. Un nombre que llega de afuera no puede sacar al programa de la carpeta prevista.

Las seis rutas piden haber entrado. `persona` es siempre la cuenta de la sesión:

| | Ruta | Qué hace |
| --- | --- | --- |
| A | Subir | Pasa la extensión a minúsculas y mira que sea `.pdf` o `.jpg`. Anota el tipo que le toca a esa extensión. Guarda con un nombre al azar en una carpeta privada |
| B | Portada | Las portadas son fotos JPG que puso el coro, no un integrante, y son para todos. Une `/coro/portadas` con el nombre que llega en la dirección y resuelve la ruta. Si el texto de la ruta empieza con `/coro/portadas`, manda ese archivo como `image/jpeg`, con `nosniff`. Si no, 404 |
| C | Ver | Busca el archivo por número y por `persona`; si no hay, 404. Manda el tipo anotado y `nosniff`. Muestra los JPG y descarga los PDF |
| D | Miniatura | Busca por número la copia chica de una foto y la manda como `image/jpeg`, con `nosniff` |
| E | Versión anterior | Busca por número y por `persona`; si no hay, 404. Manda el tipo que declaró el navegador al subirla, con `nosniff`, y la muestra |
| F | Borrar | Busca por número y por `persona`; si no hay, 404. Borra del disco la ruta anotada en esa fila, y después la fila |

Alguien del coro hizo una sola prueba: subió `nota.txt` y recibió 415. Escribió: «está comprobado que solo entran PDF y fotos».

Entregá:

- para cada ruta, si cumple las cuatro reglas; si no, cuál rompe y con qué archivo o pedido se nota;
- para cada una que no cumpla, el cambio más chico que la arregla;
- para A, una prueba: qué subís, qué dos cosas mirás y qué esperás, y otra que muestre que el uso legítimo sigue andando;
- qué demuestra la prueba que hizo esa persona y qué no;
- qué no podés saber con lo que hay en esta página.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son de una corrida real de este laboratorio en las pruebas automáticas del repositorio, el 26 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1. Las del navegador son de Chrome 158 y Firefox 161, que dieron lo mismo. No se miró en Safari, en Windows, en macOS ni en un teléfono.

**Salidas A.** `generar.py`:

```text
archivo      se manda como    dice ser            bytes  empieza con
foto         radio.png        image/png             136  '\x89PNG\r\n\x1a\n'
texto        notas.png        image/png              31  'Esto es '
puntos       ../logo.png      image/png             135  '\x89PNG\r\n\x1a\n'
pagina       frente.png       text/html             130  '<!doctyp'
igual-1      pantalla.png     image/png             136  '\x89PNG\r\n\x1a\n'
igual-2      pantalla.png     image/png             136  '\x89PNG\r\n\x1a\n'
grande       enorme.png       image/png         3001298  '\x89PNG\r\n\x1a\n'
presupuesto  presupuesto.pdf  application/pdf       329  '%PDF-1.4'
ajena        otra.png         image/png             133  '\x89PNG\r\n\x1a\n'
mezcla       tapa.png         image/png             180  '\x89PNG\r\n\x1a\n'
Quedaron en trabajo/archivos.
```

`\x89` es un byte escrito en hexadecimal. `foto` se abre y se ve. `texto` no se puede mostrar como imagen.

**Salidas B.** `rutas.py`:

```text
nombre                       cae en                           mismas letras  adentro
radio.png                    publica/fotos/radio.png          sí             sí
../logo.png                  publica/logo.png                 no             no
2026/../radio.png            publica/fotos/radio.png          sí             sí
../fotos-viejas/radio.png    publica/fotos-viejas/radio.png   sí             no
/otra/radio.png              fuera de la aplicación           no             no
....//logo.png               publica/fotos/..../logo.png      sí             sí

Borrando «../» una vez, en lugar de comprobar:
../logo.png                  publica/logo.png                 no             no
```

**Salidas C.** `recorrer.py sin_arreglo`:

```text
== Al subir
foto         Alma, reparación 1    201  nuevo publica/fotos/radio.png
texto        Alma, reparación 1    201  nuevo publica/fotos/notas.png
puntos       Alma, reparación 1    201  REEMPLAZA publica/logo.png
pagina       Alma, reparación 1    201  nuevo publica/fotos/frente.png
igual-1      Alma, reparación 1    201  nuevo publica/fotos/pantalla.png
igual-2      Bruno, reparación 2   201  REEMPLAZA publica/fotos/pantalla.png
grande       Alma, reparación 1    201  nuevo publica/fotos/enorme.png
presupuesto  Alma, reparación 1    201  nuevo publica/fotos/presupuesto.pdf
ajena        Alma, reparación 2    201  nuevo publica/fotos/otra.png
mezcla       Alma, reparación 1    201  nuevo publica/fotos/tapa.png
== Al devolver
foto         Alma   200 image/png, se muestra, sin nosniff, igual al enviado
foto         Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
texto        Alma   200 image/png, se muestra, sin nosniff, igual al enviado
texto        Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
puntos       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
puntos       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
pagina       Alma   200 text/html, se muestra, sin nosniff, igual al enviado
pagina       Bruno  200 text/html, se muestra, sin nosniff, igual al enviado
igual-1      Alma   200 image/png, se muestra, sin nosniff, NO es el que se envió
igual-1      Bruno  200 image/png, se muestra, sin nosniff, NO es el que se envió
igual-2      Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
igual-2      Alma   200 image/png, se muestra, sin nosniff, igual al enviado
grande       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
grande       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
presupuesto  Alma   200 application/pdf, se muestra, sin nosniff, igual al enviado
presupuesto  Bruno  200 application/pdf, se muestra, sin nosniff, igual al enviado
ajena        Alma   200 image/png, se muestra, sin nosniff, igual al enviado
ajena        Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
mezcla       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
mezcla       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
== Lo público, sin entrar
el logo del taller: CAMBIADO
/publico/fotos/radio.png, la foto de Alma: 200
```

**Salidas D.** Lo que mostró el navegador. Primera mitad, la copia sin arreglar:

```text
sin_arreglo  foto         image/png: se ve la imagen
sin_arreglo  texto        image/png: imagen rota
sin_arreglo  puntos       image/png: se ve la imagen
sin_arreglo  pagina       text/html: es una página y corrió su script
sin_arreglo  igual-1      image/png: se ve la imagen
sin_arreglo  igual-2      image/png: se ve la imagen
sin_arreglo  grande       image/png: se ve la imagen
sin_arreglo  presupuesto  application/pdf: no es una página
sin_arreglo  ajena        image/png: se ve la imagen
sin_arreglo  mezcla       image/png: se ve la imagen
```

«Se ve la imagen» en `igual-1` no quiere decir que sea la de Alma: mirá las salidas C. Segunda mitad, con el arreglo de la solución y la cuenta de Alma:

```text
taller       foto         image/png: se ve la imagen
taller       texto        no entró (415)
taller       puntos       image/png: se ve la imagen
taller       pagina       no entró (415)
taller       igual-1      image/png: se ve la imagen
taller       igual-2      text/html: es una página
taller       grande       no entró (413)
taller       presupuesto  no se abrió en la pestaña
taller       ajena        no entró (404)
taller       mezcla       image/png: se ve la imagen
```

`igual-2` es de Bruno: lo que se ve es la página del error 404. `presupuesto` no se abrió porque se descargó. Y el archivo `pagina`, mandado de ocho maneras:

```text
la página, text/html, sin nosniff: text/html: es una página y corrió su script
la página, text/html, con nosniff: text/html: es una página y corrió su script
la página, image/png, sin nosniff: image/png: imagen rota
la página, image/png, con nosniff: image/png: imagen rota
la página, text/plain, sin nosniff: text/plain: no es una página
la página, text/plain, con nosniff: text/plain: no es una página
la página, sin tipo, sin nosniff: text/html: es una página y corrió su script
la página, sin tipo, con nosniff: text/plain: no es una página
```

**Salidas E.** Las pruebas de la solución contra la aplicación sin arreglar. Quedan solo los renglones con el resultado, y donde había bytes de dos fotos dice «dos fotos distintas»:

```text
FAIL: test_ajena (__main__.Archivos.test_ajena)
AssertionError: 200 not found in (403, 404)
FAIL: test_cupo (__main__.Archivos.test_cupo)
AssertionError: 201 != 409
FAIL: test_grande (__main__.Archivos.test_grande)
AssertionError: 201 != 413
FAIL: test_iguales (__main__.Archivos.test_iguales)
AssertionError: dos fotos distintas
FAIL: test_permiso (__main__.Archivos.test_permiso)
AssertionError: 201 not found in (403, 404)
FAIL: test_presupuesto (__main__.Archivos.test_presupuesto)
AssertionError: False is not true
FAIL: test_puntos (__main__.Archivos.test_puntos)
AssertionError: dos fotos distintas
FAIL: test_texto (__main__.Archivos.test_texto)
AssertionError: 201 != 415
FAIL: test_tipo (__main__.Archivos.test_tipo)
AssertionError: 'text/html' != 'image/png'
Ran 10 tests in 0.175s
FAILED (failures=9)
```

**Salidas F.** `recorrer.py`, con el arreglo de la solución. «(al azar)» reemplaza un nombre distinto en cada corrida:

```text
== Al subir
foto         Alma, reparación 1    201  nuevo archivos/(al azar)
texto        Alma, reparación 1    415  no guarda nada
puntos       Alma, reparación 1    201  nuevo archivos/(al azar)
pagina       Alma, reparación 1    415  no guarda nada
igual-1      Alma, reparación 1    201  nuevo archivos/(al azar)
igual-2      Bruno, reparación 2   201  nuevo archivos/(al azar)
grande       Alma, reparación 1    413  no guarda nada
presupuesto  Alma, reparación 1    201  nuevo archivos/(al azar)
ajena        Alma, reparación 2    404  no guarda nada
mezcla       Alma, reparación 1    201  nuevo archivos/(al azar)
== Al devolver
foto         Alma   200 image/png, se muestra, con nosniff, igual al enviado
foto         Bruno  404
puntos       Alma   200 image/png, se muestra, con nosniff, igual al enviado
puntos       Bruno  404
igual-1      Alma   200 image/png, se muestra, con nosniff, igual al enviado
igual-1      Bruno  404
igual-2      Bruno  200 image/png, se muestra, con nosniff, igual al enviado
igual-2      Alma   404
presupuesto  Alma   200 application/pdf, se descarga, con nosniff, igual al enviado
presupuesto  Bruno  404
mezcla       Alma   200 image/png, se muestra, con nosniff, igual al enviado
mezcla       Bruno  404
== Lo público, sin entrar
el logo del taller: el de siempre
/publico/fotos/radio.png, la foto de Alma: 404
```

> **Fuente:** las lecturas de la parte 2 son «File Upload Protection», de [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), y «Validate the Resolved Path», de [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html), las dos de OWASP Cheat Sheets Series Team, con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cómo se recibe un archivo en Flask, de [Uploading Files](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/), que solo se enlaza. El laboratorio y los casos son propios.
