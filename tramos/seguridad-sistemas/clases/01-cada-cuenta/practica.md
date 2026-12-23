# El vivero, cuenta por cuenta

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 2.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Hacés todo. No uses un equipo del trabajo ni uno que use otra persona: el laboratorio crea cuentas y las borra.
- **Con salidas guardadas:** escribís los mismos comandos y las mismas predicciones, y donde dice «corré» leés la salida que se nombra ahí, al final de la práctica o en la carpeta `ejemplo`. Son salidas reales de este laboratorio. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. En cualquier momento, `sudo bash vivero.sh borrar` saca lo que creó el laboratorio y podés empezar de nuevo.

## 1. Leer y preparar (30 min)

1. Leé [§8.4.4 de El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.user-group-databases.html), «Desactivación de una cuenta». Anotá qué frase dice que `passwd -l` no alcanza y qué hay que agregar. En el texto falta un espacio: donde dice `chage -E 1usuario` va `chage -E 1 usuario`. El manual cuenta también el cambio de shell como una forma de desactivar la cuenta. Compará esa frase con lo que viste en la lectura 2.
2. Leé [§6.2 de la guía de ANSSI](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), «Accounts», páginas 34 a 36, en inglés. Copiá con tus palabras las recomendaciones R30, R34 y R35. ¿Qué comando propone la guía para bloquear una cuenta, y qué hace cada una de sus dos opciones?
3. Si tenés máquina virtual, sacale una snapshot (una copia de su estado, para volver atrás). Después instalá lo que falta:

   ```sh
   sudo apt install openssh-server openssh-client python3
   ```

   Al instalarse, `openssh-server` se enciende solo. La práctica usa un servidor aparte, que escucha solo en la propia máquina, así que apagá el general con `sudo systemctl disable --now ssh.service`. **No lo apagues si entrás a tu máquina virtual por SSH**: te dejaría afuera.
4. Conseguí el laboratorio adentro de la máquina virtual y entrá en su carpeta. `tar` descomprime y `cd` cambia de carpeta:

   ```sh
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.tar.gz
   tar xzf main.tar.gz
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/01-cada-cuenta
   ```

   Con salidas guardadas, bajá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) en tu computadora y abrí esa misma carpeta.
5. **La foto de antes.** Guardá los nombres de las cuentas que ya hay. `cut` deja el primer campo y `sort` los ordena:

   ```sh
   mkdir -p trabajo
   getent passwd | cut -d: -f1 | sort > trabajo/antes.txt
   ```

   Contá cuántas son con `wc -l trabajo/antes.txt`. Casi todas son del sistema y de los paquetes: van en tu tabla como un solo renglón, con ese motivo.
6. Antes de correrlo, leé `vivero.sh`: crea cuentas en tu máquina, y conviene saber qué hace un script que va a correr como root. Después:

   ```sh
   sudo bash vivero.sh crear
   ```

**Para retomar:** guardá tus notas de las dos lecturas y `trabajo/antes.txt`.

## 2. La tabla (40 min)

Caso ficticio. `lista.csv` es la lista de Irupé: cuenta, responsable, motivo y último día de trabajo, si tiene. Abrila con `cat lista.csv`.

1. **La predicción.** Solo con la lista, escribí para cada cuenta si esperás que exista, si su contraseña va a estar usable o bloqueada y si la cuenta va a estar vencida. Pensá qué corresponde a una persona, a un servicio y a alguien cuyo último día ya pasó.
2. **Del equipo a la lista.** Mirá qué cuentas aparecieron. `comm -13` muestra los renglones que están solo en el segundo archivo:

   ```sh
   getent passwd | cut -d: -f1 | sort > trabajo/despues.txt
   comm -13 trabajo/antes.txt trabajo/despues.txt
   ```

   Compará con la lista en los dos sentidos. ¿Cuál está en uno solo de los dos lados? Mirá los renglones completos con `getent passwd nombre`. ¿Cuáles se habrían perdido con un filtro de UID desde 1000?

   Con salidas guardadas: `ejemplo/antes.txt`, `ejemplo/despues.txt` y `ejemplo/passwd.txt`.
3. **El estado.** Para cada cuenta que existe, corré `sudo passwd -S nombre` y `sudo chage -l nombre`. Después buscá claves de SSH en todas las carpetas personales:

   ```sh
   sudo find /home -name authorized_keys -printf '%u %p\n'
   ```

   Con salidas guardadas: `ejemplo/estado.txt`.
4. Escribí la tabla en `trabajo/tabla.csv` con un editor, por ejemplo `nano trabajo/tabla.csv`. Va un renglón por cuenta y siete columnas separadas por punto y coma:

   ```text
   cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
   ```

   - `situacion`: `bien`, `sobra`, `falta` o `sin responsable`. **Sobra** la cuenta que existe y hoy no tiene un motivo vigente, esté abierta o cerrada.
   - `contrasena`: `usable` o `bloqueada`. Si la cuenta no existe, `-`.
   - `vencimiento`: `no vence`, `vence` (tiene una fecha futura) o `vencida`. Si no existe, `-`.
   - `prueba`: el comando y lo que mostró, en pocas palabras.
   - Donde no haya responsable o motivo, `-`. No lo inventes.
5. Anotá qué esperás que diga el verificador y corré `sudo bash check.sh`. Con salidas guardadas, `bash check.sh ejemplo`, si tenés Python 3. Señala qué revisar y no da la respuesta.
6. Con la tabla en la mano, contestá: ¿por cuál de estas cuentas podría entrar hoy alguien que no debería? ¿Cuál se ve abierta en un comando y está cerrada?

**Para retomar:** guardá `trabajo/tabla.csv` y tus dos respuestas.

## 3. Cerrar una cuenta y probar las puertas (45 min)

El script crea la cuenta `prueba`, con contraseña y con una clave de SSH, y enciende un servidor de SSH que escucha solo en `127.0.0.1`, la dirección con la que un equipo se habla a sí mismo. La clave es del tipo ECDSA P-384. Es una elección por ahora: P-384 no es poscuántica, es decir que no está pensada para resistir a una computadora cuántica, y habrá que reemplazarla.

1. Corré `sudo bash vivero.sh prueba` y mirá la contraseña con `cat trabajo/contrasena.txt`. Son datos de práctica: no la uses en otro lado.
2. Estas son las tres puertas. La primera y la tercera te piden la contraseña; al escribirla no se ve nada en la pantalla. `ssh -F` indica qué archivo de configuración usar, `su` cambia de cuenta en la misma máquina, e `id -un` muestra con qué cuenta quedaste:

   ```sh
   ssh -F trabajo/ssh_config con-contrasena 'id -un'
   ssh -F trabajo/ssh_config con-clave 'id -un'
   su - prueba -c 'id -un'
   ```

3. **La predicción.** Copiá esta tabla y completala entera, «entra» o «no», antes de probar la segunda fila:

   | Estado de `prueba` | Contraseña por SSH | Clave por SSH | `su` |
   | --- | --- | --- | --- |
   | 1. Recién creada | | | |
   | 2. Contraseña bloqueada | | | |
   | 3. Bloqueada y vencida | | | |
   | 4. Vencida, con la contraseña desbloqueada | | | |

4. **Fila 1.** Probá las tres puertas. Las tres tienen que abrir: si una falla, resolvelo antes de seguir, porque lo que venga no probaría nada.
5. **Fila 2.** Bloqueá la contraseña con `sudo passwd -l prueba`. Mirá `sudo passwd -S prueba` y `sudo chage -l prueba`, y probá las tres.
6. **Una sesión abierta.** En otra ventana, o en otra consola de la máquina virtual (Alt+F2), entrá en la carpeta del laboratorio, corré `ssh -F trabajo/ssh_config con-clave` y dejala abierta.
7. **Fila 3.** En la primera, corré `sudo usermod -e 1 prueba`. Anotá qué esperás de la sesión abierta y escribí ahí `id -un`. Después probá las tres puertas.
8. **Fila 4.** Desbloqueá la contraseña con `sudo passwd -u prueba` y probá las tres. ¿Para qué sirve esta fila, si la tercera ya dio todo cerrado?
9. Leé el registro del servidor con `sudo cat /var/lib/vivero-quintral/sshd.log`. Buscá un ingreso con clave rechazado por la cuenta y uno rechazado por la contraseña. ¿Qué renglón los distingue?
10. Cortá la sesión que quedó abierta con `sudo pkill -KILL -u prueba`. Anotá antes qué esperás ver en la otra ventana.

Con salidas guardadas: **salida A** para las filas, **B** para la sesión abierta y **C** para el registro.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio. Si reiniciaste la máquina virtual, `sudo bash vivero.sh servidor` vuelve a encender el servidor de práctica.

## 4. Antes de borrar (25 min)

`prueba` ya no hace falta y se va a borrar. Dejó archivos.

1. Anotá su número, con `id -u prueba`, y en qué carpetas esperás encontrar archivos suyos. Buscalos:

   ```sh
   sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
   ```

   ¿Cuáles están afuera de `/home/prueba`? Al lado de cada uno escribí qué harías: pasarlo a otra persona, guardarlo o borrarlo.
2. **A propósito, borrá la cuenta sin resolverlos**, para ver qué pasa: `sudo userdel prueba`. Si contesta que la usa un proceso, volvé a cortar sus sesiones. Anotá qué esperás de `ls -l /srv/vivero-quintral` y comprobalo.
3. Corré la misma búsqueda con `-nouser` en lugar de `-user prueba`. ¿Aparecen los mismos? ¿Por qué ya no sirve `-user prueba`?
4. En la lista falta una cuenta. Creala, y anotá antes qué número esperás que reciba:

   ```sh
   sudo useradd -m -s /bin/bash -c 'Teo Maidana' teo
   id -u teo
   ls -l /srv/vivero-quintral
   ```

   `-m` crea la carpeta personal, `-s` elige la shell y `-c` es el comentario. ¿De quién es ahora `notas.txt`, que solo podía leer su dueño? ¿Quién lo decidió?

   Si en tu máquina `teo` recibió otro número, es porque ya había una cuenta con uno más alto. Los archivos siguen sin dueño, y el riesgo queda para otra cuenta: anotalo y seguí con la salida D.
5. Arreglalo: dale `notas.txt` a quien corresponda con `sudo chown irupe: /srv/vivero-quintral/notas.txt`, y decidí qué hacés con el que está en `/var/tmp`.

Con salidas guardadas: **salida D**.

**Para retomar:** guardá las dos búsquedas y el `ls -l` de antes y de después de crear `teo`.

## 5. Dejar el vivero en regla (15 min)

1. Una de las cuentas que sobran todavía está abierta. Cerrala entera con un solo comando, y escribí qué prueba muestra que quedó cerrada. No tenés su clave para intentar entrar: ¿qué te permite decir igual lo que viste con `prueba`, y qué no?
2. No la borres todavía. ¿Qué archivo suyo hay en `/srv/vivero-quintral`, y a quién le preguntarías por él?
3. Preguntaste por `etiquetas`. Irupé contesta: «Esa impresora la devolvimos en agosto». ¿Cambia algo en tu tabla? Escribí qué harías y en qué orden, sin hacerlo. La lista se corrige cuando Irupé la corrige: por ahora, dejá ese renglón como está.
4. Actualizá `trabajo/tabla.csv` con el estado de ahora: cambian dos renglones. Anotá qué esperás y corré `sudo bash check.sh`. Con salidas guardadas, corregí la tabla en papel y compará con la solución: `ejemplo` tiene el estado del comienzo.
5. Copiá tu tabla afuera de la máquina virtual y limpiá: `sudo bash vivero.sh borrar`, y después `sudo userdel -r teo`, que la creaste vos. Compará las cuentas con `trabajo/antes.txt`. ¿Qué esperás que muestre `comm -13`?

**Para retomar:** guardá la tabla final y la última comparación.

## 6. El taller de relojes (20 min)

**Sin ayuda.** En papel. Caso ficticio. Un taller restaura relojes de torre. Su equipo acepta ingresos por SSH con contraseña o con clave. **Listado de ejemplo**, armado para el caso. Hoy es martes 10 de noviembre de 2026, a las 10 de la mañana.

| En la lista | Responsable | Motivo | Último día |
| --- | --- | --- | --- |
| `mirta` | Mirta Olguín | Dueña | |
| `ramiro` | Ramiro Paz | Aprendiz | 10 de noviembre |
| `copias` | Mirta Olguín | Recibe cada noche la copia de las fotos, desde otra computadora | |

| Cuenta en el equipo | `passwd -S` | `Account expires` | Tiene `authorized_keys` | Archivos |
| --- | --- | --- | --- | --- |
| `mirta` | `P` | never | Sí | 2100 |
| `ramiro` | `P` | Nov 11, 2026 | No | 85 |
| `copias` | `L` | never | Sí | 9400 |
| `sergio` | `L` | never | No | 340, en `/srv/planos` |

1. ¿Qué cuentas pueden entrar hoy, y por qué camino? ¿Y pasado mañana?
2. Alguien propone: «Todo lo que está en `L` ya está cerrado. Venzámoslo también, así queda parejo». ¿Qué se rompe? ¿Cómo te das cuenta con estas dos tablas?
3. ¿Qué hacés con `sergio`, y en qué orden?
4. ¿Qué dato que no está en las tablas te haría cambiar una de tus respuestas?

## Salidas guardadas

Son de una corrida de este laboratorio en un contenedor descartable de Debian 13. Ahí no se probaron `systemctl`, la segunda consola con Alt+F2 ni la descarga con `wget`. No las abras antes de escribir tus predicciones. Las contraseñas se escribieron con un script, así que no aparecen los pedidos. Los comandos están como los escribe la práctica y los espacios de `chage`, acortados.

**Salida A.** Las cuatro filas.

```text
1. Recién creada
$ sudo passwd -S prueba
prueba P 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba
$ ssh -F trabajo/ssh_config con-clave 'id -un'
prueba
$ su - prueba -c 'id -un'
prueba

2. Contraseña bloqueada
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba@127.0.0.1: Permission denied (publickey,password).
$ ssh -F trabajo/ssh_config con-clave 'id -un'
prueba
$ su - prueba -c 'id -un'
su: Authentication failure

3. Bloqueada y vencida
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : Jan 02, 1970
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
prueba@127.0.0.1: Permission denied (publickey,password).
$ ssh -F trabajo/ssh_config con-clave 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ su - prueba -c 'id -un'
su: Authentication failure

4. Vencida, con la contraseña desbloqueada
$ sudo passwd -S prueba
prueba P 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : Jan 02, 1970
$ ssh -F trabajo/ssh_config con-contrasena 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ ssh -F trabajo/ssh_config con-clave 'id -un'
Your account has expired; please contact your system administrator.
Connection closed by 127.0.0.1 port 2222
$ su - prueba -c 'id -un'
Your account has expired; please contact your system administrator.
su: Authentication failure
```

**Salida B.** La sesión abierta antes de vencer la cuenta, que terminaba con `id -un` tres segundos después del `usermod`.

```text
$ id -un
prueba
```

**Salida C.** El registro del servidor en las filas 3 y 4, desde que la cuenta venció. Hay un intento por SSH con contraseña y uno con clave en cada fila; `su` no pasa por este servidor.

```text
Failed password for prueba from 127.0.0.1 port 47774 ssh2
Connection closed by authenticating user prueba 127.0.0.1 port 47774 [preauth]
Access denied for user prueba by PAM account configuration [preauth]
Failed password for prueba from 127.0.0.1 port 50090 ssh2
Access denied for user prueba by PAM account configuration [preauth]
Access denied for user prueba by PAM account configuration [preauth]
```

**Salida D.** Los archivos, antes y después de borrar.

```text
$ id -u prueba
1004
$ sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
1004 prueba /home/prueba
1004 prueba /home/prueba/.ssh
1004 prueba /home/prueba/.ssh/authorized_keys
1004 prueba /home/prueba/.bash_logout
1004 prueba /home/prueba/.bashrc
1004 prueba /home/prueba/.profile
1004 prueba /var/tmp/prueba-copia.txt
1004 prueba /srv/vivero-quintral/notas.txt
$ sudo userdel prueba
$ ls -l /srv/vivero-quintral
total 12
-rw-r--r-- 1 nahuel nahuel 27 Dec 23 19:48 macetas.txt
-rw------- 1   1004   1004 19 Dec 23 19:48 notas.txt
-rw-r--r-- 1 turnos turnos 34 Dec 23 19:48 turnos.txt
$ sudo find / -path /proc -prune -o -nouser -printf '%U %u %p\n'
1004 1004 /home/prueba
1004 1004 /home/prueba/.ssh
1004 1004 /home/prueba/.ssh/authorized_keys
1004 1004 /home/prueba/.bash_logout
1004 1004 /home/prueba/.bashrc
1004 1004 /home/prueba/.profile
1004 1004 /var/tmp/prueba-copia.txt
1004 1004 /srv/vivero-quintral/notas.txt
$ sudo useradd -m -s /bin/bash -c 'Teo Maidana' teo
$ id -u teo
1004
$ ls -l /srv/vivero-quintral
total 12
-rw-r--r-- 1 nahuel nahuel 27 Dec 23 19:48 macetas.txt
-rw------- 1 teo    teo    19 Dec 23 19:48 notas.txt
-rw-r--r-- 1 turnos turnos 34 Dec 23 19:48 turnos.txt
```
