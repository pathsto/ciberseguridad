# El disco entero, y no solo los archivos (8 min)

Para estudiar un equipo comprometido se trabaja sobre una **copia**. El original se guarda: si algo sale mal, se hace otra copia y se empieza de nuevo. Si lo que se estropea es el original, no hay a dónde volver.

## Dos maneras de copiar

| | Archivo por archivo | Disco entero |
| --- | --- | --- |
| Qué copia | Las carpetas y los archivos que se ven | Todos los bytes, en el mismo orden |
| Lo que se borró | No viene | Viene lo que todavía no se haya pisado |
| El espacio libre | No viene | Viene |
| Tamaño | Lo que ocupan los archivos | Lo que mide el disco, aunque esté casi vacío |
| Tiempo | Menos | Más |

El NIST llama a la primera *logical backup* y a la segunda *bit stream imaging*. El resultado de la segunda es una **imagen**: un archivo que tiene, byte por byte, lo mismo que el disco.

¿Por qué importa lo que no se ve? Porque borrar un archivo no suele borrar su contenido. Le saca el nombre de su carpeta y deja el lugar disponible. Mientras otro dato no lo pise, puede seguir ahí.

**No siempre hace falta el disco entero.** El NIST pone un ejemplo: no se para un servidor que usan cientos de personas para juntar los archivos de una sola. Si después alguien puede ir a juicio o recibir una sanción, recomienda la imagen.

## El equipo, apagado

Un equipo encendido escribe en su disco aunque nadie lo toque. Si se copia así, el principio y el final de la copia son de momentos distintos, y no hay con qué compararla.

Por eso se copia con el equipo apagado y el disco conectado a **otra** computadora. Tampoco sirve encenderlo «un minuto, para copiar»: arrancar ya cambia el disco.

Apagar también cuesta: se pierde lo que estaba en la memoria. Eso se junta antes.

## Un hash, en dos frases

Un **hash** es un número que un programa calcula con todo el contenido de un archivo o de un disco. El mismo contenido da siempre el mismo número, y cambiar un solo byte da otro muy distinto.

Usamos **SHA-256**, que da 64 letras y números. La guía del NIST es de 2006 y habla de SHA-1 y MD5; ella misma avisa que había que pasar a una más fuerte, como SHA-256.

## Tres hashes, y no uno

| | Cuándo | Qué muestra |
| --- | --- | --- |
| 1 | Del original, **antes** de copiar | Con qué se compara todo lo demás |
| 2 | De la **copia** | Si coincide con el 1, tienen el mismo contenido |
| 3 | Del original, **después** de copiar | Si coincide con el 1, copiar no lo cambió |

El tercero es el que más se olvida. Sin él, la copia puede estar bien y nadie sabe si el original sigue igual.

## Un caso resuelto

**Caso ficticio.** En una escribanía, Amalia copia el disco de una computadora que ya está apagada. Anota:

| Paso | Hash | Qué concluye |
| --- | --- | --- |
| Original, 14:02 | `7c1e…` | Es la referencia |
| Copia, 15:10 | `7c1e…` | La copia tiene lo mismo que el original de las 14:02 |
| Original, 15:55 | `7c1e…` | Copiarlo no lo cambió |

El hash va recortado para que entre en la página; en la ficha va entero. Después Amalia guarda el original y trabaja sobre la copia.

¿Muestra eso que nadie tocó la computadora **antes** de las 14:02? No. El primer hash es de ese momento, y de lo anterior no dice nada.

Antes del chequeo, tapá las tablas y decí para qué es cada uno de los tres hashes.

> **Fuente:** las dos maneras de copiar, el ejemplo del servidor, no copiar el disco entero de un equipo en uso y los tres hashes, de los §§4.2.1 y 4.2.2 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: traducción, paráfrasis y SHA-256 en lugar de SHA-1. Que un archivo borrado puede seguir en el disco está en el §4.1.3. La tabla de los tres hashes y la escribanía son propias.
