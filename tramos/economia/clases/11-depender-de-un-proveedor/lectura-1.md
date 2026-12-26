# Lo que se apoya en otro (8 min)

Pagás un servicio y pensás en quien te manda la factura. Pero ese servicio también usa cosas de otros: un servidor alquilado, una cuenta para entrar, una lista que llega de otro programa. Si falla uno de esos, se corta lo tuyo, aunque nunca hayas firmado nada con él.

## Un caso resuelto

**Caso ficticio.** Los montos y los proveedores de esta clase son inventados. Los montos van sin moneda.

Una fábrica de cuadernos usa cuatro servicios. Delfina, que se ocupa de los sistemas, averiguó en qué se apoya cada uno:

| Servicio | Proveedor | Se apoya en | Cómo lo supo |
| --- | --- | --- | --- |
| Tienda en línea | A | proveedor F | La página de estado de A dice que sus servidores son de F |
| Etiquetas de envío | C | la tienda | Cada etiqueta sale de un pedido que manda la tienda |
| Fotos de productos | D | proveedor F | Está en el contrato, en la página 9 |
| Contabilidad | B | nadie más | Se lo preguntó a B |

Después tacha un proveedor por vez y cuenta qué se corta. **Se corta** quiere decir que no se puede usar mientras ese proveedor no funcione.

- **Tacha A.** Se corta la tienda. Las etiquetas salen de la tienda, así que también se cortan. Son dos.
- **Tacha C.** Se cortan las etiquetas. La tienda sigue vendiendo: no necesita las etiquetas para funcionar. Es uno.
- **Tacha F.** Se cortan la tienda y las fotos. Con la tienda se van las etiquetas. Son **tres de cuatro**.

F no figura en ninguna factura de la fábrica. Es el que más corta.

## Cómo se tacha

1. **Seguí la cadena hasta el final.** Si algo se corta, fijate quién se apoyaba en eso, y después quién se apoyaba en ese otro. Pará cuando no aparezca nadie nuevo.
2. **Mirá para qué lado va la flecha.** Las etiquetas necesitan a la tienda. La tienda no necesita las etiquetas. Que dos servicios estén conectados no dice cuál depende de cuál.
3. **Contá también al que tachaste.**

Cuando todo un sistema deja de funcionar porque falló una sola parte, esa parte se llama **punto único de fallo** (*single point of failure*). F no llega a tanto, porque la contabilidad sigue. Pero está cerca.

## Dónde se esconden

Las dependencias que no se ven suelen aparecer si hacés cuatro preguntas:

- **¿Dónde está?** En qué servidores corre y dónde guarda los datos. Se busca en el contrato, en la página de estado o en la ayuda.
- **¿Cómo se entra?** Si se entra con la cuenta de otro servicio, sin esa cuenta no se entra.
- **¿Qué recibe?** Qué lista, aviso o archivo le llega de otro programa.
- **¿Dónde está la copia?** Una copia que vive en el mismo lugar que el original puede caer con él.

Un mapa así muestra lo que averiguaste, no todo lo que existe. F también se apoyará en alguien. Cada renglón lleva de dónde salió el dato, para poder revisarlo.

> **Fuente:** la definición de punto único de fallo es un resumen de [Punto único de fallo](https://es.wikipedia.org/wiki/Punto_%C3%BAnico_de_fallo), colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). La fábrica, las reglas para tachar y las cuatro preguntas son propias.
