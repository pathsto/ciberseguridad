# Se perdió, pero ¿qué se perdió?

## Lo que UDP no promete

UDP manda mensajes sueltos y no lleva la cuenta de ninguno. Cada uno:

- **Puede perderse.** Un equipo del camino lo descarta, o la cola del socket está llena. UDP no lo vuelve a mandar ni avisa.
- **Puede repetirse.** La red puede entregar dos copias de un mismo datagrama, y la segunda, mucho después.
- **Puede llegar en otro orden.** Dos datagramas pueden tardar distinto, y el segundo puede llegar primero.

¿Y el checksum? Detecta datos dañados. Un datagrama que no pasa la cuenta se descarta en silencio: para el programa, es una pérdida más. No numera nada, así que no sirve para ver faltantes, copias ni desorden.

Dentro de tu máquina es difícil ver esto. Que mil mensajes a `127.0.0.1` lleguen en orden no dice cómo se va a portar el programa en una red.

Si el programa necesita algo de esto, lo tiene que hacer él. Lo primero que se le ocurre a cualquiera es reintentar.

## Dos historias, la misma pantalla

El mostrador manda `2 pizzas`, espera un segundo, no recibe nada y manda lo mismo otra vez.

**A. Se perdió el pedido.**

```text
mostrador                          cocina
   |---- 2 pizzas ------X             |   no se entera
   |     (timeout)                    |
   |---- 2 pizzas ------------------->|   anota: van 1
   |<--- anotado ---------------------|
```

**B. Se perdió la respuesta.**

```text
mostrador                          cocina
   |---- 2 pizzas ------------------->|   anota: van 1
   |             X------ anotado -----|
   |     (timeout)                    |
   |---- 2 pizzas ------------------->|   anota: van 2
   |<--- anotado ---------------------|
```

En la A salen dos pizzas. En la B, cuatro. Tapá la columna de la cocina y compará lo que ve el mostrador: un envío, silencio, otro envío, «anotado». Es lo mismo. **El cliente no puede distinguirlas**, y esperar más no lo arregla: cambia cuántas veces pasa, no lo que se sabe cuando pasa.

Entonces, después de un silencio, hay dos caminos:

- **No reintentar:** el pedido puede quedar sin hacer.
- **Reintentar:** el pedido se puede hacer dos veces.

## Que repetir no haga daño

A veces repetir da igual. Un mensaje como «el precio de la muzzarella es 9000» deja el mismo estado si se aplica una vez o tres. Una operación así se llama **idempotente** (*idempotent*). «Subí el precio 500» no lo es. Cuando se puede elegir, conviene diseñar mensajes del primer tipo. Tampoco son mágicos: si una copia vieja llega después de un precio nuevo, lo pisa.

«Anotá 2 pizzas» no es idempotente. Ahí hace falta que el servidor reconozca las copias:

1. El cliente le pone a cada pedido un **identificador**, y lo elige **una sola vez**, cuando nace el pedido. El reintento lleva el mismo.
2. El servidor guarda qué identificadores ya atendió y **qué contestó**.
3. Si llega uno conocido, no vuelve a anotar, pero sí vuelve a contestar.

El punto 3 tiene dos mitades. Si el servidor descarta la copia y se queda callado, el cliente sigue sin saber nada.

Comparar el texto no sirve: dos clientes pueden pedir `2 pizzas` con un minuto de diferencia, y son cuatro pizzas. El puerto de origen tampoco: si el programa del mostrador se cierra y se vuelve a abrir, puede salir por otro.

## Hasta dónde llega el arreglo

Con identificador y memoria, cada pedido se hace **a lo sumo una vez** (*at most once*). No es lo mismo que «exactamente una vez»: si todos los intentos se pierden, se hace cero veces. Y depende de tres cosas:

- **La memoria del servidor.** Si se reinicia y la guardaba solo en el proceso, olvida todo. El próximo reintento le parece nuevo.
- **Cuánto recuerda.** No hay un plazo máximo para que aparezca una copia vieja. El RFC 8085 recomienda soportar las que lleguen dentro de los dos minutos.
- **Que el identificador no se repita** entre pedidos distintos, tampoco entre dos clientes.

¿Y si se usa TCP, que sí reenvía lo que se pierde? Ayuda con las pérdidas en el camino, pero si la conexión se corta antes de la respuesta, el cliente vuelve a la misma duda. Por eso esto te va a servir también con otros protocolos.

## Decidí vos

Un vivero ficticio maneja el riego por UDP. Se discuten dos mensajes: `regar 5`, que riega cinco minutos más, y `regar hasta 10:35`, que deja abierto hasta esa hora. Antes del chequeo, pensá con cuál reintentarías sin identificador y qué tendría que pasar para que salga mal igual.

## Para llevarte

- Un puerto identifica un lugar de entrega en un equipo, para un protocolo. No identifica un programa ni prueba quién manda.
- Que el envío termine sin error solo dice que tu sistema lo aceptó.
- El silencio no dice qué falló. Un rechazo dice algo de un envío anterior, no de todos.
- Un reintento sin identificador puede ejecutar dos veces. Con identificador y memoria, a lo sumo una.

> **Fuente:** qué no garantiza UDP, de [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) y de §3.3 de [RFC 8085](https://www.rfc-editor.org/rfc/rfc8085.html), de donde sale también el plazo de dos minutos; la cola que se llena, de [§5.1 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html); el descarte por checksum, de §4.1.3.4 de [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html). Los identificadores, «a lo sumo una vez» e idempotente, de [§5.3](https://book.systemsapproach.org/e2e/rpc.html) del mismo libro, de Larry Peterson y Bruce Davie. Solo se enlazan. Los casos y los diagramas son propios.
