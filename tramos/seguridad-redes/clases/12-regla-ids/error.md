# La nota de traspaso

Caso ficticio. En la fábrica de acordeones, quien probó las reglas dejó esta nota para el turno siguiente. Habla de las ocho capturas y de las reglas A, B y C de tu práctica. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas:** la evidencia las contradice o no alcanza para sostenerlas.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (una captura, un renglón o un campo) y **la prueba mínima** que lo resolvería: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Reglas sobre la ruta `/interno/respaldo`**
>
> 1. En las seis primeras capturas, B y C dan la misma cantidad de avisos, pero no por las mismas capturas.
> 2. En la captura 1, el paquete por el que avisa la regla A salió de `pedidos`, no de la red de trabajo.
> 3. La regla C calla en la captura 3: en esa conexión nadie pidió la ruta vieja.
> 4. La captura 5 recibió un 404, y aun así corresponde el aviso, porque la pregunta es por el pedido.
> 5. En los avisos de C, `allowed` indica que Suricata no frenó el tráfico, no que el pedido estuviera permitido.
> 6. El aviso de C en la captura 7 muestra que `10.12.1.22` pidió la copia vieja.
> 7. En la captura 8 el pedido se puede leer entero, y C no avisa porque falta la apertura de la conexión.
> 8. Si en C cambiamos `alert` por `drop` y seguimos leyendo capturas, esos pedidos ya no llegan a `pedidos`.
> 9. Que C acierte en las seis primeras capturas no asegura que acierte con otras.

Con esta nota alguien va a decidir si la regla se pone en uso mañana.
