# La vuelta se decide aparte

## Dos viajes, no uno

Un `ping` manda un pedido y espera una respuesta. La respuesta es un paquete nuevo: lo crea el plotter, sale de `192.168.20.30` y va hacia `192.168.10.20`. El plotter no lo «devuelve» por donde vino. Mira **su** tabla, con el nuevo destino, y elige una fila. Después hacen lo mismo `r2` y `r1`.

| | Destino que se busca | Tablas que deciden |
| --- | --- | --- |
| Ida | `192.168.20.30` | caja, r1, r2 |
| Vuelta | `192.168.10.20` | plotter, r2, r1 |

De ahí salen tres consecuencias:

- Que `r1` y `r2` sepan llegar al taller no dice nada de si saben llegar al mostrador. Son filas distintas.
- La ida y la vuelta pueden usar caminos distintos, y eso solo no es una falla. Pero no siempre anda: según el ajuste `rp_filter`, un equipo Linux puede descartar un paquete si la respuesta no saldría por la misma interfaz por la que entró.
- Si la vuelta falla, el plotter **recibió** el pedido. Está encendido y conectado, y desde la caja parece apagado.

## Qué dice un silencio

`ping` sin respuesta quiere decir una sola cosa: en ese tiempo, la caja no recibió una respuesta. Pudo perderse el pedido, pudo perderse la respuesta, o el plotter pudo no contestar porque está apagado o porque un filtro ignora esos pedidos. **El silencio es el mismo en todos los casos.**

A veces no hay silencio y conviene leer el mensaje. Si falta la ruta en la propia caja, el error aparece enseguida y no sale nada. Si falta en un router, ese router **puede** avisar que no hay ruta, pero le avisa **a quien mandó ese paquete**. En la ida, a la caja. En la vuelta, el paquete perdido es del plotter, así que el aviso va al plotter y la caja no se entera.

## La observación que los separa

Hace falta mirar en otro lugar: en la interfaz del destino. En el plotter, una captura con `tcpdump` mientras la caja hace `ping` puede mostrar tres cosas:

| En la interfaz del plotter | Qué queda descartado | Dónde seguir |
| --- | --- | --- |
| No aparece el pedido | Que el problema sea solo de la vuelta | La ida: caja, r1, r2, salto a salto |
| Aparece el pedido y no sale respuesta | Un corte en la ida | El plotter: su tabla, y si contesta esos pedidos |
| Aparece el pedido y sale la respuesta | La ida y la tabla vacía del plotter | La vuelta: el siguiente salto que usó, r2, r1 |

Cada captura habla de la interfaz donde se tomó y de ese momento. Que el pedido no aparezca también puede ser porque miraste otra interfaz. Por eso conviene tener al lado una captura en la que **sí** se vea algo.

## Arreglar una falla puede mostrar otra

Si la ida y la vuelta fallan a la vez, reparar la ida no cambia nada en la caja: sigue el silencio. Es fácil concluir que el arreglo estaba mal y deshacerlo. La captura en el destino dice otra cosa: antes el pedido no llegaba, y ahora llega. Es un avance, aunque la caja no lo vea.

## Para decidir sin ayuda

Caso ficticio. Desde la caja, el `ping` al plotter no tiene respuesta. Desde `r2`, el `ping` al plotter anda bien. «Entonces el plotter contesta y el problema está entre la caja y r2», dice alguien.

Antes del chequeo, escribí qué prueba el `ping` desde `r2` y qué no. Pista: fijate a qué dirección le contesta el plotter en cada caso y qué fila usaría. La lectura no lo resuelve.

## Para llevarte

- De las filas que incluyen al destino, se usa la del prefijo más largo. La ruta por omisión las incluye a todas y pierde contra todas.
- Cada equipo decide un solo tramo, con su tabla. Que la tabla esté bien no alcanza si el router no reenvía.
- La vuelta se decide aparte de la ida, con otro destino y desde el otro extremo.
- Un `ping` sin respuesta no dice cuál de las dos falta. Lo dice una observación en el destino.

> **Fuente:** que un equipo elige la ruta por la dirección de destino de cada paquete, del §3.3.4 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Que un router sin ruta puede avisar, y que le avisa al origen de ese paquete, de «Destination Unreachable Message», en [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). `rp_filter`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). Los tres solo se enlazan. El caso, las tablas y el razonamiento son propios.
