# Reconstruir un cambio

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera, salvo entre la 1 y la 2: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona: el laboratorio crea dos cuentas, una regla de sudo y registros con datos de quien usa el equipo.
- **Con registros guardados:** hacés las mismas predicciones y la misma línea de tiempo. Donde dice «corré», leés la salida que se nombra ahí, al final de la práctica. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash caso.sh borrar` saca lo que creó el laboratorio y podés empezar de nuevo.

## 1. Leer y preparar (30 min)

1. Leé en inglés «TRUSTED JOURNAL FIELDS», en [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html), hasta `_AUDIT_LOGINUID`. Anotá quién agrega esos campos y con qué se los reconoce. ¿Qué dicen `_UID`, `_EXE` y `_AUDIT_LOGINUID`?
2. En [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html) buscá, también en inglés, `auid`, `perm` y `--loginuid-immutable`. Son tres párrafos cortos. ¿Qué mira la regla, según `perm`: cada escritura o cómo se abrió el archivo?
3. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás) e instalá lo que falte:

   ```sh
   sudo apt install auditd openssh-server sudo python3 wget
   ```

   `openssh-server` es el servidor SSH. Lo vas a usar para entrar desde la misma máquina, en `127.0.0.1`, la dirección con la que un equipo se habla a sí mismo.
4. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/11-quien-hizo-que
   ```

5. Leé `caso.sh` antes de correrlo: va a correr como root. Después:

   ```sh
   bash preparar.sh
   sudo bash caso.sh crear
   ```

   El segundo crea las cuentas `maia` y `bruno`, la planilla `/srv/fundicion/aleaciones.txt` y una regla que solo le permite a maia agregarle renglones. Muestra la contraseña de maia: anotala, no queda guardada.

   Con registros guardados: en tu computadora, descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo, entrá con `cd` en la misma carpeta y corré `bash preparar.sh muestra`. Necesitás Bash y Python 3.

**Para retomar:** guardá tus notas de lectura. La parte 2 conviene hacerla entera y sin reiniciar la máquina.

## 2. Poner la regla y generar los hechos (30 min)

1. **Tu propio auid.** El kernel muestra el de cada proceso en `/proc/self/loginuid`. Predecí los cuatro números y después corré:

   ```sh
   id -u
   cat /proc/self/loginuid; echo
   sudo cat /proc/self/loginuid; echo
   cat /proc/1/loginuid; echo
   ```

   `id -u` muestra el número de tu cuenta, y `echo` solo baja de renglón. ¿Por qué el tercero no es 0, si `sudo` corre como root? ¿Qué quiere decir el último? Con registros guardados: **salida A**.
2. **La regla.** Todavía nadie vigila la planilla. Agregá la regla y mirala:

   ```sh
   sudo auditctl -a always,exit -F arch=b64 -F path=/srv/fundicion/aleaciones.txt -F perm=wa -F key=aleaciones
   sudo auditctl -l
   ```

   | Parte | Qué pide |
   | --- | --- |
   | `-a always,exit` | Agregar una regla que anote siempre, cuando la llamada al sistema termina |
   | `-F arch=b64` | Mirar las llamadas de programas de 64 bits |
   | `-F path=…` | Solo este archivo |
   | `-F perm=wa` | Lo que lo abre para escribir (`w`) o le cambia atributos (`a`) |
   | `-F key=aleaciones` | Una etiqueta para buscar después |

   `auditctl -l` muestra la misma regla con muchos nombres de llamadas agregados: es normal. La regla dura hasta que la máquina se reinicie.
3. **Predecí.** Vas a hacer seis cosas con la cuenta de maia. Copiá la tabla y anotá en qué registro esperás encontrarlas y con qué auid:

   | Nombre | Hecho | ¿Journal, audit o los dos? | ¿Qué auid? |
   | --- | --- | --- | --- |
   | `fallido` | Un ingreso con la contraseña equivocada | | |
   | `ingreso` | Un ingreso correcto | | |
   | `sudo` | maia pide agregar un renglón | | |
   | `cambio` | La planilla cambia | | |
   | `abrio` | maia repite el comando sin mandarle ningún renglón | | |
   | `falso` | maia manda un mensaje que dice ser de `sudo` | | |

4. **Hacelas.** Entrá por SSH a tu propia máquina. La primera vez pregunta si reconocés la clave del servidor: es tu máquina, contestá `yes`. Cuando pida la contraseña, escribí primero una equivocada y después la correcta:

   ```sh
   ssh maia@127.0.0.1
   ```

   Ya como maia, un comando por vez. El primero agrega un renglón, y `sudo` va a pedir la contraseña de maia. El segundo no manda nada: `< /dev/null` es una entrada vacía.

   ```sh
   echo 'campana grande: molde 9, fundida en julio' | sudo tee -a /srv/fundicion/aleaciones.txt
   sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null
   ```

   Ahora el mensaje que se hace pasar por otro programa. `logger` escribe en el registro y `-t` elige con qué nombre. El segundo intento va más lejos: escribe los campos en un archivo, también tres con guion bajo, y se los manda al journal tal cual:

   ```sh
   logger -t sudo 'bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt'
   printf '%s\n' 'MESSAGE=bruno : otro aviso' SYSLOG_IDENTIFIER=sudo _COMM=sudo _UID=0 _AUDIT_LOGINUID=0 > falso.txt
   logger --journald=falso.txt
   exit
   ```

   Con registros guardados: **salida B**.
5. De vuelta en tu cuenta, copiá los registros en `trabajo/`:

   ```sh
   sudo bash recolectar.sh
   ```

   Hacelo antes de apagar: después de reiniciar, esta copia es la que usa el verificador.

**Para retomar:** guardá la carpeta `trabajo/` y tu tabla con predicciones.

## 3. La línea de tiempo (45 min)

1. Buscá en el journal. `-b` limita a este arranque y `-t`, al nombre que cada mensaje dice tener:

   ```sh
   sudo journalctl -b -t sshd-session
   sudo journalctl -b -t sudo
   ```

   Van a aparecer también tus propios `sudo`. El número entre corchetes es el del proceso. Con registros guardados: **salida C**.
2. Buscá en audit. `-i` traduce números a nombres, `-k` busca por la etiqueta de la regla y `-m`, por tipo de registro:

   ```sh
   sudo ausearch -i -k aleaciones
   sudo ausearch -i --start boot -m LOGIN,USER_LOGIN,USER_CMD
   ```

   Cada evento empieza con `----` y puede tener varios renglones. El número del evento está después de los dos puntos: en `audit(12/23/26 10:00:00.120:9000)` es 9000. De cada renglón `SYSCALL` mirá `syscall`, `success`, `auid`, `uid`, `ses` y `comm`. Con registros guardados: **salida D**.
3. Aparecen dos eventos de `tee`, casi iguales. ¿Cuál cambió la planilla? Escribí si lo podés decidir solo con audit. Después mirá la última modificación y su contenido:

   ```sh
   stat -c '%y' /srv/fundicion/aleaciones.txt
   cat /srv/fundicion/aleaciones.txt
   ```

   Con registros guardados: **salida E**.
4. Completá `trabajo/linea.txt` con un editor de texto. Para cada hecho va la fuente y el número, como `journal 9000` o `audit 9000`. Varios hechos quedaron en más de un registro: vale cualquiera que lo muestre. Los tres últimos datos salen del renglón `SYSCALL` del cambio. Poné solo el valor: `7`, no `ses=7`.
5. Escribí en cuáles de los nueve renglones tenés dudas y después corré:

   ```sh
   bash check.sh
   ```

   Compara tus citas con los registros de `trabajo/`. No dice la respuesta: dice qué mirar. Cuando todo está bien, ordena los hechos por hora.
6. Aparece otro `LOGIN` con el auid de maia y un número de sesión distinto. ¿Qué programa lo pidió? ¿Cómo sabés que el cambio no salió de esa sesión?
7. Pasá la línea de tiempo a limpio en una tabla, un hecho por fila: hora, qué pasó, fuente y número, auid, uid, y **qué no demuestra**. La última columna no puede quedar vacía.

**Para retomar:** guardá `trabajo/`, tu tabla y la salida de `check.sh`.

## 4. El mensaje falso y la copia afuera (25 min)

1. `journalctl -t sudo` trajo mensajes que hablan de Bruno. Predecí cuáles de ellos trae esta otra búsqueda y correla:

   ```sh
   sudo journalctl -b _COMM=sudo
   ```

2. Mirá tres fichas. `_UID` se queda con los mensajes que mandó la cuenta maia, `-n 3` pide los tres últimos y `--output-fields`, solo esos campos:

   ```sh
   sudo journalctl -b -t sudo _UID="$(id -u maia)" -n 3 -o json-pretty --output-fields=MESSAGE,SYSLOG_IDENTIFIER,_COMM,_EXE,_UID,_AUDIT_LOGINUID,_PID
   ```

   Vienen además unos campos que empiezan con dos guiones bajos: son del propio journal, para ordenar. Con registros guardados: **salida F**, para los pasos 1 y 2.
3. La primera es del `sudo` verdadero; las otras dos, falsas. Comparalas y completá:

   | Campo | Verdadero | Falso con `-t` | Falso con `--journald` | ¿Lo eligió maia? |
   | --- | --- | --- | --- | --- |
   | `MESSAGE` | | | | |
   | `SYSLOG_IDENTIFIER` | | | | |
   | `_COMM` | | | | |
   | `_EXE` | | | | |
   | `_UID` | | | | |
   | `_AUDIT_LOGINUID` | | | | |

   Si un campo no aparece, escribí «falta». ¿Qué pasó con `_COMM=sudo`, `_UID=0` y `_AUDIT_LOGINUID=0`, que estaban en el archivo?
4. `_UID` no alcanza para distinguirlos. ¿Por qué? ¿Qué campo usarías, y cómo se podría engañar también a ese?
5. **En papel, sin hacerlo.** Imaginá que cada registro sale a otro equipo en el momento, y que quien entró como maia consigue **root completo** apenas abre la sesión, justo después de `ingreso`. Ese permiso no le sirve en el otro equipo. Para cada uno de los seis hechos escribí qué vale el registro local y qué vale la copia. Después contestá: con la regla de `sudo` del caso, ¿maia consiguió ese root?
6. Si terminaste con la máquina virtual, limpiá: `sudo bash caso.sh borrar`. Los registros quedan.

**Para retomar:** guardá la tabla de campos y tu respuesta sobre la copia.

## 5. Dos eventos de Windows (15 min)

La oficina de la fundición tiene una computadora con Windows, `BADAJO`. Estos dos eventos son **de ejemplo**: los escribimos para la clase con la forma que describe Microsoft, recortados. No salieron de una máquina.

```text
Event ID 4625    An account failed to log on.             23/09/2026 08:12:40
  Subject                         Security ID: NULL SID   Logon ID: 0x0
  Logon Type                      3
  Account For Which Logon Failed  Account Name: maia      Account Domain: BADAJO
  Failure Information             Status: 0xC000006D      Sub Status: 0xC000006A
  Network Information             Source Network Address: 192.0.2.17

Event ID 4624    An account was successfully logged on.   23/09/2026 08:12:58
  Subject                         Account Name: BADAJO$   Logon ID: 0x3E7
  Logon Type                      10
  New Logon                       Account Name: maia      Logon ID: 0x5F2A1C
  Process Information             Process Name: C:\Windows\System32\svchost.exe
  Network Information             Source Network Address: 192.0.2.17
```

Usá como referencia, en inglés, las páginas de Microsoft sobre [4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624) y [4625](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625): la tabla de tipos de ingreso y la lista de códigos del final.

1. ¿Qué cuenta entró, y de qué manera? ¿Quién es `BADAJO$`?
2. ¿Qué motivo del rechazo da el código de `Sub Status`?
3. Querés saber qué más hizo esa sesión. ¿Qué valor buscarías en los otros eventos, y con qué campo del laboratorio se corresponde? ¿Por qué el 4625 no te da uno?
4. Las dos direcciones son iguales. Escribí la frase más fuerte que eso sostiene y una que no.

**Para retomar:** guardá las cuatro respuestas.

## 6. El club de globos (30 min)

En papel y **sin ayuda**, por las dos vías. Caso ficticio.

Un club de globos aerostáticos guarda en `/srv/vuelos/autorizados.txt` quién puede despegar. El equipo se llama `canasta` y tiene un solo reloj. Noemí (cuenta 1001) y Ulises (1002) pueden usar `sudo` para todo. Una regla vigila ese archivo con `perm=wa` y la clave `autorizados`. A la mañana, el archivo tiene un nombre que nadie esperaba. Los datos están escritos para la clase con la forma de los registros del laboratorio, recortados.

| | Dato |
| --- | --- |
| A | Journal: `07:51:02 sshd-session[1902]: Failed password for noemi from 192.0.2.40`; `07:51:30 sshd-session[1907]: Accepted password for ulises from 192.0.2.40`. En las dos fichas, `_COMM=sshd-session`. |
| B | Audit: `LOGIN 07:51:30…:801 pid=1907 old-auid=unset auid=ulises ses=14`. |
| C | Audit: `SYSCALL 07:58:12…:812 syscall=openat success=yes auid=ulises uid=root ses=14 comm=tee key=autorizados`. |
| D | `journalctl -t sudo`: `08:19:40 sudo[2210]: noemi : TTY=pts/0 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/vuelos/autorizados.txt`. Su ficha: `_COMM=logger _UID=1002 _AUDIT_LOGINUID=1002 _AUDIT_SESSION=14`. |
| E | Audit: `SYSCALL 08:20:03…:845 syscall=openat success=yes auid=unset uid=root ses=unset ppid=1 comm=python3 key=autorizados`. |
| F | `stat` del archivo: última modificación, 08:20:03. El `tee` del dato C y el `python3` del E terminaron en el mismo segundo en que abrieron el archivo. |
| G | Journal: `08:20:03 systemd[1]: Starting vuelos-sync.service`. El servicio corre `/usr/local/lib/vuelos/sync.py`, que es de la cuenta `noemi`, se modificó ayer a las 18:10 y no está vigilado. |

Alguien escribió este informe:

1. «Noemí hizo el cambio: su `sudo` es de las 08:19:40 y el archivo cambió 23 segundos después.»
2. «El evento 845 no tiene auid: alguien borró ese dato.»
3. «A las 07:58, desde la sesión de Ulises, se agregó un nombre: `success=yes`.»
4. «Desde una sesión de la cuenta de Ulises se mandó un mensaje a nombre de Noemí.»
5. «La contraseña equivocada en la cuenta de Noemí la puso Ulises: es la misma dirección.»

Entregá:

- un dictamen de cada punto, con el dato que decide: **se sostiene** si los datos lo muestran; **es falso** si un dato contradice lo que afirma o la razón que da; **no alcanza** si podría ser cierto y estos datos no lo muestran;
- la línea de tiempo, con la fuente de cada hecho;
- qué hizo la última modificación, y a quién le preguntarías algo antes de acusar a nadie;
- qué falta: al menos tres cosas que estos datos no pueden contestar;
- un cambio en lo que se registra para que la próxima vez falte menos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, del 23 de diciembre de 2026, en una máquina virtual con Debian 13.8, systemd 257, auditd 4.0.2 y sudo 1.9.16p2. Un programa escribió en la terminal lo que pide la práctica. En esa máquina la regla la puso un servicio, y no una persona: por eso el evento que la agrega no tiene auid. Lo que va con `[...]` está acortado.

**Mirá cada una después de escribir tu predicción.**

**Salida A.** La cuenta de maia es la 1000. En su sesión, y en el proceso 1:

```text
maia@fundicion:~$ id -un; cat /proc/self/loginuid; echo
maia
1000
$ cat /proc/1/loginuid
4294967295
```

El `sudo cat` del paso 1 no está en esta corrida, porque maia no puede pedirlo. Predecilo, y comprobalo con el `auid` de los eventos de `tee` en la salida D.

**Salida B.**

```text
maia@127.0.0.1's password: 
Permission denied, please try again.
maia@127.0.0.1's password: 
[...]
maia@fundicion:~$ echo 'campana grande: molde 9, fundida en julio' | sudo tee -a /srv/fundicion/aleaciones.txt
[sudo] password for maia: 
campana grande: molde 9, fundida en julio
maia@fundicion:~$ sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null
maia@fundicion:~$ logger -t sudo 'bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt'
maia@fundicion:~$ cat falso.txt
MESSAGE=bruno : otro aviso
SYSLOG_IDENTIFIER=sudo
_COMM=sudo
_UID=0
_AUDIT_LOGINUID=0
maia@fundicion:~$ logger --journald=falso.txt
maia@fundicion:~$ exit
logout
Connection to 127.0.0.1 closed.
```

**Salida C.**

```text
$ journalctl -b -t sshd-session
Dec 23 21:04:33 fundicion sshd-session[490]: pam_unix(sshd:auth): authentication failure; logname= uid=0 euid=0 tty=ssh ruser= rhost=127.0.0.1  user=maia
Dec 23 21:04:36 fundicion sshd-session[490]: Failed password for maia from 127.0.0.1 port 51042 ssh2
Dec 23 21:04:40 fundicion sshd-session[490]: Accepted password for maia from 127.0.0.1 port 51042 ssh2
Dec 23 21:04:40 fundicion sshd-session[490]: pam_unix(sshd:session): session opened for user maia(uid=1000) by maia(uid=0)
[...]
Dec 23 21:04:46 fundicion sshd-session[511]: Disconnected from user maia 127.0.0.1 port 51042
Dec 23 21:04:46 fundicion sshd-session[490]: pam_unix(sshd:session): session closed for user maia

$ journalctl -b -t sudo
Dec 23 21:04:44 fundicion sudo[519]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:44 fundicion sudo[525]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:45 fundicion sudo[529]: bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:45 fundicion sudo[531]: bruno : otro aviso
```

**Salida D.** De cada evento van los renglones que usa la práctica:

```text
$ ausearch -i -k aleaciones
----
type=CONFIG_CHANGE msg=audit(12/23/26 21:04:31.977:21) : auid=unset ses=unset subj=unconfined op=add_rule key=aleaciones list=exit res=yes 
----
type=PATH msg=audit(12/23/26 21:04:44.249:42) : item=0 name=/srv/fundicion/aleaciones.txt inode=7883 [...] nametype=NORMAL [...]
type=SYSCALL msg=audit(12/23/26 21:04:44.249:42) : arch=x86_64 syscall=openat success=yes exit=3 a0=AT_FDCWD a1=0x7ffe27d86e96 a2=O_WRONLY|O_CREAT|O_APPEND a3=0x1b6 items=1 ppid=523 pid=524 auid=maia uid=root [...] tty=pts2 ses=1 comm=tee exe=/usr/bin/tee subj=unconfined key=aleaciones 
----
type=PATH msg=audit(12/23/26 21:04:44.673:49) : item=0 name=/srv/fundicion/aleaciones.txt inode=7883 [...] nametype=NORMAL [...]
type=SYSCALL msg=audit(12/23/26 21:04:44.673:49) : arch=x86_64 syscall=openat success=yes exit=3 a0=AT_FDCWD a1=0x7ffe33fc6e96 a2=O_WRONLY|O_CREAT|O_APPEND a3=0x1b6 items=1 ppid=527 pid=528 auid=maia uid=root [...] tty=pts2 ses=1 comm=tee exe=/usr/bin/tee subj=unconfined key=aleaciones 

$ ausearch -i --start boot -m LOGIN,USER_LOGIN,USER_CMD
----
type=USER_LOGIN msg=audit(12/23/26 21:04:36.265:23) : pid=490 uid=root auid=unset ses=unset subj=unconfined msg='op=login acct=maia exe=/usr/lib/openssh/sshd-session hostname=? addr=127.0.0.1 terminal=sshd res=failed' 
----
type=SYSCALL msg=audit(12/23/26 21:04:40.433:27) : [...] pid=490 auid=maia uid=root [...] ses=1 comm=sshd-session exe=/usr/lib/openssh/sshd-session subj=unconfined key=(null) 
type=LOGIN msg=audit(12/23/26 21:04:40.433:27) : pid=490 uid=root subj=unconfined old-auid=unset auid=maia tty=(none) old-ses=4294967295 ses=1 res=yes 
----
type=SYSCALL msg=audit(12/23/26 21:04:40.965:31) : [...] pid=498 auid=maia uid=root [...] ses=2 comm=(systemd) exe=/usr/lib/systemd/systemd-executor subj=unconfined key=(null) 
type=LOGIN msg=audit(12/23/26 21:04:40.965:31) : pid=498 uid=root subj=unconfined old-auid=unset auid=maia tty=(none) old-ses=4294967295 ses=2 res=yes 
----
type=USER_LOGIN msg=audit(12/23/26 21:04:41.861:36) : pid=490 uid=root auid=maia ses=1 subj=unconfined msg='op=login id=maia exe=/usr/lib/openssh/sshd-session hostname=127.0.0.1 addr=127.0.0.1 terminal=/dev/pts/1 res=success' 
----
type=USER_CMD msg=audit(12/23/26 21:04:44.229:39) : pid=519 uid=maia auid=maia ses=1 subj=unconfined msg='cwd=/home/maia cmd=tee -a /srv/fundicion/aleaciones.txt exe=/usr/bin/sudo terminal=pts/1 res=success' 
----
type=USER_CMD msg=audit(12/23/26 21:04:44.653:46) : pid=525 uid=maia auid=maia ses=1 subj=unconfined msg='cwd=/home/maia cmd=tee -a /srv/fundicion/aleaciones.txt exe=/usr/bin/sudo terminal=pts/1 res=success' 
```

**Salida E.**

```text
$ stat -c '%y' /srv/fundicion/aleaciones.txt
2026-12-23 21:04:44.253282533 +0000
$ cat /srv/fundicion/aleaciones.txt
campana chica: molde 4, fundida en mayo
campana mediana: molde 7, fundida en junio
campana grande: molde 9, fundida en julio
```

**Salida F.** La búsqueda por `_COMM` y tres fichas, con los campos que pide la práctica en el mismo orden:

```text
$ journalctl -b _COMM=sudo
Dec 23 21:04:44 fundicion sudo[519]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[519]: pam_unix(sudo:session): session closed for user root
Dec 23 21:04:44 fundicion sudo[525]:     maia : TTY=pts/1 ; PWD=/home/maia ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session opened for user root(uid=0) by maia(uid=1000)
Dec 23 21:04:44 fundicion sudo[525]: pam_unix(sudo:session): session closed for user root

{
	"MESSAGE" : "pam_unix(sudo:session): session closed for user root",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "sudo",
	"_EXE" : "/usr/bin/sudo",
	"_UID" : "1000",
	"_AUDIT_LOGINUID" : "1000",
	"_PID" : "525"
}
{
	"MESSAGE" : "bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "logger",
	"_UID" : "1000",
	"_PID" : "529"
}
{
	"MESSAGE" : "bruno : otro aviso",
	"SYSLOG_IDENTIFIER" : "sudo",
	"_COMM" : "logger",
	"_UID" : "1000",
	"_PID" : "531"
}
```

En otras corridas del mismo laboratorio, una de las fichas falsas o las dos trajeron también `_AUDIT_LOGINUID`, con el valor 1000.
