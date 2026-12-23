# Primero mirar, después frenar (9 min)

Un perfil escrito de memoria casi nunca sale completo a la primera. Si le falta algo, el programa deja de andar. Por eso un perfil tiene dos modos.

| Modo | Lo que no está en la lista | En el registro |
| --- | --- | --- |
| **complain** | Pasa | `apparmor="ALLOWED"` |
| **enforce** | Se niega | `apparmor="DENIED"` |

Sin decir nada, un perfil es enforce. Para complain se agrega `flags=(complain)` antes de la llave:

```text
profile etiquetas /opt/velas/etiquetas.py flags=(complain) {
```

El archivo se guarda en `/etc/apparmor.d/`, de donde se carga cada vez que arranca el equipo. Después de cambiarlo hay que cargarlo otra vez:

```sh
sudo apparmor_parser -r /etc/apparmor.d/etiquetas
```

`-r` reemplaza el que ya estaba. `sudo aa-status` muestra qué perfiles hay en el kernel y en qué modo.

**Complain no protege.** Anota y deja pasar. Es para una prueba corta, no para quedarse ahí. La guía de la agencia francesa de ciberseguridad (ANSSI) pide en R45 que, donde se usa AppArmor, los perfiles estén en enforce.

## Leer un renglón

Lo que un perfil frena, o hubiera frenado, queda en el registro del kernel, que se ve con `sudo dmesg`:

```text
apparmor="ALLOWED" operation="open" class="file" profile="etiquetas" name="/etc/velas/marcas.csv"
comm="etiquetas.py" requested_mask="r" denied_mask="r" fsuid=0 ouid=0
```

Es un ejemplo escrito para la clase. De ahí salen cuatro datos: el modo, el perfil, la ruta (`name`) y qué faltaba (`denied_mask`). `fsuid` es la cuenta que pidió y `ouid`, la dueña del archivo: 0 es root. En `denied_mask` aparecen letras que no se escriben en un perfil: `c` es crear y `d`, borrar. Las dos se piden con `w`.

## Lo pidió no quiere decir que lo necesita

El registro muestra qué **hizo** el programa. Que lo necesite es otra pregunta. Hay herramientas, como `aa-logprof`, que proponen una regla por cada renglón; quien acepta todo escribe un perfil que permite también lo que sobra.

Para cada renglón, dos preguntas:

1. ¿Qué parte de su tarea deja de andar sin esto?
2. Si hace falta, ¿cuál es la regla más chica que alcanza?

Si la primera no tiene respuesta, no se agrega. En enforce, ese acceso va a fallar, y hay que probar que el programa sigue con lo suyo.

Se puede dejar escrito con `deny /ruta r,`. Una regla `deny` gana sobre cualquier otra que permita lo mismo, no deja renglón en el registro y **frena también en complain**.

## El silencio engaña

Que no aparezcan más renglones no demuestra que el perfil esté completo:

- **Solo se anota lo que corrió.** Si el programa hace algo distinto los lunes y probaste un martes, falta.
- **El kernel corta.** Sin otro programa que junte los avisos, escribe hasta diez de este tipo cada cinco segundos y descarta el resto. Un solo archivo puede dejar tres renglones iguales.

Por eso se trabaja por vueltas: correr, agregar lo que hace falta, cargar y correr otra vez, hasta que solo quede lo que decidiste no permitir.

**Completá vos.** `etiquetas` dejó estos tres renglones en complain. La tarea es leer los pedidos y escribir `hoy.txt`, con el nombre de cada marca:

| `name` | `denied_mask` | ¿Se agrega? | Razón |
| --- | --- | --- | --- |
| `/etc/velas/marcas.csv` | `r` | Sí: `/etc/velas/marcas.csv r,` | Sin eso las etiquetas salen sin marca |
| `/srv/velas/etiquetas/ayer.txt` | `d` | ______ | Borra la etiqueta del día anterior, y esa carpeta no la limpia nadie más |
| `/srv/velas/sueldos.csv` | `r` | ______ | ______ |

**Para comparar, después de completarla:** `ayer.txt` sí, con `/srv/velas/etiquetas/ayer.txt w,`: borrar se pide con `w` y es parte de la tarea. `sueldos.csv` no: ninguna etiqueta lo usa. En enforce hay que probar que `hoy.txt` sale igual.

> **Fuente:** los modos, qué hace `deny` y el límite de avisos, de [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html); la carga, de [apparmor_parser(8)](https://manpages.debian.org/trixie/apparmor/apparmor_parser.8.en.html). Solo se enlazan. R45, de §6.3.2 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: resumen en español. `aa-logprof`, de [El manual del Administrador de Debian, §14.4.3](https://debian-handbook.info/browse/es-ES/stable/sect.apparmor.html), CC BY-SA 3.0, resumido. Los diez avisos cada cinco segundos, los tres renglones por archivo y `c` cubierta por `w` salen de pruebas propias con las herramientas de Debian 13. El caso es propio.
