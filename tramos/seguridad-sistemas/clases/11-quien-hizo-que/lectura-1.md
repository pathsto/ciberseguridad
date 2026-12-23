# La cuenta que queda anotada (8 min)

Caso ficticio. Una fundición de campanas guarda en `/srv/fundicion/aleaciones.txt` qué se fundió y con qué molde. El archivo es de root y se corrige con `sudo`, que corre un comando con otra cuenta si una regla lo permite. Un renglón cambió y nadie recuerda haberlo tocado. El sistema dice que lo cambió root. Pero nadie se llama root: varias personas pueden pedir ese permiso prestado.

## Dos números para cada proceso

Un **proceso** es un programa en marcha. El kernel, la parte central del sistema, le anota varias cuentas. Hoy importan dos:

| Número | Qué dice | ¿Cambia con `sudo`? |
| --- | --- | --- |
| **uid** | Con qué cuenta corre: decide qué puede hacer | Sí, pasa a ser root |
| **auid** (*audit uid*, también *loginuid*) | Con qué cuenta se inició la sesión | No |

El auid se escribe una vez, cuando alguien entra. En Debian lo hace un módulo llamado `pam_loginuid`, que está en la lista de cosas que el sistema hace al abrir una sesión por SSH o por la consola. Su manual avisa que no hay que ponerlo en `sudo` ni en `su`, porque cambiaría justo el dato que se quiere conservar.

Desde ahí, cada proceso nuevo recibe el auid del que lo creó. Junto con él viaja **ses**, el número de esa sesión. Si maia entra dos veces, las dos sesiones tienen el mismo auid y distinto ses.

## Un caso resuelto

`auditd` es el programa que guarda lo que el kernel anota. Sobre un archivo, solo anota lo que una **regla** le pide. Los ingresos y los `sudo` llegan sin regla, porque esos programas avisan por su cuenta. Acá una regla vigilaba la planilla. Estos renglones son de una corrida de prueba del laboratorio de la clase, en Debian 13, recortados a lo que importa:

```text
type=LOGIN    ...:32) : pid=501 uid=root old-auid=unset auid=maia ses=1 res=yes
type=USER_CMD ...:44) : pid=530 uid=maia auid=maia ses=1 cmd=tee -a /srv/fundicion/aleaciones.txt
type=SYSCALL  ...:47) : syscall=openat success=yes ppid=534 pid=535 auid=maia uid=root ses=1 comm=tee
```

El número antes del paréntesis es el del **evento**. Leídos de abajo hacia arriba:

1. **Evento 47.** Un proceso `tee` pidió abrir la planilla y lo consiguió. Corría como root (`uid=root`), pero la sesión era de maia (`auid=maia`, `ses=1`). `tee -a` agrega al final de un archivo lo que recibe. `comm` es el nombre del proceso.
2. **Evento 44.** En la misma sesión, maia pidió ese comando con `sudo`. Todavía figura `uid=maia`.
3. **Evento 32.** La sesión 1 empezó acá. Antes no había auid (`unset`, sin asignar) y después es maia.

Los tres comparten `ses=1`. Eso une el cambio con el ingreso, y no la cercanía de las horas: dos sesiones pueden actuar en el mismo segundo.

## Cuando no hay auid

Un proceso que no nació de una sesión no tiene auid. `ausearch`, el programa que busca en estos registros, lo muestra como `unset`. En el archivo es 4294967295, el número más grande que entra en 32 bits. En la misma prueba, un servicio que arrancó systemd, el programa que pone en marcha los demás, abrió la planilla:

```text
type=SYSCALL  ...:66) : syscall=openat success=yes ppid=1 pid=559 auid=unset uid=root ses=unset comm=sh
```

`auid=unset` y `ses=unset` dicen que no nació de una sesión. `ppid=1` dice que su padre es el proceso 1, que es systemd: acá lo arrancó él. Solo, `ppid=1` no alcanza: un programa que maia deja corriendo puede quedar a cargo del proceso 1 cuando termina el que lo creó, y conserva `auid=maia`. En este evento no falta un dato: nadie entró para hacerlo. La pregunta pasa a ser quién configuró ese servicio.

## Lo que el auid no dice

- **Qué persona fue.** Dice qué cuenta inició la sesión. Si alguien conocía la contraseña de maia, el auid es maia.
- **Que nadie lo tocó.** Un proceso con permiso de administrar la auditoría puede cambiarlo, y root normalmente lo tiene. Hay una opción que lo deja fijo (`--loginuid-immutable`). En nuestra prueba no estaba activada.

> **Fuente:** qué es el auid y la opción que lo deja fijo, de [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html); dónde se escribe y por qué no va en `sudo`, de [pam_loginuid(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_loginuid.8.en.html). Los dos manuales solo se enlazan. El caso es propio y las salidas son del laboratorio.
