# Tres partes, y se pierden por separado (8 min)

Alguien borró un archivo y ya no aparece. «¿Se perdió?» es una pregunta mal hecha, porque un archivo no es una sola cosa. Son tres, guardadas en lugares distintos del disco:

| Parte | Qué es | Qué prueba si aparece |
| --- | --- | --- |
| **Nombre** | Cómo se llamaba | Que en esa carpeta hubo una entrada con ese nombre |
| **Metadatos** | Tamaño, fechas y dónde empezaba | Cuánto medía y desde qué lugar |
| **Contenido** | Los bytes del archivo | Qué hay en ese lugar **hoy** |

Puede quedar una y faltar otra. Un nombre sin contenido prueba que el archivo existió, y no qué decía. Un contenido sin nombre muestra un texto, y no cómo se llamaba el archivo.

## Qué hace el borrado

El NIST lo resume así: al borrar, lo habitual es que el archivo no se limpie del disco. Se marca como borrada la información que decía dónde estaba. El sistema considera libre ese espacio y puede escribir encima cuando quiera, todo o una parte.

Borrar se parece a tachar un renglón del índice de un cuaderno. La hoja sigue ahí hasta que alguien la use para otra cosa.

## Un índice que se puede leer a mano

Vamos a usar **FAT12**, el sistema de archivos de los disquetes. Es viejo y simple, y sus parientes FAT32 y exFAT siguen en tarjetas y pendrives. Tiene tres zonas que importan:

- **El directorio:** una entrada de 32 bytes por archivo, con el nombre y los metadatos.
- **La tabla de asignación**, que le da el nombre a FAT: dice qué lugares están ocupados y, si un archivo ocupa varios, cuál sigue a cuál.
- **Los datos**, repartidos en **clusters**: pedazos del mismo tamaño, numerados desde el 2.

Al borrar cambian las dos primeras. En la entrada, el primer byte pasa a ser `E5`. En la tabla, los clusters quedan libres, y se pierde en qué orden iban. Los datos no se tocan.

## La entrada, byte por byte

| Bytes | Qué guardan |
| --- | --- |
| 0 a 7 | El nombre, con espacios al final si es corto |
| 8 a 10 | La extensión. El punto no se guarda |
| 11 a 25 | Atributos y fechas |
| 26 y 27 | El primer cluster |
| 28 a 31 | El tamaño, en bytes |

Los bytes se cuentan desde el 0, y se escriben en **hexadecimal**, que usa los dígitos del 0 al 9 y las letras de la A a la F. La A vale 10, la B 11, y así hasta la F, que vale 15. Cada lugar vale 16 veces el de su derecha: 1, 16, 256 y 4.096. Los números de varios bytes van al revés de como los escribimos: **primero el que menos vale**.

## Un caso resuelto

**Caso ficticio.** En una rotisería se borró una planilla. `xxd`, un programa que muestra los bytes de un archivo, da esto de su entrada:

```text
00000000: e54c 414e 494c 4c41 5458 5420 0000 0048  .LANILLATXT ...H
00000010: 415e 6f5e 0000 8092 6f5e 1400 b004 0000  A^o^....o^......
```

A la izquierda está la posición, en el medio hay 16 bytes por renglón y a la derecha, los que son letras. Berta la lee así:

1. **Byte 0: `e5`.** Está borrada. La primera letra del nombre estaba justo ahí, y se perdió.
2. **Bytes 1 a 10:** `LANILLA` y `TXT`. Anota `_LANILLA.TXT`. ¿Era una P? Es lo más probable, y la entrada no lo dice. En un pendrive, un nombre largo se guarda además en otras entradas, y ahí la primera letra puede seguir estando.
3. **Bytes 26 y 27: `1400`.** Son los que están en las posiciones 10 y 11 del segundo renglón, contando desde 0. Al darlos vuelta queda `0014`. En decimal, 1 × 16 + 4 = **20**.
4. **Bytes 28 a 31: `b004 0000`.** Al darlos vuelta queda `000004b0`. En decimal, 4 × 256 + 11 × 16 + 0 = **1.200**.

¿Qué puede afirmar Berta? Que en ese disco hubo un archivo `_LANILLA.TXT` de 1.200 bytes que empezaba en el cluster 20. Qué decía, todavía no: falta mirar los datos.

Antes del chequeo, tapá las tablas y decí qué cambia en el disco cuando se borra un archivo, y qué queda igual.

> **Fuente:** qué pasa al borrar y que el sistema puede pisar una parte o todo, del §4.1.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST; qué es una unidad de asignación o cluster, del §4.1.2. Dominio público en Estados Unidos. Cambios: traducción y paráfrasis. El lugar de cada byte, el valor `E5` y los nombres largos, de [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry); las zonas y qué dice la tabla, de [Tabla de asignación de archivos](https://es.wikipedia.org/wiki/Tabla_de_asignaci%C3%B3n_de_archivos). Los dos son de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: recorte, traducción y orden propio. La rotisería y las tres partes en una tabla son propias.
