# Si trae el arreglo

## El número que engaña

Un fallo de seguridad conocido recibe un identificador, el **CVE**: por ejemplo, CVE-2025-32463. Ese es de `sudo`, y su descripción dice que afecta a las versiones anteriores a la 1.9.17p1. En Debian 13 (`trixie`) está instalada la 1.9.16p2, que es anterior. ¿Está afectada?

No. Debian no trajo la 1.9.17p1: tomó el arreglo y lo puso en la versión que ya tenía. Eso se llama **backport**. Lo hace para que una versión estable cambie lo menos posible y no se rompa otra cosa al arreglar un fallo.

El dato está en la segunda parte del número:

| Parte | En `1.9.16p2-3+deb13u9` | Quién la pone |
| --- | --- | --- |
| Versión original | `1.9.16p2` | El proyecto `sudo` |
| Revisión de Debian | `3+deb13u9` | Debian: cada arreglo la sube |

La descripción de un CVE habla de la primera parte. El arreglo de Debian se ve en la segunda.

## Dónde se mira

El [rastreador de seguridad de Debian](https://security-tracker.debian.org/tracker/) tiene una página por cada CVE, con dos tablas:

- La primera dice, para cada versión de Debian, qué versión del paquete **ofrece hoy** el repositorio y si está `vulnerable` o `fixed`. No sabe qué tenés instalado.
- La segunda dice **en qué versión llegó el arreglo** (*Fixed Version*). Es la que sirve para comparar con la tuya.

En la segunda se elige una sola fila:

1. La de **tu versión de Debian**, si está.
2. Si no está, la que dice `(unstable)`.

Y se lee así:

| Dice | Qué quiere decir |
| --- | --- |
| Un número | El arreglo llegó en esa versión del paquete. Con esa o una posterior, lo tenés |
| `(unfixed)` | Todavía no hay arreglo en esa rama |
| `(not affected)` | A esa versión de Debian no le toca. Por ejemplo, el código con el fallo se agregó después |

## Un caso resuelto

Caso ficticio con datos reales. Ofelia tiene `sudo 1.9.16p2-3+deb13u5` en Debian 13. Sale CVE-2026-155918. El 23 de diciembre de 2026 la segunda tabla dice:

```text
Release      Fixed Version
trixie       1.9.16p2-3+deb13u8
(unstable)   (unfixed)
```

1. Su Debian es `trixie`, y hay una fila de `trixie`: vale esa.
2. `deb13u5` es anterior a `deb13u8`. **El fallo la alcanza.** Tiene que actualizar.
3. Actualiza y queda `1.9.16p2-3+deb13u9`. **Ya tiene el arreglo.**

Mirá ahora el otro lado: ese día, `unstable` ofrecía la 1.9.17p2-13. Es un número más alto que el de Ofelia, y seguía sin arreglo.

## Comparar sin equivocarse

Las versiones no se comparan como palabras. `dpkg`, el programa que instala los `.deb`, tiene la regla y contesta:

```sh
dpkg --compare-versions 1.9.16p2-3+deb13u9 ge 1.9.16p2-3+deb13u10; echo "salida: $?"
```

`ge` pregunta si la primera es **mayor o igual** (*greater or equal*); `lt`, si es **menor** (*less than*). La respuesta es el código de salida: 0 es sí y 1 es no. Acá da 1. Tres cosas para saber:

- **Los números se comparan como números:** `u9` es anterior a `u10`.
- **La virgulilla va antes que nada:** `3.5-1~deb13u1` es anterior a `3.5-1`.
- **Si hay un número y dos puntos adelante, pesa más que todo lo que sigue:** `1:2.0` es posterior a `9.0`. Es la **época** (*epoch*).

Otra trampa: el rastreador usa la versión del **paquete fuente**, el código del que salen los paquetes que se instalan. Casi siempre coincide con la del instalado. Cuando no, vale la de la fuente, y `dpkg-query` muestra las dos.

## Lo que «alcanza» no dice

Que el fallo alcance a tu versión quiere decir que el código está ahí. Puede que tu equipo no use esa función. Eso sirve para decidir qué se actualiza primero, no para dejarlo sin actualizar: la configuración cambia, y el fallo sigue ahí.

Y al revés: que un CVE figure `fixed` no habla de los otros. Se miran de a uno.

## Para completar

Caso ficticio. Tadeo tiene Debian 13. Un paquete dice `2.4.1-3+deb13u2` y el aviso del proyecto original dice «corregido en la 2.5.0». La segunda tabla tiene una sola fila, `(unstable)`, con `2.4.1-3`. Decí qué fila vale, qué comparás y qué concluís. Está en el chequeo.

> **Fuente:** por qué Debian arregla la versión que ya tenía, de las [preguntas frecuentes de seguridad de Debian](https://www.debian.org/security/faq.es.html). Las partes del número y cómo se ordenan, de [deb-version(7)](https://manpages.debian.org/trixie/dpkg-dev/deb-version.7.en.html). Qué significa cada marca del rastreador, de la [documentación del equipo de seguridad](https://security-team.debian.org/security_tracker.html). Los datos de `sudo`, de las páginas de [CVE-2025-32463](https://security-tracker.debian.org/tracker/CVE-2025-32463) y [CVE-2026-155918](https://security-tracker.debian.org/tracker/CVE-2026-155918), leídas el 23 de diciembre de 2026. Todas solo se enlazan; el texto y los casos son propios.
