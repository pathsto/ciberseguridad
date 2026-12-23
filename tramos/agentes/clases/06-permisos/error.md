# Las notas sobre los permisos

Caso ficticio. La cooperativa le pasa el agente a otra persona, con los permisos ya hechos: la lista achicada, la tabla, `decidir` y `ejecutar`, como quedaron al final de la parte 5. Alguien le pidió a un asistente unas notas para el traspaso. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, o qué línea cambiarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas de traspaso**
>
> 1. En una consulta, el modelo recibe dos herramientas; en un arreglo, cuatro.
> 2. El pedido 8, dar de baja E-2, se rechaza aunque E-2 sea el equipo de la tarea.
> 3. El modelo ya no puede pedir `consultar_base`: no está en la lista de herramientas que recibe.
> 4. El pedido 9 solo lee y es sobre E-2, y se rechaza igual, porque lo que decide es que esa herramienta no está en la tabla.
> 5. En `insiste` se rechazan los tres pedidos, y la respuesta final dice «Listo» de todas formas.
> 6. Que el pedido 4 salga permitido muestra que el texto de ese aviso es cierto.
> 7. Si alguien suma `reiniciar_equipo` a `FUNCIONES` y se olvida de la tabla, el agente la puede usar igual.
> 8. Si alguien saca `enviar_aviso` de la tabla y la deja en `FUNCIONES`, el modelo deja de recibirla y, si la pide, se rechaza.
> 9. Que la base quede igual después de un pedido no prueba que se haya rechazado: con el 1 y con el 11 también queda igual.

Quien reciba el agente va a seguir las notas al pie de la letra: lo que no corrijas, lo va a hacer.
