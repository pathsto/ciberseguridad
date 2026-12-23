# La nota para el taller de tranvías

Caso ficticio. Con la lista ya escrita, alguien del taller le pidió a un asistente una nota que explique cómo queda la salida del equipo `agente`. Vale todo lo de la práctica: el mismo router, el mismo proxy, las mismas tareas y tu lista de la parte 3, con nombres exactos. La nota está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué pedido probarías, o qué renglón mirarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Cómo queda la salida del agente**
>
> 1. Lo que nadie pensó también queda afuera: si un destino no figura en la lista, el pedido se rechaza.
> 2. El registro del proxy dice a qué nombre y a qué puerto se pidió ir, y no qué se mandó adentro del túnel.
> 3. Con la dirección del proxy puesta en cada programa, la regla del router queda de más.
> 4. `indices.costos.example` está en la lista aunque no aparezca ni una vez en la semana que miramos.
> 5. `pegar.example` y las fotos de los barnices comparten dirección, y con nombres el proxy puede aceptar el pedido a una y rechazar el pedido a la otra.
> 6. Un pedido de DNS por HTTPS a un servidor de afuera, hecho por el proxy, lo frena la lista de nombres.
> 7. Por el servidor de DNS del taller no puede salir un dato, porque es nuestro y está en la red.
> 8. Una semana sin rechazos no prueba que la lista esté completa.
> 9. Para el proveedor de barnices, `*.barnices.example` permite lo mismo que los dos nombres, en un renglón.

El taller va a configurar lo que diga la nota: lo que no corrijas, queda así.
