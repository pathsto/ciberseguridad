# Qué se puede afirmar de lo que volvió (8 min)

`icat` devolvió algo. Ahora hay que decir qué es, y hasta dónde llega.

## Con hash y sin hash

Un **hash** es un número calculado con todo el contenido: si cambia un solo byte, cambia el hash.

- **Si hay un hash de antes de borrar** y coincide, lo recuperado es igual al original. Si no coincide, algo cambió, y el hash no dice qué ni cuánto.
- **Si no lo hay**, que es lo más común, no se puede afirmar que esté completo. Se busca otra cosa con qué comparar: una copia de seguridad, un correo donde viajó ese archivo, un renglón final que se esperaba.

Que mida lo justo no sirve de prueba: `icat` siempre intenta llegar al tamaño de la entrada. Que se lea bien, tampoco: los pedazos ajenos también se leen bien.

En la práctica vas a tener los hashes de antes, porque la imagen la arma un programa. Es para que puedas comprobar tu predicción.

## Una frase por archivo

La frase dice qué parte quedó y en qué se apoya:

| Lo que hay | Se puede escribir | No se puede escribir |
| --- | --- | --- |
| Solo el nombre y los metadatos | «Hubo un archivo `_ORARIOS.TXT` de 1.800 bytes» | Qué decía |
| Una parte del contenido | «Se recuperó el comienzo, hasta tal renglón» | «Se recuperó el archivo» |
| Todo, con el hash igual | «Lo recuperado es igual al original» | Quién lo escribió |

## Lo que la entrada no guarda

- **Quién lo borró.** En FAT no hay dueños ni cuentas.
- **Cuándo.** En las entradas que vas a ver no hay una fecha de borrado. Están la de creación, la de última escritura y la de último acceso, que no trae la hora. A veces se puede acotar: si otro archivo ocupa hoy uno de sus clusters, se borró antes de que ese otro llegara ahí.
- **Si alguien lo leyó.** La fecha de acceso puede moverla una persona o un programa que recorre el disco. Y recuperar el contenido muestra que estaba guardado, no que alguien lo haya abierto.

Para esas preguntas hace falta otra fuente: el registro del equipo donde se usó el disco, o preguntar.

## No siempre queda tanto

Cada sistema de archivos borra a su manera, y un disco puede limpiar lo que quedó. En muchas unidades **SSD**, el sistema avisa cada tanto qué bloques ya no usa, para que la unidad los descarte. Linux lo hace con `fstrim`. Después de eso, puede no haber nada para recuperar.

Por eso no se promete. «Voy a mirar qué quedó» es cierto; «lo recupero», no.

## Dos cuidados

**Se trabaja sobre una copia.** Se calcula el hash del original, se copia y se comprueba que la copia dé el mismo. Al terminar se vuelve a calcular, para mostrar que nada cambió.

**Lo que sale se abre como texto y nunca se ejecuta.** No sabés qué es hasta que lo mirás, y un pedazo de un programa ajeno sigue siendo ajeno.

## Para decidir

**Caso ficticio.** En la biblioteca no hay hashes ni copias. `icat` devuelve 1.500 bytes de `_AMILIAS.TXT`: es una lista en orden alfabético, y termina en «Zárate». Pensá qué escribirías, qué no y qué te haría cambiar de idea. No hay una respuesta escrita: en el chequeo hay casos parecidos.

## Para llevarte

- Nombre, metadatos y contenido se pierden por separado. Cada uno prueba algo distinto.
- Antes de abrir, se predice: qué clusters ocupaba y quién los usa hoy.
- Libre no es intacto, y que mida lo justo no es que esté completo.
- La entrada no dice quién lo borró ni si alguien lo leyó.

> **Fuente:** que las unidades SSD pueden descartar los bloques que el sistema de archivos no usa, de [fstrim(8)](https://manpages.debian.org/trixie/util-linux/fstrim.8.en.html), **solo enlace**. Trabajar sobre una copia y dejar aparte la principal, del §4.2 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis. Qué fechas tiene una entrada de FAT, de [File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table#Directory_entry), de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: paráfrasis. Las frases y los casos son propios.
