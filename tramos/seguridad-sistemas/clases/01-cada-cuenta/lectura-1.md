# Una cuenta es un renglón, y alguien responde por él

## Dos listas que no coinciden

Caso ficticio. Vivero Quintral lleva los turnos de riego en un equipo con Debian. Irupé, la encargada, tiene una lista de quién usa el equipo y para qué. El equipo tiene la suya. Nadie las comparó en dos años.

Una **cuenta** (*account*) es un nombre con un número, el **UID**. El kernel decide permisos con el número; el nombre es para las personas. Que una cuenta exista no dice que alguien la necesite: puede ser de quien trabaja ahí, de quien ya se fue o de un programa que se dejó de usar.

Por eso cada cuenta necesita dos datos que el sistema no guarda: un **dueño**, la persona que responde por ella, y un **motivo**, para qué existe hoy. La guía de la agencia francesa de ciberseguridad (ANSSI) lo pide desde el otro lado: las cuentas que no se usan se sacan (R30), y cada servicio tiene una propia, solo para él (R35).

## Leer el renglón

`getent passwd` muestra las cuentas que conoce el sistema, una por renglón. Con un nombre, muestra una sola. **Listado de ejemplo**, armado para el caso:

```text
$ getent passwd rocio
rocio:x:1004:1004:Rocío Vidal:/home/rocio:/bin/bash
```

Son siete campos separados por dos puntos:

| Campo | En el ejemplo | Qué es |
| --- | --- | --- |
| 1 | `rocio` | El nombre |
| 2 | `x` | La contraseña no está acá: está en `/etc/shadow`, que solo lee root |
| 3 y 4 | `1004` | El UID y el grupo principal |
| 5 | `Rocío Vidal` | Un comentario, casi siempre el nombre completo |
| 6 | `/home/rocio` | Su carpeta |
| 7 | `/bin/bash` | El programa que se abre al entrar, la **shell** |

El UID da una pista de qué clase de cuenta es. En Debian, de 0 a 99 son fijas y vienen con el sistema; de 100 a 999 las crean los paquetes para sus servicios, y desde 1000 van las de personas. Es una costumbre, no un control: quien administra puede elegir otro número.

De ahí sale un error común: mostrar solo los UID desde 1000 y dar la revisión por terminada. Las cuentas de los servicios propios quedan afuera, y son las que menos gente mira.

## Un caso resuelto

El vivero tiene otro equipo, el de la balanza. Su lista y sus cuentas:

| En la lista | Responsable | Motivo |
| --- | --- | --- |
| `rocio` | Rocío Vidal | Pesa los pedidos |
| `balanza` | Rocío Vidal | Corre el programa que lee la balanza |
| `lautaro` | Lautaro Gil | Pesa los sábados, desde este mes |

```text
rocio:x:1004:1004:Rocío Vidal:/home/rocio:/bin/bash
balanza:x:997:997::/nonexistent:/usr/sbin/nologin
invitado:x:1005:1005:Invitado:/home/invitado:/bin/bash
```

Se recorre en los dos sentidos:

1. **De la lista al equipo.** `rocio` y `balanza` están. `lautaro` no: **falta**. Hoy pesa los sábados con la cuenta de otra persona, o no pesa. Vale la pena preguntarlo.
2. **Del equipo a la lista.** `invitado` no figura: **sobra**. Con el filtro de 1000 para arriba, `balanza` no habría aparecido.
3. **Por cada una, quién responde.** Si `balanza` no tuviera un nombre al lado, estaría **sin responsable**: nadie podría decir si todavía hace falta.

«Sobra» no quiere decir «borrala ya». Quiere decir que no hay un motivo vigente. Antes de tocarla hay que saber si alguien entra con ella, y eso no lo muestra este renglón. Es lo que sigue.

> **Fuente:** los campos de `/etc/passwd` y `getent`, adaptado de §8.4 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.user-group-databases.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen, tabla y ejemplo propio. R30 y R35, de §6.2 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. Los rangos de UID, de §9.2.2 del [Debian Policy Manual](https://www.debian.org/doc/debian-policy/ch-opersys.html#uid-and-gid-classes), que solo se enlaza. El caso es propio.
