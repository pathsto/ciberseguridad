Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** no cuentan a, b, c, d ni k de la parte 2. Cada objetivo queda en «logrado» con lo demás.
-->

## 1. Qué se aparta de lo decidido

**a. Quién entra hoy por SSH:**

| Cuenta | Con contraseña | Con clave |
| --- | --- | --- |
| `odile` | sí | sí |
| `ciro` | sí | sí |
| `mabel` | sí | no: no tiene ninguna |
| `lauti` | no: está bloqueada | **sí**: bloquear la contraseña no toca la clave |
| `tadea` | sí | sí |
| `respaldo` | no | sí, y con dos claves |
| `anuncios` | no | no |

**b. Las trece diferencias:**

| Listado | Qué se aparta | El dato |
| --- | --- | --- |
| A | `lauti` sigue abierta | `never` y su clave en B |
| A | `tadea` pierde su último día | `Feb 28, 2027`: ese día ya no entra |
| B | Lauti puede entrar como `respaldo` | La huella `h3Lx…` es la de su clave, aunque el comentario diga `oficina-2` |
| B | La clave de la oficina puede más que copiar | Tiene `command` y no `restrict`: el reenvío de puertos queda permitido |
| B | `mabel` no puede entrar como se decidió | No figura |
| C | La contraseña entra | `passwordauthentication yes`: gana `05-instalacion.conf`, que se lee antes |
| C | La contraseña entra también por preguntas | `kbdinteractiveauthentication yes`: lo pone `50-odile.conf` |
| D | `ciro` puede todo | Está en el grupo `sudo` |
| D | `ciro` puede reiniciar otros servicios | El `*` también coincide con un espacio y otro nombre |
| D | `ciro` puede cambiar cualquier archivo | Un editor que corre como root abre lo que le pidan |
| D | `lauti` conserva una regla | `lauti ALL=(root) NOPASSWD: …` |
| E | Lauti está adentro ahora, dos veces | PID 2214, y PID 3311 con la huella `h3Lx…` a las 23:10. La copia es a las 2:00 |
| F | Un programa sin uso corre como root | La `s` de `-rwsr-xr-x` en `aforo` |

Dos cosas que parecen fallas y no lo son. `permitrootlogin without-password` deja entrar a root con clave, y root no tiene ninguna. La shell de `respaldo` hace falta: `sshd` corre el comando fijo con ella. Con `/usr/sbin/nologin`, la copia se rompe.

**El objetivo 1 queda en «logrado»** si las catorce respuestas coinciden y las trece diferencias están, cada una con su dato. Vale si una apareció recién en la parte 3 o en la 4.

## 2. Diez ingresos

| | ¿Entra? | Qué lo decide |
| --- | --- | --- |
| a | sí | La 2 acepta la contraseña. En `account`, la 6 dice que sí |
| b | no | La 2 no acepta una contraseña bloqueada y la 3 corta |
| c | no | La 1. Con cuatro fallos la cuenta queda frenada quince minutos. La contraseña correcta no alcanza |
| d | **sí** | La 6. Es `sufficient`: termina ahí y la 7, que mira el vencimiento, no se lee |
| e | sí | 13 = 1 + 4 + 8. Están la presencia, que vale 1, y la verificación, que vale 4 |
| f | no | 9 = 1 + 8. Falta el 4 |
| g | no | El origen. Con otro puerto es otro origen |
| h | sí | A las 10:01:24 corre el paso de las 10:01:00. El código es del anterior y no se usó |
| i | no | Ya se usó |
| j | no | A las 10:06:02 el anterior es el de las 10:05:30. Este es de dos pasos atrás |

**k.** Está mal la d. Se saca la línea 6. También sirve pasarla debajo de la 7, o cambiar `sufficient` por `required`: lo que importa es que `pam_unix.so` llegue a opinar. Ciro sigue entrando.

**l.** El código no lleva escrito en qué página se puso. Si llega a tiempo y sin usar, el panel verdadero lo acepta. La passkey no firma para la página falsa, porque el navegador le dice en qué sitio está. El botón deja abierto el camino viejo: la página falsa muestra «usá un código» y pide lo mismo que antes. Para que el cambio sirva, hay que sacar ese camino para la cuenta de Mabel, o pedir ahí algo que tampoco se pueda pasar de una página a otra.

**El objetivo 2 queda en «logrado»** si coinciden los diez, con lo que los decide, y si están la k y la l. En la a y en la b alcanza con nombrar una de las dos líneas.

## 3. Un estado final que cumple

**a. Las claves:**

```text
odile     ecdsa-sha2-nistp384 AAAA…k1 odile
ciro      ecdsa-sha2-nistp384 AAAA…k2 ciro
mabel     ecdsa-sha2-nistp384 AAAA…k6 mabel
tadea     ecdsa-sha2-nistp384 AAAA…k4 tadea
respaldo  restrict,command="/usr/local/sbin/copiar" ecdsa-sha2-nistp384 AAAA…k5 oficina
```

`lauti` y `anuncios`, ninguna.

**b. sudo.** `ciro` sale del grupo `sudo`. `odile` sigue. El archivo queda así:

```text
ciro ALL=(root)     /usr/bin/systemctl restart anuncios.service
ciro ALL=(anuncios) sudoedit /srv/circo/funciones.txt
```

**c. SSH.** `PasswordAuthentication no` en `05-instalacion.conf` y `KbdInteractiveAuthentication no` en `50-odile.conf`.

**d. Las cuentas.** `lauti`, con la contraseña bloqueada y vencida: `usermod -L -e 1 lauti`. `tadea` vence el 1 de marzo: `chage -E 2027-03-01 tadea`. `respaldo` y `anuncios` no cambian. Siguen usables las contraseñas de `odile`, `ciro`, `mabel` y `tadea`.

**e. Los archivos.** `aforo` se borra. `vestuario.txt` pasa a ser de `mabel`, con el mismo contenido.

**También cumplen:**

- En `respaldo`, `command` con `no-port-forwarding,no-agent-forwarding,no-X11-forwarding,no-pty`, y sumar `from="192.0.2.30"`.
- Un permiso de escritura para Ciro sobre `funciones.txt`, con un grupo o una ACL, sin regla de sudo.
- `sudoedit` como root para ese mismo archivo: `ciro ALL=(root) sudoedit /srv/circo/funciones.txt`.
- Un archivo nuevo de SSH que se lea antes que los otros, con las dos opciones en `no`.
- Borrar la cuenta `lauti`, si antes `vestuario.txt` pasó a otra persona.
- Sacarle a `aforo` solo el setuid.
- Bloquear la contraseña de `tadea`: nadie dijo que la necesite.

**No cumplen:**

- `passwd -l lauti` y nada más: su clave sigue entrando.
- Las opciones de SSH en `no` solo en `sshd_config`: los otros archivos se leen antes.
- `PasswordAuthentication no` sin la otra opción.
- Un comodín más corto, como `restart anuncios.*`: sigue coincidiendo con `anuncios.service ssh.service`.
- `vim` como `anuncios`: ya no es root, pero abre otros archivos de esa cuenta y corre comandos con ella.
- Bloquear las contraseñas de Ciro o de Mabel: SSH queda bien y la boletería se cierra.
- Vencer `respaldo` o darle `/usr/sbin/nologin`: esta noche no hay copia.

**El objetivo 3 queda en «logrado»** si, cuenta por cuenta, nadie puede más de lo que dice la tabla y nadie pierde algo que le toca.

## 4. Un orden que no deja a nadie afuera

1. Abro una segunda sesión de `odile` y la dejo quieta. Guardo una copia de los archivos que voy a tocar.
2. **Cierro lo de Lauti.** Venzo su cuenta, saco k3 de `lauti` y de `respaldo` y borro su regla.
3. Recién ahí corto sus dos sesiones, los PID 2214 y 3311. Al revés, podría volver a entrar.
4. Agrego `restrict` al renglón de k5 y pido en la oficina una copia de prueba ahora, sin esperar a las 2:00.
5. Reemplazo las reglas de `/etc/sudoers.d/circo` por las dos de arriba, con `visudo`, que revisa la escritura. Saco a Ciro del grupo `sudo` y prueba sus dos tareas. Los grupos se leen al entrar: lo compruebo en una sesión nueva suya.
6. Corrijo la fecha de `tadea`. Borro `aforo` y paso `vestuario.txt`.
7. **Instalo la clave de Mabel y ella entra con su clave**, en una conexión nueva.
8. Programo una vuelta atrás: dentro de diez minutos se reponen los dos archivos de SSH y se recarga, si no la cancelo.
9. Cambio las dos opciones, miro `sshd -T` y recargo.
10. Pruebo desde otra terminal. Si está bien, cancelo la vuelta atrás y cierro la sesión vieja.

**Pruebas:**

| Tiene que andar | Tiene que fallar |
| --- | --- |
| `odile` entra con k1 y usa `sudo` | `mabel` con contraseña, con un cliente que solo ofrece `password` |
| `ciro` reinicia `anuncios.service` | `mabel` con contraseña, con un cliente que contesta preguntas |
| `ciro` corrige `funciones.txt` con `sudoedit` | Buscar la huella `h3Lx…` en todos los `authorized_keys`: no aparece |
| `mabel` entra con k6 | `ciro` reinicia `anuncios.service ssh.service` |
| La oficina recibe una copia con k5 | `ciro` lee `/etc/shadow` con `sudo` |
| `mabel` entra en la boletería | k5 pide un reenvío de puertos |

La clave de Lauti la tiene Lauti: por eso se busca su huella, en lugar de intentar entrar con ella.

**Un límite.** Las pruebas miran cómo quedó el equipo. No dicen qué hizo Lauti en `respaldo` desde las 23:10, ni si dejó algo en otro lado.

**El objetivo 4 queda en «logrado»** si:

- la clave de Mabel se prueba antes de cerrar las contraseñas;
- hay una sesión abierta y una vuelta atrás, y se prueba con una conexión nueva;
- las dos sesiones de Lauti se cortan después de sacar sus accesos;
- la copia se prueba con tiempo para corregirla;
- hay cuatro pruebas que andan y cuatro que fallan, todas ciertas con tu estado final, y un límite verdadero.

El resto puede ir en otro orden.

## Cómo seguir

Si los cuatro están en «logrado», elegí un dato de cada uno, comprobalo y cerrá el desafío. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Si un asistente te dijo otra cosa, pedile la línea, la cuenta o el paso que lo decide y seguilo vos en los listados.

Para ver que lo entendiste, contestá sin mirar: ¿qué cambiaría si Ciro tuviera que reiniciar también `ssh.service`? ¿Y si la oficina cambiara de computadora?

> **Fuente:** qué hace cada opción, de los manuales, que solo se enlazan, en inglés: [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html), [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), [chage(1)](https://manpages.debian.org/trixie/passwd/chage.1.en.html), [pam.conf(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.conf.5.en.html) y [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html). La norma de los códigos es el [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), §5.2, y la de las passkeys, [Web Authentication, nivel 3](https://www.w3.org/TR/webauthn-3/), §6.1 y §7.2. El 23 de diciembre de 2026 armamos estas cuentas, claves, reglas y archivos en un contenedor de Debian 13 y probamos las entradas de hoy, las del estado final y las filas a, b, c y d. `systemctl` fue ahí un reemplazo, porque el contenedor no tenía systemd. Las filas e a j se siguieron a mano.
