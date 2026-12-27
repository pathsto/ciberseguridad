# Cuatro fechas, y ninguna historia (8 min)

Alguien entró a un equipo y querés saber qué tocó. Lo primero que se mira son las fechas de los archivos. Sirven, con un límite que cambia todo: **cada archivo guarda solo la última vez**. Si se editó el lunes y el miércoles, el lunes ya no está.

## Las cuatro

En ext4, el sistema de archivos de muchos Linux, cada archivo tiene cuatro fechas. Las herramientas las muestran con una letra:

| Letra | Nombre en inglés | Qué dice |
| --- | --- | --- |
| `m` | *modification* | La última vez que cambió el **contenido** |
| `a` | *access* | La última lectura que quedó anotada |
| `c` | *change* | La última vez que cambiaron los **metadatos**: permisos, dueño, nombre o tamaño |
| `b` | *birth* | Cuándo se creó el archivo **en este disco** |

La `c` no es de creación. Es la confusión más común.

Cambiar el contenido mueve también los metadatos: por eso `m` y `c` suelen ir juntas. Cuando no coinciden, hay algo para averiguar.

## Qué mueve cada una

Lo probamos en un Ubuntu 26.04, con ext4 y las opciones de fábrica:

| Qué se hizo | `m` contenido | `a` acceso | `c` metadatos | `b` creación |
| --- | --- | --- | --- | --- |
| Crear el archivo | Ahora | Ahora | Ahora | Ahora |
| Agregarle texto | **Ahora** | Igual | **Ahora** | Igual |
| Cambiarle el nombre (`mv`) o los permisos (`chmod`) | Igual | Igual | **Ahora** | Igual |
| Leerlo | Igual | A veces | Igual | Igual |
| Copiarlo (`cp`): el archivo nuevo | Ahora | Ahora | Ahora | Ahora |
| Copiarlo conservando fechas (`cp -p`): el nuevo | **La del original** | La del original | Ahora | Ahora |
| Ponerle otra fecha (`touch -d`) | **La que se pida** | La que se pida | **Ahora** | Igual |

Tres cosas para mirar en esa tabla:

- **Leer deja poco rastro.** Linux viene con una opción, `relatime`, que anota una lectura solo si la anterior era más vieja que el último cambio, o si pasó más de un día.
- **La de contenido se puede poner a mano** o venir de otro lado. La de metadatos la pone el sistema, y no hay un comando común para atrasarla.
- **Un programa puede guardar de otra manera.** Algunos crean un archivo nuevo y le ponen el nombre del viejo. Ahí la creación también es nueva.

## Un caso resuelto

**Caso ficticio.** En una heladería, la lista `precios.txt` tiene estas fechas. Van en **UTC**, la hora de referencia que es igual en todas partes, y por eso terminan en `Z`:

```text
b  2027-02-01T12:00:00Z
m  2027-05-11T17:31:10Z
c  2027-05-11T17:40:02Z
a  2027-05-11T17:31:15Z
```

Mirta razona así:

1. **Creación, 1 de febrero.** El archivo está en ese disco desde entonces.
2. **Contenido, 17:31:10.** Es la última vez que cambió lo que dice. Pudo haber diez cambios antes: no se ven.
3. **Metadatos, 17:40:02.** Nueve minutos después cambió otra cosa: el nombre, los permisos, el dueño o alguna fecha. No fue el contenido, salvo que alguien le haya puesto a mano la de las 17:31.
4. **Acceso, 17:31:15.** Hubo una lectura cinco segundos después de guardarlo. Pudo haber otras antes de las 17:40:02, sin anotar. Después de esa hora, con `relatime`, una lectura nueva habría movido esta fecha.

¿Quién lo cambió? **Las fechas no lo dicen.** Para eso hay que ir a otra fuente.

Antes del chequeo, tapá las tablas y decí qué letra se mueve al cambiar un permiso.

> **Fuente:** qué registra cada fecha y qué la cambia, de [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html); `relatime`, de [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); qué fechas pone `touch`, de [touch(1)](https://manpages.debian.org/trixie/coreutils/touch.1.en.html). Todo **solo enlace**, con palabras nuestras. La segunda tabla sale de una prueba propia, con el kernel 7.0 y `stat`. La heladería es propia.
