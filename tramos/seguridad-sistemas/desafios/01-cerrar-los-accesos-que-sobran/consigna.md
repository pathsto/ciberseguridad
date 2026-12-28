Una escuela de circo tiene un equipo al que entra más gente de la que debería. Comparás lo decidido con lo que hay, decidís diez ingresos, escribís cómo tiene que quedar y en qué orden se cambia. Si cerrás de más, alguien se queda sin trabajar o se pierde la copia de la noche.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La boletería usa PAM, de la clase 2, para profundizar: en la parte 2 podés saltear a, b, c, d y k. Hacé todo lo demás.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 1 a 5 y las páginas de manual que enlazan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. No necesitás una máquina virtual. **No corras estos comandos en un equipo que uses:** cierran accesos.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. El equipo se llama `carpa` y tiene Debian 13. Hoy es lunes 1 de febrero de 2027, son las 10:00. Vos lo administrás a distancia, con la cuenta `odile`. Todas las horas y las fechas están en UTC, también las de lo decidido.

### Lo decidido

| Cuenta | Qué tiene que poder | Por dónde entra |
| --- | --- | --- |
| `odile` | Administrar todo el equipo | SSH, con su clave |
| `ciro` | Dos cosas con permisos ajenos: reiniciar `anuncios.service` y corregir `/srv/circo/funciones.txt`. Nada más | SSH, con su clave |
| `mabel` | Trabajar con sus planillas, en `/srv/circo/cuotas` | SSH, con su clave |
| `tadea` | Subir rutinas. Da clases hasta el 28 de febrero **inclusive** | SSH, con su clave |
| `anuncios` | Correr el servicio `anuncios` | Por ningún lado |
| `respaldo` | Entregar la copia que la computadora de la oficina pide todas las noches, a las 2:00. Nada más | SSH, con la clave de la oficina |

Además:

- **Por SSH se entra solo con clave.** Nadie entra por SSH con una contraseña.
- **Las contraseñas siguen haciendo falta.** Las piden `sudo` y el programa de la boletería, donde atienden Ciro y Mabel.
- Lo que no está en esta lista se cierra.

### Lo que hay

En los listados, `…` es un recorte nuestro. Los comandos se corrieron hoy, como root.

**A. Las cuentas.** Las siete que no trae el sistema. `P` es una contraseña usable y `L`, una bloqueada.

| Cuenta | UID | Shell | `passwd -S` | `Account expires` | Otros grupos |
| --- | --- | --- | --- | --- | --- |
| `odile` | 1000 | `/bin/bash` | `P` | `never` | `sudo` |
| `ciro` | 1001 | `/bin/bash` | `P` | `never` | `sudo` |
| `mabel` | 1002 | `/bin/bash` | `P` | `never` | — |
| `lauti` | 1003 | `/bin/bash` | `L` | `never` | — |
| `tadea` | 1004 | `/bin/bash` | `P` | `Feb 28, 2027` | — |
| `respaldo` | 995 | `/bin/bash` | `L` | `never` | — |
| `anuncios` | 996 | `/usr/sbin/nologin` | `L` | `never` | — |

Lauti ayudaba con el equipo y dejó la escuela en diciembre.

**B. Las claves.** Los renglones de cada `authorized_keys` y, en la última columna, la huella que da `ssh-keygen -lf`. Las cuentas que no figuran, y root, no tienen ese archivo.

| Cuenta | Renglón | Huella |
| --- | --- | --- |
| `odile` | `ecdsa-sha2-nistp384 AAAA…k1 odile` | `SHA256:Qd7w…` |
| `ciro` | `ecdsa-sha2-nistp384 AAAA…k2 ciro` | `SHA256:m2Zr…` |
| `lauti` | `ecdsa-sha2-nistp384 AAAA…k3 lauti` | `SHA256:h3Lx…` |
| `tadea` | `ecdsa-sha2-nistp384 AAAA…k4 tadea` | `SHA256:V9bn…` |
| `respaldo` | `command="/usr/local/sbin/copiar" ecdsa-sha2-nistp384 AAAA…k5 oficina` | `SHA256:p8Vd…` |
| `respaldo` | `ecdsa-sha2-nistp384 AAAA…k3 oficina-2` | `SHA256:h3Lx…` |

Mabel ya te mandó una clave pública suya, `ecdsa-sha2-nistp384 AAAA…k6 mabel`. Comparaste la huella por teléfono y coincide. Falta instalarla.

**C. SSH.** Lo que contesta `sshd -T` y los archivos de donde sale. No hay bloques `Match`.

```text
$ sshd -T | grep -E '^(password|kbdinteractive|pubkey)authentication|^permitrootlogin'
permitrootlogin without-password
pubkeyauthentication yes
passwordauthentication yes
kbdinteractiveauthentication yes

/etc/ssh/sshd_config.d/05-instalacion.conf
    PasswordAuthentication yes

/etc/ssh/sshd_config.d/50-odile.conf
    PasswordAuthentication no
    KbdInteractiveAuthentication yes

/etc/ssh/sshd_config
    Include /etc/ssh/sshd_config.d/*.conf
    KbdInteractiveAuthentication no
    UsePAM yes
```

**D. sudo.** Están la regla que trae Debian, `%sudo ALL=(ALL:ALL) ALL`, y este archivo:

```text
/etc/sudoers.d/circo
    ciro  ALL=(root) /usr/bin/systemctl restart anuncios*
    ciro  ALL=(root) /usr/bin/vim /srv/circo/funciones.txt
    lauti ALL=(root) NOPASSWD: /usr/bin/systemctl restart anuncios.service
```

`funciones.txt` es de `anuncios`, con permisos `-rw-r--r--`. La carpeta `/srv/circo` es de root, con permisos `drwxr-xr-x`.

**E. Las sesiones.** Las que están abiertas ahora, además de la tuya, y cuatro renglones del registro de SSH. La copia de la noche tarda diez minutos.

```text
USER      PID   STARTED        COMMAND
lauti     2214  Jan 29 18:40   sshd-session: lauti@pts/1
respaldo  3311  Jan 31 23:10   sshd-session: respaldo@pts/2
mabel     3706  Feb 01 08:55   sshd-session: mabel@pts/3

Jan 29 18:40:12  Accepted publickey for lauti from 203.0.113.9 port 51822 ssh2: ECDSA SHA256:h3Lx…
Jan 31 23:10:45  Accepted publickey for respaldo from 203.0.113.9 port 52290 ssh2: ECDSA SHA256:h3Lx…
Feb 01 02:00:03  Accepted publickey for respaldo from 192.0.2.30 port 40118 ssh2: ECDSA SHA256:p8Vd…
Feb 01 08:55:31  Accepted password for mabel from 198.51.100.14 port 49907 ssh2
```

**F. Archivos.** El único programa con setuid que no trae ningún paquete, y lo que tiene Lauti fuera de su carpeta personal. No tiene tareas programadas.

```text
-rwsr-xr-x root  root   /usr/local/bin/aforo       contaba público; lo dejó Lauti y ya no se usa
-rw-r--r-- lauti lauti  /srv/circo/vestuario.txt   lista de talles; Mabel la consulta
```

## Qué hay que hacer

### 1. Qué se aparta de lo decidido

**a.** Para cada una de las siete cuentas: ¿alguien puede entrar **hoy por SSH** con la contraseña? ¿Y con una clave? Catorce respuestas, sí o no.

**b.** Todo lo que se aparta de lo decidido, cada cosa con el dato que la muestra. En cada listado, de la A a la F, hay por lo menos una.

### 2. Diez ingresos

**La boletería** es un programa con su propio servicio de PAM. Hace las dos preguntas, `auth` y, si sale bien, `account`. Lo puede usar cualquier cuenta de `carpa` que esté vigente:

```text
1  auth     required       pam_faillock.so preauth deny=4 unlock_time=900
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=4 unlock_time=900
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  sufficient     pam_permit.so
7  account  required       pam_unix.so
```

`pam_permit.so` siempre dice que sí. Los números no están en el archivo.

**El panel de inscripciones** está en `https://inscripciones.circo.example`. Mabel entra con contraseña y un código TOTP de 30 segundos. Odile entra con una passkey. El panel acepta el código del paso actual y el del anterior, una sola vez. De una passkey exige `webauthn.get`, el desafío de ese ingreso, el origen `https://inscripciones.circo.example`, el RP ID `inscripciones.circo.example`, presencia, verificación, ES384 y que la firma pase.

Para cada ingreso decidí **si entra** y **qué lo decide**: el número de línea en la boletería; en el panel, el control.

| | Qué llega |
| --- | --- |
| a | Boletería: `ciro`, contraseña correcta, sin fallos anotados |
| b | Boletería: alguien prueba con `lauti` y la contraseña que Lauti usaba. Sin fallos anotados |
| c | Boletería: `odile`, contraseña correcta, un minuto después de cuatro contraseñas equivocadas seguidas |
| d | Boletería: el 3 de marzo, con la cuenta de `tadea` ya vencida, su contraseña correcta. Sin fallos anotados |
| e | Panel: la passkey de Odile, con banderas 13. Todo lo demás es lo esperado |
| f | Panel: la passkey de Odile, con banderas 9. Todo lo demás es lo esperado |
| g | Panel: la passkey de Odile, con origen `https://inscripciones.circo.example:9443`. Todo lo demás es lo esperado |
| h | Panel: un código que el teléfono de Mabel mostró de 10:00:30 a 10:00:59. Llega a las 10:01:24 y nadie lo había usado |
| i | Panel: el mismo código de la h, desde otra computadora, a las 10:01:27 |
| j | Panel: un código que el teléfono de Mabel mostró de 10:05:00 a 10:05:29. Llega a las 10:06:02 y nadie lo había usado |

Y contestá dos preguntas:

- **k.** Uno de los cuatro ingresos de la boletería da un resultado que no tendría que dar. ¿Qué cambiarías en el archivo?
- **l.** Mabel escribe su contraseña y su código en una copia falsa del panel, y quien la armó los pasa enseguida al verdadero. ¿Por qué entra? Mabel se pasa a una passkey, pero el panel le deja un botón «¿No anda? Usá un código». ¿Qué arregló y qué no?

### 3. Cómo tiene que quedar

Escribí el estado final. Alcanza con los renglones, no hace falta el comando:

- **a.** Los `authorized_keys` de las siete cuentas: qué renglones quedan, con sus opciones.
- **b.** Las reglas de sudo y los grupos.
- **c.** SSH: qué valores quedan y en qué archivo los cambiás.
- **d.** Las cuentas: cuáles se cierran, cuáles vencen y qué día. Qué contraseñas siguen usables.
- **e.** Qué hacés con `aforo` y con `vestuario.txt`.

Vale cualquier solución que cumpla lo decidido.

### 4. En qué orden, y cómo lo probás

- **a.** Los pasos, numerados. Vos también entrás a distancia: escribí qué hacés para no quedarte afuera y para volver atrás.
- **b.** Por lo menos ocho pruebas para después del cambio, con la cuenta que usás y qué esperás ver: cuatro que tienen que andar y cuatro que tienen que fallar.
- **c.** Algo que tus pruebas no demuestran.

## Qué entregás

Un solo texto con las cuatro partes numeradas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las respuestas, un estado final que cumple, un orden posible y cómo decidir si el tuyo también sirve.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un acceso por SSH:** mirá en C si ese camino está abierto y en A y B si la cuenta lo puede usar.
   - **Un ingreso:** recorré la lista desde arriba hasta la línea o el control que lo decide.
   - **Una regla de sudo:** buscá un comando que coincida con ella y que no debería pasar.
   - **El estado final:** elegí dos cuentas de la tabla y seguilas en lo que escribiste. ¿Pueden algo de más? ¿Les falta algo?
   - **El orden:** después de cada paso, preguntate quién no puede entrar.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan los cuatro, sin lo que salteaste.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.<!-- con-niveles  En la esencial van sin lo que salteaste.-->
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto.<!-- con-niveles  Lo que salteaste en la esencial va como «no corresponde».--> Si falta algo, te lo nombra y te da una pista, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal una regla, inventar un requisito o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que alguien queda afuera,** pedile qué paso o qué línea lo deja afuera, y seguilo vos.
- **Si dice que una regla de sudo entrega de más,** pedile un comando que coincida con ella y que no debería pasar.
- **Si discute un ingreso,** pedile la línea o el control que lo decide.
- **No corras un comando que te dé en un equipo que uses.** Este desafío no lo necesita.
- **Si dice «logrado»,** comprobá vos un dato, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No ves cómo entra alguien con la contraseña bloqueada.** La contraseña es una entrada, no la cuenta. Volvé a la [lectura 2 de la clase 1](../../clases/01-cada-cuenta/lectura-2.md).
- **Dos archivos de SSH dicen cosas distintas.** Mirá cuál se lee primero. Volvé a la [lectura 3 de la clase 4](../../clases/04-claves-de-ssh/lectura-3.md).
- **No sabés qué línea de PAM decide.** Recorré de arriba hacia abajo y frená donde una corta. Volvé a la [lectura 1 de la clase 2](../../clases/02-pam/lectura-1.md).
- **No te cierran las banderas.** Es una suma de avisos. Volvé a la [lectura 2 de la clase 3](../../clases/03-segundo-factor/lectura-2.md).
- **Tu regla de sudo te parece exacta y no estás seguro.** Hacele las tres preguntas de la [lectura 2 de la clase 5](../../clases/05-un-permiso-prestado/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, las cuentas, las claves y los listados son propios. La norma de los códigos TOTP es el [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), §5.2, y la de las passkeys, [Web Authentication, nivel 3](https://www.w3.org/TR/webauthn-3/), §7.2; las dos en inglés, y solo se enlazan. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
