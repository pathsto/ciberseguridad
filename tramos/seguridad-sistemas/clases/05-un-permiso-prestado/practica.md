# Una regla para Teo

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona: el laboratorio crea dos cuentas, un servicio y una regla de sudo.
- **Con salidas guardadas:** escribís la misma regla y las mismas predicciones, y donde dice «corré» leés la salida que se nombra ahí, al final de la práctica. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash vivero.sh borrar` saca lo que creó el laboratorio, también la regla, y podés empezar de nuevo.

## 1. Leer y preparar (25 min)

1. Leé en [la guía de ANSSI](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), en inglés, las recomendaciones R39 a R44 (páginas 40 a 42) y R56 (página 52). Copiá con tus palabras qué piden R40, R42, R43 y R44. En R39 hay una lista de opciones para todas las reglas: anotá para qué sirven `noexec` y `env_reset`, sin aplicarlas.
2. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás). Después instalá lo que falte:

   ```sh
   sudo apt install sudo python3 nano wget
   ```

3. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/05-un-permiso-prestado
   ```

4. Leé `vivero.sh` antes de correrlo: va a correr como root, y conviene saber qué hace. Después:

   ```sh
   sudo bash vivero.sh crear
   wget -qO- http://127.0.0.1:8044/
   ```

   El segundo comando le pide la página al servicio. Tiene que mostrar los turnos y un aviso sobre el martes. `127.0.0.1` es la dirección con la que un equipo se habla a sí mismo: el servicio no se ve desde afuera.
5. Mirá de quién es cada cosa con `ls -l /srv/turnos /usr/local/lib/turnos` y `ls -ld /srv/turnos`. ¿Qué puede hacer hoy Teo con `avisos.txt`? ¿Y con el programa `turnos.py`?

   Con salidas guardadas: **salida A**.

**Para retomar:** guardá tus notas de la lectura y tu respuesta sobre Teo.

## 2. Escribir la regla y predecir (30 min)

Caso ficticio. La tarea, como la escribió Irupé:

> Teo corrige `/srv/turnos/avisos.txt` y después reinicia el servicio `turnos.service`. Nada más. Para corregir el archivo actúa como la cuenta `turnos`, que es su dueña. sudo le pide su contraseña, la de Teo.

Teo va a escribir exactamente `sudo systemctl restart turnos.service` y `sudoedit -u turnos /srv/turnos/avisos.txt`.

1. Escribí la regla en `trabajo/turnos-teo`. Son dos permisos, y pueden ir en dos líneas:

   ```sh
   mkdir -p trabajo
   nano trabajo/turnos-teo
   ```

2. Revisá cómo está escrita con `sudo visudo -cf trabajo/turnos-teo`. Hasta que no conteste `parsed OK`, no sigas.
3. Hacé una copia, `cp trabajo/turnos-teo trabajo/rota`, y sacale la ruta a `systemctl`, para que diga solo `systemctl`. ¿Qué esperás que conteste `sudo visudo -cf trabajo/rota`? Comprobalo y borrá la copia.
4. **La predicción.** Teo va a hacer estos diez pedidos. Copiá la tabla y escribí «sale» o «no sale» para cada uno, según tu regla, con el motivo en pocas palabras. Fijate que el 6 pide lo mismo que el 1, escrito distinto:

   | N.º | Pedido de Teo | Con tu regla | Lo que dio |
   | --- | --- | --- | --- |
   | 1 | `sudo systemctl restart turnos.service` | | |
   | 2 | `sudoedit -u turnos /srv/turnos/avisos.txt` | | |
   | 3 | `sudo systemctl stop turnos.service` | | |
   | 4 | `sudo systemctl restart ssh.service` | | |
   | 5 | `sudo systemctl restart turnos.service ssh.service` | | |
   | 6 | `sudo systemctl restart turnos` | | |
   | 7 | `sudoedit -u turnos /srv/turnos/plantilla.txt` | | |
   | 8 | `sudoedit /srv/turnos/avisos.txt` | | |
   | 9 | `sudo -u turnos cat /srv/turnos/avisos.txt` | | |
   | 10 | `sudo bash` | | |

   `-u` elige la cuenta de destino. Sin `-u`, es root.
5. Corré `bash check.sh`. Le hace esos pedidos a tu archivo sin instalarlo ni ejecutar nada, y compara con la tarea. No dice cómo corregir la regla. Si tu predicción y el resultado no coinciden, explicá qué leíste mal antes de tocar nada.

   Con salidas guardadas, resolvé la tabla en papel y seguí: la vas a comparar en la parte 3. Si tu computadora tiene Linux con sudo y Python 3, `check.sh` también anda ahí.

**Para retomar:** guardá `trabajo/turnos-teo` y la tabla con tus predicciones.

## 3. Instalarla y probar los dos lados (40 min)

1. **La vuelta atrás, primero.** Abrí otra consola de la máquina virtual (Alt+F2, y Alt+F1 para volver) u otra ventana de terminal, y dejá ahí una sesión de root abierta, con `sudo -i`. Si algo sale mal con las reglas, desde esa sesión podés borrar el archivo.
2. Instalá la regla. `install` copia el archivo y le pone dueño y permisos en un solo paso; `0440` es solo lectura para root y su grupo:

   ```sh
   sudo install -o root -g root -m 0440 trabajo/turnos-teo /etc/sudoers.d/turnos-teo
   sudo visudo -c
   ```

   El nombre importa: sudo saltea los archivos de esa carpeta que tienen un punto en el nombre.
3. Anotá qué esperás de `sudo -l -U teo` y corrélo. ¿Aparece alguna regla que no escribiste vos? Después corré `sudo bash check.sh instalada`: muestra todas las reglas que le tocan a Teo en la máquina y revisa los mismos pedidos con ellas.

   Con salidas guardadas: **salida B**.
4. Las dos comprobaciones anteriores son consultas. Falta hacer los pedidos de verdad, con la cuenta de Teo. Ponele una contraseña con `sudo passwd teo` y entrá con su cuenta en una tercera consola o ventana, o con `su - teo`.
5. **Pedido 2, con el editor abierto.** Como Teo:

   ```sh
   SUDO_EDITOR=nano sudoedit -u turnos /srv/turnos/avisos.txt
   ```

   `SUDO_EDITOR` elige el editor. Antes de tocar nada, desde la sesión de root corré `ps -o user,args -C nano`, que muestra con qué cuenta corre y qué archivo tiene abierto. Anotá antes qué esperás. Después cambiá «martes» por «jueves», guardá y salí.
6. Pedí la página con `wget -qO- http://127.0.0.1:8044/`. ¿Muestra el aviso nuevo? ¿Por qué?
7. **Pedido 1.** Mirá el número de proceso del servicio con `systemctl show -p MainPID turnos.service`. Hacé el pedido como Teo, y volvé a mirar el número y la página. ¿Qué cambió?
8. **Los que no tienen que salir.** Hacé los pedidos 3 a 10 como Teo y completá la última columna de la tabla. sudo recuerda la contraseña quince minutos, así que no la va a pedir cada vez. Si el 10 te abre una shell de root, escribí `exit` y volvé a la parte 2: tu regla entrega todo.
9. Sin sudo, como Teo, probá escribir el archivo: `echo x >> /srv/turnos/avisos.txt`. ¿Qué te dice eso sobre lo que presta la regla?

   Con salidas guardadas: **salida C** para los pasos 5 a 9. Sale de un contenedor, donde no corre systemd: el pedido 1 pasa sudo y `systemctl` falla después. Alcanza para ver que sudo lo permitió, no que el servicio se reinició.
10. Contestá: si Teo estuviera además en el grupo `sudo`, ¿qué filas cambiarían? ¿Qué comando te lo mostraría? No lo hagas: escribilo, y comparalo con la **salida D**.

**Para retomar:** guardá la tabla completa y la salida de `sudo -l -U teo`. La regla queda instalada; podés cerrar la sesión de root de la otra consola.

## 4. Cuatro reglas en papel (25 min)

Caso ficticio. En el equipo de la balanza hay cuatro reglas, escritas por personas distintas. **Se revisan en papel: no las instales ni las pruebes en ningún equipo.** Ya sabés qué hay que buscar, y probar una regla que entrega de más es abrir ese permiso.

| | La regla | Para qué se escribió |
| --- | --- | --- |
| A | `rocio ALL=(root) /usr/bin/tail -n 50 /var/log/balanza/*` | Que Rocío lea lo último del registro, `/var/log/balanza/balanza.log` |
| B | `irupe ALL=(root) ALL, !/usr/bin/su, !/usr/bin/bash` | Que Irupé apague o reinicie el equipo, sin abrir una shell de root |
| C | `lautaro ALL=(root) /usr/bin/nano /etc/balanza/equivalencias.conf` | Que Lautaro corrija ese archivo, que es de root |
| D | `teo ALL=(root) /home/teo/herramientas/limpiar-fotos.sh` | Que Teo borre las fotos viejas de `/srv/fotos`, que son de la cuenta `balanza` |

El registro es de la cuenta `balanza`, que lo puede leer. En `/etc/balanza` escribe solo root.

1. Para cada una escribí, en una frase: qué más entrega, y cuál de las tres preguntas de la segunda lectura lo muestra (qué más coincide, qué más sabe hacer el programa, quién puede cambiarlo).
2. Corregila. Escribí la regla nueva y, si hace falta, qué hay que cambiar además de la regla. Puede haber más de una buena solución.
3. Al lado de cada corrección, escribí un pedido que tiene que salir y uno que no.
4. ¿En cuál de las cuatro se podría resolver la tarea sin sudo? ¿Con qué?

**Para retomar:** guardá las cuatro correcciones.

## 5. Los programas setuid de tu máquina (25 min)

1. ¿Cuántos esperás encontrar, y cuáles? Anotá al menos tres nombres. Después:

   ```sh
   sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
   ```

   Con salidas guardadas: **salida E**.
2. Para cada uno, buscá el paquete con `dpkg -S` y la ruta. Armá una tabla: ruta, si es setuid o setgid y de quién, paquete, para qué sirve, y tu decisión (dejar, averiguar o sacar el permiso). Para saber qué hace un programa, `man` y su nombre.
3. Al menos uno no lo trae ningún paquete: el que está en `/usr/local/bin`. Encontralo y contestá: ¿qué pudo haberlo puesto ahí? Buscalo en `vivero.sh`. ¿Qué habrías hecho si no supieras de dónde salió?
4. Es una copia de `true`, un programa que no hace nada, puesta para esta práctica. Sacale el permiso con `sudo chmod u-s` y su ruta, anotá qué esperás ver y repetí la búsqueda.
5. Elegí un paquete de tu tabla y corré `sudo dpkg -V` con su nombre. ¿Qué comprueba esa salida y qué no?
6. No le saques el permiso a los demás. Elegí uno que en tu máquina no se use y escribí qué comprobarías antes de sacárselo, y cuándo volverías a mirarlo.
7. Copiá tus tablas afuera de la máquina virtual y limpiá con `sudo bash vivero.sh borrar`. Comprobá con `sudo visudo -c` y `getent passwd teo` que no quedó nada. ¿Qué esperás que muestre cada uno?

**Para retomar:** guardá la tabla de programas.

## 6. El planetario (20 min)

**Sin ayuda.** En papel. Caso ficticio. En un planetario municipal, Lucio atiende las funciones y mantiene el programa que mueve el proyector. A veces se cuelga y hay que reiniciarlo. **Listados de ejemplo**, armados para el caso:

```text
$ sudo -l -U lucio
User lucio may run the following commands on cupula:
    (root) /usr/bin/systemctl restart proyector.service

$ grep -E '^(User|ExecStart)=' /etc/systemd/system/proyector.service
ExecStart=/home/lucio/proyector/iniciar.py

$ sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
-rwsr-xr-x root:root /opt/cupula/girar
-rwsr-xr-x root:root /usr/bin/passwd
-rwsr-xr-x root:root /usr/bin/su
-rwsr-xr-x root:root /usr/bin/sudo
```

`ExecStart` es el programa que arranca el servicio. Si la unidad no dice `User=`, systemd lo corre como root. `girar` mueve la cúpula, no viene de ningún paquete y lo usa solo Renata, la técnica.

1. La encargada dice: «La regla de Lucio está perfecta: el comando y los argumentos son exactos». ¿Le entrega algo más que un reinicio? ¿Qué dato de los listados lo muestra?
2. Proponé un arreglo con el que Lucio siga pudiendo mantener su programa y reiniciarlo. ¿Hay que cambiar la regla?
3. ¿Qué hacés con `girar`? Escribí qué permiso queda, para quién, y qué averiguarías antes.
4. Escribí dos pruebas para tu arreglo de la pregunta 2: una que tiene que salir y una que no.
5. ¿Qué dato que no está en los listados te haría cambiar una de tus respuestas?

## Salidas guardadas

(En preparación: salen de la prueba en Debian 13.)
