# El disquete de la sala (130 min)

La práctica suma 130 minutos en siete partes. Podés cortar al terminar cualquiera: todo queda guardado en `trabajo/`. El mejor lugar es después de la 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí con qué leer la imagen** y anotalo. Ninguna de las dos formas pide ser root.

- **Con `leer.py`**, que viene en el laboratorio. Hace falta Python 3.9 o posterior, y nada más.
- **Con Sleuth Kit**, el programa que se usa en el oficio, si ya lo tenés o querés sumarlo a tu máquina virtual. En Debian 13 está en el paquete `sleuthkit`. No hace falta para esta clase.

`leer.py` está escrito siguiendo el código de Sleuth Kit 4.12.1. La prueba automática del laboratorio corre los dos y exige que den lo mismo.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** En la Radio Comunitaria Totoral, la sala de grabación tiene un equipo viejo que guarda sus textos en disquetes. El 9 de septiembre de 2027, Lucía Ferreyra, que atiende al público, busca ahí la lista de socios y no la encuentra. Iván Sosa, que se ocupa de los sistemas, traba el disquete para que no se pueda escribir, copia el disco entero y calcula su hash. Marta Quiroga, que dirige la radio, quiere saber cuatro cosas: qué había, qué se puede recuperar, quién lo borró y si alguien leyó la lista.

Iván te da la imagen. Es un archivo de 1.474.560 bytes con lo mismo que el disquete.

## 1. Tres textos (20 min)

1. En la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, en inglés, leé los §§4.1.2 y 4.1.3, en las páginas 4-3 a 4-5. El número está al pie de cada página. De la lista de sistemas de archivos, alcanza con FAT12.
2. En [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry), de Wikipedia, en inglés, buscá la tabla de «Directory entry». Puede aparecer plegada: se abre con «show». Leé las filas `0x00`, `0x08`, `0x1A` y `0x1C`. Son los bytes 0, 8, 26 y 28.
3. En [Tabla de asignación de archivos](https://es.wikipedia.org/wiki/Tabla_de_asignaci%C3%B3n_de_archivos), de Wikipedia, en español, leé «Estructura» y «El directorio raíz».
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según el §4.1.3, ¿qué se marca como borrado? ¿Qué puede hacer el sistema con ese espacio, y cuándo?
   - En el ejemplo del §4.1.3, un archivo de 7 KB ocupa 32 KB. ¿Qué puede haber en los otros 25?
   - Según la tabla de Wikipedia, ¿qué quiere decir `0xE5` en el primer byte? ¿Qué tiene que hacer un programa que recupera archivos con ese byte?
   - Según el artículo en español, ¿qué número lleva en la tabla un cluster libre?

Si una página no abre, seguí con las otras y anotá cuál faltó.

## 2. Recibir la imagen (10 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/09-archivo-borrado
   ```

2. Prepará los archivos:

   ```sh
   python3 preparar.py
   ```

   Un programa arma la imagen y la deja en `trabajo/`, con los archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
3. Calculá el hash, copiá y comprobá. Los tres tienen que coincidir:

   ```sh
   sha256sum trabajo/original.img
   cat disquete.sha256
   cp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/copia.img
   ```

   Sin `sha256sum`, usá `python3 preparar.py hash trabajo/original.img`. De acá en adelante se trabaja con `copia.img`.

## 3. Treinta y dos bytes a mano (25 min)

1. En este disquete, el directorio empieza en el byte 9728. Mirá las cinco primeras entradas, de 32 bytes cada una:

   ```sh
   xxd -s 9728 -l 160 trabajo/copia.img
   ```

   `-s` dice desde qué byte, y `-l`, cuántos. Si no tenés `xxd`, esto muestra lo mismo:

   ```sh
   python3 leer.py xxd trabajo/copia.img 9728 160
   ```

   Son diez renglones: dos por entrada.
2. ¿Cuáles están borradas? Sleuth Kit numera las entradas, y la primera es la **3**. Las borradas son la 4, la 5 y la 6.
3. Para cada borrada, buscá en papel el nombre, el primer cluster y el tamaño, como en la primera lectura. Para pasar un número a decimal podés usar la terminal:

   ```sh
   printf '%d\n' 0x04b0
   ```

   Ese es el tamaño de la rotisería: da 1200.
4. Abrí `trabajo/archivos.csv` con un editor de texto. Hay un renglón por entrada. Completá `nombre`, con `_` en lugar de la letra que falta, `tamano` y `primer_cluster`. Lo demás va después.
5. Comprobá:

   ```sh
   python3 revisar.py entradas
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito.
6. Mirá otra vez la entrada 5. Escribí tres nombres que podrían ser, cambiando la letra que falta. ¿Cuál es el correcto?

## 4. Predecir (20 min)

1. Listá los nombres. Compará con lo que leíste a mano:

   ```sh
   python3 leer.py fls trabajo/copia.img
   ```

   Con Sleuth Kit, en lugar de eso:

   ```sh
   fls trabajo/copia.img
   ```

   El asterisco marca los borrados. Los cuatro nombres con `$` los agrega Sleuth Kit: no son archivos del disquete.
2. Averiguá qué lugares ocupan los dos archivos a la vista, la entrada 3 y la 7:

   ```sh
   python3 leer.py istat trabajo/copia.img 3
   python3 leer.py istat trabajo/copia.img 7
   ```

   Con Sleuth Kit:

   ```sh
   istat -z UTC trabajo/copia.img 3
   istat -z UTC trabajo/copia.img 7
   ```

   - `Sectors` da sectores, no clusters. En este disquete cada cluster mide un sector, de 512 bytes, y el cluster 2 es el sector 33: **cluster = sector − 31**.
   - Al lado de las fechas dice `(UTC)` porque se lo pide `-z`. FAT guarda la hora del equipo y no anota el huso.
3. ¿Los clusters de la entrada 7 están seguidos? Anotá qué te dice eso sobre los borrados.
4. En `archivos.csv`, completá para cada borrada:
   - `clusters`: los que ocupaba si estaban seguidos, como `20-22`;
   - `ocupados`: cuáles de esos usa hoy un archivo a la vista, o `ninguno`;
   - `prediccion`: cuánto de su contenido va a volver. Va `completo`, `en parte` o `nada`.
5. Comprobá las cuentas. De la predicción, el programa mira solo que esté:

   ```sh
   python3 revisar.py prediccion
   ```

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 5. Sacar, comparar y recién después abrir (20 min)

1. Sacá las tres entradas:

   ```sh
   python3 leer.py icat trabajo/copia.img 4 > trabajo/recuperado-4.txt
   python3 leer.py icat trabajo/copia.img 5 > trabajo/recuperado-5.txt
   python3 leer.py icat trabajo/copia.img 6 > trabajo/recuperado-6.txt
   ```

   Con Sleuth Kit:

   ```sh
   icat trabajo/copia.img 4 > trabajo/recuperado-4.txt
   icat trabajo/copia.img 5 > trabajo/recuperado-5.txt
   icat trabajo/copia.img 6 > trabajo/recuperado-6.txt
   ```

2. **Predecí** cuánto mide cada uno, y miralo con `wc -c trabajo/recuperado-*.txt`. ¿Alguno mide lo mismo que dice su entrada sin estar completo?
3. Calculá los hashes y comparalos con `hashes-antes.csv`, los que guardó el programa antes de borrar:

   ```sh
   sha256sum trabajo/recuperado-4.txt trabajo/recuperado-5.txt trabajo/recuperado-6.txt
   cat trabajo/hashes-antes.csv
   ```

   En `archivos.csv`, completá `coincide` con `si` o `no`. Si una predicción no se cumplió, dejala como está y escribí qué no habías visto.
4. Comprobá:

   ```sh
   python3 revisar.py recuperados
   ```

5. Ahora sí, abrilos **solo como texto**, con `cat` o un editor, sin guardar cambios. No les des permiso de ejecución.
   - En el 4, buscá el lugar exacto donde deja de ser la lista de socios. ¿De qué archivo es lo que sigue?
   - En el 6, buscá de qué archivo a la vista es ese texto.
6. Pedí `istat` de la entrada 4, con el mismo comando de la parte 4. Pasá los sectores a clusters y comparalos con los que anotaste en `clusters`. ¿Por qué no son los mismos?

## 6. Lo que se le contesta a Marta (20 min)

1. En `trabajo/informe.txt`, escribí una frase o dos en cada campo:
   - `archivo_4`, `archivo_5` y `archivo_6`: qué se puede afirmar de cada uno, y en qué te apoyás. Decí por separado qué quedó del nombre, de los metadatos y del contenido;
   - `quien_los_borro`: qué dice el disquete, y qué otra fuente haría falta;
   - `leyeron_la_lista`: mirá la fecha `Accessed` de la entrada 4, y decí qué alcanza a mostrar y qué no.
2. En `trabajo/bitacora.csv`, la lista de lo que se supo y se hizo, anotá al menos tres entradas:
   - una `accion`: la copia, con su hash;
   - un `hecho`: qué coincidió y qué no;
   - una `pregunta`: lo que falta averiguar.

   Las columnas son `numero`, `hora_hecho` (cuándo pasó), `hora_anotado` (cuándo se escribió), `quien`, `tipo`, `que`, `motivo`, `evidencia` (dónde se puede comprobar) y `corrige` (el número de la entrada que corrige, si hay). Las horas van en UTC, así: `2027-09-09T14:00:00Z`. Sirven las de tu reloj o unas inventadas de ese día. Un texto con comas va entre comillas dobles.
3. Revisá todo junto. El hash de la imagen tiene que ser el del comienzo:

   ```sh
   python3 revisar.py
   ```

   El programa mira que el informe esté completo. No lee si tus frases afirman de más: eso lo comparás con la solución.
4. Ahora podés abrir `armar.py`, el programa que creó la imagen. Buscá cómo se llamaba la entrada 5, y si estaba entre tus tres nombres.

## 7. El taller de relojería (15 min)

En papel y **sin ayuda**. Caso ficticio.

En un taller de relojería, Ramiro encontró un disquete con menos archivos de los que recordaba. Los clusters miden 512 bytes. Hay dos archivos a la vista: `HORARIO.TXT`, en los clusters 2 a 4, y `TURNOS.TXT`, en el 20. Estas son las tres entradas borradas, y las fechas que muestra `istat`:

```text
00002620: e552 4543 494f 5320 5458 5420 0000 0050  .RECIOS TXT ...P
00002630: 635e 635e 0000 c053 635e 0800 6c07 0000  c^c^...Sc^..l...
00002640: e545 4449 444f 5320 5458 5420 0000 0058  .EDIDOS TXT ...X
00002650: 745e 745e 0000 0059 745e 0a00 a406 0000  t^t^...Yt^......
00002660: e54c 4945 4e54 4553 5458 5420 0000 0078  .LIENTESTXT ...x
00002670: 765e 765e 0000 007a 765e 1400 d007 0000  v^v^...zv^......
```

| Entrada | Creado | Última escritura |
| --- | --- | --- |
| 4 | 3 de marzo de 2027, 10:00 | 3 de marzo de 2027, 10:30 |
| 5 | 20 de marzo de 2027, 11:00 | 20 de marzo de 2027, 11:08 |
| 6 | 22 de marzo de 2027, 15:00 | 22 de marzo de 2027, 15:16 |

Nadie guardó hashes ni copias.

1. Sacá el nombre, el tamaño y el primer cluster de las tres. ¿Qué clusters ocupaba cada una, si estaban seguidos?
2. Alguien dice: «Los clusters de la 4 están todos libres, así que está completa». ¿Qué le contestás?
3. De la 5, ¿qué se puede afirmar? ¿Qué te falta para decir que está completa?
4. `icat` devuelve 512 bytes de la entrada 6. ¿De quién son? ¿Quiere decir que no queda nada más de ese archivo? ¿Dónde mirarías?
5. Ramiro pregunta quién borró la lista de clientes y si la copiaron. Escribí tu respuesta.

Guardá tu respuesta antes de abrir la solución.
