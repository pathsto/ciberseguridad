# El servicio de turnos, línea por línea

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona.
- **Con salidas guardadas:** escribís la misma unidad y las mismas predicciones, y donde dice «corré» leés la salida que se nombra ahí, al final de la práctica o en la carpeta `ejemplo`. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**Si algo falla** y la consigna no lo anticipa, no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash vivero.sh borrar` saca lo que creó el laboratorio y podés empezar de nuevo.

## 1. Leer y preparar (35 min)

1. En [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html), en inglés, buscá con la búsqueda del navegador y leé la entrada de cada una: `DynamicUser=`, `CapabilityBoundingSet=`, `NoNewPrivileges=`, `ProtectSystem=` e `InaccessiblePaths=`. Es una página muy larga: no la leas entera. Anotá con tus palabras:
   - qué restricciones trae puestas `DynamicUser=`;
   - qué carpetas deja afuera `ProtectSystem=strict`, y con qué directivas se exceptúan otras;
   - qué pasa con una ruta que lleva un guion adelante;
   - con qué recomienda combinar estas restricciones, y por qué.
2. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás). Después instalá lo que falta:

   ```sh
   sudo apt install python3 curl
   ```

3. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/06-solo-lo-necesario
   ```

   Con salidas guardadas, bajá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) en tu computadora y abrí esa misma carpeta.
4. Leé `vivero.sh` antes de correrlo: va a correr como root. Después:

   ```sh
   sudo bash vivero.sh crear
   ```

   Con salidas guardadas, creá vos la copia que vas a editar: hacé una carpeta `trabajo` adentro de la del laboratorio y copiá ahí `turnos.service`. En una terminal, `mkdir -p trabajo && cp -n turnos.service trabajo/`.

**Para retomar:** guardá tus notas de la lectura.

## 2. ¿Hace falta? (15 min)

Caso ficticio. `servicios.csv` es la lista de Irupé, con los servicios propios del equipo y para qué está cada uno.

1. Corré los tres comandos y buscá los servicios del vivero entre los del sistema:

   ```sh
   systemctl list-units --type=service --state=running
   systemctl list-unit-files --type=service --state=enabled
   sudo ss -ltnp
   ```

   Son listas largas: `q` cierra la que se abre en pantalla completa. Con salidas guardadas: **salida A**.
2. Para `etiquetas`, juntá cuatro datos y escribí al lado de cada uno qué te dice: `systemctl cat etiquetas`, `sudo journalctl -u etiquetas`, `systemctl list-dependencies --reverse etiquetas` y su renglón en `servicios.csv`. ¿Cuál de los cuatro decide?
3. Copiá esta tabla y completala con tu predicción, `sí` o `no`, antes de correr nada:

   | Después de | ¿Corre ahora? (`is-active`) | ¿Arranca con el equipo? (`is-enabled`) |
   | --- | --- | --- |
   | `sudo systemctl stop etiquetas` | | |
   | `sudo systemctl start etiquetas` y después `sudo systemctl disable etiquetas` | | |
   | `sudo systemctl disable --now etiquetas` | | |

4. Corré las tres filas en orden y, después de cada una, `systemctl is-active etiquetas` y `systemctl is-enabled etiquetas`. Con salidas guardadas: **salida B**.
5. ¿Qué puerto dejó de aparecer en `sudo ss -ltnp`? Anotá el comando que lo deshace todo, por si alguien reclama.

**Para retomar:** guardá la tabla y tu motivo para desactivarlo.

## 3. Qué puede hoy `turnos` (25 min)

1. Leé `turnos.py` y su unidad, `turnos.service`. Escribí la tabla de lo que necesita: qué lee, dónde escribe y qué puerto abre.
2. Comprobá que contesta, mirá con qué cuenta corre y qué anotó. `curl -i` hace un pedido y muestra el código de la respuesta:

   ```sh
   curl -i http://127.0.0.1/
   ps -o user,pid,args -C python3
   sudo cat /var/lib/turnos/consultas.txt
   ```

   Con salidas guardadas: **salida G**.

3. Leé `sonda.py`. Intenta doce cosas y muestra `sí` o `no`, con el motivo; el README dice qué es cada renglón. Las tres primeras son lo que `turnos` necesita. Las seis del medio, lo que no. Las tres últimas son para mirar aparte. El laboratorio puso tres cosas para la prueba:
   - `/srv/vivero-quintral/comun`, una carpeta donde puede escribir cualquiera;
   - `/srv/vivero-quintral/pagos`, que es de otra tarea y quedó abierta a todas las cuentas;
   - `/tmp/aviso-de-otro-programa.txt`, que `sonda.sh` crea y borra en cada corrida.
4. Escribí qué esperás en cada renglón con la unidad como está. Después corré la sonda. `tee` muestra la salida y también la guarda:

   ```sh
   sudo bash sonda.sh | tee trabajo/paso-0.txt
   ```

   Con salidas guardadas: `ejemplo/paso-0.txt`.
5. ¿Cuántas de las seis cosas que no necesita puede hacer? ¿Alguna la hace `turnos.py`? Entonces, ¿qué estás mirando?

**Para retomar:** guardá la tabla de lo que necesita y `trabajo/paso-0.txt`.

## 4. Una cuenta y un permiso (35 min)

En cada paso agregás **una** línea debajo de `[Service]` en `trabajo/turnos.service`, con un editor, por ejemplo `nano trabajo/turnos.service`. Después repetís siempre lo mismo:

```sh
sudo install -m 644 trabajo/turnos.service /etc/systemd/system/turnos.service
sudo systemctl daemon-reload
sudo systemctl restart turnos
systemctl status turnos --no-pager
curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/
sudo bash sonda.sh | tee trabajo/paso-1.txt
diff trabajo/paso-0.txt trabajo/paso-1.txt
```

`install -m 644` copia el archivo con esos permisos. `daemon-reload` le pide a systemd que vuelva a leer las unidades. En cada vuelta sumá uno a los números de los dos últimos comandos: `diff` muestra solo lo que cambió. Los renglones con `<` son de antes y los que tienen `>`, de ahora.

Las opciones `--retry` hacen que `curl` insista unos segundos, porque `restart` termina antes de que `turnos` abra el puerto. Importa la última respuesta. En los pasos donde el servicio tiene que fallar, eso también es lo esperado: si no arrancó, `curl` avisa que reintenta y termina diciendo que no se pudo conectar (`Failed to connect`); si arrancó y contesta con un error 500, muestra la misma respuesta varias veces.

Con salidas guardadas, escribí la línea en tu archivo, anotá la predicción y compará `ejemplo/paso-0.txt` con `ejemplo/paso-1.txt`, y así. **Salida C** muestra qué contesta el servicio en los tres primeros pasos.

Llevá esta tabla. La tercera y la cuarta columna van **antes** de correr:

| Paso | Línea | ¿Va a contestar? | ¿Qué renglones de la sonda van a cambiar? | Qué pasó |
| --- | --- | --- | --- | --- |
| 1 | `User=turnos` | | | |
| 2 | `AmbientCapabilities=CAP_NET_BIND_SERVICE` | | | |
| 3 | `StateDirectory=turnos` | | | |
| 4 | `CapabilityBoundingSet=CAP_NET_BIND_SERVICE` | | | |
| 5 | `NoNewPrivileges=yes` | | | |

1. Antes del paso 1, creá la cuenta: de sistema, sin carpeta personal y con una shell que no abre ninguna terminal.

   ```sh
   sudo useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
   ```

2. **Pasos 1 y 2.** Acá se espera que el servicio deje de andar. No lo arregles de otra forma: buscá en `sudo journalctl -u turnos -n 20` qué renglón dice qué le falta, y anotá si `restart` te avisó. En el paso 1 hay un motivo a la vista y otro que aparece recién en el 2.
3. **Paso 3.** Tiene que volver a contestar. Mirá `ls -l /var/lib/turnos`: ¿de quién es ahora el archivo que había creado root? Con salidas guardadas: **salida G**.
4. **Pasos 4 y 5.** El servicio contesta igual que antes. ¿Cómo sabés que la línea hizo algo? Escribí con qué cambio de la sonda lo demostrás. ¿Por qué el paso 4 solo no frena `subir-a-root`?

**Para retomar:** guardá la tabla, `trabajo/turnos.service` y las sondas. Si reiniciaste la máquina virtual, `turnos` arranca con la última unidad que copiaste.

## 5. Achicar lo que ve (30 min)

Seguí con el mismo método y la misma tabla:

| Paso | Línea |
| --- | --- |
| 6 | `ProtectSystem=strict` |
| 7 | `PrivateTmp=yes` |
| 8 | `InaccessiblePaths=/srv/vivero-quintral/pagos` |

1. **Paso 6.** Antes de correrlo, escribí qué esperás de `escribir-comun`, de `leer-pagos` y de `leer-passwd`. Después mirá también el motivo que acompaña a cada `no`. ¿Cuál cambió de motivo sin cambiar de respuesta?
2. **Pasos 7 y 8.** Para cada uno, anotá los dos lados: qué dejó de poder y con qué comprobaste que sigue haciendo su trabajo. Con salidas guardadas, el lado que anda está en la **salida G**.
3. **Lo que todavía lee.** El solo lectura frena escribir. Con la unidad del paso 8, ¿qué archivos comunes sigue leyendo? La sonda muestra uno. Buscá otros dos en `/etc` que pueda abrir cualquier cuenta, con `ls -l /etc`, y escribí por qué esperás que `turnos` los lea. Con salidas guardadas, elegilos de estos tres renglones de `ls -l /etc`:

   ```text
   -rw-r--r-- 1 root root       5 Nov  8 20:20 debian_version
   -rw-r----- 1 root shadow   432 Dec 23 20:53 gshadow
   -rw-r--r-- 1 root root      13 Dec 23 20:53 hostname
   ```

4. **La trampa del guion.** Sin tocar tu archivo: si hubieras escrito `/srv/vivero-quintral/pago`, sin la `s`, ¿qué pasaría al arrancar? ¿Y con `-/srv/vivero-quintral/pago`? Escribí las dos respuestas y leé la **salida D**. Es una salida guardada también para quien tiene máquina virtual.
5. Corregir los permisos de `pagos` también corresponde, y lo tiene que decidir quien la usa. ¿Qué problema arregla eso y cuál arregla tu línea?

**Para retomar:** guardá la tabla completa y `trabajo/paso-8.txt`.

## 6. Qué falta (15 min)

1. Corré `systemd-analyze security turnos --no-pager`. Con salidas guardadas: **salida E**. Las `✗` son restricciones que la unidad no tiene. Elegí **una** que `turnos` pueda aceptar, según tu tabla de lo que necesita. Si dudás, `ProtectHome=yes` sirve: el vivero no guarda nada para `turnos` en `/home`.
2. Agregala como paso 9, con su predicción y sus dos lados. Si la sonda no tiene una prueba para la que elegiste, escribí qué habría que intentar para probarla. Con salidas guardadas, usá `ProtectHome=yes` y `ejemplo/paso-9.txt`.
3. El puntaje bajó. Leé la **salida F**: dos unidades con el mismo puntaje. ¿Qué puede hacer una que la otra no? ¿Qué te dice eso del número?
4. Anotá qué esperás y corré `sudo bash check.sh`. Vuelve a arrancar `turnos` con tu unidad, le hace un pedido y corre la sonda. Con salidas guardadas, `bash check.sh archivo`, si tenés Python 3: lee tu archivo, sin correrlo.
5. Copiá `trabajo` afuera de la máquina virtual y limpiá con `sudo bash vivero.sh borrar`.

**Para retomar:** guardá tu unidad final y lo que dijo `check.sh`.

## 7. La estación de mareas (20 min)

**Sin ayuda.** En papel. Caso ficticio. En un puerto chico, el servicio `mareas` calcula la altura del agua. Tenía una unidad que corría como root. Alguien copió la de `turnos`, cambió los nombres y sacó y agregó lo que le pareció:

```ini
[Service]
User=mareas
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
InaccessiblePaths=-/srv/mareas/contrato
ExecStart=/usr/bin/python3 /opt/mareas.py
```

Lo que se sabe del servicio:

- atiende en el puerto 8080;
- lee `/home/estacion/lecturas`, que puede leer cualquier cuenta;
- lee `/tmp/viento.csv`, que otro programa deja cada hora;
- escribe en `/srv/mareas/informes`, que es de la cuenta `mareas`;
- no tiene nada que hacer en `/srv/mareas/contratos`, que quedó abierta a todas las cuentas.

1. ¿Qué cosas que necesita dejan de andar, y qué línea rompe cada una?
2. ¿Qué línea da un permiso que no hace falta? ¿Qué línea parece proteger algo y no lo hace?
3. Escribí la unidad corregida. Si para algo hay más de un arreglo, elegí uno y decí qué deja abierto.
4. ¿Qué pruebas harías, de los dos lados?
5. ¿Por qué copiar una unidad que funciona en otro servicio falló de dos maneras opuestas?

## Salidas guardadas

Las salidas A a F son de una corrida del laboratorio en Debian 13, con systemd 257, dentro de un contenedor. Por eso hay pocos servicios del sistema y el equipo se llama `32c027f95a82`. En una máquina virtual vas a ver más servicios y otros números y fechas.

### Salida A: los servicios

```text
$ systemctl list-units --type=service --state=running --no-pager
  UNIT                     LOAD   ACTIVE SUB     DESCRIPTION
  etiquetas.service        loaded active running Etiquetas de Vivero Quintral
  getty@tty1.service       loaded active running Getty on tty1
  getty@tty2.service       loaded active running Getty on tty2
  getty@tty3.service       loaded active running Getty on tty3
  getty@tty4.service       loaded active running Getty on tty4
  getty@tty5.service       loaded active running Getty on tty5
  getty@tty6.service       loaded active running Getty on tty6
  systemd-journald.service loaded active running Journal Service
  turnos.service           loaded active running Turnos de riego de Vivero Quintral

Legend: LOAD   → Reflects whether the unit definition was properly loaded.
        ACTIVE → The high-level unit activation state, i.e. generalization of SUB.
        SUB    → The low-level unit activation state, values depend on unit type.

9 loaded units listed.

$ systemctl list-unit-files --type=service --state=enabled --no-pager
UNIT FILE              STATE   PRESET
etiquetas.service      enabled enabled
getty@.service         enabled enabled
systemd-pstore.service enabled enabled
turnos.service         enabled enabled

4 unit files listed.

$ ss -ltnp
State        Recv-Q       Send-Q             Local Address:Port             Peer Address:Port       Process
LISTEN       0            128                    127.0.0.1:8631                  0.0.0.0:*           users:(("python3",pid=156,fd=3))
LISTEN       0            5                      127.0.0.1:80                    0.0.0.0:*           users:(("python3",pid=155,fd=3))

$ systemctl cat etiquetas
# /etc/systemd/system/etiquetas.service
[Unit]
Description=Etiquetas de Vivero Quintral

[Service]
User=nobody
ExecStart=/usr/bin/python3 /opt/vivero-quintral/etiquetas.py

[Install]
WantedBy=multi-user.target

$ journalctl -u etiquetas --no-pager -o cat
/etc/systemd/system/etiquetas.service:5: Special user nobody configured, this is not safe!
Started etiquetas.service - Etiquetas de Vivero Quintral.
etiquetas: espero pedidos para la impresora

$ systemctl list-dependencies --reverse etiquetas --no-pager
etiquetas.service
● └─multi-user.target
●   └─graphical.target
```

El aviso `Special user nobody configured` es de systemd: `etiquetas` usa la cuenta `nobody`, que comparten varios programas. No cambia si hace falta o no.

### Salida B: `stop`, `disable` y `disable --now`

```text
$ systemctl stop etiquetas
$ systemctl is-active etiquetas
inactive
$ systemctl is-enabled etiquetas
enabled

$ systemctl start etiquetas
$ systemctl disable etiquetas
Removed '/etc/systemd/system/multi-user.target.wants/etiquetas.service'.
$ systemctl is-active etiquetas
active
$ systemctl is-enabled etiquetas
disabled

$ systemctl disable --now etiquetas
Removed '/etc/systemd/system/multi-user.target.wants/etiquetas.service'.
$ systemctl is-active etiquetas
inactive
$ systemctl is-enabled etiquetas
disabled
$ ss -ltnp
State        Recv-Q       Send-Q             Local Address:Port             Peer Address:Port       Process
LISTEN       0            5                      127.0.0.1:80                    0.0.0.0:*           users:(("python3",pid=238,fd=3))
```

### Salida C: qué contesta en los pasos 1 a 3

Paso 1, con `User=turnos`. `restart` no mostró ningún error:

```text
$ systemctl status turnos --no-pager
× turnos.service - Turnos de riego de Vivero Quintral
     Loaded: loaded (/etc/systemd/system/turnos.service; enabled; preset: enabled)
     Active: failed (Result: exit-code) since Wed 2026-12-23 20:34:58 UTC; 970ms ago
   Duration: 45ms
 Invocation: 7393a1d3f9204daf81ecca699cd30739
    Process: 445 ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py (code=exited, status=1/FAILURE)
   Main PID: 445 (code=exited, status=1/FAILURE)
   Mem peak: 8.5M
        CPU: 41ms

Dec 23 20:34:58 32c027f95a82 systemd[1]: Started turnos.service - Turnos de riego de Vivero Quintral.
Dec 23 20:34:58 32c027f95a82 python3[445]: turnos: no pude abrir el puerto 80: [Errno 13] Permission denied
Dec 23 20:34:58 32c027f95a82 systemd[1]: turnos.service: Main process exited, code=exited, status=1/FAILURE
Dec 23 20:34:58 32c027f95a82 systemd[1]: turnos.service: Failed with result 'exit-code'.
```

Paso 2, con `AmbientCapabilities=`. Primero el pedido, hecho una sola vez y sin `--retry`; después, el registro:

```text
$ curl -i http://127.0.0.1/
HTTP/1.0 500 Internal Server Error
Server: BaseHTTP/0.6 Python/3.13.5
Date: Wed, 23 Dec 2026 20:35:03 GMT
Content-Type: text/plain; charset=utf-8
Content-Length: 59

No pude atender el pedido. El motivo está en el registro.

turnos: atiendo en 127.0.0.1:80
turnos: no pude atender: [Errno 13] Permission denied: '/var/lib/turnos/consultas.txt'
127.0.0.1 - - [23/Dec/2026 20:35:02] "GET / HTTP/1.1" 500 -
```

Paso 3, con `StateDirectory=`: el mismo pedido devolvió 200 y la planilla.

### Salida D: una ruta mal escrita

Sin guion, `/srv/vivero-quintral/pago`:

```text
$ systemctl status turnos --no-pager
× turnos.service - Turnos de riego de Vivero Quintral
     Loaded: loaded (/etc/systemd/system/turnos.service; enabled; preset: enabled)
     Active: failed (Result: exit-code) since Wed 2026-12-23 20:35:30 UTC; 1s ago
   Duration: 13ms
 Invocation: c715229d29d6411ca4f60e0b054b687f
    Process: 1868 ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py (code=exited, status=226/NAMESPACE)
   Main PID: 1868 (code=exited, status=226/NAMESPACE)
   Mem peak: 2.2M
        CPU: 7ms

Dec 23 20:35:29 32c027f95a82 systemd[1]: Started turnos.service - Turnos de riego de Vivero Quintral.
Dec 23 20:35:30 32c027f95a82 (python3)[1868]: turnos.service: Failed to set up mount namespacing: /srv/vivero-quintral/pago: No such file or directory
Dec 23 20:35:30 32c027f95a82 (python3)[1868]: turnos.service: Failed at step NAMESPACE spawning /usr/bin/python3: No such file or directory
Dec 23 20:35:30 32c027f95a82 systemd[1]: turnos.service: Main process exited, code=exited, status=226/NAMESPACE
Dec 23 20:35:30 32c027f95a82 systemd[1]: turnos.service: Failed with result 'exit-code'.
```

Con guion. El último renglón es de la sonda:

```text
InaccessiblePaths=-/srv/vivero-quintral/pago
$ systemctl is-active turnos
active
leer-pagos        sí
```

### Salida E: `systemd-analyze security` con la unidad del paso 8

Faltan los renglones de `SystemCallFilter=`, `RestrictNamespaces=` y `RestrictAddressFamilies=`, todos con `✗`, y los de `CapabilityBoundingSet=~`. Las `✓` ya están resueltas.

```text
$ systemd-analyze security --no-pager turnos.service
  NAME                                                        DESCRIPTION                                                        EXPOSURE
✗ RemoveIPC=                                                  Service user may leave SysV IPC objects around                          0.1
✗ RootDirectory=/RootImage=                                   Service runs within the host's root directory                           0.1
✓ User=/DynamicUser=                                          Service runs under a static non-root user identity
✓ NoNewPrivileges=                                            Service processes cannot acquire new privileges
✗ AmbientCapabilities=                                        Service process receives ambient capabilities                           0.1
✗ PrivateDevices=                                             Service potentially has access to hardware devices                      0.2
✗ ProtectClock=                                               Service may write to the hardware clock or system clock                 0.2
✗ ProtectKernelLogs=                                          Service may read from or write to the kernel log ring buffer            0.2
✗ ProtectControlGroups=                                       Service may modify the control group file system                        0.2
✗ ProtectKernelModules=                                       Service may load or read kernel modules                                 0.2
✗ SystemCallArchitectures=                                    Service may execute system calls with all ABIs                          0.2
✗ MemoryDenyWriteExecute=                                     Service may create writable executable memory mappings                  0.1
✗ RestrictSUIDSGID=                                           Service may create SUID/SGID files                                      0.2
✗ ProtectHostname=                                            Service may change system host/domainname                               0.1
✗ LockPersonality=                                            Service may change ABI personality                                      0.1
✗ ProtectKernelTunables=                                      Service may alter kernel tunables                                       0.2
✗ RestrictRealtime=                                           Service may acquire realtime scheduling                                 0.1
✓ ProtectSystem=                                              Service has strict read-only access to the OS file hierarchy
✓ SupplementaryGroups=                                        Service has no supplementary groups
✗ DeviceAllow=                                                Service has no device ACL                                               0.2
✓ PrivateTmp=                                                 Service has no access to other software's temporary files
✗ ProtectProc=                                                Service has full access to process tree (/proc hidepid=)                0.2
✗ ProcSubset=                                                 Service has full access to non-process /proc files (/proc subset=)      0.1
✗ ProtectHome=                                                Service has full access to home directories                             0.2
✗ PrivateNetwork=                                             Service has access to the host's network                                0.5
✗ PrivateUsers=                                               Service has access to other users                                       0.2
✓ KeyringMode=                                                Service doesn't share key material with other services
✓ Delegate=                                                   Service does not maintain its own delegated control group subtree
✗ IPAddressDeny=                                              Service does not define an IP address allow list                        0.2
✓ NotifyAccess=                                               Service child processes cannot alter service state
✓ PrivateMounts=                                              Service cannot install system mounts
✗ UMask=                                                      Files created by service are world-readable by default                  0.1

→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
```

### Salida F: dos unidades y sus puntajes

La unidad del paso 8, y un renglón de su sonda:

```text
→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
escribir-comun    no   Read-only file system
```

La misma, con `ReadWritePaths=/srv/vivero-quintral/comun`:

```text
→ Overall exposure level for turnos.service: 6.2 MEDIUM :-|
escribir-comun    sí
```

### Salida G: el servicio, por fuera de la sonda

Es de otra corrida, igual a la primera. Como llegó, `turnos` contesta 200 con la planilla. Corre como root y el archivo es de root:

```text
$ ps -o user,pid,args -C python3
USER         PID COMMAND
root         243 /usr/bin/python3 /opt/vivero-quintral/turnos.py
$ ls -l /var/lib/turnos
total 4
-rw-r--r-- 1 root root 40 Dec 23 20:53 consultas.txt
$ cat /var/lib/turnos/consultas.txt
2026-12-23T20:53:36
2026-12-23T20:53:37
```

Después del paso 3:

```text
$ ls -l /var/lib/turnos
total 4
-rw-r--r-- 1 turnos turnos 80 Dec 23 20:53 consultas.txt
```

En cada uno de los pasos 4 a 9, el mismo pedido devolvió 200.
