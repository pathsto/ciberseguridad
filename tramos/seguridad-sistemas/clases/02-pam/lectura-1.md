# Una lista de reglas

## Dos preguntas en cada ingreso

Caso ficticio. En una fundición de campanas, la computadora que registra la temperatura del horno la usan seis personas. Es un Debian 13. Úrsula, que la administra, quiere poder contestar esto: cuando alguien escribe su cuenta y su contraseña, ¿qué se comprueba, en qué orden y qué línea decide?

En Linux, muchos programas que dejan entrar no lo deciden solos. Se lo preguntan a **PAM** (*Pluggable Authentication Modules*, módulos de autenticación que se enchufan). Cada programa que lo usa tiene un nombre de **servicio**, y para cada servicio puede haber un archivo de reglas en `/etc/pam.d/`. El programa que abre la sesión en la consola se llama `login`, y sus reglas están en `/etc/pam.d/login`.

PAM separa las reglas en cuatro tipos. En esta clase usamos dos:

| Tipo | Pregunta |
| --- | --- |
| `auth` | ¿Quien quiere entrar demuestra que es quien dice? |
| `account` | ¿Esta cuenta puede entrar ahora? |

Son dos preguntas distintas. Una cuenta **vencida** es la que tiene una fecha límite que ya pasó: la contraseña sigue siendo la correcta, y la cuenta ya no puede entrar. La primera pregunta da que sí; la segunda, que no.

Los otros dos tipos son `password`, para cambiar la contraseña, y `session`, para lo que se hace al abrir y al cerrar la sesión.

## Una regla por línea

Este archivo tiene dos reglas:

```text
auth     required   pam_unix.so
account  required   pam_unix.so
```

Cada una dice, en orden: el tipo, el **control** y el **módulo**. El módulo es el programa que comprueba algo y contesta si salió bien o mal. El control dice qué hace PAM con esa respuesta.

`pam_unix.so` es el módulo de las cuentas comunes de Linux. En una regla `auth`, pide la contraseña y la compara con lo guardado. En una regla `account`, mira si la cuenta venció. Es el mismo módulo con dos trabajos.

## Tres controles

PAM recorre las reglas de un tipo de arriba hacia abajo. En cada una mira la respuesta del módulo y su control:

| Control | Si el módulo dice que sí | Si dice que no |
| --- | --- | --- |
| `required` | Sigue | Anota el rechazo y **sigue**: el final ya está decidido |
| `requisite` | Sigue | Rechaza y **corta** ahí |
| `sufficient` | Acepta y **corta**, si antes no se anotó un rechazo | Sigue como si nada |

Si llega al final sin cortar, acepta cuando alguna regla dijo que sí y ninguna anotó un rechazo. Si ninguna dijo que sí, rechaza.

`required` y `requisite` rechazan lo mismo. Cambia lo que pasa después: con `required` las demás reglas se consultan igual, y desde afuera cuesta más saber cuál falló.

## Un caso resuelto

Los módulos `pam_a.so`, `pam_b.so` y `pam_c.so` son inventados. Entre paréntesis está lo que contestó cada uno:

```text
1  auth  required    pam_a.so   (no)
2  auth  sufficient  pam_b.so   (sí)
3  auth  required    pam_c.so   (sí)
```

1. La línea 1 falla. Como es `required`, queda anotado el rechazo y se sigue.
2. La 2 dice que sí. Es `sufficient`, pero ya hay un rechazo anotado: no corta ni acepta.
3. La 3 dice que sí. No borra lo anotado.

Resultado: **rechazado**. La línea que decidió es la **1**, aunque después hubo dos que dijeron que sí.

En esta clase, **la línea que decidió** es siempre una de estas:

- En un rechazo, la primera regla `required` o `requisite` que dijo que no.
- En una aceptación, la `sufficient` que cortó.
- Si no hubo ninguna de esas, «el final de la lista».

Antes del chequeo, tapá las tablas y decí de memoria qué hace cada control cuando su módulo falla.

> **Fuente:** los tipos, el formato de las reglas y lo que hace cada control, de [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html), la página de manual de Debian 13. Que se rechaza cuando ninguna regla dijo que sí, del código de [Linux-PAM 1.7.0](https://github.com/linux-pam/linux-pam/blob/v1.7.0/libpam/pam_dispatch.c). Qué es una cuenta vencida, de [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html). Los tres solo se enlazan. El caso y los módulos `pam_a`, `pam_b` y `pam_c` son inventados.
