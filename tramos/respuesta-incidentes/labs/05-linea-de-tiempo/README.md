# La línea de tiempo de un equipo

Caso ficticio. En la Radio Comunitaria Totoral, alguien usó la computadora `cabina` una madrugada. Acá está la imagen de su disco. Se sacan las fechas de los archivos, se suman tres registros y se arma un relato de diez renglones, cada uno con su fuente.

Hace falta Python 3.9 o posterior. **No hace falta** una máquina virtual, ser root ni instalar nada: `leer.py` lee la imagen sin montarla. Quien ya tenga Sleuth Kit puede usar `fls`, `mactime` e `icat`. La demostración del final de la práctica pide Linux, y si no, hay una corrida guardada.

Ocupa unos 20 MB. No usa la red.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `imagen/` | La imagen, comprimida, y su hash. |
| `preparar.py` | Crea `trabajo/`, con la imagen y tres archivos para completar. |
| `leer.py` | Lee la imagen: `fls` saca las fechas, `mactime` las ordena e `icat` saca un archivo. |
| `revisar.py` | Revisa los diez renglones, la ficha, las respuestas y el hash. |
| `comun.py` | Cómo se lee cada archivo. |
| `armar.py` | Arma la imagen. **Cuenta la historia completa:** abrilo recién en la parte 7. |
| `ejemplo/` | Salidas guardadas de corridas reales. Tienen las respuestas de las partes 3 y 4: miralas después de probar. |

`probar.py`, `probar.sh` y `prueba-debian/` son para quien mantiene la clase.

## Qué tiene la imagen

Es un ext4 de 6 MB, con unos 200 archivos: la grilla de la radio, notas, tres registros, un paquete de íconos y algunos archivos de configuración. Todo es inventado, y nada de lo que hay adentro es un programa. No tiene un sistema completo: solo lo necesario para la clase. El caso pasa en junio de 2027.

## Usarlo

```sh
python3 preparar.py
cp trabajo/original.img trabajo/copia.img
python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
python3 leer.py icat trabajo/copia.img INODO > trabajo/ARCHIVO
python3 revisar.py linea
python3 revisar.py archivo
python3 revisar.py preguntas
python3 revisar.py
```

`INODO` es el número de la columna `Meta` de `cronologia.csv`. `python3 preparar.py hash ARCHIVO` calcula un SHA-256 si no tenés `sha256sum`. Con `python3 preparar.py en`, los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`.

## Qué revisa `revisar.py`

- **`linea`:** que haya diez renglones completos, en orden y en UTC. Busca cada cita en la imagen y compara la hora con la de ese renglón, o con una de las cuatro fechas del archivo citado. También pide un renglón de cada registro, uno del historial y tres de `fechas`.
- **`archivo`:** que el inodo, el hash y el archivo que sacaste sean los de la imagen, y que no se pueda ejecutar.
- **`preguntas`:** que las cinco estén completas y que una diga que no se puede contestar. No dice si acertaste.
- **`imagen`:** que el original y la copia tengan el hash del comienzo.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. Lo que deducís lo comparás vos con la solución.

## Las corridas de ejemplo

- **`ejemplo/sleuthkit.txt`** es una corrida real de los comandos de la práctica, del 27 de diciembre de 2026, con Sleuth Kit 4.12.1 en un contenedor Debian 13. Debajo de cada comando está lo que quedó en su archivo. Los dos avisos que empiezan con `Old package separator` los muestra `mactime` en la terminal, y no son errores. `leer.py` da lo mismo que esa corrida.
- **`ejemplo/armar.txt`** es la demostración de la parte 7, del mismo día, en un Ubuntu 26.04 con una cuenta común.

## Si algo falla

- **«Ya existe trabajo/»**: para empezar otra vez, cambiale el nombre a esa carpeta.
- **«No pude leer»**: `leer.py` no encontró una imagen ext4 en ese archivo, o no existe ese inodo. Fijate que sea `trabajo/copia.img` y que el número sea el de la columna `Meta`.
- **«Permission denied» al escribir en `original.img`**: está protegida a propósito. Trabajá sobre `copia.img`.
- **«copia.img cambió»**: algo escribió en ella. Anotá qué corriste, borrala y copiala otra vez.
- **«copiaste la hora local como si fuera UTC»**: esa fuente está en la hora de Buenos Aires. Sumale tres horas.
- **«no encontré esa cita»**: copiá un pedazo de un solo renglón, sin cambiarle nada. Con `…` podés saltear una parte del medio.
- **Un renglón tiene ocho columnas**: hay una coma suelta en un texto. Ponelo entre comillas dobles. Si adentro ya hay comillas, van dos seguidas: `""`.
- **`/usr/sbin/mke2fs` o `debugfs` no existe**: no estás en Linux o falta el paquete `e2fsprogs`. Leé `ejemplo/armar.txt`.
- **En Windows, `>` guarda mal los acentos o aparecen símbolos raros**: puede pasar con algunas versiones de PowerShell. Usá la terminal de una máquina virtual con Linux. No probamos la práctica en Windows.

Al terminar podés borrar `trabajo/`.

## Mantenimiento

`bash probar.sh` corre con un usuario común, sin `sudo`, en menos de un minuto. Vuelve a armar la imagen, compara los archivos y las fechas con la publicada, prueba entregas válidas distintas y rechaza las que tienen errores previsibles. También compara `leer.py` con `ejemplo/sleuthkit.txt`.

En el CI, además, corre los comandos publicados de Sleuth Kit en un contenedor Debian 13, muestra la salida completa y exige que `leer.py` dé lo mismo, byte por byte.

`python3 armar.py SALIDA.img` arma la imagen. Con e2fsprogs 1.47.2, el de Debian 13, da el hash publicado. Con otra versión puede dar otro, con los mismos archivos y fechas: pasa en el Ubuntu 24.04 del CI. La práctica no se probó de punta a punta en una máquina virtual con Debian 13, ni en Windows o macOS.
