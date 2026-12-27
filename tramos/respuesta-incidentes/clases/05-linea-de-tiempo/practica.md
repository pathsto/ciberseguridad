# La madrugada de la cabina (175 min)

La práctica suma 175 minutos en ocho partes. Podés cortar al terminar cualquiera: todo queda guardado en `trabajo/`. El mejor lugar es después de la 4.

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí con qué leer la imagen** y anotalo. Ninguna de las dos formas pide ser root, y con esta imagen dan lo mismo, byte por byte: lo comparamos en un Debian 13, con Sleuth Kit 4.12.1.

- **Con `leer.py`**, que viene en el laboratorio. Hace falta Python 3.9 o posterior, y nada más.
- **Con Sleuth Kit**, el programa que se usa en el oficio, si ya lo tenés o querés sumarlo a tu máquina virtual. En Debian 13 está en el paquete `sleuthkit`. No hace falta para esta clase.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** En la Radio Comunitaria Totoral, la computadora `cabina` guarda la grilla que se lee al aire. La usan todos con una misma cuenta, `turno`. El 23 de junio de 2027, a la mañana, Lucía Ferreyra, que atiende al público, encontró un horario cambiado y lo corrigió. Iván Sosa, que se ocupa de los sistemas, apagó el equipo en orden y copió su disco. Marta Quiroga, que dirige la radio, pregunta qué pasó esa madrugada.

Iván te da la imagen, de 6 MB, y su hash. Nadie de la radio usó `cabina` esa noche.

## 1. Leer sobre las herramientas (20 min)

1. En [fls(1)](https://manpages.debian.org/trixie/sleuthkit/fls.1.en.html), en inglés, leé la descripción y las opciones `-m` y `-r`.
2. En [mactime(1)](https://manpages.debian.org/trixie/sleuthkit/mactime.1.en.html), en inglés, leé la descripción y las opciones `-b`, `-d`, `-y` y `-z`.
3. En [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.dealing-with-compromised-machine.html), en español, leé los §§14.7.5 y 14.7.6. El ejemplo es un ataque real **de 2004**: los programas que nombra son viejos, y la manera de razonar sirve igual. No busques esos archivos ni esas direcciones.
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Para qué sirve la salida de `fls -m`?
   - ¿Qué hace `-y` en `mactime`, y qué dice el manual de usarla junto con `-z`?
   - ¿Qué cinco lugares propone mirar el manual de Debian?
   - ¿Con qué dice que suele coincidir la creación de los primeros archivos sospechosos?

Si una página no abre, seguí con las otras y anotá cuál faltó.

## 2. Recibir la imagen (10 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/05-linea-de-tiempo
   ```

2. Prepará los archivos:

   ```sh
   python3 preparar.py
   ```

   Crea `trabajo/`, con la imagen y tres archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
3. Se trabaja sobre una copia. Calculá el hash, copiá y comprobá:

   ```sh
   sha256sum trabajo/original.img
   cat imagen/cabina.sha256
   cp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/copia.img
   ```

   Un **hash** es un número calculado con todo el contenido: si dos archivos dan el mismo, tienen lo mismo. Los tres tienen que coincidir. Sin `sha256sum`, usá `python3 preparar.py hash trabajo/original.img`.

## 3. Todas las fechas, en orden (30 min)

1. Sacá las cuatro fechas de cada archivo:

   ```sh
   python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
   ```

   Con Sleuth Kit, en lugar de eso:

   ```sh
   fls -r -m / trabajo/copia.img > trabajo/fechas.txt
   ```

   - `-r` entra en todas las carpetas.
   - `-m /` escribe las fechas para `mactime`, y pone `/` adelante de cada ruta.
   - `>` guarda la salida en un archivo.

   Hay un renglón por archivo, con las fechas en segundos desde 1970. Así no se leen.
2. Ordenalas:

   ```sh
   python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
   ```

   Con Sleuth Kit:

   ```sh
   mactime -d -y -z UTC -b trabajo/fechas.txt > trabajo/cronologia.csv
   ```

   - `-b` dice de qué archivo leer.
   - `-y` escribe las fechas como `2027-06-23T05:13:05Z`, en UTC.
   - `-z UTC` fija el huso. Con `-y` no cambia lo que se ve; se pone para que nada dependa del huso de tu computadora.
   - `-d` separa las columnas con comas y repite la hora en cada renglón. Sin `-d`, si varios renglones tienen la misma hora, la muestra solo en el primero.
   - En Debian 13, `mactime` puede mostrar dos avisos que empiezan con `Old package separator`. No son errores: la salida se guarda igual.
3. Abrí `trabajo/cronologia.csv` con un editor de texto. Las columnas que vas a usar son la fecha, `Type`, con las letras `macb`; `Meta`, con el número de inodo, el que usa el disco para identificar cada archivo, y `File Name`, con la ruta.
4. **Predecí:** ¿en qué minuto cambiaron más archivos? ¿Va a ser el momento del problema? Después contá los renglones de cada minuto:

   ```sh
   cut -c1-16 trabajo/cronologia.csv | sort | uniq -c | sort -rn | head -n 4
   ```

   `cut -c1-16` deja la fecha hasta el minuto; `sort | uniq -c` cuenta cuántas hay de cada una, y `sort -rn | head -n 4` muestra las cuatro mayores.
5. Mirá el primer renglón de datos. Buscá todos los de ese mismo archivo:

   ```sh
   grep actualizar.sh trabajo/cronologia.csv
   ```

   Anotá qué letra tiene cada fecha y qué dos fechas no pueden contar la misma historia.

## 4. Lo que dicen los registros (25 min)

1. Buscá en `cronologia.csv` el inodo de `/var/log/auth.log`, que guarda los ingresos. Sacalo con ese número en lugar de `INODO`:

   ```text
   python3 leer.py icat trabajo/copia.img INODO > trabajo/auth.log
   ```

   Con Sleuth Kit:

   ```text
   icat trabajo/copia.img INODO > trabajo/auth.log
   ```

2. Sacá igual, cada uno con su inodo y su nombre:

   | En la imagen | Qué es |
   | --- | --- |
   | `/var/log/dpkg.log` | Los paquetes que se instalaron o actualizaron |
   | `/var/log/cron.log` | Las tareas programadas que se cambiaron o corrieron |
   | `/home/turno/.bash_history` | Los comandos escritos con la cuenta `turno` |
   | `/home/turno/notas/cambios.txt` | Las notas de quien edita la grilla |
   | `/var/spool/cron/crontabs/turno` | Las tareas programadas de `turno` |

3. Mirá las horas de cada archivo. ¿Cuáles dicen su huso? ¿Cuáles no dicen ninguno? ¿Cuál no tiene horas?
4. ¿Con qué huso está escrito `dpkg.log`? Encontrá en la imagen dos pistas: una está en `/etc`, y la otra sale de comparar ese registro con las fechas de los 180 archivos.
5. Pasá a UTC la hora en que empezó la actualización de `iconos-cabina`, y comprobá que cierre con `cronologia.csv`.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 5. Diez renglones (30 min)

Completá `trabajo/linea.csv` con un editor de texto. Son **diez** renglones, del más viejo al más nuevo:

| Columna | Qué va |
| --- | --- |
| `hora` | En UTC, como `2027-03-02T13:05:00Z`. Si la fuente no la dice, `sin hora` o `entre … y …`, con las dos horas en UTC. Esos van donde creas que ocurrieron |
| `hecho` | Qué pasó, sin interpretar |
| `fuente` | La ruta del archivo de la imagen, como `/var/log/auth.log`. Para las fechas de un archivo, `fechas` |
| `cita` | Un pedazo del renglón, copiado igual y que se pueda buscar. Para una fecha, la ruta del archivo |
| `se_deduce` | Qué concluís, con «pudo» si no es seguro |
| `falta` | Qué no dice esta fuente |

Un texto con comas va entre comillas dobles. Tiene que haber al menos un renglón de cada uno de los tres registros, uno del historial y tres de `fechas`. Elegí lo que cambia la respuesta a Marta, no lo que más se repite.

**Predecí** qué va a decir el verificador, y comprobá:

```sh
python3 revisar.py linea
```

Busca cada cita en la imagen, compara la hora con la del renglón citado y mira el orden. `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito. No juzga lo que deducís.

## 6. El archivo que nadie reconoce (15 min)

En la radio nadie sabe qué es uno de los archivos que aparecieron esa madrugada. Vas a dejarlo listo para quien lo estudie.

1. Elegí cuál es, y anotá su inodo.
2. Sacalo con `icat`, igual que los registros, y guardalo como `trabajo/sospechoso.txt`. No le des permiso de ejecución ni le hagas doble clic.
3. Calculá su hash **antes** de abrirlo. Después abrilo **solo como texto**, con `cat` o un editor:

   ```sh
   sha256sum trabajo/sospechoso.txt
   cat trabajo/sospechoso.txt
   ```

   Es un texto inofensivo, que ocupa el lugar de un programa ajeno. Uno de verdad se trata igual.
4. Completá `trabajo/ficha.txt`. En `por_que` va qué lo hace sospechoso, y en `no_se_sabe`, lo que todavía no podés afirmar. Comprobá:

   ```sh
   python3 revisar.py archivo
   ```

## 7. Cinco preguntas, y cómo se armó la imagen (30 min)

1. Contestá en `trabajo/preguntas.txt`. En `renglones` van los números de tu `linea.csv` en los que te apoyás. **Una de las cinco no se puede contestar con este disco:** en esa, `se_puede` va en `no`, y en `haria_falta`, qué otra fuente ayudaría.
2. Revisá todo junto. El hash de la imagen tiene que ser el del comienzo:

   ```sh
   python3 revisar.py
   ```

   **Hasta acá, no abras `armar.py`.**
3. Ahora sí, abrilo. La primera mitad, `escena()`, es la lista de archivos con sus fechas. La segunda, `construir()`, tiene dos pasos. Vas a hacerlos a mano con un solo archivo. Hace falta Linux; si no lo tenés, leé `ejemplo/armar.txt`.

   ```sh
   mkdir trabajo/carpeta
   echo hola > trabajo/carpeta/nota.txt
   touch -d "2025-03-10 12:00 UTC" trabajo/carpeta/nota.txt
   /usr/sbin/mke2fs -q -t ext4 -d trabajo/carpeta trabajo/chica.img 8M
   python3 leer.py fls trabajo/chica.img | grep nota
   ```

   `touch -d` cambia la fecha de contenido. `mke2fs -d` crea una imagen ext4 con lo que hay en una carpeta, sin ser root. Las cuatro fechas salen en este orden: acceso, contenido, metadatos y creación.

   **Predecí** antes del último renglón: ¿cuáles van a ser de 2025?
4. Cambiá la de metadatos adentro de la imagen, y volvé a mirar:

   ```sh
   date -u -d "2025-03-10 12:00" +%s
   /usr/sbin/debugfs -w -R "set_inode_field /nota.txt ctime @1741608000" trabajo/chica.img
   python3 leer.py fls trabajo/chica.img | grep nota
   ```

   `date +%s` da los segundos desde 1970 de esa hora. `debugfs` abre la imagen, `-w` le permite escribir y `set_inode_field` cambia un dato de un archivo. `@` avisa que el número son segundos.
5. Contestá: ¿por qué no alcanza con `touch`? ¿Qué te dice esto sobre confiar en la fecha de metadatos de un disco que otra persona pudo escribir?

En el proyecto vas a copiar `armar.py` y a cambiar su escena.

## 8. Otra madrugada (15 min)

En papel y **sin ayuda**. Caso ficticio.

En una cooperativa de tejido, la computadora de los pedidos está en Lima, cinco horas detrás de UTC. Hay una imagen de su disco, bien copiada. La lista de precios que recibieron las clientas el 14 de abril está mal, y quieren saber qué pasó. Esto es todo lo que se encontró:

```text
auth.log       2027-04-14T01:58:20-05:00 pedidos sshd-session[901]: Accepted password for ventas from 198.51.100.7
auth.log       2027-04-14T02:20:44-05:00 pedidos sshd-session[901]: session closed for user ventas
dpkg.log       2027-04-14 02:05:10 upgrade fuentes-letra:all 1.0 1.1
cronologia     2027-04-14T07:05:12Z  .acb  /usr/share/fuentes-letra/tejido.ttf   (y 95 archivos más de esa carpeta)
cronologia     2027-04-13T22:10:00Z  m...  /home/ventas/precios.csv
cronologia     2027-04-14T07:11:37Z  ..c.  /home/ventas/precios.csv
.bash_history  mv precios-nuevos.csv precios.csv
```

Escribí la línea de tiempo en UTC, y qué le contestás a la cooperativa. Decí qué no se puede saber con esto.

Guardá tu respuesta antes de abrir la solución.
