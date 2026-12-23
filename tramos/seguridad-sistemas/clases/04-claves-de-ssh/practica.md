# Quién entra a la cabina

La práctica suma 190 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Debian:** una máquina virtual tuya con Debian 13, como la de Arquitectura. Hacés todo.
- **Con salidas guardadas:** si no tenés dónde correrlo. Leés los mismos archivos, escribís las mismas predicciones y usás las salidas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. El servidor de práctica escucha solo en `127.0.0.1`, que es tu propia computadora, y todo queda en la carpeta `trabajo`. No toca tu `~/.ssh` ni el `sshd` del sistema.

**Si algo falla,** no sigas con el paso siguiente. Mirá «Si algo falla» en el README y el final de `trabajo/servidor/registro.txt`, que dice por qué el servidor rechazó una entrada. Si no lo resolvés en 15 minutos, seguí esa parte con las salidas guardadas.

## 1. Conocer al servidor y entrar (40 min)

1. En tu máquina virtual, instalá lo que hace falta y bajá el repositorio:

   ```sh
   sudo apt install openssh-server git
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/seguridad-sistemas/labs/04-claves-de-ssh
   ```

   `openssh-server` trae el programa `sshd` y además arranca un servidor en el puerto 22 de la máquina virtual. Si no lo usás, apagalo con `sudo systemctl disable --now ssh`. La práctica usa otro, aparte.
2. Creá el servidor de la cabina:

   ```sh
   bash crear.sh
   ```

   Todo corre con tu usuario. En la vida real, `trabajo/servidor` estaría en la cabina, y lo demás, en la computadora de cada uno. Leé `trabajo/servidor/sshd_config`: cada línea es una opción y su valor.
3. **La huella, por otro camino.** Hacé de cuenta que estás en la cabina, delante de la pantalla, y anotá la huella del servidor. `-l` pide la huella y `-f` dice de qué archivo:

   ```sh
   ssh-keygen -lf trabajo/servidor/clave_host.pub
   ```

   El número del principio es el tamaño, y al final está el tipo.
4. **La clave de Renata.** Ahora sos Renata, en su casa. Creá su par de claves:

   ```sh
   ssh-keygen -t ecdsa -b 384 -C renata -f trabajo/renata
   ```

   `-t` es el tipo y `-b` el tamaño: juntos piden P-384. `-C` es el comentario y `-f`, el archivo. Pide una frase dos veces y no la muestra mientras escribís. Inventá una de varias palabras que no uses en otro lado.
5. Mirá los permisos con `ls -l trabajo`. ¿Quién puede leer `renata`? ¿Y `renata.pub`?
6. Autorizá la pública. `>>` agrega al final del archivo; con un solo `>` borrarías lo que había:

   ```sh
   cat trabajo/renata.pub >> trabajo/servidor/authorized_keys
   ```

7. **La predicción.** Escribí qué dos cosas va a preguntar `ssh` y en qué orden. Después entrá:

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/renata esclusa
   ```

   `-F` usa la configuración de la práctica, donde `esclusa` es un nombre corto para `127.0.0.1` y su puerto. `-i` dice con qué clave. Cuando pregunte si querés seguir, **pegá la huella que anotaste** en vez de escribir `yes`.
8. Estás en otra sesión, con tu misma cuenta y en tu carpeta personal: por eso se ve casi igual. Para notar la diferencia, corré `echo $SSH_CONNECTION`. Adentro de la sesión muestra las direcciones y los puertos de la conexión. Salí con `exit` y corrélo otra vez.
9. Entrá de nuevo. ¿Qué preguntó esta vez? Buscá la razón en `trabajo/known_hosts`.
10. **Qué métodos se usaron.** `-v` hace que `ssh` cuente cada paso. `true` es un comando que no hace nada, y `2>&1 |` le pasa todo a `grep`, que se queda con los renglones que buscamos:

    ```sh
    ssh -v -F trabajo/cliente.conf -i trabajo/renata esclusa true 2>&1 | grep 'kex: \(algorithm\|host\)'
    ssh -Q key-sig
    ```

    La segunda lista las firmas que conoce tu `ssh`. ¿Qué parte de la conexión es poscuántica y cuál no? ¿Hay alguna firma con ML-DSA, que aparecería como `mldsa`?

Con salidas guardadas: **salidas A**.

**Para retomar:** guardá la huella, tus predicciones y las salidas. No borres `trabajo`: la vas a usar hasta la parte 5. Si apagás la máquina virtual, al volver corré `bash servidor.sh iniciar` en la carpeta del laboratorio.

## 2. Dos lecturas (20 min)

1. En [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), en inglés, buscá **«AUTHORIZED_KEYS FILE FORMAT»**. Leé el comienzo y las opciones `command`, `expiry-time` y `restrict`. *Forwarding* es reenvío. Contestá:
   - ¿Para qué usa el servidor el comentario del final del renglón?
   - Si hay un `command`, ¿qué pasa con el comando que pidió el cliente? ¿Dónde queda?
   - ¿Qué advierte la página sobre los reenvíos cuando solo hay `command`?
   - ¿En qué zona horaria se lee la fecha de `expiry-time`? ¿Cómo se cambia?
2. En [El manual del Administrador de Debian, §9.2.1](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), leé «Autenticación basada en llaves» y el recuadro «Protección de la llave privada». Una parte está en inglés. Contestá:
   - Alguien copió una privada que tenía frase. ¿Qué dos cosas recomienda hacer?
   - El manual crea la clave con `ssh-keygen -t rsa`. ¿Qué cambia en esta clase y por qué?

**Para retomar:** guardá tus respuestas.

## 3. La clave del cartel (40 min)

1. Creá la clave del cartel. `-N ''` la deja sin frase, porque en el muelle no hay nadie para escribirla:

   ```sh
   ssh-keygen -t ecdsa -b 384 -N '' -C cartel -f trabajo/cartel
   cat trabajo/cartel.pub >> trabajo/servidor/authorized_keys
   ```

2. Vas a probar dos intentos. Fijate qué busca cada uno:

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
   ```

   Pide correr un comando que no es el del nivel.

   ```sh
   ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
   ```

   `-W` pide llegar, a través de la cabina, a otro puerto. Acá usamos el del propio servidor de práctica, porque ya está andando: si el pasillo se abre, contesta con su nombre, `SSH-2.0-OpenSSH…`. `< /dev/null` quiere decir que no le mandás nada.
3. **La predicción.** Completá la tabla antes de probar:

   | Renglón del cartel | `'echo hola'` | `-W` |
   | --- | --- | --- |
   | A. Sin opciones | | |
   | B. Solo `command` | | |
   | C. Solo `restrict` | | |
   | D. `restrict` y `command` | | |

4. Probá los dos intentos con el renglón como está: es la fila A.
5. Averiguá la ruta completa del script que muestra el nivel con `realpath nivel.sh`. Abrí el archivo con `nano trabajo/servidor/authorized_keys` y buscá el renglón que termina en `cartel`. Al principio, antes de `ecdsa-sha2`, escribí la opción y un espacio, con tu ruta:

   ```text
   command="bash /home/vos/…/nivel.sh" ecdsa-sha2-nistp384 AAAA…
   ```

   Es un solo renglón, aunque la pantalla lo muestre en varios. Guardá con Ctrl+O y Enter, y salí con Ctrl+X. No hace falta recargar nada. Repetí los dos intentos: es la fila B.
6. Hacé lo mismo con la fila C, `restrict` en lugar de `command`, y con la D, `restrict,command="…"`. Sin espacios alrededor de la coma.
7. Con la fila D puesta, pedí una terminal con `-t` y leé qué contesta:

   ```sh
   ssh -t -F trabajo/cliente.conf -i trabajo/cartel esclusa
   ```

8. **El vencimiento.** `date` calcula fechas en el formato que hace falta:

   ```sh
   date -d yesterday +%Y%m%d
   date -d '+30 days' +%Y%m%d
   ```

   Agregá `,expiry-time="…"` después del `command`, primero con la fecha de **ayer**. Predecí qué ve el cartel. Después probá y buscá la razón en el registro del servidor:

   ```sh
   ssh -F trabajo/cliente.conf -o BatchMode=yes -i trabajo/cartel esclusa
   grep expired trabajo/servidor/registro.txt | tail -n 1
   ```

   `BatchMode=yes` hace que `ssh` no pregunte nada, como en el muelle, donde no hay nadie. ¿Quién se entera del motivo, el cliente o el servidor?
9. Cambiá la fecha por la de dentro de 30 días y comprobá que el nivel vuelve. ¿Qué tiene que pasar en la vida real antes de que se cumpla ese plazo?

Con salidas guardadas: **salidas B**.

**Para retomar:** guardá la tabla y el renglón final del cartel. Lo que está en `trabajo` queda.

## 4. Cerrar la contraseña (40 min)

Vas a necesitar **dos terminales**, las dos en la carpeta del laboratorio. En una máquina virtual sin escritorio, Alt+F2 abre otra consola y Alt+F1 vuelve a la primera.

1. Este cliente solo ofrece contraseña. `-o` cambia una opción por esta vez: que el único método sea `password`, que no use claves y que pregunte una sola vez. Predecí si va a preguntar y corré:

   ```sh
   ssh -F trabajo/cliente.conf -o PreferredAuthentications=password \
       -o PubkeyAuthentication=no -o NumberOfPasswordPrompts=1 esclusa
   ```

   **No escribas tu contraseña:** apretá Enter. Este servidor corre con tu usuario, no puede comprobar contraseñas y rechaza cualquiera. Lo que miramos es si la pide. En el mensaje final, entre paréntesis, están los métodos que acepta.
2. Mirá qué vale ahora. `sshd` tiene que llamarse con su ruta completa, y `"$PWD/…"` completa la del archivo:

   ```sh
   /usr/sbin/sshd -T -f "$PWD/trabajo/servidor/sshd_config" | grep -E '^(password|kbdinteractive|pubkey)authentication'
   ```

3. **La red de seguridad.** En la segunda terminal, entrá como Renata y dejá esa sesión abierta. En la primera, prepará la vuelta atrás:

   ```sh
   bash vuelta.sh 20
   ```

   Copia la configuración y la repone sola en 20 minutos, si no la cancelás antes.
4. Con `nano trabajo/servidor/sshd_config`, cambiá `PasswordAuthentication yes` por `no`. Predecí qué va a decir `sshd -T`. Después recargá y miralo:

   ```sh
   bash servidor.sh recargar
   ```

5. ¿Dio lo que esperabas? Encontrá qué archivo está ganando y por qué. Corregilo, recargá y mirá otra vez.
6. Repetí el cliente del punto 1. Ya no pide contraseña. Leé los métodos entre paréntesis: ¿queda alguno además de `publickey`? Agregá en `sshd_config` la línea que falta, recargá y comprobá que quede uno solo.
7. En la segunda terminal, la que estaba abierta, corré `echo sigo`. ¿Qué demuestra que conteste y qué no? En la primera, entrá como Renata en una conexión nueva y salí.
8. Si todo dio bien, cancelá la vuelta atrás:

   ```sh
   bash vuelta.sh cancelar
   ```

   Si pasaron los 20 minutos y la configuración volvió sola, repetí los cambios: esta vez ya sabés cuáles son.

Con salidas guardadas: **salidas C**. En el punto 5, los archivos están en las salidas.

**Para retomar:** guardá qué líneas cambiaste, en qué archivos, y las salidas de `sshd -T`. Cerrá la sesión de la segunda terminal.

## 5. Una tablet perdida (20 min)

1. Leé `trabajo/perdida.txt`. Mirá después las huellas de todas las claves autorizadas:

   ```sh
   ssh-keygen -lf trabajo/servidor/authorized_keys
   ```

   ¿Alcanza el comentario para saber cuál se perdió?
2. En la segunda terminal, hacé de cuenta que tenés la tablet perdida. Las privadas de las dos están en `trabajo/tablet-a` y `trabajo/tablet-b`, y con `ssh-keygen -lf trabajo/tablet-a.pub` sabés cuál es. Entrá con la perdida y dejá la sesión abierta. Corré ahí `tty`, que dice el nombre de esa terminal, y anotalo.
3. **La predicción.** Escribí qué va a pasar con una entrada nueva de cada tablet, y con la sesión abierta, cuando borres el renglón.
4. En la primera terminal, borrá el renglón que corresponde con `nano`. Los renglones están en el mismo orden que las huellas; en `nano`, Ctrl+K borra uno entero. Probá las dos tablets con `'echo adentro'` y mirá la segunda terminal.
5. Cerrá esa sesión desde el servidor. `ps` lista los programas que están corriendo; el de tu sesión dice `sshd` y el nombre que anotaste, sin `/dev/`. El número de la primera columna lo identifica:

   ```sh
   ps -u "$USER" -o pid,args | grep sshd
   kill NÚMERO
   ```

6. Buscá la huella perdida en el registro. El segundo `grep` deja solo las entradas y los rechazos:

   ```sh
   grep -F 'SHA256:…' trabajo/servidor/registro.txt | grep -E '^(Accepted publickey|Failed)'
   ```

   ¿Qué podés decir de lo que hizo quien la tenía? ¿Qué no?
7. **La tabla.** Escribí quién entra a la cabina, con qué y a hacer qué. Una fila por cada clave que quedó, otra para la que retiraste y otra para la contraseña, con la prueba que lo muestra en cada una.
8. Predecí qué va a decir el verificador, que prueba ocho puntos, y corrélo. Si alguno dice `REVISAR`, buscá la causa antes de abrir la solución:

   ```sh
   bash check.sh
   ```

Con salidas guardadas: **salidas D**.

**Para retomar:** guardá tu tabla y la salida del verificador. Para terminar, corré `bash servidor.sh detener` y borrá la carpeta `trabajo` con `rm -r trabajo`: tiene claves de prueba que no hay que usar para nada más.

## 6. El planetario (30 min)

En papel y **sin ayuda**. Caso ficticio.

El proyector de un planetario se maneja con una computadora con Debian. Se entra por SSH con la cuenta `cupula`. La red del planetario usa direcciones que empiezan con `192.0.2.`; lo que viene de internet tiene otras. Los renglones de `authorized_keys` están numerados y las claves, acortadas:

```text
1  ecdsa-sha2-nistp384 AAAA…k1 orlando
2  restrict ecdsa-sha2-nistp384 AAAA…k2 boleteria
3  command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k3 pantalla-entrada
4  restrict,command="/srv/copiar-funciones",expiry-time="20261201" ecdsa-sha2-nistp384 AAAA…k4 empresa-copias
```

La boletería y la pantalla de la entrada solo tienen que ver la próxima función. La empresa de copias trabajó hasta el 30 de noviembre. Nadie cambió PAM: como en la prueba de la lectura 3, lo único que pregunta es la contraseña de la cuenta.

| | Constancia |
| --- | --- |
| A | `sshd -T`, el 9 de diciembre: `pubkeyauthentication yes`, `passwordauthentication no`, `kbdinteractiveauthentication yes`, `usepam yes` |
| B | Registro, 9 de diciembre, 03:12: `Accepted keyboard-interactive/pam for cupula from 198.51.100.24` |
| C | Registro, 10 de diciembre, 02:00: entrada rechazada para la clave `k4` |
| D | Registro, 10 de diciembre, 11:20: `Accepted publickey for cupula from 192.0.2.15`, con la huella de `k2` |
| E | 10 de diciembre, 11:40: Orlando borra el renglón 2 y recarga el servidor |
| F | 10 de diciembre, 12:05: en la lista de procesos sigue la sesión que se abrió a las 11:20 |

Este es el informe que circula:

1. «Las contraseñas a distancia están apagadas desde antes del 9.»
2. «La boletería no podía abrir una terminal, así que no podía cambiar nada.»
3. «La clave de la empresa de copias ya no entra.»
4. «A las 12:05, la clave de la boletería todavía abre sesiones nuevas.»
5. «El 9 a las 03:12 entró Orlando.»

Entregá:

- un dictamen de cada punto y con qué constancia o renglón: **correcto** si lo muestran, **equivocado** si lo contradicen, **sin sustento** si no lo muestran ni lo contradicen;
- los cuatro renglones como tendrían que quedar, y por qué;
- qué cambiarías para cerrar la entrada con contraseña, en qué orden y con qué dos pruebas lo darías por hecho;
- qué hacés con la sesión de las 12:05;
- una tabla de quién entra, con qué y a hacer qué, después de tus cambios;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son de una corrida del laboratorio con el OpenSSH de Debian 13 en un contenedor, el 23 de diciembre de 2026. La hizo un programa que sigue los pasos de la práctica. Las huellas y los puertos cambian en cada corrida. Sacamos un aviso de `ssh` que solo aparece cuando lo corre un programa.

### Salidas A: conocer al servidor y entrar

La configuración, `trabajo/servidor/sshd_config`:

```text
# Configuración del sshd de práctica. La de un Debian está en /etc/ssh/sshd_config.
Include /esclusa/trabajo/servidor/sshd_config.d/*.conf

# Solo escucha en esta computadora.
ListenAddress 127.0.0.1
Port 2222

# Archivos de la práctica.
HostKey /esclusa/trabajo/servidor/clave_host
AuthorizedKeysFile /esclusa/trabajo/servidor/authorized_keys
PidFile /esclusa/trabajo/servidor/sshd.pid

# Anota también por qué rechaza una clave. Es solo para la práctica: DEBUG anota de más.
# Con VERBOSE queda la huella de cada clave que se presenta, y no el motivo.
LogLevel DEBUG

# Corre con un usuario común: no puede usar PAM ni comprobar contraseñas.
UsePAM no

# Quién puede entrar.
PubkeyAuthentication yes
PasswordAuthentication yes

# Solo para la práctica: acá vas a fallar a propósito muchas veces seguidas.
# En un servidor de verdad no pongas esta línea.
PerSourcePenalties no
```

La huella del servidor, los permisos y lo que preguntó `ssh` la primera vez:

```text
$ ssh-keygen -lf trabajo/servidor/clave_host.pub
384 SHA256:q97n6OeUB7HSoX/DzUUhsuODZtYi9AcGTvFcH6+v72g esclusa (ECDSA)
$ ls -l trabajo
-rw------- 1 mantenimiento mantenimiento  266 Dec 23 20:43 cliente.conf
-rw------- 1 mantenimiento mantenimiento  196 Dec 23 20:43 perdida.txt
-rw------- 1 mantenimiento mantenimiento  643 Dec 23 20:43 renata
-rw------- 1 mantenimiento mantenimiento  212 Dec 23 20:43 renata.pub
drwx------ 3 mantenimiento mantenimiento 4096 Dec 23 20:43 servidor
-rw------- 1 mantenimiento mantenimiento  622 Dec 23 20:43 tablet-a
-rw------- 1 mantenimiento mantenimiento  226 Dec 23 20:43 tablet-a.pub
-rw------- 1 mantenimiento mantenimiento  622 Dec 23 20:43 tablet-b
-rw------- 1 mantenimiento mantenimiento  226 Dec 23 20:43 tablet-b.pub
$ ssh -F trabajo/cliente.conf -i trabajo/renata esclusa
The authenticity of host '[127.0.0.1]:2222 ([127.0.0.1]:2222)' can't be established.
ECDSA key fingerprint is SHA256:q97n6OeUB7HSoX/DzUUhsuODZtYi9AcGTvFcH6+v72g.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? 
Enter passphrase for key 'trabajo/renata': 
```

Adentro de la sesión, `echo $SSH_CONNECTION` muestra esto, y afuera, un renglón vacío:

```text
127.0.0.1 36132 127.0.0.1 2222
```

La segunda vez solo preguntó `Enter passphrase for key`. Los métodos y las firmas que conoce este `ssh`:

```text
$ ssh -v … | grep 'kex: …'
debug1: kex: algorithm: mlkem768x25519-sha256
debug1: kex: host key algorithm: ecdsa-sha2-nistp384
$ ssh -Q key-sig
ssh-ed25519
ssh-ed25519-cert-v01@openssh.com
sk-ssh-ed25519@openssh.com
sk-ssh-ed25519-cert-v01@openssh.com
ecdsa-sha2-nistp256
ecdsa-sha2-nistp256-cert-v01@openssh.com
ecdsa-sha2-nistp384
ecdsa-sha2-nistp384-cert-v01@openssh.com
ecdsa-sha2-nistp521
ecdsa-sha2-nistp521-cert-v01@openssh.com
sk-ecdsa-sha2-nistp256@openssh.com
sk-ecdsa-sha2-nistp256-cert-v01@openssh.com
webauthn-sk-ecdsa-sha2-nistp256@openssh.com
ssh-rsa
ssh-rsa-cert-v01@openssh.com
rsa-sha2-256
rsa-sha2-256-cert-v01@openssh.com
rsa-sha2-512
rsa-sha2-512-cert-v01@openssh.com
```

### Salidas B: la clave del cartel

Fila A, sin opciones:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
hola
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
SSH-2.0-OpenSSH_10.0p2 Debian-7+deb13u4
```

Fila B, solo `command`. El renglón empieza con `command="bash /esclusa/nivel.sh"`:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
Nivel del canal: 2,14 m. La esclusa funciona.
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
SSH-2.0-OpenSSH_10.0p2 Debian-7+deb13u4
```

Fila C, solo `restrict`:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
hola
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
channel 0: open failed: administratively prohibited: open failed
stdio forwarding failed
```

Fila D, los dos:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa 'echo hola'
Nivel del canal: 2,14 m. La esclusa funciona.
$ ssh -F trabajo/cliente.conf -i trabajo/cartel -W 127.0.0.1:2222 esclusa < /dev/null
channel 0: open failed: administratively prohibited: open failed
stdio forwarding failed
```

Con `-t`, desde una terminal:

```text
$ ssh -t -F trabajo/cliente.conf -i trabajo/cartel esclusa
PTY allocation request failed on channel 0
```

Con la fecha de ayer, y el registro del servidor:

```text
$ ssh -F trabajo/cliente.conf -o BatchMode=yes -i trabajo/cartel esclusa
mantenimiento@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
$ grep expired trabajo/servidor/registro.txt | tail -n 1
debug1: /esclusa/trabajo/servidor/authorized_keys:4: entry expired at 2026-12-22T00:00:00
```

Con la fecha de dentro de 30 días:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/cartel esclusa
Nivel del canal: 2,14 m. La esclusa funciona.
```

### Salidas C: cerrar la contraseña

Punto 1. El cliente que solo ofrece contraseña, antes de cambiar nada:

```text
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1's password: 
mantenimiento@127.0.0.1: Permission denied (publickey,password,keyboard-interactive).
```

Punto 2. Lo que vale:

```text
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes
```

Punto 4. Después de poner `PasswordAuthentication no` en `sshd_config` y recargar:

```text
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes
```

Punto 5. La primera línea de `sshd_config` incluye los archivos de `sshd_config.d`. Hay uno, `10-instalacion.conf`. El principal está entero en las salidas A:

```text
# Lo dejó el programa que instaló el equipo.
PasswordAuthentication yes
```

Punto 6. Después de corregirlo y recargar, lo que vale y el mismo cliente. Esta vez no preguntó nada:

```text
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication yes
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1: Permission denied (publickey,keyboard-interactive).
```

Con la línea que faltaba:

```text
pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication no
$ ssh … -o PreferredAuthentications=password …
mantenimiento@127.0.0.1: Permission denied (publickey).
```

Punto 7. La sesión abierta siguió contestando después de cada recarga. Una conexión nueva de Renata:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/renata esclusa 'echo adentro'
adentro
```

### Salidas D: una tablet perdida

El aviso y las claves autorizadas:

```text
$ cat trabajo/perdida.txt
Aviso de pérdida (ficticio). Se perdió una tablet de mantenimiento.
La otra se sigue usando todos los días. La huella de la clave perdida es:
SHA256:fcPgUbfNrdtF2G0/LBSCmJsw83+vUR31+MhsPpZLJ1g
$ ssh-keygen -lf trabajo/servidor/authorized_keys
384 SHA256:ACFBQ3EerbU6p09ptzTbJQQW0Wwno4hu/IsVneaVq+g tablet-mantenimiento (ECDSA)
384 SHA256:fcPgUbfNrdtF2G0/LBSCmJsw83+vUR31+MhsPpZLJ1g tablet-mantenimiento (ECDSA)
384 SHA256:uKYtldCF6rSDDKRjGCgMhbBUUzJ7CyziIx7k8Js8D1g renata (ECDSA)
384 SHA256:o62dYkgo90Xe68mwzm8i4+lIeY0TwX8jt66WBFd7zHQ cartel (ECDSA)
```

La perdida es `tablet-a`. `tty`, en su sesión, dice `/dev/pts/0`. Después de borrar su renglón:

```text
$ ssh -F trabajo/cliente.conf -i trabajo/tablet-a esclusa 'echo adentro'
mantenimiento@127.0.0.1: Permission denied (publickey).
$ ssh -F trabajo/cliente.conf -i trabajo/tablet-b esclusa 'echo adentro'
adentro
```

La sesión que estaba abierta siguió contestando. Los procesos, con su número adelante:

```text
45 sshd: /usr/sbin/sshd -f /esclusa/trabajo/servidor/sshd_config -E /esclusa/trabajo/servidor/registro.txt [listener] 0 of 10-100 startups
4477 sshd-session: mantenimiento [priv]
4479 sshd-session: mantenimiento@pts/0
```

Se cerró con `kill` y el número de la última fila. Lo que dice el registro de la huella perdida, en sus dos últimos renglones:

```text
debug1: userauth_pubkey: publickey test pkalg ecdsa-sha2-nistp384 pkblob ECDSA SHA256:fcPgUbfNrdtF2G0/LBSCmJsw83+vUR31+MhsPpZLJ1g [preauth]
Failed publickey for mantenimiento from 127.0.0.1 port 60736 ssh2: ECDSA SHA256:fcPgUbfNrdtF2G0/LBSCmJsw83+vUR31+MhsPpZLJ1g
```

Y el verificador, al final:

```text
$ bash check.sh
bien     solo se entra con clave
bien     la clave de renata
bien     la tablet perdida no entra
bien     la otra tablet sigue entrando
bien     el cartel solo consulta el nivel
bien     el cartel no tiene terminal ni reenvíos
bien     el cartel vence dentro de 31 días como mucho
bien     no queda una vuelta atrás pendiente
Todo coincide: 8 puntos
```

> **Fuente:** el formato de `authorized_keys`, de [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), y el §9.2.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), de Raphaël Hertzog y Roland Mas, CC BY-SA 3.0. Los dos se enlazan. El laboratorio, los casos y las salidas son propios.
