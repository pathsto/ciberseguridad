# Una línea de base que sale de lo decidido

Caso ficticio. Calesitas Tornavira, un taller que arregla calesitas, tiene un equipo con una agenda de trabajos. Hay una lista de lo que se decidió sobre ese equipo. Sirve para escribir un script que lo compara con esa lista sin cambiar nada, y para probarlo con cambios elegidos al azar.

Hay dos maneras de usarlo:

- **En una máquina virtual tuya** con Debian 13 y una cuenta que use `sudo`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: crea cuentas, servicios y tareas, y después cambia permisos y configuración al azar. La agenda atiende solo en `127.0.0.1`: desde otro equipo no se llega.
- **Con la foto**, en Linux o en macOS, con Bash y Python 3.9 o posterior: tu script le pregunta a un archivo que guarda lo que contestó un Debian 13. No hace falta root y no cambia nada fuera de la carpeta `trabajo`. En Windows no lo probamos.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `decisiones.md` | Las quince decisiones, con lo que queda libre en cada una. |
| `decidido.json` | La línea de base. La completás vos. |
| `mirar.py` | El script. Tres áreas están resueltas; las otras las escribís vos. |
| `equipo.py` | Lee archivos y corre comandos que solo miran. Si no pudo, avisa. |
| `taller.sh` | Arma el equipo del caso y lo borra. Leelo antes de correrlo. |
| `cambiar.py` | Hace cambios al azar y guarda la respuesta aparte. |
| `check.sh` | Comprueba tu script y, al final, las quince decisiones. |
| `agenda.py`, `unidades/`, `claves/` | El servicio, sus archivos y las claves públicas. Las privadas se borraron al crearlas: con ninguna se puede entrar. |

`cambios.py`, `revisar.py`, `armar.py`, `grabar.py`, `evidencia.sh`, `probar.py`, `probar.sh`, el `Dockerfile` y la carpeta `foto` tienen las respuestas: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia |
| --- | --- |
| `sudo bash taller.sh crear` | Crea las cuentas `malvina`, `dardo`, `selva`, `elvio` y `agenda`, dos servicios, un temporizador, una tarea de cron, una regla de sudo y un archivo de configuración del journal, que se reinicia. Si algo ya existe con esos nombres, se detiene. |
| `sudo python3 mirar.py` | Nada. Termina con 0 si todo está igual, con 1 si hay diferencias y con 2 si algo no se pudo comprobar. |
| `bash check.sh` | Nada. Prueba tu script con fotos que tienen un cambio cada una. |
| `sudo python3 cambiar.py` | Varias cosas del equipo. Pide que confirmes que es una copia. |
| `sudo python3 cambiar.py respuesta` | Nada. Muestra los cambios, si ya escribiste `trabajo/hallazgos.txt`. |
| `sudo bash check.sh equipo` | Nada. Mira las quince decisiones, también lo que tu script no ve. |
| `sudo bash taller.sh borrar` | Saca todo lo que crearon `taller.sh` y `cambiar.py`. Tu carpeta `trabajo` queda. |

Con la foto: `python3 mirar.py --foto trabajo/foto.json`, `python3 cambiar.py --foto`, `python3 cambiar.py --foto respuesta`, `python3 cambiar.py --foto reparar` con el nombre del área, y `bash check.sh foto`. Para simular que falta permiso, agregale `--sin-sudo` a `mirar.py`.

Para mirar una sola cosa sin salir del script, `python3 equipo.py leer` y una ruta, `listar` y una carpeta, o `correr` y un comando. Con `--foto` y el archivo, se lo pregunta a la foto.

## Comandos para reparar

Son comandos de uso general: cuál hace falta, y si hace falta, lo decidís vos. Todos van con `sudo`. Donde dice `CUENTA`, `PAQUETE` o `UNIDAD`, va el nombre.

| Para | Comando |
| --- | --- |
| Cambiar la terminal de una cuenta | `usermod -s /bin/bash CUENTA` |
| Poner una fecha de vencimiento | `chage -E 2026-06-01 CUENTA` |
| Borrar una cuenta y su carpeta | `userdel -r CUENTA`. Mirá antes qué hay en la carpeta: no se recupera |
| Sacar una cuenta de un grupo | `gpasswd -d CUENTA GRUPO` |
| Corregir una regla de sudo | `visudo -f /etc/sudoers.d/ARCHIVO`. Revisa la sintaxis antes de guardar |
| Corregir un archivo de texto | `nano RUTA` |
| Borrar un archivo que sobra | `rm RUTA` |
| Que systemd lea de nuevo sus archivos | `systemctl daemon-reload` |
| Que un servicio use lo que dice su unidad | `systemctl restart UNIDAD`, después del anterior |
| Apagar un servicio y que no arranque solo | `systemctl disable --now UNIDAD` |
| Encenderlo y que arranque solo | `systemctl enable --now UNIDAD` |
| Ver las tareas de una cuenta, y borrarlas todas | `crontab -u CUENTA -l`, `crontab -u CUENTA -r` |
| Dejar de retener un paquete | `apt-mark unhold PAQUETE` |
| Que el journal use su configuración nueva | `systemctl restart systemd-journald` |
| Cambiar los permisos de un archivo | `chmod 644 RUTA` |

`systemctl cat UNIDAD` muestra de qué archivos sale una unidad, también los agregados. `systemd-analyze cat-config systemd/journald.conf` hace lo mismo con el journal.

## Si algo falla

- **«ya existe una cuenta» o «ya existe …»**: es de otra clase o tuyo. El script no lo toca. Si es de otra clase, usá su `borrar`.
- **«el caso ya está creado»**: seguí con el paso que ibas, o `sudo bash taller.sh borrar` y empezá de nuevo.
- **`curl` dice «Failed to connect» y después muestra las plazas**: está bien, el servicio terminaba de arrancar. Si no las muestra, mirá `sudo journalctl -u agenda.service -n 20`. Si dice «Address already in use», otro programa usa el puerto 8045.
- **«decidido.json está mal escrito»**: el mensaje dice el renglón. Suele ser una coma que falta en el renglón anterior, o una que sobra antes de `}`.
- **`NO PUDE` en `versiones`**: falta la lista de versiones o está vencida. Corré `sudo apt update`.
- **`DISTINTO` en `sudo`, `cron` o `systemd`, con una versión disponible**: hay una actualización. Instalala con `sudo apt upgrade`.
- **`NO PUDE` con «no está en la foto»**: pediste algo que la foto no guardó. Escribí el comando igual que en el comentario de la función. Si quisiste mirar algo más, la idea sirve: anotala para el último punto de la parte 5 y sacala para correr `check.sh`.
- **`IndentationError` o `SyntaxError`**: hay un error de escritura en `mirar.py`, en el renglón que dice el mensaje. Lo que va adentro de un `for` o de un `if` lleva cuatro espacios más.
- **«un cambio no se pudo hacer»**: volvé a la snapshot y probá otra vez.
- **«ya hay cambios hechos y sin contestar»**: encontralos y pedí la respuesta antes de otra ronda.
- **«todavía hay una decisión que no se cumple»**: mirá cuál con `sudo bash check.sh equipo`, o `bash check.sh foto`, y reparala antes de otra ronda.
- **«dejaste un cambio que no rompía nada»**: volvelo atrás en el equipo, o en la foto con `reparar`, y en `decidido.json`.
- **Querés empezar un archivo de nuevo**: descomprimí otra vez el laboratorio en otra carpeta y copiá el original.

## Mantenimiento

`bash probar.sh` corre con un usuario común: arma `mirar.py` y `decidido.json` con lo que publica la solución de la clase, los pasa por el verificador con otras formas válidas y con errores, y hace dos rondas sobre la foto. En el CI, además, arranca un Debian 13 con systemd en un contenedor y hace la práctica entera con `evidencia.sh`: cada cambio, cada reparación, una ronda y el borrado. `foto/equipo.json` y `foto/cambios.json` salen de los renglones `FOTO-BASE` y `FOTO-CAMBIOS` de esa corrida, que falla si las diferencias guardadas dejan de coincidir.
