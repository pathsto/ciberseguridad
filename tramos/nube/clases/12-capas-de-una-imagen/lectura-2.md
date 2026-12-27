# Un nombre que se mueve y otro que no (7 min)

Una imagen se puede nombrar de dos maneras. Se escriben parecido y prometen cosas distintas.

## El digest

Un **digest** es un nombre calculado con el contenido. Se le pasan los bytes a una función de hash, SHA-256, y sale siempre el mismo resultado para los mismos bytes. Si cambia un byte, sale otro. En OCI se escribe así: `sha256:` y 64 letras y números.

En una imagen, cada pieza nombra a la siguiente por su digest:

**índice → manifiesto → configuración y capas**

Entonces el digest del manifiesto alcanza para nombrar la imagen entera. Si cambia una capa, cambia su digest. El manifiesto que la nombra tiene que decir otra cosa, y su digest también cambia.

## La etiqueta

Una **etiqueta** (*tag*) es la parte de `web:5` que va después de los dos puntos. La elige quien publica, y la puede **mover**: hoy `web:5` lleva a un manifiesto y mañana a otro. No hace falta mala intención. Es la forma normal de publicar un arreglo con el mismo nombre.

| Nombre | Qué promete | Para qué conviene |
| --- | --- | --- |
| `web:5` | Lo que hoy tenga ese nombre | Seguir los arreglos que se publican |
| `web@sha256:…` | Ese contenido y ningún otro | Saber que lo que corre es lo que se revisó |

Fijar el digest tiene un costo: si mañana corrigen `web:5`, vos seguís con la de antes hasta que cambies el digest.

## Hasta dónde llega la comprobación

**Caso ficticio.** Una casa de telares baja una imagen y vuelve a calcular los digests.

1. **Una capa da distinto de lo que dice el manifiesto.** Esos bytes no son los que el manifiesto nombra. Puede ser una descarga cortada, un disco que falla o alguien que la cambió: el número no dice cuál. En los tres casos, no se usa.
2. **Todas dan igual.** Las piezas son las que nombra **ese** manifiesto. Falta saber si ese manifiesto es el que esperabas. Quien cambia una capa y vuelve a escribir los digests, el manifiesto y el índice deja todo coincidiendo.

Lo que resuelve el segundo caso es tener el digest **por otro lado**: anotado cuando se revisó, o recibido por un medio en el que confiás. Ahí la cuenta compara contra algo que quien cambió la imagen no pudo tocar.

Tampoco dice si el contenido es bueno. Una imagen con una clave adentro tiene digests perfectos.

## Un caso para completar

La misma casa revisó `pedidos:2` el lunes y anotó su digest. El viernes la baja de nuevo.

| Qué encuentra el viernes | Qué puede decir |
| --- | --- |
| La misma etiqueta y el mismo digest | … porque … |
| La misma etiqueta y otro digest | … porque … |

Completá las dos en tu hoja antes de seguir.

Para comparar: en la primera, que es la misma imagen que revisó, porque el digest nombra el contenido. En la segunda, que la etiqueta ahora lleva a otro contenido y que esa imagen no la revisó. No sabe todavía si es un arreglo o un problema.

> **Fuentes:** qué es un digest, cómo se comprueba y que hace falta recibirlo por un medio seguro, adaptado de «Digests» en [Content Descriptors](https://github.com/opencontainers/image-spec/blob/v1.1.1/descriptor.md), de la Open Container Initiative, versión 1.1.1, en inglés, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: traducción, resumen y ejemplos propios. Que una etiqueta se puede mover, y lo que se gana y se pierde al fijar un digest, de «Pin base image versions» en [Building best practices](https://docs.docker.com/build/building/best-practices/), de Docker, en inglés, solo enlazada y con palabras propias. La casa de telares es inventada.
