# Probar lo que tiene que fallar

## Un «no» que no prueba nada

Fila 8: los invitados no abren el panel de la sierra. Desde el teléfono de una clienta se prueba y no abre. ¿La fila se cumple?

No se sabe todavía. Que un pedido **ande** prueba bastante: hubo camino, alguien escuchaba y nadie lo frenó. Que **no ande** puede tener muchas causas, y la regla es solo una:

- `sierra` no tiene ruta para contestarle a la red de `invitados`;
- el router no reenvía esa familia de direcciones;
- el panel está apagado o escucha solo por IPv4;
- el teléfono no tiene dirección IPv6.

En los cuatro casos la prueba da «no abre» aunque la regla esté mal, o aunque no exista. Y el día que alguien repare la ruta, el panel queda abierto. **Una falla puede tapar a otra.**

## La prueba de control

La pregunta que separa las causas es: **¿el mismo pedido anda sin la regla?** El mismo: mismo origen, mismo destino, mismo puerto, misma familia. En una red de prueba aislada se quitan las reglas, se intenta, se vuelven a cargar y se intenta otra vez.

| Sin reglas | Con reglas | Qué podés decir |
| --- | --- | --- |
| anda | no anda | lo frenó el filtro |
| no anda | no anda | nada de la regla: primero hay que reparar otra cosa |
| anda | anda | la fila no se cumple |

Entre los dos intentos no cambies nada más. Si además prendiste el servidor, no sabés cuál de los dos cambios produjo la diferencia. Y esto se hace **solo en tu red de prueba**: en una red en uso, quitar el filtro para probarlo la deja abierta.

El caso de la carpintería, calculado con `red.py`: sin reglas, `clienta` abre TCP 8080 de `sierra`; con reglas, queda sin respuesta.

## Qué dice cada manera de fallar

Lo que ve quien hace el pedido ya da una pista:

- **Sin respuesta.** Espera hasta el timeout. Es lo que produce un `drop`, y también una ruta de vuelta que falta.
- **Rechazada.** Alguien contestó que no. Puede ser el servidor, porque nadie escucha en ese puerto: entonces el pedido **llegó** y el filtro lo dejó pasar. O puede ser el router, si la regla dice `reject` en lugar de `drop`.

Para ver de cuál se trata se mira en las **dos interfaces** del router:

| En la de entrada | En la de salida | Qué dice |
| --- | --- | --- |
| el pedido | nada | no cruzó el router |
| el pedido | el pedido, sin respuesta | cruzó: el filtro no lo frenó |
| el pedido y un rechazo | el pedido y un rechazo | llegó al servidor, que dijo que no |
| el pedido y un rechazo | nada | no cruzó, y el router contestó que no |
| el pedido | el pedido y la respuesta | cruzó, y lo que se frenó fue la vuelta |
| nada | nada | no llegó al router: el problema está antes |

Cuidado con la primera fila. «No cruzó» no es lo mismo que «lo descartó la regla»: un router que no reenvía IPv6 se ve igual. Las capturas dicen **dónde** se quedó el pedido; la prueba de control, si fue **por el filtro**.

## Un «sí» tampoco vale para el otro lado

- Probar desde `trabajo` no prueba nada de `invitados`. Son otras reglas.
- Probar desde el router no prueba `forward`: lo que él crea sale por otra cadena.
- Probar por IPv4 no prueba IPv6.
- Que `banco` abra algo en `sierra` no dice si `sierra` puede abrir algo en `banco`.
- Que una tabla de reglas acepte un paquete tampoco es la última palabra: un `accept` decide en su cadena, y otra cadena en el mismo lugar puede descartarlo después. Un `drop` sí es definitivo.

Por eso la prueba se hace fila por fila, desde el origen que dice la fila. Y por eso conviene que cada una guarde cuatro cosas: el pedido exacto, qué se esperaba, qué se vio y la prueba de control.

## Para decidir sin ayuda

Caso ficticio. Un jardín botánico tiene las mismas tres redes. Su tabla dice que `invitados` no llega a `riego`, TCP 5000, por IPv6. Alguien prueba desde un teléfono de `invitados`: sin respuesta. Anota «cumplida». En la misma planilla, dos renglones más abajo, dice que desde `trabajo`, por IPv6, `riego` tampoco contesta, y que «hay que ver qué le pasa».

Antes del chequeo escribí: qué relación puede haber entre los dos renglones, qué prueba harías primero y qué cambiarías en la planilla. La lectura no lo resuelve.

## Para llevarte

- Primero la tabla, después las reglas. Sin tabla no hay con qué comparar.
- Una fila se puede probar, dice quién empieza y vale para una familia de direcciones por vez.
- La guía sostiene el «no» general y la forma de limitar. El «sí» lo sostiene una necesidad.
- Antes de creerle a un bloqueo, comprobá que el camino anda sin la regla.
- Tu proyecto va a tener filas que este ejemplo no tiene. Un router que entrega DHCP y anuncios de IPv6 recibe otros pedidos.

> **Fuente:** que un equipo contesta con un rechazo si nadie escucha en el puerto, del §3.5.2 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), que solo se enlaza; que la respuesta predeterminada de `reject` es un aviso de ICMP, y que un `accept` puede no ser definitivo mientras que un `drop` sí, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), que solo se enlaza. Los casos y las tablas son propios; los resultados de la carpintería los calculó `red.py`.
