# Solución: la madrugada de la cabina

Tus frases y tu elección de renglones pueden ser otras. La imagen es la misma para todos, así que los inodos, las horas y los hashes tienen que coincidir. Las de las partes 3 y 6 salen de una corrida real de Sleuth Kit 4.12.1 en Debian 13, del 27 de diciembre de 2026, que está completa en `ejemplo/sleuthkit.txt`. Con `leer.py` dan lo mismo.

## 1. Leer sobre las herramientas

- **`fls -m`** escribe los nombres y las fechas en el formato que lee `mactime`, para armar una línea de tiempo.
- **`-y`** muestra las fechas en formato ISO 8601. El manual avisa que `-z` «Does not work with -y»: con `-y`, las horas salen siempre en UTC.
- **Los cinco lugares:** `.bash_history`; los archivos creados, cambiados o leídos hace poco; los programas que alguien instaló, mirados con `strings`; los registros de `/var/log/`, y lo que se pueda recuperar de lo borrado.
- **La creación de los primeros archivos sospechosos** suele coincidir con los registros que muestran la intrusión. Es lo que vas a hacer: comparar archivos y registros.

## 2. Recibir la imagen

Los tres hashes son el de `imagen/cabina.sha256`. Que coincidan dice que tu copia es igual a la imagen que te dieron. No dice que el equipo estuviera intacto antes.

## 3. Todas las fechas, en orden

```text
$ cut -c1-16 trabajo/cronologia.csv | sort | uniq -c | sort -rn | head -n 4
    184 2027-06-23T09:40
    180 2027-06-10T15:00
     22 2027-05-03T13:00
      6 2027-06-23T09:00
```

El minuto con más renglones es la actualización, cuatro horas después de lo que buscamos. Mucho movimiento no es lo mismo que mucha importancia. Los 180 renglones del 10 de junio son **los mismos archivos**: esa es la fecha de contenido que traía el paquete. Los seis de las 09:00 son lecturas de la grilla, un segundo después de un lanzamiento de `actualizar.sh`. Pudo leerlos esa tarea u otro programa: la fecha no dice cuál. También vale como renglón.

```text
$ grep actualizar.sh trabajo/cronologia.csv
2025-03-10T12:00:00Z,161,m...,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:20:31Z,161,...b,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:21:50Z,161,..c.,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
2027-06-23T05:30:01Z,161,.a..,r/rrwxr-xr-x,1000,1000,22,"/home/turno/.cache/actualizar.sh"
```

El contenido dice marzo de 2025 y la creación, junio de 2027. El archivo no estaba en este disco en 2025. Una copia que conserva fechas también deja eso; acá, el historial muestra otra cosa.

## 4. Lo que dicen los registros

- **Dicen su huso** `auth.log` y `cron.log`: cada hora termina en `-03:00`. **No lo dicen** `dpkg.log` ni `cambios.txt`. **No tiene horas** `.bash_history`; la lista de tareas tampoco dice cuándo se escribió.
- **Las dos pistas:** `/etc/localtime` apunta a `America/Argentina/Buenos_Aires`, tres horas detrás de UTC. Y `dpkg.log` dice 06:40:05 para lo mismo que las fechas de los archivos ponen a las 09:40:05Z.
- **La actualización** empezó a las 06:40:05 de la hora local: `2027-06-23T09:40:05Z`.

## 5. Diez renglones

Una entrega que pasa el verificador:

```csv
numero,hora,hecho,fuente,cita,se_deduce,falta
1,2027-06-23T05:12:40Z,Falla un ingreso a turno desde 203.0.113.45,/var/log/auth.log,Failed password for turno from 203.0.113.45 port 40112 ssh2,Es el primer rastro de esa madrugada en estas fuentes,Quién usaba esa dirección
2,2027-06-23T05:13:05Z,Entra con la contraseña de turno desde esa dirección,/var/log/auth.log,Accepted password for turno from 203.0.113.45,Por acá pudo empezar todo: nadie de la radio usó el equipo esa noche,De dónde sacó la contraseña
3,2027-06-23T05:20:31Z,Se crea actualizar.sh,fechas,/home/turno/.cache/actualizar.sh,Pudo crearlo quien entró: la sesión estaba abierta,Quién lo creó: la fecha no lo dice
4,sin hora,Se escribe un comando que pone la fecha de contenido en 2025,/home/turno/.bash_history,"touch -d ""2025-03-10 09:00"" .cache/actualizar.sh",La fecha de 2025 no sirve para ubicar ese archivo,Cuándo se escribió y en qué sesión
5,2027-06-23T05:21:50Z,Cambian los metadatos de actualizar.sh,fechas,/home/turno/.cache/actualizar.sh,Pudo ser el efecto de ese comando: touch atrasa la de contenido y no esta,Qué cambió: esta fecha guarda solo la última vez
6,2027-06-23T05:24:02Z,Se reemplaza la lista de tareas de turno,/var/log/cron.log,crontab[1894]: (turno) REPLACE (turno),Pudo ser para que el archivo corra solo cada quince minutos,Qué decía la lista anterior
7,2027-06-23T05:30:01Z,Se lanza actualizar.sh por primera vez,/var/log/cron.log,CRON[1901]: (turno) CMD (/home/turno/.cache/actualizar.sh),Siguió cada quince minutos hasta que se apagó el equipo,Qué hizo: el registro dice que se lanzó y nada más
8,2027-06-23T05:41:10Z,Se cierra esa sesión,/var/log/auth.log,sshd-session[1821]: pam_unix(sshd:session): session closed for user turno,Duró 28 minutos. Después no hay otro ingreso en el registro,Si volvió por otro camino
9,2027-06-23T09:40:05Z,Empieza la actualización de iconos-cabina,/var/log/dpkg.log,upgrade iconos-cabina:all 2.1-1 2.2-1,Explica los 180 archivos de ese minuto. El registro está en hora local,Quién la pidió
10,2027-06-23T11:04:44Z,Se guarda miercoles.txt por última vez,fechas,/home/turno/programacion/miercoles.txt,Pudo ser la corrección de Lucía: la anotó un minuto después,A qué hora se hizo el cambio que ella encontró
```

- **El renglón 4** va ahí porque el archivo ya existía a las 05:20:31, y sus metadatos cambiaron a las 05:21:50. Es una deducción. También vale `entre 2027-06-23T05:20:31Z y 2027-06-23T05:21:50Z`.
- **El renglón 10** muestra la segunda edición. La primera se deduce de las notas de Lucía: el 22 a las 18:10 los horarios estaban bien, y el 23 a las 08:05 uno estaba mal. En el historial, alguien abrió ese archivo con `nano`. El disco no guarda a qué hora fue.
- **Otras elecciones que valen:** la segunda falla, a las 05:12:47Z; la creación de `/var/spool/cron/crontabs/turno`, a las 05:24:02Z; la nota de Lucía, a las 11:05Z; la fecha de `.bash_history`, a las 05:41:10Z, o el apagado, a las 12:41:00Z.

## 6. El archivo que nadie reconoce

```text
ruta: /home/turno/.cache/actualizar.sh
inodo: 22
sha256: 4d31869d3fe04a16cac87a48a6fa24b074b82909d3beef673bad759f8731f7c0
guardado_en: sospechoso.txt
por_que: Se creó durante una sesión que nadie de la radio reconoce, su fecha de contenido está atrasada y una tarea programada lo lanza cada quince minutos.
no_se_sabe: Quién lo escribió, qué hizo las veces que se lanzó y si hay otra copia en otro equipo.
```

Se entrega el archivo, esta ficha y el hash de la imagen de la que salió. El hash permite comprobar que quien lo estudie recibe el mismo. No dice que sea dañino.

## 7. Cinco preguntas, y cómo se armó la imagen

| | ¿Se puede? | Respuesta | Renglones |
| --- | --- | --- | --- |
| 1 | Sí | El ingreso fallido de las 05:12:40Z, desde 203.0.113.45. La fecha de 2025 es más vieja, pero la puso alguien | 1, 4 |
| 2 | Sí | Pudo entrar por SSH, la conexión para usar otro equipo a distancia, con la contraseña de `turno`. Después de dos fallas, el registro muestra un ingreso aceptado | 1, 2 |
| 3 | Sí | Se creó `actualizar.sh` y se reemplazó la lista de tareas: las dos cosas tienen hora y caen dentro de la sesión. `miercoles.txt` es menos seguro: el historial dice que se abrió, y no cuándo | 3, 5, 6, 10 |
| 4 | Sí | Nada en este disco los une. El registro de paquetes nombra la actualización, la lista del paquete nombra los 180 archivos y las horas cierran. Fue cuatro horas después de la sesión | 9 |
| 5 | **No** | Pudo adivinarla, haberla visto o sacarla de otro servicio donde se repetía. Dos fallas no alcanzan para elegir | 1, 2 |

**Qué haría falta para la 5:** preguntar a quienes usan la cuenta si la contraseña se repite en otro lado o si la escribieron en una página rara, y mirar los registros de esos servicios. Puede que ni así se sepa.

En la 4, «nada los une» no es «el paquete es bueno». El registro dice qué se instaló, no qué trae.

**El archivo que armaste a mano.** De `ejemplo/armar.txt`, con las fechas en este orden: acceso, contenido, metadatos y creación.

```text
$ python3 leer.py fls trabajo/chica.img | grep nota
0|/nota.txt|13|r/rrw-rw-r--|1000|1000|5|1741608000|1741608000|1798346288|1798346288
$ date -u -d "2025-03-10 12:00" +%s
1741608000
$ /usr/sbin/debugfs -w -R "set_inode_field /nota.txt ctime @1741608000" trabajo/chica.img
debugfs 1.47.2 (1-Jan-2025)
$ python3 leer.py fls trabajo/chica.img | grep nota
0|/nota.txt|13|r/rrw-rw-r--|1000|1000|5|1741608000|1741608000|1741608000|1798346288
```

- **Primero**, solo la de acceso y la de contenido son de 2025. `touch` cambió esas dos, y `mke2fs -d` las conservó. Las otras dos son del momento en que se armó la imagen.
- **Después de `debugfs`**, la de metadatos también es de 2025.
- **No alcanza con `touch`** porque la de metadatos la pone el sistema cada vez que el archivo cambia, también cuando lo que cambia es otra fecha.
- **Sobre confiar en ella:** cuesta más de falsear que la de contenido, y no es imposible. Quien puede escribir directo en el disco la pone donde quiere. Por eso cada hora se compara con otra fuente.

## 8. Otra madrugada

| Hora | Hecho | Fuente |
| --- | --- | --- |
| 2027-04-13T22:10:00Z | Última vez que se escribió el contenido que hoy tiene `precios.csv` | Fecha de contenido |
| 2027-04-14T06:58:20Z | Entra `ventas` desde 198.51.100.7 | `auth.log`, 01:58:20 en Lima |
| 2027-04-14T07:05:10Z | Empieza la actualización de `fuentes-letra` | `dpkg.log`, 02:05:10 sin huso |
| 2027-04-14T07:05:12Z | Cambian 96 archivos de ese paquete | Fechas |
| 2027-04-14T07:11:37Z | Cambian los metadatos de `precios.csv` | Fecha de metadatos |
| Sin hora | `mv precios-nuevos.csv precios.csv` | Historial |
| 2027-04-14T07:20:44Z | Se cierra la sesión | `auth.log` |

**Qué se contesta.** La lista pudo quedar en su lugar a las 07:11:37Z, con la sesión abierta: `mv` le cambia el nombre a un archivo, y eso mueve la fecha de metadatos y no la de contenido. El contenido es anterior a la sesión: por su fecha, se escribió unas nueve horas antes. **No corresponde decir que alguien editó los precios esa madrugada.**

**Qué no se puede saber con esto:**

- quién usó `ventas`, ni si ese ingreso era ajeno: puede ser alguien de la cooperativa trabajando desde otro lado;
- quién escribió el contenido, ni si esa fecha de contenido es verdadera;
- si el `mv` del historial es de esa sesión;
- qué decía la lista anterior.

La actualización cayó en el medio de la sesión. Eso no la une con los precios: explica los 96 archivos, y habría que preguntar quién la pidió.

## La fila que faltaba en la segunda lectura

**`2027-05-11T17:32:00Z`.** El registro de paquetes está en hora local, tres horas detrás de UTC: a 14:32 se le suman tres.
