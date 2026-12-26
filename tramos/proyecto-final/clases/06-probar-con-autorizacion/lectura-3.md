# Un hallazgo que otra persona pueda usar

## Para quién es

Un hallazgo no es la prueba de que sos bueno buscando. Es un encargo: alguien que no estuvo ahí tiene que poder **entenderlo, repetirlo y arreglarlo** sin llamarte. Si le falta un dato, esa persona va a probar otra cosa, le va a dar bien y va a cerrar el tema.

## Cinco partes

1. **Condición.** Qué hay que tener para lograrlo: una cuenta, un archivo, estar en la misma red.
2. **Evidencia.** Con qué versión, qué pasos, qué se esperaba y qué salió.
3. **Efecto.** Qué se logra, hasta donde se vio.
4. **Causa.** Qué decisión o qué renglón lo permite.
5. **Arreglo.** Qué cambiar y cómo se va a saber que quedó.

Dos se confunden seguido. «Un socio puede ver la dirección de otro» es lo que pasa. «La página usa el número que viene en la dirección y nunca pregunta de quién es» es la causa. Quien arregla lo primero esconde el enlace. Quien arregla lo segundo cambia la página.

## Un caso resuelto

Caso ficticio. En la web de un vivero comunitario, un hallazgo decía esto:

> «Se pueden ver pedidos ajenos. Es gravísimo. Probé con varios y se ven todos los datos de los clientes. Hay que revisar los permisos».

Así quedó:

| Parte | Texto |
| --- | --- |
| Condición | Una cuenta de cliente cualquiera. El número del pedido está en la dirección y va de uno en uno |
| Evidencia | Copia de prueba, versión del 3 de mayo. Con `cliente1` se abre `/pedido/12`, que es de `cliente2`. Se esperaba un rechazo. Salió la página, con el nombre y el teléfono de `cliente2` |
| Efecto | Se lee el nombre y el teléfono de otro cliente. Se probó con ese pedido. No se probó cambiarlo |
| Causa | La página busca el pedido por su número y no compara su dueño con la cuenta que lo pide |
| Arreglo | Comparar antes de mostrar. Con `cliente1`, `/pedido/12` tiene que rechazarse, y su propio pedido, `/pedido/9`, abrir igual |

Mirá las decisiones:

1. **«Varios» y «todos» desaparecieron.** Se dice qué pedido se abrió. Con uno alcanza para mostrar la falla, y no hay que juntar datos de más.
2. **El teléfono no se copia.** Se dice que apareció. El informe va a pasar por más manos que la web.
3. **El efecto incluye lo que no se probó.** Quien decide cuánto apurarse necesita saber que lo de cambiar un pedido es una pregunta abierta.
4. **El arreglo trae las dos comprobaciones:** la que tiene que dejar de pasar y la que tiene que seguir andando.

## Lo que no se arregla, y volver a probar

Casi nunca alcanza el tiempo para todo. Lo que queda abierto lleva **quién lo acepta, hasta cuándo y qué se hace mientras tanto**. «Pendiente» no es una decisión: nadie la tomó.

Después de un arreglo se vuelve a correr la prueba que encontró la falla. No alcanza con esa:

- **las otras pruebas,** porque dos defensas pueden depender del mismo renglón;
- **el trabajo de todos los días,** porque la manera más rápida de que una prueba dé «nada» es que la página no le abra a nadie.

Hecho todo eso, sabés que esa falla no apareció por ese camino, en esa versión. No sabés que no haya otras.

## Para llevarte

- Primero se escribe qué está permitido, qué no y cuándo se frena.
- Cada prueba tiene un control. Sin él, «nada» y «no corrió» se ven igual.
- Una prueba vale cuando se la vio encontrar algo.
- Un hallazgo se repite con lo escrito y nombra la causa.
- Después de arreglar se prueba todo de nuevo. Lo que queda abierto tiene nombre y fecha.

> **Fuentes:** que un hallazgo traiga lo necesario para entenderlo, repetirlo y resolverlo, que se tapen los datos delicados y que la segunda vuelta diga cómo quedó cada uno sale de «Findings», en [Reporting Structure](https://wstg.owasp.org/latest/18-Reporting/01-Reporting_Structure/), de la Web Security Testing Guide de OWASP Foundation, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Buscar la causa y no solo el síntoma sale de [SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf), del National Institute of Standards and Technology, solo enlace. Cambios: resumen, traducción propia, las cinco partes y los ejemplos. Este texto se comparte con la misma licencia que la guía de OWASP.
