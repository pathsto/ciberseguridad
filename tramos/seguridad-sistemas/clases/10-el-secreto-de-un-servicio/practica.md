# La clave de turnos, de un lugar a otro

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona.
- **Con salidas guardadas:** escribís la misma unidad y las mismas predicciones, y donde dice «corré» leés la salida que se nombra ahí, al final de la práctica. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

La clave es inventada y no abre nada fuera de tu máquina. Tratala igual como si fuera de verdad: en tus notas escribí `k1` o `k2`, nunca la clave.

**Si algo falla** y la consigna no lo anticipa, no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash vivero.sh borrar` saca lo que creó el laboratorio y podés empezar de nuevo.

## 1. Leer y preparar (30 min)

1. En [System and Service Credentials](https://systemd.io/CREDENTIALS/), en inglés, leé la introducción y «Configuring per-Service Credentials». Anotá con tus palabras:
   - dos motivos por los que una variable de entorno es problemática;
   - cuándo recibe el servicio la credencial, y si puede cambiar mientras corre;
   - para qué sirve `SetCredential=` y para qué no.
2. En la [guía de secretos de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), en inglés, leé §2.7, «Secret Lifecycle». Anotá las cinco etapas y, al lado de cada una, quién la haría en el vivero: el servicio, systemd, quien emite la clave o una persona.
3. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás). Después instalá lo que falta:

   ```sh
   sudo apt install python3 curl git
   ```

4. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/10-el-secreto-de-un-servicio
   ```

   Con salidas guardadas, bajá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) en tu computadora y abrí esa misma carpeta.
5. Leé `vivero.sh` antes de correrlo: va a correr como root. Después:

   ```sh
   sudo bash vivero.sh crear
   curl -i http://127.0.0.1/
   ```

   `curl -i` hace un pedido y muestra el código de la respuesta: tiene que ser 200, con la planilla y la humedad. Con salidas guardadas, creá vos la copia que vas a editar: en una terminal, `mkdir -p trabajo && cp -n turnos.service trabajo/`. En la tuya, donde iría la clave dice `CLAVE-DE-HUMEDAD`.

El script crea tres cuentas sin contraseña. `turnos` es la del servicio. `visita` no tiene ningún permiso especial. `soporte` está en el grupo `systemd-journal`, que lee todo el registro.

**Para retomar:** guardá tus notas de las dos lecturas.

## 2. Dónde se ve (40 min)

1. Leé `turnos.py` hasta la función `pedir_humedad`. ¿De qué tres lugares puede tomar la clave, y en qué orden? ¿Qué hace `--detalle`?
2. Copiá esta tabla y completala con tu predicción, `sí` o `no`, antes de buscar nada. La unidad es la que instaló el script, con la clave en los argumentos:

   | Lugar | ¿La ve `visita`? | ¿La ve `soporte`? |
   | --- | --- | --- |
   | Argumentos del proceso | | |
   | Entorno del proceso | | |
   | Archivo de la unidad | | |
   | Lo que contesta systemd | | |
   | Registro de `turnos` | | |
   | Historial de Git | | |

3. Buscala con la cuenta `visita`, un comando por lugar. El primero guarda el número del proceso, para usarlo en los dos que siguen:

   ```sh
   pid=$(systemctl show -P MainPID turnos)
   sudo -u visita ps -ww -o user,args -p $pid
   sudo -u visita cat /proc/$pid/environ
   sudo -u visita systemctl cat turnos
   sudo -u visita systemctl show turnos -p ExecStart -p Environment
   sudo -u visita journalctl -u turnos -n 3 -o cat --no-pager
   ```

   En `ps`, `-ww` evita que corte el renglón y `-o user,args` pide la cuenta y el comando. `/proc/$pid/environ` es el entorno del proceso. `systemctl cat` muestra el archivo de la unidad, y `systemctl show`, lo que systemd tiene cargado. En `journalctl`, `-u` elige el servicio, `-n 3` pide los tres últimos renglones y `-o cat`, solo el mensaje. Con salidas guardadas: **salida A**.
4. Repetí el último con `soporte` en lugar de `visita`. ¿Qué cambió, y por qué?
5. Falta Git. La carpeta `/srv/vivero-quintral/unidades` es un repositorio con las unidades del vivero:

   ```sh
   sudo git -C /srv/vivero-quintral/unidades log --oneline
   sudo git -C /srv/vivero-quintral/unidades show HEAD:turnos.service
   sudo git -C /srv/vivero-quintral/unidades log -p -S viv_
   ```

   `-C` dice en qué carpeta trabajar. `log --oneline` lista los commits. `show HEAD:turnos.service` muestra el archivo como está en el último. `log -p -S viv_` busca los commits que agregaron o sacaron ese texto, con sus cambios. `q` cierra la pantalla. ¿En cuáles está la clave? Con salidas guardadas: **salida B**.
6. Ahora todo junto. `buscar.py` hace la misma búsqueda con cuatro cuentas y dice `k1` donde la encuentra, sin mostrarla. El README explica cada renglón. Corré y compará con tu tabla:

   ```sh
   sudo python3 buscar.py | tee trabajo/tabla-1.txt
   ```

   `tee` muestra la salida y también la guarda. Con salidas guardadas: **salida C**.
7. **Al entorno.** En `trabajo/turnos.service`, con un editor como `nano`, sacá `--clave` y lo que le sigue, y agregá arriba de `ExecStart=` una línea `Environment=TURNOS_CLAVE=` con la clave pegada al final. Predecí qué renglones de la tabla van a cambiar. Después instalala, hacé un pedido y buscá otra vez:

   ```sh
   sudo install -m 644 trabajo/turnos.service /etc/systemd/system/turnos.service
   sudo systemctl daemon-reload
   sudo systemctl restart turnos
   curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/
   sudo python3 buscar.py | tee trabajo/tabla-2.txt
   diff trabajo/tabla-1.txt trabajo/tabla-2.txt
   ```

   `install -m 644` copia el archivo con esos permisos. `daemon-reload` le pide a systemd que vuelva a leer las unidades. `--retry` y `--retry-connrefused` hacen que `curl` insista unos segundos: `restart` termina antes de que `turnos` abra el puerto. Si avisa que va a reintentar, esperá: importa la última respuesta. `diff` muestra solo los renglones que cambiaron: con `<` los de antes y con `>` los de ahora. Con salidas guardadas: **salida D**.
8. Alguien propone cerrar el archivo de la unidad con `sudo chmod 600`. Escribí qué renglones cambiarían y cuáles no, y leé la **salida E**. Es una salida guardada también para quien tiene máquina virtual.

**Para retomar:** guardá las dos tablas. Si reiniciaste la máquina virtual, `turnos` arranca con la última unidad que copiaste.

## 3. Entregarla con LoadCredential (35 min)

1. Creá la carpeta y un archivo vacío que lea solo root. Después pegá adentro la clave que está en tu unidad:

   ```sh
   sudo install -d -m 700 /etc/turnos
   sudo install -m 600 /dev/null /etc/turnos/clave-humedad
   sudo nano /etc/turnos/clave-humedad
   sudo ls -l /etc/turnos
   ```

   `install -d` crea una carpeta. `/dev/null` es un archivo que siempre está vacío: copiarlo deja uno vacío con los permisos ya puestos. ¿Por qué se crean los permisos antes de escribir la clave, y no después? ¿Y por qué no se hizo con `echo` y la clave en el comando?
2. En `trabajo/turnos.service`, sacá la línea `Environment=` y agregá la que entrega la credencial. El programa la busca con el nombre `clave-humedad`. Decidí también qué hacer con `--detalle`, y escribí por qué.
3. Antes de instalarla, hacé la tabla de predicción con ocho renglones: los seis de antes, el archivo de la clave y la copia que systemd le deja al servicio. Las columnas son las cuatro cuentas.
4. Instalala con los mismos comandos de la parte 2, punto 7, hasta el `curl`. Tiene que contestar 200. Mirá de dónde tomó la clave y buscá otra vez:

   ```sh
   sudo journalctl -u turnos -n 3 -o cat --no-pager
   sudo python3 buscar.py | tee trabajo/tabla-3.txt
   ```

   Con salidas guardadas: `bash check.sh archivo`, si tenés Python 3, lee tu unidad sin correrla. Después, **salida F**.
5. Probá con `visita` los dos lugares nuevos y la unidad como quedó:

   ```sh
   sudo -u visita cat /etc/turnos/clave-humedad
   sudo -u visita cat /run/credentials/turnos.service/clave-humedad
   sudo -u visita systemctl cat turnos
   ```

   ¿Qué averigua `visita` sobre la clave con el último? ¿Le alcanza para leerla?
6. En `tabla-3.txt`, ¿en qué lugares sigue apareciendo `k1` para una cuenta que no debería verla? ¿Cuál de tus cambios podría haberla sacado de ahí?
7. Hay otra copia que `buscar.py` no mira, porque la hiciste vos. ¿Dónde estuvo la clave mientras trabajabas?

**Para retomar:** guardá `trabajo/turnos.service` y `trabajo/tabla-3.txt`.

## 4. Rotarla (25 min)

`emisor.py` hace de quien emite las claves de `humedad`. Las llama `k1`, `k2`, y nunca las muestra.

1. Mirá qué hay, emití una nueva y probá las dos. `probar` hace un pedido con la clave de un archivo:

   ```sh
   sudo python3 emisor.py lista
   sudo python3 emisor.py emitir /etc/turnos/clave-humedad.nueva
   sudo python3 emisor.py probar /etc/turnos/clave-humedad
   sudo python3 emisor.py probar /etc/turnos/clave-humedad.nueva
   ```

   Antes del tercero y del cuarto, escribí qué esperás de cada uno. Con salidas guardadas, para toda esta parte: **salida G**, de a un comando por vez.
2. Poné la nueva en el lugar de la anterior. `mv` cambia el nombre:

   ```sh
   sudo mv /etc/turnos/clave-humedad /etc/turnos/clave-humedad.vieja
   sudo mv /etc/turnos/clave-humedad.nueva /etc/turnos/clave-humedad
   ```

3. Sin reiniciar, predecí con cuál va a pedir `turnos`. Comprobalo. El segundo comando muestra el último renglón de `humedad`, que anota el nombre de la clave:

   ```sh
   curl -s http://127.0.0.1/
   sudo journalctl -u humedad -n 1 -o cat --no-pager
   ```

4. Corré `sudo systemctl restart turnos`, esperá unos segundos y repetí los dos comandos. Si el primero no muestra la planilla, repetilo antes de mirar el registro.
5. Retirá la anterior y hacé **las dos pruebas de la rotación**. Escribí antes qué código esperás en cada una:

   ```sh
   sudo python3 emisor.py retirar k1
   sudo python3 emisor.py probar /etc/turnos/clave-humedad.vieja
   curl -i http://127.0.0.1/
   ```

6. Si hubieras retirado `k1` antes del punto 4, ¿qué habría contestado `turnos`? Escribilo y leé la **salida H**, también si tenés máquina virtual.
7. Buscá por última vez y borrá la vieja:

   ```sh
   sudo python3 buscar.py | tee trabajo/tabla-4.txt
   sudo rm /etc/turnos/clave-humedad.vieja
   ```

   Con salidas guardadas: **salida I**. Los paréntesis marcan una clave retirada.

**Para retomar:** guardá `trabajo/tabla-4.txt` y el resultado de las dos pruebas.

## 5. Qué arregló cada cosa (15 min)

1. Armá la tabla que te llevás: los ocho lugares, y qué clave veía una cuenta que no debía en `tabla-1.txt` y en `tabla-4.txt`.
2. En el registro y en el historial la tabla casi no cambió. ¿Por qué ya no importa igual? Contestá en dos frases por qué borrar la clave del archivo no alcanzaba.
3. ¿Qué habría pasado con `k2` si dejabas `--detalle`?
4. Anotá qué esperás y corré `sudo bash check.sh`. Reinicia `turnos`, repite la búsqueda y prueba `k1`. Con salidas guardadas ya usaste `bash check.sh archivo`: ¿qué de todo esto no puede comprobar?
5. Copiá `trabajo` afuera de la máquina virtual y limpiá con `sudo bash vivero.sh borrar`.

**Para retomar:** guardá tu tabla y lo que dijo `check.sh`.

## 6. La boya (20 min)

**Sin ayuda.** En papel. Caso ficticio. Un club náutico tiene una boya que mide el viento. Dos servicios le piden datos con **la misma clave**, `k7`: `tablero`, que los muestra en una pantalla, y `alarma`, que avisa por radio cuando hay que volver a puerto. Hoy es sábado, hay veleros en el agua y se espera viento. Esto es lo que se sabe:

```ini
# tablero.service
[Service]
User=tablero
LoadCredential=clave-boya:/etc/boya/clave
ExecStart=/usr/bin/python3 /opt/tablero.py

# alarma.service
[Service]
User=alarma
EnvironmentFile=/etc/boya/entorno
ExecStart=/usr/bin/python3 /opt/alarma.py
```

- `/etc/boya` tiene permisos `drwx------`, a nombre de root;
- `alarma.py` llama a otro programa, `emitir-radio`, para hablar por la radio;
- el jueves alguien mandó `/etc/boya/entorno` por correo a tres personas, para pedir ayuda;
- con `k7` se puede leer el viento y nada más. La boya acepta varias claves a la vez;
- el registro de la boya anota el nombre de la clave y no la dirección de quien pide. Desde el jueves no muestra nada raro.

1. ¿Quién puede tener `k7` hoy? Hacé la lista y decí de dónde sale cada uno.
2. «El registro no muestra nada raro: nadie la usó». ¿Qué le contestás?
3. ¿Retirás `k7` ahora mismo o superponés? Decidilo con dos datos del caso y escribí los pasos en orden, con lo que mirás antes de cada uno.
4. ¿Qué pruebas cierran la rotación? Son más de dos.
5. ¿Qué cambiarías después, con calma, en la unidad de `alarma` y en la forma de repartir las claves?
6. ¿Qué dato del caso, si fuera otro, daría vuelta tu respuesta del punto 3?

## Salidas guardadas

Son de una corrida del laboratorio en Debian 13, con systemd 257, dentro de un contenedor. Se corrió como root, así que los comandos de administración figuran sin `sudo`. En tu máquina vas a ver otra clave, otros números y otras fechas.

### Salida A: la búsqueda a mano

```text
$ sudo -u visita ps -ww -o user,args -p 190
USER     COMMAND
turnos   /usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1

$ sudo -u visita cat /proc/190/environ
cat: /proc/190/environ: Permission denied
(salida: 1)

$ sudo -u visita systemctl cat turnos
# /etc/systemd/system/turnos.service
[Unit]
Description=Turnos de riego de Vivero Quintral
After=humedad.service

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1

[Install]
WantedBy=multi-user.target

$ sudo -u visita systemctl show turnos -p ExecStart -p Environment
ExecStart={ path=/usr/bin/python3 ; argv[]=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1 ; ignore_errors=no ; start_time=[Wed 2026-12-23 21:05:40 UTC] ; stop_time=[n/a] ; pid=190 ; code=(null) ; status=0/0 }
Environment=

$ sudo -u visita journalctl -u turnos -n 3 -o cat --no-pager
No journal files were opened due to insufficient permissions.
(salida: 1)

$ journalctl -u turnos -n 3 -o cat --no-pager
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1
turnos: pido http://127.0.0.1:8640/humedad con la clave viv_7197ac512c68918cb326e9aa3266e7f1

$ id soporte
uid=994(soporte) gid=994(soporte) groups=994(soporte),999(systemd-journal)
```

El penúltimo comando es el registro, visto por root. `soporte` ve los mismos renglones: la última línea muestra que está en el grupo `systemd-journal`.

### Salida B: el historial de Git

```text
$ git -C /srv/vivero-quintral/unidades log --oneline
cfead1a Saco la clave de la unidad
bd83ca0 Unidad de turnos

$ git -C /srv/vivero-quintral/unidades show HEAD:turnos.service
[Unit]
Description=Turnos de riego de Vivero Quintral
After=humedad.service

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave CLAVE-DE-HUMEDAD

[Install]
WantedBy=multi-user.target

$ git -C /srv/vivero-quintral/unidades log -p -S viv_
commit cfead1aea79c8e8dd618f60f5161a5655c8a278a
Author: Rocío <rocio@vivero.example>
Date:   Wed Dec 23 21:05:40 2026 +0000

    Saco la clave de la unidad

diff --git a/turnos.service b/turnos.service
index 75c8eb9..1f2405b 100644
--- a/turnos.service
+++ b/turnos.service
@@ -10,7 +10,7 @@ NoNewPrivileges=yes
 ProtectSystem=strict
 PrivateTmp=yes
 StateDirectory=turnos
-ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1
+ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave CLAVE-DE-HUMEDAD
 
 [Install]
 WantedBy=multi-user.target

commit bd83ca032693905c8942b9f23f1aa182e43672cc
Author: Rocío <rocio@vivero.example>
Date:   Wed Dec 23 21:05:40 2026 +0000

    Unidad de turnos

diff --git a/turnos.service b/turnos.service
new file mode 100644
index 0000000..75c8eb9
--- /dev/null
+++ b/turnos.service
@@ -0,0 +1,16 @@
+[Unit]
+Description=Turnos de riego de Vivero Quintral
+After=humedad.service
+
+[Service]
+User=turnos
+AmbientCapabilities=CAP_NET_BIND_SERVICE
+CapabilityBoundingSet=CAP_NET_BIND_SERVICE
+NoNewPrivileges=yes
+ProtectSystem=strict
+PrivateTmp=yes
+StateDirectory=turnos
+ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_7197ac512c68918cb326e9aa3266e7f1
+
+[Install]
+WantedBy=multi-user.target
```

### Salida C: la búsqueda, con la clave en los argumentos

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  k1          k1          k1          k1
entorno     no          no          no          no
unidad      k1          k1          k1          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Salida D: con la clave en el entorno

```text
$ sudo -u visita systemctl show turnos -p ExecStart -p Environment
ExecStart={ path=/usr/bin/python3 ; argv[]=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle ; ignore_errors=no ; start_time=[Wed 2026-12-23 21:05:42 UTC] ; stop_time=[n/a] ; pid=394 ; code=(null) ; status=0/0 }
Environment=TURNOS_CLAVE=viv_7197ac512c68918cb326e9aa3266e7f1

$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          k1          k1
unidad      k1          k1          k1          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Salida E: la unidad con `chmod 600`

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          k1          k1
unidad      no          no          no          k1
systemd     k1          k1          k1          k1
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          no
credencial  no          no          no          no
```

### Salida F: con LoadCredential

```text
$ ls -l /etc/turnos
total 4
-rw------- 1 root root 37 Dec 23 21:05 clave-humedad

$ curl -si http://127.0.0.1/
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:48 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 111

dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u turnos -n 3 -o cat --no-pager
Started turnos.service - Turnos de riego de Vivero Quintral.
turnos: tomé la clave de la credencial de systemd
turnos: atiendo en 127.0.0.1:80

$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          no          no
unidad      no          no          no          no
systemd     no          no          no          no
registro    no          k1          no          k1
historial   k1          k1          k1          k1
archivo     no          no          no          k1
credencial  no          no          k1          k1

$ sudo -u visita cat /etc/turnos/clave-humedad
cat: /etc/turnos/clave-humedad: Permission denied
(salida: 1)

$ sudo -u visita cat /run/credentials/turnos.service/clave-humedad
cat: /run/credentials/turnos.service/clave-humedad: Permission denied
(salida: 1)

$ sudo -u visita grep LoadCredential /etc/systemd/system/turnos.service
LoadCredential=clave-humedad:/etc/turnos/clave-humedad

$ ls -la /run/credentials/turnos.service
total 4
dr-xr-x---+ 2 root root 60 Dec 23 21:05 .
drwxr-xr-x  3 root root 60 Dec 23 21:05 ..
-r--r-----+ 1 root root 37 Dec 23 21:05 clave-humedad
```

El `+` de los dos últimos renglones avisa que hay un permiso extra, aparte de los que se ven: es el que deja entrar a la cuenta `turnos`.

### Salida G: la rotación, en orden

```text
$ python3 emisor.py lista
k1  vigente

$ python3 emisor.py emitir /etc/turnos/clave-humedad.nueva
k2 emitida y guardada en /etc/turnos/clave-humedad.nueva. No la muestro.

$ python3 emisor.py probar /etc/turnos/clave-humedad
200: la aceptan

$ python3 emisor.py probar /etc/turnos/clave-humedad.nueva
200: la aceptan

$ mv /etc/turnos/clave-humedad /etc/turnos/clave-humedad.vieja

$ mv /etc/turnos/clave-humedad.nueva /etc/turnos/clave-humedad

$ curl -s http://127.0.0.1/
dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 200, clave k1

$ systemctl restart turnos

$ curl -s http://127.0.0.1/
dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 200, clave k2

$ python3 emisor.py retirar k1
k1 retirada.

$ python3 emisor.py probar /etc/turnos/clave-humedad.vieja
401: la rechazan

$ curl -si http://127.0.0.1/
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:52 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 111

dia;sector;hora
lunes;almacigos;08:00
miercoles;frutales;07:30
viernes;almacigos;08:00
Humedad del suelo: 41 %
```

### Salida H: retirar antes de reiniciar

Es de otra vuelta: `turnos` estaba usando `k2` y se retiró `k2` sin entregarle otra.

```text
$ python3 emisor.py retirar k2
k2 retirada.

$ curl -si http://127.0.0.1/
HTTP/1.0 502 Bad Gateway
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 21:05:55 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 41

No pude pedir la humedad: contestó 401.

$ journalctl -u humedad -n 1 -o cat --no-pager
humedad: 401, clave k2, retirada
```

Después se puso el archivo con la clave nueva, sin reiniciar, y siguió contestando 502. Al reiniciarlo volvió a 200.

### Salida I: la búsqueda después de rotar

```text
$ python3 buscar.py
            visita      soporte     turnos      root
argumentos  no          no          no          no
entorno     no          no          no          no
unidad      no          no          no          no
systemd     no          no          no          no
registro    no          (k1)        no          (k1)
historial   (k1)        (k1)        (k1)        (k1)
archivo     no          no          no          (k1) k2
credencial  no          no          k2          k2
```
