# La guía para el próximo turno

Caso ficticio. Alguien dejó esta guía para quien se ocupe del sistema de la rotisería. La cocina y el mostrador corren en una misma computadora con Linux, sin reglas de filtrado, y hablan por UDP en `127.0.0.1`. La cocina recuerda los identificadores en la memoria del programa. El mostrador hace hasta tres intentos de cada pedido, con el mismo identificador. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía del sistema de pedidos**
>
> 1. Que `sendto` termine sin error no confirma que el pedido haya llegado: el sistema lo aceptó para enviarlo, y nada más.
> 2. Si un cliente **conectado** ve «rechazado» en su primer envío, en ese momento ningún socket UDP recibía en esa dirección y ese puerto.
> 3. Si un cliente **sin conectar** ve «tiempo agotado», la cocina está abierta: cerrada, habría dado «rechazado».
> 4. Un servidor web puede usar el puerto 20007 de TCP mientras la cocina usa el 20007 de UDP, sin que se molesten.
> 5. La cocina no necesita una lista con los puertos de los mostradores: contesta al origen que trae cada mensaje.
> 6. El checksum de UDP le permite a la cocina reconocer un pedido que ya le había llegado y descartarlo.
> 7. Dos mensajes con el mismo texto y distinto identificador son dos ventas, aunque lleguen en el mismo segundo.
> 8. Con tres intentos y el mismo identificador, cada pedido queda anotado exactamente una vez.
> 9. Si la cocina se reinicia entre dos intentos de un mismo pedido, ese pedido puede quedar anotado antes y después del reinicio.

Quien lea la guía va a decidir con ella qué hacer un viernes a la noche: lo que no corrijas, lo va a creer.
