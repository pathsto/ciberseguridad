# ¿Se puede repetir?

Un pedido se repite muchas veces sin que nadie lo decida: alguien recarga la página, la conexión se corta y el navegador vuelve a probar, o un programa recorre un sitio y sigue todos los enlaces. A veces no pasa nada. Otras veces quedan dos compras.

## Qué promete cada método

El método es la primera palabra del pedido y dice **qué intención tiene**. Con un enlace, una imagen o una dirección escrita a mano, el navegador usa `GET`. Un formulario puede usar `GET` o `POST`.

| Método | Qué dice | Si se repite |
| --- | --- | --- |
| `GET` | «Traeme esto». No pide ningún cambio | Se puede: el pedido no busca cambiar nada |
| `POST` | «Tomá estos datos y hacé algo con ellos». Muchas veces, guardar | El método no promete nada: puede hacer lo mismo otra vez |

La norma usa dos palabras para esto:

- **Seguro** (*safe*): el pedido es solo de lectura. `GET` es seguro; `POST`, no.
- **Idempotente** (*idempotent*): hacerlo varias veces busca el mismo efecto que hacerlo una. Todo método seguro es idempotente. `POST` no lo es.

En la tabla de MDN vas a ver también `PUT` y `DELETE`: cambian cosas y son idempotentes. Un formulario de HTML no los manda, así que en esta clase quedan afuera.

## Dos cosas que «seguro» no quiere decir

- **No quiere decir «sin rastro».** Un `GET` deja una línea en el registro del servidor, y no por eso deja de ser seguro: eso lo hizo el servidor por su cuenta. Quien hizo el pedido no pidió ningún cambio.
- **No quiere decir «permitido».** Que ver un análisis de sangre sea un `GET` no dice quién puede verlo. Eso lo tiene que comprobar el servidor.

## El método no hace cumplir nada

El método es una promesa, y la tiene que cumplir quien programa el servidor. Nada impide escribir un servidor que borre cosas al recibir un `GET`. Es un error, y se paga caro: los programas que recorren páginas, y los navegadores que se adelantan a pedir algo, hacen `GET` confiados en que no cambian nada. Si «Borrar» es un enlace, alguno lo va a seguir.

Tampoco alcanza con poner `POST` y olvidarse. Mirá estos dos:

- «Dejar el volumen en 20». La segunda vez ya está en 20: queda igual.
- «Subir el volumen un punto». La segunda vez sube otro punto.

Los dos piden un cambio, así que los dos son `POST`. Repetir el primero no hace daño y repetir el segundo, sí. **Eso no se ve en el método**: hay que saber qué hace la acción. El navegador no lo sabe, y por eso no debería repetir un `POST` por su cuenta.

Entonces, para cada acción van dos preguntas, en este orden:

1. ¿Le pide al servidor que cambie algo? Si no, `GET`. Si sí, `POST`.
2. Si se repite enseguida, ¿lo pedido queda como la primera vez, o pasa de nuevo y se nota?

## Para decidir sin ayuda

Caso ficticio: la aplicación de un club. Contestá las dos preguntas para cada acción antes del chequeo. La lectura no lo resuelve.

- Buscar los horarios de natación.
- Anotarse como socio nuevo.
- Cambiar el teléfono de contacto por otro.

## Para llevarte

- Una página son varios pedidos: primero el HTML, después lo que el HTML y los otros archivos nombran.
- Cada pedido tiene su respuesta. Un 404 deja afuera ese archivo y lo que dependía de él, no toda la página.
- El registro muestra lo que llegó al servidor. Lo que el navegador sacó de su caché no está ahí.
- `GET` promete que no se pide ningún cambio. Con `POST`, lo que pasa al repetir depende de la acción.

> **Fuente:** seguro, idempotente y qué no debe repetir solo un programa, de los §§9.2.1 y 9.2.2 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), que solo se enlaza. Qué método tiene cada propiedad, de «Safe, idempotent, and cacheable request methods», en [HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods), y qué métodos manda un formulario, de [`<form>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/form), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); cambios: resumen y ejemplos propios. Los casos son propios.
