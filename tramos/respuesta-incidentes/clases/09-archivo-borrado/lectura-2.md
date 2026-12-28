# Quién ocupa hoy esos clusters (8 min)

La entrada dice dónde empezaba el archivo y cuánto medía. Con eso se puede predecir qué se va a recuperar **antes** de abrir nada.

## La cuenta

1. **¿Cuántos clusters ocupaba?** El tamaño dividido por el tamaño del cluster, redondeado para arriba. Un cluster no se comparte: si sobra lugar en el último, queda sin usar.
2. **¿Cuáles eran?** Desde el primero, uno detrás del otro. **Esto es una suposición.** Un archivo puede estar en pedazos separados, y al borrarlo se perdió la tabla que los unía. Sin otro dato, se supone que estaban seguidos y se escribe que se supuso.
3. **¿Quién los usa hoy?** Se buscan los clusters de los archivos que siguen a la vista. En un cluster que hoy es de otro archivo, lo de antes está pisado. A lo sumo queda un resto en el lugar que ese otro no llenó.

## Tres resultados

| Clusters que ocupaba | Qué se puede esperar |
| --- | --- |
| Todos libres | Puede estar completo |
| Algunos ocupados | A lo sumo, una parte |
| Todos ocupados | Nada, salvo quizás un resto en lo que sobra de un cluster |

**«Libre» no es «intacto».** Quiere decir que hoy no lo usa nadie. Pudo usarlo otro archivo que después también se borró. Por eso el primer renglón dice «puede».

## Lo que hace la herramienta cuando faltan pedazos

**Sleuth Kit** es un juego de programas para estudiar imágenes de discos. Usamos tres:

- `fls` lista los nombres, también los borrados, con un asterisco;
- `istat` muestra los metadatos de una entrada;
- `icat` saca el contenido.

Con un archivo borrado de un disco FAT, `icat` no sabe cuáles eran sus clusters. Sigue una regla fija:

- Si el primero está **libre**, toma ese y los siguientes libres hasta juntar el tamaño. **Los ocupados los saltea.**
- Si el primero está **ocupado**, devuelve ese solo, que ya es de otro archivo.

En ninguno de los dos casos avisa. El primero es el que más engaña: si hay un cluster ocupado en el medio, `icat` completa el tamaño con otros de más adelante, que nunca fueron de ese archivo. Lo que sale **mide lo justo y tiene pedazos ajenos**.

`istat` tampoco lo aclara. En un archivo borrado, los sectores que muestra (los pedazos fijos del disco; un cluster tiene uno o más) son los que esa regla elige hoy, y no un recuerdo de los que tenía.

## Para completar

**Caso ficticio.** En una biblioteca hay un disquete con clusters de 512 bytes. Los archivos a la vista ocupan los clusters 2 a 6 y el 21. Hay dos borrados:

| Entrada | Tamaño | Primer cluster | Ocupaba, si estaban seguidos | Ocupados hoy | Qué se espera |
| --- | --- | --- | --- | --- | --- |
| `_AMILIAS.TXT` | 1.500 | 10 | 10 a 12 | Ninguno | Puede estar completo |
| `_ORARIOS.TXT` | 1.800 | 19 | … | … | … |

Completá el segundo renglón en tu hoja. Después agregá qué clusters va a leer `icat`, y cuál de ellos no era de ese archivo. La respuesta está al final de la solución de la práctica.

> **Fuente:** que un archivo ocupa unidades enteras y que el espacio libre puede conservar datos viejos, de los §§4.1.2 y 4.1.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis. Que los clusters de un archivo pueden no estar seguidos, de [Tabla de asignación de archivos](https://es.wikipedia.org/wiki/Tabla_de_asignaci%C3%B3n_de_archivos), de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). **Solo enlace:** la regla de `icat`, de la función `fatfs_make_data_runs` en el [código de Sleuth Kit 4.12.1](https://github.com/sleuthkit/sleuthkit/blob/sleuthkit-4.12.1/tsk/fs/fatfs_meta.c). La biblioteca es propia.
