# Un permiso prestado: sudo y setuid

Caso ficticio. En Vivero Quintral, Teo corrige un archivo de avisos y reinicia el servicio que los muestra. Sirve para darle ese permiso con una regla de sudo, probar lo que deja y lo que no, y revisar los programas setuid de una máquina.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `sudo`, `python3`, `nano` y `wget`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: crea cuentas, un servicio y una regla de sudo. Sin máquina virtual, las salidas de la práctica alcanzan para hacerla leyendo.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `vivero.sh` | Crea y borra el caso. Leelo antes de correrlo. |
| `turnos.py` | El servicio: muestra los turnos y los avisos en `http://127.0.0.1:8044/`. |
| `turnos.service` | La unidad de systemd que lo arranca. |
| `check.sh` | Le hace diez pedidos a tu regla y compara con la tarea. No cambia nada. |
| `revisar.py` | El programa que usa `check.sh`. |

`variantes.py`, `evidencia.sh`, `Dockerfile` y `probar.sh` son para quien mantiene la clase y tienen las respuestas: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `sudo bash vivero.sh crear` | Crea las cuentas `teo` y `turnos`, `/srv/turnos`, `/usr/local/lib/turnos`, el servicio `turnos` y `/usr/local/bin/turnos-ayuda`. |
| `bash check.sh` | Nada: lee `trabajo/turnos-teo`, la regla que escribís vos. |
| `sudo bash check.sh instalada` | Nada: muestra todas las reglas que le tocan a Teo en la máquina y les hace los mismos pedidos. |
| `sudo bash vivero.sh borrar` | Borra todo lo anterior y la regla `/etc/sudoers.d/turnos-teo`. |

El script no toca una cuenta ni un archivo que ya existían: si encuentra un nombre repetido, se detiene.

## Qué dice el verificador

- **`BIEN`:** la regla contesta lo que pide la tarea en esos diez pedidos. Acepta cualquier forma de escribirla que dé ese resultado.
- **`REVISAR`:** deja algo que la tarea no pide, no deja algo que Teo necesita, o cambia cómo se pide la contraseña.
- **`NO SÉ`:** la regla usa algo que el programa no sabe evaluar. No quiere decir que esté mal.
- **`aviso`:** algo para mirar a mano. Con `instalada`, los pedidos de `sudoedit` se calculan leyendo las reglas, porque `sudo -l` no los sabe contestar. La prueba de verdad es abrir el archivo con la cuenta de Teo.

En la columna de la tarea, «da lo mismo» es un pedido que puede salir o no. Un `BIEN` no prueba los pedidos que no están en la lista.

## Si algo falla

- **«ya existe una cuenta»:** tu máquina tiene una con el mismo nombre. Usá otra máquina virtual: no la borres.
- **La página no contesta:** mirá `systemctl status turnos.service`. Si el puerto 8044 lo usa otro programa, el servicio no arranca.
- **`visudo: command not found`:** está en `/usr/sbin`. Escribilo con `sudo` adelante.
- **`visudo -c` marca un error después de instalar:** desde la sesión de root que dejaste abierta, `rm /etc/sudoers.d/turnos-teo`, corregí tu archivo e instalalo de nuevo.
- **`sudo -l -U teo` no muestra tu regla:** revisá que el archivo esté en `/etc/sudoers.d` y que su nombre no tenga un punto.
- **Te quedaste sin `sudo` y sin la otra sesión:** volvé a la snapshot.
- **`sudoedit` dice que el archivo quedó sin cambios:** cerraste el editor sin guardar.
- **Querés empezar de nuevo:** `sudo bash vivero.sh borrar` y otra vez `crear`. Tu archivo en `trabajo/` queda.

Los mensajes de los programas pueden salir en castellano si tu Debian está en ese idioma. Para verlos como en la clase, corré antes `export LC_ALL=C`; en los comandos con `sudo`, escribí `sudo LC_ALL=C` y el comando.
