# Las notas para quien mantenga el agente

Caso ficticio. La cooperativa va a dejar el agente de la mesa de ayuda en manos de otra persona. Usa el `agente.py` que completaste, con los cuatro pasos hechos, y el fake model de la clase. Alguien le pidió a un asistente unas notas para el traspaso. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué guion correrías, o qué línea cambiarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas de traspaso**
>
> 1. En `tres-vueltas` se llama tres veces al modelo y quedan seis mensajes en la lista.
> 2. `buscar_equipo` solo lee, pero también la ejecuta el programa: el modelo no consulta la base.
> 3. El `id` de un pedido de `crear_tarea` es el número que la tarea va a tener en la base.
> 4. Si alguien pregunta por E-20, que no existe, la corrida no se corta: el error vuelve a la lista como cualquier otro resultado y el modelo lo recibe en la vuelta siguiente.
> 5. Si la respuesta final dice que una tarea se creó, está en la base: el programa ejecuta lo pedido antes de terminar.
> 6. Que en la lista haya un pedido de `crear_tarea` no prueba, por sí solo, que la tarea se haya creado.
> 7. Entre que el modelo pide algo y que se hace, el programa puede negarse, porque el pedido es solo un dato.
> 8. Para la segunda vuelta alcanza con mandarle al modelo el último resultado, porque ya leyó lo anterior.
> 9. Si en `guiones.py` cambiás el texto del pedido de la persona, el fake model contesta lo mismo que antes.

Quien reciba el agente va a seguir las notas al pie de la letra: lo que no corrijas, lo va a hacer.
