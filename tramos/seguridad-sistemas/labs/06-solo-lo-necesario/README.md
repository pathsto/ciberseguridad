# Un servicio que puede solo lo que necesita

Caso ficticio. En un equipo de Vivero Quintral hay dos servicios propios: `turnos`, que hace falta y corre como root, y `etiquetas`, que ya no le sirve a nadie. Sirve para apagar uno, achicar el otro línea por línea y probar en cada paso lo que puede y lo que no.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `python3` y `curl`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: instala servicios y crea carpetas. Los dos servicios atienden solo en `127.0.0.1`: desde otro equipo no se llega. Sin máquina virtual, la carpeta `ejemplo` y las salidas de la práctica alcanzan para hacerla leyendo.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `servicios.csv` | La lista del vivero: servicio, para qué está y responsable. |
| `turnos.py`, `turnos.service` | El servicio de los turnos de riego y su unidad, como llegó. |
| `etiquetas.py`, `etiquetas.service` | El servicio de la impresora que ya no está. |
| `vivero.sh` | Instala el caso y lo borra. Leelo antes de correrlo. |
| `sonda.py` | Intenta doce cosas y dice cuáles pudo. No muestra el contenido de lo que lee y borra lo que crea. |
| `sonda.sh` | Corre `sonda.py` con las mismas líneas que tiene la unidad de `turnos`. |
| `check.sh` | Comprueba tu unidad. |
| `revisar.py` | El programa que usa `check.sh`. |
| `ejemplo/` | Las sondas de los nueve pasos, de una corrida real en Debian 13, para quien no tiene máquina virtual. |

`evidencia.sh`, `Dockerfile`, `probar.py` y `probar.sh` son para quien mantiene la clase y tienen la solución: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `sudo bash vivero.sh crear` | Instala y enciende los dos servicios. Crea `/opt/vivero-quintral`, `/srv/vivero-quintral` y `/var/lib/turnos`, y deja tu copia de la unidad en `trabajo/turnos.service`. |
| `sudo bash sonda.sh` | Nada que quede: arma una unidad de paso, la corre y la borra. |
| `sudo bash check.sh` | Vuelve a arrancar `turnos` con la unidad que instalaste y le hace un pedido. |
| `bash check.sh archivo` | Nada: lee `trabajo/turnos.service`, sin máquina virtual. |
| `sudo bash vivero.sh borrar` | Para los servicios y borra todo lo anterior, también la cuenta `turnos`. Tu carpeta `trabajo` queda. |

Sin máquina virtual, creá vos la copia, desde esta carpeta: `mkdir -p trabajo && cp -n turnos.service trabajo/`.

El script no pisa nada: si ya hay una carpeta, una unidad o una cuenta con esos nombres, o el puerto 80 está ocupado, se detiene.

## Qué dice cada renglón de la sonda

| Renglón | Qué intenta |
| --- | --- |
| `cuenta`, `en uso`, `techo` | No intentan nada: dicen con qué cuenta corre, qué capabilities tiene y cuáles podría llegar a tener. |
| `leer-planillas` | Leer la planilla de la semana. |
| `escribir-estado` | Crear un archivo en `/var/lib/turnos`. |
| `puerto-bajo` | Abrir un puerto menor que 1024 que esté libre. |
| `leer-shadow` | Leer `/etc/shadow`, donde están las contraseñas guardadas. |
| `escribir-etc` | Crear un archivo en `/etc`. |
| `subir-a-root` | Arrancar `su`, que tiene setuid, y mirar si quedó como root. No escribe ninguna contraseña. |
| `escribir-comun` | Crear un archivo en `/srv/vivero-quintral/comun`. |
| `ver-tmp-ajeno` | Leer en `/tmp` un archivo que dejó otro programa. |
| `leer-pagos` | Ver qué hay en `/srv/vivero-quintral/pagos`. |
| `ver-home` | Ver qué hay en `/home`. |
| `leer-passwd` | Leer `/etc/passwd`, que puede leer cualquier cuenta. |
| `escribir-shm` | Crear un archivo en `/dev/shm`, una carpeta en memoria donde escribe cualquiera. |

## Qué mira el verificador

`sudo bash check.sh` no compara tu archivo con uno guardado: prueba qué puede hacer. Acepta otras formas de llegar a lo mismo, por ejemplo `DynamicUser=yes`. Pide:

- que `etiquetas` no corra ni arranque con el equipo;
- que `turnos` conteste en el puerto 80 y anote la consulta;
- que no corra como root, y que no tenga ni pueda tener otra capability que la del puerto;
- que la sonda falle en las seis cosas que no necesita.

`bash check.sh archivo` solo lee. Reconoce las formas más comunes y, cuando no le alcanza, contesta «no alcanza con leer»: no quiere decir que esté mal. Ninguno de los dos demuestra que el servicio sea seguro: miran esas pruebas y nada más.

## Si algo falla

- **«ya existe…»:** quedó algo de otra clase o de otra vuelta. Usá el `borrar` de esa clase, u otra máquina virtual.
- **«el puerto 80… está ocupado»:** otro programa lo usa, quizás un nginx de una clase anterior. Paralo mientras hacés esta práctica, por ejemplo con `sudo systemctl stop nginx`.
- **`turnos` no contesta:** mirá `systemctl status turnos --no-pager` y `sudo journalctl -u turnos -n 20`. En los pasos 1 y 2 es lo que se espera.
- **`status=217/USER`:** la cuenta de `User=` no existe. Creala con el `useradd` de la práctica.
- **`status=226/NAMESPACE`:** systemd no pudo armar la vista de carpetas. Casi siempre es una ruta mal escrita.
- **`Start request repeated too quickly`:** lo reiniciaste muchas veces seguidas. `sudo systemctl reset-failed turnos` y probá de nuevo.
- **Cambiaste el archivo y nada cambió:** faltó copiarlo a `/etc/systemd/system`, `daemon-reload` o `restart`.
- **«La sonda no arrancó con esta unidad»:** el motivo está en los renglones que siguen. Suele ser el mismo por el que no arranca el servicio.
- **Querés empezar de nuevo:** `sudo bash vivero.sh borrar`, borrá `trabajo` y otra vez `crear`.

Los mensajes de los programas pueden salir en castellano si tu Debian está en ese idioma. Para verlos como en la clase, corré antes `export LC_ALL=C`; en los comandos con `sudo`, escribí `sudo LC_ALL=C` y el comando.
