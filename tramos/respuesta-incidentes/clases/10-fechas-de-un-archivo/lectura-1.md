# Cuatro fechas, cuatro reglas (8 min)

Alguien dice: «este archivo es de 2019, lo dice la fecha». ¿Qué fecha? En ext4, el sistema de archivos de muchos Linux, cada archivo tiene cuatro. Cada una tiene su regla, y ninguna cuenta la historia completa.

| Fecha | Qué guarda | Cómo la muestra `stat` |
| --- | --- | --- |
| **Contenido** | La última vez que se escribió lo que dice el archivo | `Modify` |
| **Metadatos** | La última vez que se escribió el contenido o cambió un dato del archivo: permisos, dueño, nombre o alguna fecha | `Change` |
| **Acceso** | La última lectura que quedó anotada | `Access` |
| **Nacimiento** | Cuándo apareció este archivo en este disco | `Birth` |

`stat` es el comando que las muestra. Al nacimiento también se le dice creación.

**`Modify` y `Change` no son lo mismo.** Escribir en el archivo mueve las dos. Cambiar un permiso mueve solo `Change`.

## La de acceso se saltea lecturas

Anotar cada lectura obligaría a escribir en el disco cada vez que se lee. Por eso Linux viene con una opción, `relatime`, que anota una lectura solo en dos casos:

- si el acceso guardado no es posterior al último cambio de contenido o de metadatos;
- si el acceso guardado tiene más de un día.

Entonces, que la fecha de acceso no se mueva **no** quiere decir que nadie leyó.

## ¿El mismo archivo o uno nuevo?

Antes de mirar una fecha, hacete esta pregunta. Decide casi todo.

- **La acción toca un archivo que ya estaba:** el nacimiento queda igual. Las otras se mueven o no, según la tabla de arriba.
- **La acción deja un archivo nuevo**, como una copia: el nacimiento y los metadatos son de ese momento. **El contenido y el acceso dependen del programa.** Puede poner la hora de ese momento o copiar las del original.

Copiar una fecha vieja en un archivo nuevo no es una trampa: muchos programas lo hacen para que no se pierda. En la práctica vas a ver cuáles sí y cuáles no.

## Un caso resuelto

**Caso ficticio.** Una sastrería guarda `medidas.txt`. Las horas van en **UTC**, la referencia que es igual en todas partes, y por eso terminan en `Z`:

```text
contenido    2027-03-02T10:00:00Z
metadatos    2027-06-15T18:30:00Z
acceso       2027-03-02T10:20:00Z
nacimiento   2027-01-08T09:00:00Z
```

Nora razona así:

1. **¿Desde cuándo está?** Este archivo apareció en este disco el 8 de enero.
2. **¿Cuándo se escribió lo que dice?** Por última vez, el 2 de marzo. Pudo haber cambios antes: no se ven.
3. **¿Qué pasó el 15 de junio?** Algo que movió los metadatos y no el contenido. Un cambio de nombre, de permisos o de dueño alcanza.
4. **¿Se leyó después de junio?** No quedó anotado. Y acá eso dice algo: el acceso guardado es anterior a los metadatos, así que `relatime` habría anotado la primera lectura posterior.

El paso 4 vale si el disco usa `relatime`. Otras opciones de montaje no anotan ninguna lectura.

Antes del chequeo, tapá la tabla y decí qué fechas mueve agregar una línea.

> **Fuente:** qué guarda cada fecha y qué la mueve, de [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html); `relatime`, de [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); los nombres que muestra `stat`, de [stat(1)](https://manpages.debian.org/trixie/coreutils/stat.1.en.html). Todo **solo enlace**, con palabras nuestras. Que cambiar el nombre mueve los metadatos en ext4 sale de las pruebas de este tramo. La sastrería es propia.
