# Dos estados, dos comandos

## La contraseña es una entrada, no la cuenta

Para entrar a un equipo hay que pasar dos preguntas. La primera es **quién sos**: se contesta con una contraseña, una clave de SSH u otra cosa. La segunda es **si esta cuenta puede entrar hoy**. En Debian, la segunda la contesta PAM, el conjunto de módulos que usan los programas de ingreso: mira la fecha de vencimiento de la cuenta, haya entrado por donde haya entrado.

Hay un comando que toca cada pregunta:

- `sudo passwd -l nombre` **bloquea la contraseña** (*lock*). Agrega un `!` adelante de lo que hay guardado en `/etc/shadow`, y así ninguna contraseña coincide. Es una respuesta menos a la primera pregunta. Las otras siguen.
- `sudo usermod -e 1 nombre` **vence la cuenta** (*expire*). El 1 es una fecha: un día después del 1 de enero de 1970. Como ya pasó, la segunda pregunta se contesta que no, para todos.

Una **clave de SSH** es un par de archivos: la parte privada queda en la computadora de la persona y la pública, en `.ssh/authorized_keys`, dentro de su carpeta en el servidor. No usa la contraseña de la cuenta para nada. Por eso bloquear la contraseña no la toca.

## Mirar cada estado

Se ven con comandos distintos, y cada uno calla lo que no sabe:

| Qué querés saber | Comando | Dónde mirar | Qué no dice |
| --- | --- | --- | --- |
| Si la contraseña sirve | `sudo passwd -S nombre` | Segunda columna: `P` usable, `L` bloqueada, `NP` vacía | Si la cuenta venció, o si hay una clave |
| Si la cuenta venció | `sudo chage -l nombre` | `Account expires` | Si hay una contraseña o una clave |
| Si hay una clave de SSH | `sudo ls -l ~nombre/.ssh/authorized_keys` | Si el archivo existe y no está vacío | Si el servidor la va a aceptar |

En la salida de `chage -l` hay otro renglón parecido, `Password expires`. Es de la contraseña: obliga a cambiarla cuando se cumple. El que cierra la cuenta es `Account expires`.

Esta es la cuenta de prueba de la práctica, con la contraseña ya bloqueada. Es una salida real, de un Debian 13; `grep` deja solo el renglón que se le pide:

```text
$ sudo passwd -S prueba
prueba L 2026-12-23 0 99999 7 -1
$ sudo chage -l prueba | grep 'Account expires'
Account expires : never
```

La `L` está, y la cuenta no vence nunca. Con esos dos datos, ¿alguien puede entrar? Falta el tercero: esta cuenta tiene una clave.

**Completá vos.** Si después de eso se corre `sudo usermod -e 1 prueba`, ¿qué renglón de esas salidas cambia y cuál queda igual? Escribilo antes de seguir: lo vas a comprobar en la práctica.

## La fecha es el primer día cerrado

`chage -E 2026-06-01` no quiere decir «hasta el 1 de junio». La cuenta deja de servir **ese día**. Para alguien que trabaja hasta el 31 de mayo inclusive, la fecha es el 1 de junio. Los días se cuentan en hora UTC: en la Argentina, el cambio ocurre a las 21 del día anterior.

Poner la fecha el día que se crea la cuenta sirve con quien tiene un final conocido, como una ayudante de temporada: se cierra sola aunque nadie se acuerde. Con `sudo chage -E -1 nombre` se saca el vencimiento.

## Lo que parece cerrar y no cierra

Las cuentas de servicios suelen tener como shell `/usr/sbin/nologin`, que muestra un mensaje y termina. Está bien usarla: un servicio no necesita una terminal. Pero la shell es lo que se abre **después** de entrar. En la prueba de esta clase, a una cuenta con `nologin` y una clave el servidor de SSH le aceptó el ingreso y le mantuvo la conexión abierta. No le dio una terminal ni le corrió un comando, porque las dos cosas pasan por la shell. Pero SSH puede hacer otras que no la usan, como pasar conexiones hacia otros equipos.

> **Fuente:** qué bloquea `passwd -l` y qué agrega vencer la cuenta, adaptado de §8.4.4 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.user-group-databases.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen y tabla propia. Las letras de `passwd -S`, de [passwd(1)](https://manpages.debian.org/trixie/passwd/passwd.1.en.html); el `!` y la fecha, de [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html) y [chage(1)](https://manpages.debian.org/trixie/passwd/chage.1.en.html); que PAM mira la cuenta para toda forma de ingreso, de `UsePAM` en [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html), y que mira el vencimiento, de [pam_unix(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_unix.8.en.html). Las páginas de manual solo se enlazan. Las salidas son de pruebas propias.
