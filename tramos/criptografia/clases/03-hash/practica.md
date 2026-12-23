# Contar intentos y engañar a tu propio control

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los archivos son inventados y quedan en tu máquina. Nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Mirar una huella y leer dos fuentes (30 min)

1. Conseguí el laboratorio. Si tenés `git`, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` lo trae. Si no, en esa misma página, **Code** y **Download ZIP**, y descomprimilo.
2. Abrí una **terminal**: la ventana donde se escriben comandos. En macOS es la aplicación Terminal. Entrá a la carpeta del laboratorio con `cd`, que cambia de carpeta. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`:

   ```sh
   cd ciberseguridad/tramos/criptografia/labs/03-hash
   python3 --version
   bash preparar.sh
   ls trabajo/publicado
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `bash preparar.sh` crea la carpeta `trabajo/`, con las plantillas del taller. `ls` muestra lo que hay adentro.
3. Abrí `huella.py` con un editor de texto y leelo. Son pocas líneas y tienen cinco cosas que quizá no viste:
   - El texto entre comillas triples del principio es la ayuda. El programa la muestra si no le das ningún archivo.
   - `import hashlib` trae funciones que ya vienen con Python, listas para usar.
   - `sys.argv` es la lista de lo que escribiste en la terminal después de `python3`.
   - `open(nombre, "rb")` abre un archivo para leer sus **bytes**, los números de 0 a 255 que están guardados en el disco. SHA-256 trabaja con bytes, no con letras.
   - `entera[:6]` se queda con los primeros 6 caracteres de un string.
4. **La predicción.** ¿Cuántos caracteres va a tener la huella entera de cada plantilla? ¿Se van a parecer las de dos plantillas que se parecen? Comprobalo:

   ```sh
   python3 huella.py trabajo/publicado/borde.csv trabajo/publicado/escalera.csv trabajo/publicado/roseton.csv
   cat trabajo/publicado/HUELLAS.txt
   ```

   `cat` muestra el contenido de un archivo. ¿Coinciden las huellas del programa con las de la lista del taller?
5. Leé en inglés la [SP 800-175B del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf): el §3.1 hasta el final de los pasos de «Hash Verification», y el §4.2.1, que es un solo párrafo. El primero dice que, si las dos huellas coinciden, se puede suponer que los datos no cambiaron. El segundo dice que un hash solo no da garantía frente a un adversario. Escribí en una frase **qué condición** hace que los dos tengan razón.
6. Leé en inglés el [§2 del RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html#section-2), desde el título hasta el final del §2.2. Podés saltear las referencias entre corchetes. Anotá para qué dice que MD5 ya no se acepta, y qué número da para la otra tarea.

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tu frase del punto 5 y los dos datos del 6.

## 2. Dos predicciones (15 min)

Con la huella recortada a 6 dígitos, escribí **antes de correr nada**:

1. Cuántos intentos esperás, en promedio, para encontrar **dos textos cualesquiera** que coincidan. Mostrá la cuenta.
2. Cuántos esperás para encontrar **uno que coincida con otro ya dado**. Mostrá la cuenta.
3. Cuántas veces más grande es el segundo número.
4. Si repetís la primera búsqueda 20 veces, ¿van a dar todas un número parecido? Escribí el menor y el mayor que esperás ver.
5. ¿Cuánto creés que va a tardar cada búsqueda en tu máquina: menos de un segundo, segundos, minutos u horas?

No corrijas estas respuestas después: anotá al lado lo que dio.

**Para retomar:** guardá las cinco predicciones.

## 3. Contar (40 min)

1. Abrí `intentos.py` y leé `recortada` y `buscar_par`. El resto del programa mide el tiempo y muestra los resultados: no hace falta entenderlo. Cuatro cosas nuevas:
   - `while True` repite sin fin: de ese bucle se sale con `return`.
   - `texto.encode()` convierte un texto en bytes.
   - `f"Plantilla de prueba {ronda}-{intentos}"` arma un string con el valor de esas variables adentro.
   - `return intentos, vistas[huella], texto` devuelve tres resultados juntos.

   Contestá: ¿qué guarda `vistas`?, ¿con cuántos textos se compara el intento número 100?
2. Corré las 20 rondas y compará el promedio y los extremos con tus predicciones:

   ```sh
   python3 intentos.py pares
   ```

3. La pareja de la ronda 1 quedó guardada en dos archivos. **Predecí** qué va a coincidir y qué no, y miralo:

   ```sh
   python3 huella.py trabajo/par-a.txt trabajo/par-b.txt
   ```

4. Ahora la otra tarea. En `intentos.py`, `buscar_dado` está sin hacer. Completala en lugar de `return None`: tiene que probar textos como los de `buscar_par`, comparar cada huella recortada con la de `DADO` y devolver cuántos intentos hizo y el texto que encontró. Antes de escribir, decidí: ¿hace falta un diccionario?
5. Correla. Primero mide cuántos textos por segundo prueba tu máquina. Con ese número y tu predicción, calculá cuánto debería tardar. Puede ser menos de un minuto o varios:

   ```sh
   python3 intentos.py dado
   ```

   Si a los 15 minutos de intentarlo tu función no anda, usá la que viene resuelta con `python3 intentos.py dado 2 resuelto`, abrí `resuelto.py` y anotá qué te faltaba. El resultado de la ronda 2 tiene que ser el mismo con las dos. Si lleva más de 10 minutos y querés cortarla, Ctrl-C la frena y muestra `KeyboardInterrupt`; probá con la ronda 1: `python3 intentos.py dado 1`.
6. Una corrida sola dice poco. Corré otra ronda, por ejemplo `python3 intentos.py dado 6`, y después compará con esta tabla. Es de 40 rondas que corrimos al escribir la clase, de la 1 a la 40:

   | | Intentos para igualar la plantilla dada |
   | --- | --- |
   | La que menos pidió | 175.771 |
   | La del medio (la mitad pidió menos) | 10.497.109 |
   | Promedio | 16.450.712 |
   | La que más pidió | 91.080.690 |

   ¿Se parece el promedio a tu cuenta? ¿Por qué más de la mitad de las rondas queda por debajo del promedio?
7. Decidí con tus números: el taller quiere dictar por teléfono solo los primeros 6 dígitos de cada huella, para que se detecte un cambio hecho a propósito. ¿Qué le contestás?

Sin Linux ni macOS: **salidas B**. Escribí igual la función en papel.

**Para retomar:** guardá los conteos junto a tus predicciones. Podés borrar los archivos que empiezan con `par-`, `dado` y `otro`.

## 4. Cambiar el archivo y la lista (30 min)

Ahora hacés dos papeles: el del taller y el de alguien que consiguió la contraseña de la carpeta. Los archivos son tuyos y de prueba.

En macOS, si `sha256sum` no existe, usá `shasum -a 256` en su lugar en todos los comandos. Antes de cada control, escribí qué va a decir de cada archivo.

1. **El lunes.** Entrá a la carpeta publicada, corré el control y guardá una copia de la lista en `cuaderno/`. Esa copia representa la que un taller anotó el lunes en su cuaderno, y nadie más la toca. `cp` copia un archivo, y `..` es la carpeta de arriba:

   ```sh
   cd trabajo/publicado
   sha256sum -c HUELLAS.txt
   cp HUELLAS.txt ../cuaderno/lunes.txt
   ```

2. **El martes.** Alguien entra y agrega una pieza falsa. `>>` suma un renglón al final del archivo:

   ```sh
   printf '4,rojo,41,81\n' >> roseton.csv
   sha256sum -c HUELLAS.txt
   ```

3. **Un minuto después** rehace la lista. Con un solo `>`, el archivo se escribe de nuevo desde cero:

   ```sh
   sha256sum borde.csv escalera.csv roseton.csv > HUELLAS.txt
   sha256sum -c HUELLAS.txt
   ```

   ¿Qué tuvo que saber esa persona para hacerlo? ¿Necesitó algún secreto además de entrar a la carpeta?
4. **El miércoles.** Compará lo mismo con el cuaderno del lunes:

   ```sh
   sha256sum -c ../cuaderno/lunes.txt
   ```

5. **Otro taller**, más confiado, recién el miércoles anota las huellas en su cuaderno:

   ```sh
   cp HUELLAS.txt ../cuaderno/miercoles.txt
   sha256sum -c ../cuaderno/miercoles.txt
   ```

   Los dos cuadernos están igual de bien guardados. ¿Por qué uno avisa y el otro no?
6. **Decidí dónde va la lista del taller.** Hacé una tabla con tres lugares posibles, y para cada uno: quién puede escribir ahí, quién actualiza la lista cuando una plantilla cambia de verdad y en qué caso fallaría. Elegí uno.
7. Volvé a la carpeta del laboratorio con `cd ../..`.

Sin Linux ni macOS: **salidas C**.

**Para retomar:** guardá las cinco salidas con sus predicciones y tu tabla.

## 5. Seis situaciones (20 min)

1. `trabajo/situaciones.txt` tiene seis situaciones del mismo taller. Miralas con `cat trabajo/situaciones.txt`. Sin Linux ni macOS, usá la **ronda 3**, en las salidas guardadas.
2. En cada una, alguien corre el control con la lista que dice el texto. Escribí en `trabajo/respuestas.txt` una línea por situación, con la letra y una de estas palabras:
   - `avisa`: al menos un archivo da `FAILED`.
   - `alcance`: da todo `OK`, porque quien hizo el cambio también escribió la lista que se usa.
   - `tarde`: da todo `OK`, y quien hizo el cambio no escribió la lista que se usa. Otra persona o un programa la calculó cuando el archivo ya estaba cambiado.

   Abrí el archivo con tu editor, o en la terminal con `nano trabajo/respuestas.txt`: Ctrl-O y Enter guardan, Ctrl-X sale.
3. **Antes de comprobar**, anotá cuál te da más dudas y por qué. Corré `bash check.sh`. Dice qué revisar, no la respuesta.

El programa hace en memoria lo que cuenta cada situación y corre el control: no compara con una lista de respuestas escritas.

**Para retomar:** guardá tus líneas y el número de ronda, que está en `trabajo/numero.txt`.

## 6. Los relojes de torre (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Una asociación cuida tres relojes de torre. Cada uno se ajusta con un archivo que se baja de una carpeta del servidor. Ruth aprueba los ajustes. Hoy es 10 de marzo, y Iván tiene que cargar los tres archivos en los relojes. La tabla resume los datos del caso, escritos para la clase; no son salidas de un programa.

| | Dato |
| --- | --- |
| A | La carpeta `ajustes/` tiene `norte.cfg`, `sur.cfg`, `puerto.cfg` y `HUELLAS.txt`. La cuenta `publicar` puede escribir en todo el servidor. La usan Ruth y un agente que ordena archivos. |
| B | El 3 de marzo Ruth aprobó los tres archivos y mandó las tres huellas enteras en una carta impresa. Iván la tiene en su cajón. |
| C | El 10 de marzo, `sha256sum -c HUELLAS.txt`, corrido en la carpeta, da tres `OK`. |
| D | El 10 de marzo, las huellas de `norte.cfg` y `puerto.cfg` coinciden con la carta. La de `sur.cfg`, no. |
| E | El registro del agente dice: «6 de marzo: ordené `ajustes/` y regeneré `HUELLAS.txt`». No dice si cambió algún contenido. |

Este es el informe de Iván:

1. «Los tres archivos son los que aprobó Ruth, porque el control de la carpeta da tres `OK`.»
2. «`norte.cfg` y `puerto.cfg` tienen hoy el mismo contenido que Ruth aprobó el 3 de marzo.»
3. «El agente cambió `sur.cfg`.»
4. «Para que no vuelva a pasar, movamos `HUELLAS.txt` a otra carpeta del mismo servidor.»
5. «La carta es incómoda: que la próxima traiga solo los primeros 6 dígitos de cada huella.»

Entregá:

- un dictamen de cada punto: qué dato lo sostiene o lo contradice;
- qué archivos cargás hoy, cuál no, y qué le preguntás a Ruth y por qué medio;
- qué hacés según lo que conteste;
- dónde tendría que estar la referencia, quién la actualiza y cuándo;
- qué no se puede saber con esta evidencia.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3. Se sacaron los renglones que se repiten. Los conteos dan lo mismo en cualquier máquina; los tiempos, no.

**Salidas A.** `huella.py` con las tres plantillas. Las huellas de `HUELLAS.txt` son las mismas:

```text
994d26 994d26a91c822f94fb28280e3c2fabc961f59761f042d67c3505e549f99976b0 trabajo/publicado/borde.csv
d60a95 d60a95ea2d695d84fbe2a61a876d2265857e474d58349a4a862bc8c23920c940 trabajo/publicado/escalera.csv
06693f 06693fdb9263bae026dfe762927ec46263fba1781d2aa2b9b04d773d7abbb380 trabajo/publicado/roseton.csv
```

**Salidas B.** `intentos.py pares` y las huellas de la pareja de la ronda 1:

```text
ronda  1:   5991 intentos
ronda  2:   7102 intentos
ronda  3:   2862 intentos
ronda  4:   7482 intentos
ronda  5:   5469 intentos
ronda  6:   4126 intentos
ronda  7:  10367 intentos
ronda  8:   8767 intentos
ronda  9:   6209 intentos
ronda 10:   8627 intentos
ronda 11:   3707 intentos
ronda 12:   2045 intentos
ronda 13:   5836 intentos
ronda 14:   4196 intentos
ronda 15:   3914 intentos
ronda 16:   3154 intentos
ronda 17:   3497 intentos
ronda 18:   4420 intentos
ronda 19:   1757 intentos
ronda 20:   1959 intentos
promedio: 5074
b1a8a1 b1a8a1decdfd2891a145f7d5157f7054d67a2ba9f4bd71a7e06f45c0135fed0f trabajo/par-a.txt
b1a8a1 b1a8a11270e872120a1018d137013fd87c14d553ba793c9b94bdc806fb784bf7 trabajo/par-b.txt
```

`intentos.py dado`, con la función completa, en las rondas 2 y 1, y las huellas de los dos textos de la ronda 2:

```text
Esta máquina prueba unos 2110000 textos por segundo.
ronda 2: 11134070 intentos, 6 segundos
Quedaron en trabajo/dado.txt y trabajo/otro.txt
Esta máquina prueba unos 2200000 textos por segundo.
ronda 1: 857804 intentos, 0 segundos
Quedaron en trabajo/dado.txt y trabajo/otro.txt
734058 73405819ca9ca979c2a1d130bc771bd1b0a145f2f7bc3470ec56bfba734ac9a3 trabajo/dado.txt
734058 734058f8f3bee5d9b71ebf974c4a1504cea798e44a591305ffc86ba5729bc629 trabajo/otro.txt
```

**Salidas C.** Los cinco controles de la parte 4, en orden:

```text
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
$ sha256sum -c HUELLAS.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
$ sha256sum -c ../cuaderno/lunes.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
$ sha256sum -c ../cuaderno/miercoles.txt
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
```

**Ronda 3 de la parte 5:**

- **A.** La lista está en otra página, y quien cambia las plantillas no puede editarla. Todas las noches un programa del taller calcula las huellas de la carpeta y las publica ahí. El martes a la tarde alguien cambia una plantilla. El miércoles usás la lista de la página.
- **B.** Un agente ordena la carpeta y también puede editar la página donde está la lista. El martes, por una instrucción mal entendida, cambia una medida y actualiza la lista. El miércoles usás la lista de la página.
- **C.** La lista está en otra página, que se edita con la misma cuenta que la carpeta. El martes alguien entra con esa cuenta, cambia una plantilla y rehace la lista. El miércoles usás la lista de la otra página.
- **D.** La lista está en otra página, con una cuenta que solo tiene la encargada, y ella la actualiza a mano. El martes alguien entra con la cuenta de la carpeta y cambia una plantilla. El miércoles usás la lista de la página, que nadie tocó.
- **E.** El martes alguien cambia una plantilla en la carpeta. El miércoles bajás todo, calculás vos las huellas y las anotás en tu cuaderno, que nadie más toca. El jueves controlás tus archivos con el cuaderno.
- **F.** La lista está en otra página. El martes alguien consigue la cuenta de esa página, pero no la de la carpeta, y cambia un dígito de un renglón. Las plantillas siguen iguales. El miércoles usás la lista de la página.
