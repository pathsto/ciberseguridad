# Montar el servidor y anotar cada cambio

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de la clase, las páginas de manual (`man systemctl`, `man diff`) y la documentación de nginx. Sirve para buscar cómo se escribe algo, no para que te den el registro hecho. En el tramo 5, **sin ayuda**. Todo es gratis y sin cuenta: nginx y curl están en los paquetes de Debian.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala en tu registro:

- **Con máquina virtual:** la de la clase 3, con el árbol `/srv/ferreteria` y las cuentas de la clase 9. Hacés todo.
- **Sin máquina virtual:** escribís a mano los mismos comandos, archivos, predicciones y entradas del registro, y donde dice «comprobá» usás los listados de ejemplo del final. Cada tramo dice cuál. Junto a cada resultado anotá «leído en un listado», no «ejecutado».

No abras los listados del final antes de escribir tu predicción. Si trabajás con la máquina virtual, no los necesitás.

El servidor va a escuchar solo en `127.0.0.1`: no se expone nada a la red. Entre que instalás nginx y lo configurás, el puerto 80 queda abierto en la máquina virtual. Con la red NAT que VirtualBox pone por omisión, desde afuera [no se llega a ella](https://www.virtualbox.org/manual/topics/networkingdetails.html) si no configurás un reenvío de puertos: no lo configures.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- Si falla `apt`, no saques la foto como si hubiera terminado: leé el error y corré `sudo apt install` de nuevo cuando lo resuelvas.
- Si nginx no arranca, mirá `systemctl status nginx` y `sudo journalctl -u nginx`.
- Si `nginx -t` falla, no hagas `reload` ni reinicies: corregí la línea que indica. Para volver al sitio de ejemplo, borrá el enlace `ferreteria`, creá otra vez el de `default` con `sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default` y repetí el `-t`.
- Si cortás en el tramo 4 y ya habías roto el archivo, devolvelo desde `ferreteria.bien`. En todos los casos, antes de irte comprobá el `-t` y corré `sudo systemctl enable --now nginx`.
- Si no podés volver, restaurá la snapshot, con tu registro ya guardado afuera.

En el tramo 4 vas a romper el archivo a propósito: ahí el `-t` y el `reload` tienen que fallar.

## 1. Un lugar para cada cosa (20 min)

1. **Antes de abrir nada**, escribí en qué carpeta pondrías cada una de estas seis cosas y por qué: la configuración de nginx, la lista de precios que se publica, un script tuyo para revisar el servidor, el log (archivo de registro) de los pedidos, el programa nginx y una nota tuya sobre los cambios.
2. En el capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), leé §39.1, «Files And Directories», y §39.17, «Making And Mounting A File System». Anotá con tus palabras qué es la jerarquía de directorios y qué le hace `mount` al árbol. ¿Cuáles de tus seis respuestas confirma el libro?
3. En el [manual de Debian, §B.2.1](https://debian-handbook.info/browse/es-ES/stable/sect.filesystem-hierarchy.html), buscá las carpetas que elegiste y corregí tu lista. Marcá qué frase te hizo cambiar cada una.
4. Anotá qué esperás que diga `findmnt -T /srv`, que muestra en qué sistema de archivos está una carpeta. Comprobalo. Sin máquina virtual: en la salida de `mount` que muestra §39.17, decí en qué sistema de archivos estaría `/srv` y por qué.

**Para retomar:** guardá las seis respuestas, con las correcciones y su frase.

## 2. El punto de partida (35 min)

**Con máquina virtual.** Hace falta `sudo`. Si tu cuenta no puede usarlo, abrí aparte una terminal de root con `su -` solo para esos comandos y sacales el `sudo`. En esa terminal `~` es `/root`: escribí siempre la ruta completa, `/home/<tu-cuenta>/registro/...`, también después de `>` y en el `cp` del tramo 4.

1. Abrí tu registro en un archivo de texto **fuera** de la máquina virtual. Escribí la **entrada 0**: qué cambió desde la instalación de la clase 3 hasta hoy. Usá tus notas de las clases 3, 9, 10 y 11, y buscá evidencia de lo que no anotaste:

   ```sh
   zgrep -h -E '^(Start-Date|Commandline)' /var/log/apt/history.log*
   apt-mark showmanual
   getent passwd | grep /home
   ls -l /usr/local/bin
   ```

   Marcá cada cosa como «anotado», «lo dice esta salida» o «no lo puedo reconstruir». ¿Qué clase de cambio no aparece en ninguna de las cuatro salidas?
2. Opcional: con la máquina virtual apagada, sacá una snapshot en VirtualBox y anotá su nombre. Va antes de actualizar, para poder volver también si falla la actualización. Al restaurarla se pierde lo que hagas después.
3. Poné el sistema al día con `sudo apt update` y `sudo apt upgrade`, y anotalo también en la entrada 0. Así, la foto que sigue no mezcla actualizaciones con tus cambios.
4. Sacá la primera foto. Escribí los comandos a mano:

   ```sh
   mkdir -p ~/registro/0-antes
   chmod 700 ~/registro
   cd ~/registro/0-antes
   dpkg-query -W -f '${db:Status-Abbrev} ${binary:Package} ${Version}\n' | LC_ALL=C sort > paquetes.txt
   systemctl list-unit-files --state=enabled --no-legend | awk '{print $1}' | LC_ALL=C sort > arranque.txt
   ss -Hltn | awk '{print $4}' | LC_ALL=C sort > puertos.txt
   sudo find /etc -type f -exec sha256sum {} + | LC_ALL=C sort -k2 > etc-contenido.txt
   sudo find /etc /srv /usr/local -printf '%M %u %g %p %l\n' | LC_ALL=C sort -k4 > permisos.txt
   ```

   `awk '{print $1}'` deja solo la primera columna, y `sort` los pone siempre en el mismo orden: sin eso, dos fotos iguales podrían parecer distintas.
5. **Probá el método antes de confiar en él.** Para las fotos que siguen podés recuperar los comandos desde el historial de la terminal (flecha arriba), cambiando solo la carpeta de destino en el `mkdir` y el `cd`, y en las rutas completas si usás la terminal de root. Sin cambiar nada, sacá otra foto en `~/registro/0-otra` con los mismos comandos y compará: `diff -r ~/registro/0-antes ~/registro/0-otra; echo "salida: $?"`. Anotá antes qué esperás. Si aparece alguna diferencia, averiguá de dónde sale: la vas a volver a ver en las próximas comparaciones y no es un cambio tuyo.

**Sin máquina virtual.** Escribí la entrada 0 para una instalación nueva de Debian 13 sin escritorio, con el árbol y las cuentas de la clase 9: qué pondrías como «antes». Para cada una de las cinco fotos, escribí un cambio que mostraría y uno que no. Explicá qué probaría el punto 5 y qué harías si diera una diferencia.

**Para retomar:** guardá la entrada 0 y la carpeta `0-antes`, o tus dos listas de cambios.

## 3. Tres cambios, tres entradas (60 min)

Después de cada cambio, sacá una foto nueva con los mismos comandos (`1-curl`, `2-nginx`, `3-sitio`), comparala con la anterior con `diff -r` y escribí la entrada con los seis datos.

**Primero, la predicción.** Hacé una tabla con tres filas, una por cambio, y cinco columnas, una por foto. Escribí en cada casilla «igual» o qué línea esperás que aparezca o desaparezca. Completala entera antes de empezar.

1. **curl**, un cliente para hacer pedidos desde la terminal: `sudo apt install curl`. Si ya lo tenías, anotá desde cuándo según `history.log` y seguí con el segundo cambio. Compará. Sin máquina virtual: **listado A**.
2. **nginx**: `sudo apt install nginx`. Compará y probá `curl -i http://127.0.0.1/`. Después comprobá con qué cuenta corre cada proceso: `ps -o user,pid,ppid,args -C nginx`. ¿Cuál es el principal? Sin máquina virtual: **listado B**.
3. **El sitio de la ferretería.** Fijate en `puertos.txt` que el 8080 esté libre; si no, elegí otro y anotalo.
   - Escribí el archivo con `sudo nano /etc/nginx/sites-available/ferreteria`, con las cuatro líneas de la lectura 2.
   - Activalo, y desactivá el sitio de ejemplo:

     ```sh
     sudo ln -s /etc/nginx/sites-available/ferreteria /etc/nginx/sites-enabled/ferreteria
     sudo rm /etc/nginx/sites-enabled/default
     sudo nginx -t
     ```

   - **Antes del reload**, anotá qué esperás de `curl -i http://127.0.0.1:8080/lista.txt` y de `curl -i http://127.0.0.1/`. Comprobalo.
   - Corré `sudo systemctl reload nginx`, anotá qué esperás ahora de los mismos dos pedidos y comprobalo.
   - Sacá la foto y compará. ¿En cuál de las cinco aparece que el sitio de ejemplo se desactivó? Sin máquina virtual: **listado C**.
4. **Qué se puede leer.** Con `root` en `precios`, anotá qué contesta nginx a `/lista.txt`, `/nada.txt`, `/sueldos.txt` y `/`, y por qué. Comprobalo con `curl -i` y mirá las últimas líneas de `sudo tail /var/log/nginx/error.log`. ¿Alguno de los que fallan se debe a permisos? Mostrá la línea del log en la que te basás. Sin máquina virtual: **listado D**.
5. Releé tus tres entradas. ¿Podría otra persona deshacerlas en orden inverso, sin preguntarte nada? Corregí lo que falte. No las deshagas.

**Para retomar:** guardá la tabla con las casillas en las que fallaste, las comparaciones y las tres entradas.

## 4. Que vuelva solo (30 min)

**La tabla, antes de probar.** Una fila por momento y tres columnas: `systemctl is-active nginx`, `systemctl is-enabled nginx` y qué contesta `curl -i http://127.0.0.1:8080/lista.txt`.

1. Ahora, sin tocar nada.
2. Después de `sudo systemctl disable nginx`.
3. Después de reiniciar la máquina virtual (`sudo reboot`).
4. Después de `sudo systemctl start nginx`.
5. Después de `sudo systemctl enable nginx` y otro reinicio.

Comprobá cada fila. Los momentos 2 y 4 están separados por un reinicio. ¿Se distinguen con estas tres columnas? Si no, ¿qué otra prueba los distingue? Sin máquina virtual: **listado E**.

**El archivo roto.** Guardá una copia en tu carpeta: `cp /etc/nginx/sites-available/ferreteria ~/registro/ferreteria.bien`. Sacale el punto y coma a la línea de `root`. Anotá qué esperás de `sudo nginx -t`, de `sudo systemctl reload nginx` y del `curl` de siempre, y comprobalo. ¿Qué pasaría si reiniciaras ahora? Contestalo sin probarlo. Después devolvé el archivo con `sudo cp ~/registro/ferreteria.bien /etc/nginx/sites-available/ferreteria`, y comprobá el `-t`, el `reload` y el `curl`. Sin máquina virtual: **listado F**.

Terminá con una foto `4-final`. Compará con `3-sitio`: ¿qué esperás, si dejaste todo como estaba?

**Para retomar:** guardá la tabla y la foto final. El servidor tiene que quedar andando y habilitado.

## 5. El registro de Iván (35 min)

Las dos vías hacen este tramo igual, en papel. Caso ficticio.

Iván montó un servidor en la máquina virtual `recepcion` del consultorio de Nora, para que se vean los horarios. El plan era que los horarios quedaran en `127.0.0.1:8082`, y que el servidor volviera solo después de un corte de luz. Este es su registro:

| Hora | Qué hice | Antes | Comprobé | Se deshace con |
| --- | --- | --- | --- | --- |
| 10:05 | `sudo apt install nginx` | No había servidor web | `curl -i http://127.0.0.1/` da 200 | `sudo apt purge nginx` |
| 10:20 | Creé `/etc/nginx/sites-available/turnos` (puerto `127.0.0.1:8081`, carpeta `/srv/turnos/publico`), lo enlacé en `sites-enabled`, borré el enlace `default` e hice `reload` | Solo el sitio `default` | `curl -i http://127.0.0.1:8081/horarios.txt` da 200 | Borrar el enlace, volver a crear el de `default` y `reload` |
| 10:40 | Cambié `8081` por `8082` en `turnos` | `8081` | `sudo nginx -t` dice «test is successful» | Volver a `8081` |
| 10:55 | Revisé el arranque | — | `arranque.txt` da igual que antes de empezar: el arranque quedó bien | — |

A las 11:00 sacó las fotos y las comparó con las de las 10:00. Entre las 10:55 y las 11:10 nadie tocó la máquina, y desde las 9 no se reinició. **Listado de ejemplo**, armado para el caso y recortado: están todas las diferencias, salvo los otros archivos que trae `nginx-common` y los enlaces de `/etc/rc*.d`.

```text
$ diff -r fotos/10-00 fotos/11-00
paquetes.txt
> ii  nginx 1.26.3-3+deb13u12
> ii  nginx-common 1.26.3-3+deb13u12
puertos.txt
> 127.0.0.1:8081
etc-contenido.txt
> (hash)  /etc/nginx/nginx.conf
> (hash)  /etc/nginx/sites-available/default
> (hash)  /etc/nginx/sites-available/turnos
permisos.txt
> -rw-r--r-- root root /etc/nginx/nginx.conf
> -rw-r--r-- root root /etc/nginx/sites-available/default
> -rw-rw-rw- root root /etc/nginx/sites-available/turnos
> lrwxrwxrwx root root /etc/nginx/sites-enabled/turnos /etc/nginx/sites-available/turnos
< -rw-r----- nora nora /srv/turnos/fichas.txt
> -rw-r--r-- nora nora /srv/turnos/fichas.txt

$ systemctl is-active nginx
active
$ cat /etc/nginx/sites-available/turnos
server {
    listen 127.0.0.1:8082;
    root /srv/turnos/publico;
}
```

`/srv/turnos` y `/srv/turnos/publico` son `drwxr-xr-x`, de nora. Entregá:

- un dictamen de cada entrada: qué sostiene la evidencia y qué no;
- lo que cambió y el registro no dice;
- qué pasa si esta noche se corta la luz y la máquina vuelve a encenderse, en el 8081 y en el 8082;
- los comandos, en orden, para llegar a lo que pedía el plan, cada uno con su comprobación, y las entradas que escribirías;
- qué no podés saber con esta evidencia.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Listados de ejemplo para la vía sin máquina virtual

Ninguno es la salida de una máquina. A, B y C se armaron con el índice y el contenido de los paquetes de Debian 13 (diciembre de 2026), para una instalación sin escritorio y con las utilidades estándar. D, E y F, con la documentación y el código fuente de nginx y de systemd. Con las actualizaciones de seguridad podés ver versiones posteriores. Están recortados: solo las líneas que agrega (`>`) o saca (`<`) cada comparación, bajo el nombre de cada foto. Una foto que no figura dio igual.

**Listado A.** `0-antes` contra `1-curl`:

```text
paquetes.txt
> ii  curl 8.14.1-2+deb13u7
> ii  libcurl4t64:amd64 8.14.1-2+deb13u7
> ii  libldap-common 2.6.10+dfsg-1
> ii  libldap2:amd64 2.6.10+dfsg-1
  (y otras 6 bibliotecas)
etc-contenido.txt
< (un hash)  /etc/ld.so.cache
> (otro hash)  /etc/ld.so.cache
> ab6e6cc0dad4  /etc/ldap/ldap.conf
permisos.txt
> drwxr-xr-x root root /etc/ldap
> -rw-r--r-- root root /etc/ldap/ldap.conf
```

`/etc/ld.so.cache` es la lista de bibliotecas que el sistema rehace cuando se instala una nueva.

**Listado B.** `1-curl` contra `2-nginx`: el de la lectura 1. Además:

```text
$ curl -i http://127.0.0.1/
HTTP/1.1 200 OK
(recortado)
$ ps -o user,pid,ppid,args -C nginx
USER         PID    PPID COMMAND
root         812       1 nginx: master process /usr/sbin/nginx -g daemon on; master_process on;
www-data     813     812 nginx: worker process
```

**Listado C.** Antes del `reload`, el pedido al 8080 no se puede conectar y el del 80 da 200. Después, al revés. `2-nginx` contra `3-sitio`:

```text
puertos.txt
< 0.0.0.0:80
< [::]:80
> 127.0.0.1:8080
etc-contenido.txt
> a3dba4b84748  /etc/nginx/sites-available/ferreteria
permisos.txt
> -rw-r--r-- root root /etc/nginx/sites-available/ferreteria
< lrwxrwxrwx root root /etc/nginx/sites-enabled/default /etc/nginx/sites-available/default
> lrwxrwxrwx root root /etc/nginx/sites-enabled/ferreteria /etc/nginx/sites-available/ferreteria
```

**Listado D.** Código de cada pedido y lo que agrega a `error.log`, sin la fecha ni los datos del pedido:

```text
/lista.txt    200
/nada.txt     404   open() "/srv/ferreteria/precios/nada.txt" failed (2: No such file or directory)
/sueldos.txt  404   open() "/srv/ferreteria/precios/sueldos.txt" failed (2: No such file or directory)
/             403   directory index of "/srv/ferreteria/precios/" is forbidden
```

**Listado E.** Tres salidas sin decir de qué momento son. Asignale a cada una los momentos de tu tabla que correspondan. Una misma salida puede servir para más de uno:

```text
(x)  active    enabled   200
(y)  inactive  disabled  no se puede conectar
(z)  active    disabled  200
```

**Listado F.** Con el punto y coma borrado:

```text
$ sudo nginx -t
nginx: [emerg] unexpected "}" in /etc/nginx/sites-enabled/ferreteria:4
nginx: configuration file /etc/nginx/nginx.conf test failed
$ sudo systemctl reload nginx; echo "salida: $?"
Job for nginx.service failed.
(recortado)
salida: 1
$ curl -i http://127.0.0.1:8080/lista.txt
HTTP/1.1 200 OK
(recortado)
```

> **Fuente:** *Operating Systems: Three Easy Pieces*, de Remzi y Andrea Arpaci-Dusseau, solo se enlaza (sin licencia abierta). *El manual del Administrador de Debian*, de Raphaël Hertzog y Roland Mas, se enlaza en castellano, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Los formatos de cada foto salen de [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html), [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html), [ss(8)](https://manpages.debian.org/trixie/iproute2/ss.8.en.html) y [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); los mensajes de nginx, de su [código fuente](https://github.com/nginx/nginx/tree/release-1.26.3/src). Todo eso solo se enlaza. Los casos, el sitio y los listados son propios.
