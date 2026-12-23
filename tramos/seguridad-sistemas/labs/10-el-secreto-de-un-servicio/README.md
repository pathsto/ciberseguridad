# El secreto de un servicio: entregarlo, rotarlo y retirarlo

Caso ficticio. En un equipo de Vivero Quintral, el servicio `turnos` le pide la humedad del suelo a otro, `humedad`, y para eso manda una clave. La clave está escrita en la unidad de systemd de `turnos`. Sirve para buscar quién más la ve, entregarla solo a `turnos`, cambiarla por otra y comprobar que la anterior ya no se acepta.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `python3`, `curl` y `git`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: instala servicios y crea cuentas y carpetas. Los dos servicios atienden solo en `127.0.0.1`: desde otro equipo no se llega. Sin máquina virtual, las salidas de la práctica alcanzan para hacerla leyendo.

La clave es inventada, distinta en cada vuelta, y no abre nada fuera de tu máquina.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `turnos.py`, `turnos.service` | El servicio de los turnos de riego y su unidad. Donde dice `CLAVE-DE-HUMEDAD`, el laboratorio pone la clave al instalarla. |
| `humedad.py`, `humedad.service` | La estación de humedad. Acepta pedidos con una clave vigente y anota el nombre de la clave, nunca la clave. |
| `emisor.py` | Emite, lista, prueba y retira claves. Hace las veces de la página de un proveedor. |
| `buscar.py` | Busca claves en ocho lugares, con cuatro cuentas. No las muestra. |
| `vivero.sh` | Instala el caso y lo borra. Leelo antes de correrlo. |
| `check.sh` | Comprueba tu trabajo. |
| `revisar.py` | El programa que usa `check.sh`. |

`evidencia.sh`, `Dockerfile`, `probar.py` y `probar.sh` son para quien mantiene la clase y tienen la solución: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `sudo bash vivero.sh crear` | Crea las cuentas `turnos`, `visita` y `soporte`; las carpetas `/opt/vivero-quintral`, `/srv/vivero-quintral`, `/var/lib/turnos` y `/var/lib/vivero-10`; instala y enciende los dos servicios, y deja tu copia de la unidad en `trabajo/turnos.service`. |
| `sudo python3 buscar.py` | Nada: mira. |
| `sudo python3 emisor.py lista` | Nada: dice qué claves hay y en qué estado. |
| `sudo python3 emisor.py emitir RUTA` | Crea una clave y la guarda en un archivo nuevo, que lee solo root. |
| `sudo python3 emisor.py probar RUTA` | Hace un pedido con la clave de ese archivo. |
| `sudo python3 emisor.py retirar k1` | Desde ese momento, `humedad` rechaza `k1`. |
| `sudo bash check.sh` | Vuelve a arrancar `turnos` con lo que instalaste y repite la búsqueda. |
| `bash check.sh archivo` | Nada: lee `trabajo/turnos.service`, sin máquina virtual. |
| `sudo bash vivero.sh borrar` | Para los servicios y borra todo lo anterior, también `/etc/turnos` y las tres cuentas. Tu carpeta `trabajo` queda. |

El script no pisa nada: si ya hay una carpeta, una unidad o una cuenta con esos nombres, o un puerto ocupado, se detiene.

## Qué dice cada renglón de la búsqueda

| Renglón | Qué corre con cada cuenta |
| --- | --- |
| `argumentos` | `ps`, sobre el proceso de `turnos` |
| `entorno` | `cat /proc/NÚMERO/environ` |
| `unidad` | `cat` del archivo de la unidad |
| `systemd` | `systemctl show turnos` |
| `registro` | `journalctl -u turnos` |
| `historial` | `git log -p --all` en `/srv/vivero-quintral/unidades` |
| `archivo` | `cat` de lo que haya en `/etc/turnos`, y del archivo que nombre la unidad |
| `credencial` | `cat` de la copia que systemd le deja al servicio |

En cada casilla, `no` quiere decir que esa cuenta no encontró ninguna clave ahí. `k1`, que encontró la primera. `(k1)`, que la encontró y ya está retirada. `otra`, que hay una clave de una vuelta anterior del laboratorio: el registro del sistema las conserva.

`systemctl show` no muestra el valor de `SetCredential=`, aunque systemd se lo dé a quien lo pida de otra forma. Con esa línea, la clave aparece en `unidad`.

`visita` no tiene permisos especiales. `soporte` está en el grupo `systemd-journal`. `turnos` corre como el servicio, con su misma cuenta y su única capability. root ve casi todo: su columna está para recordarlo.

`humedad` no guarda las claves. Guarda su hash, un resumen del que no se puede volver a la clave, y por eso ese archivo lo puede leer cualquiera. Sirve porque la clave es al azar y muy larga; con una contraseña corta no alcanzaría.

## Qué mira el verificador

`sudo bash check.sh` no compara tu unidad con una guardada: prueba qué pasa. Acepta otras formas de entregar la clave, por ejemplo `LoadCredentialEncrypted=` o un archivo en `/etc/credstore`. Pide:

- que `turnos` conteste con la planilla y la humedad;
- que la clave en uso no esté en los argumentos, el entorno, la unidad, lo que contesta systemd, el registro ni el historial;
- que el archivo y la copia los lean solo `turnos` y root;
- que `k1` esté retirada y se rechace, y que quede una sola clave vigente.

`bash check.sh archivo` solo lee. Cuando no le alcanza, contesta «no alcanza con leer»: no quiere decir que esté mal. Ninguno de los dos demuestra que la clave esté a salvo: miran esos lugares y esas cuentas, y nada más.

## Si algo falla

- **«ya existe…»:** quedó algo de otra clase o de otra vuelta. Usá el `borrar` de esa clase, u otra máquina virtual.
- **«el puerto 80 o el 8640… está ocupado»:** otro programa lo usa, quizás un nginx de una clase anterior. Paralo mientras hacés esta práctica, por ejemplo con `sudo systemctl stop nginx`.
- **`turnos` no contesta:** mirá `systemctl status turnos --no-pager` y `sudo journalctl -u turnos -n 20 -o cat`.
- **`status=243/CREDENTIALS`:** systemd no pudo leer el archivo de `LoadCredential=`. Casi siempre es una ruta mal escrita.
- **«no encontré la clave»:** falta la línea `LoadCredential=`, o el nombre a la izquierda de los dos puntos no es `clave-humedad`.
- **`turnos` contesta 502:** `humedad` rechazó la clave. Mirá qué anotó: `sudo journalctl -u humedad -n 3 -o cat`. Si dice «retirada», falta reiniciar `turnos`. Si dice «desconocida», el archivo tiene algo de más o de menos.
- **«Ya existe … y no lo piso»:** `emitir` pide un archivo nuevo. Elegí otro nombre.
- **`Start request repeated too quickly`:** lo reiniciaste muchas veces seguidas. `sudo systemctl reset-failed turnos` y probá de nuevo.
- **`check.sh` dice que la clave en uso está en el registro:** arrancaste con `--detalle` y la anotó. Sacá la opción y rotá otra vez: borrar el renglón no alcanza.
- **Querés empezar de nuevo:** `sudo bash vivero.sh borrar`, borrá `trabajo` y otra vez `crear`.

Los mensajes de los programas pueden salir en castellano si tu Debian está en ese idioma. Para verlos como en la clase, corré antes `export LC_ALL=C`; en los comandos con `sudo`, escribí `sudo LC_ALL=C` y el comando.
