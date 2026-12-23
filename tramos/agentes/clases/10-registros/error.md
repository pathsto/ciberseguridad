# Las notas para leer el registro

Caso ficticio. La cooperativa va a dejar que otras personas lean el registro del agente. Usa los programas de la práctica, con los cuatro pasos hechos. Alguien le pidió a un asistente unas notas que expliquen cómo leerlo. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas para leer el registro**
>
> 1. Un pedido rechazado deja una sola línea, la de la decisión, porque no se ejecutó nada.
> 2. Si una decisión permitida no tiene su resultado, la acción no llegó a hacerse.
> 3. En R-22, el mensaje final no cuenta que se creó la tarea 9, pero el registro y la base la muestran.
> 4. Si mañana `buscar_equipo` devuelve además un campo `clave`, su valor va a salir tapado aunque nadie toque la lista.
> 5. Que falte la línea de cierre no alcanza para saber si la corrida se cortó o si alguien borró el final.
> 6. Si los pasos de una corrida van de uno en uno y el último es un cierre, no le falta ninguna línea.
> 7. El texto de un aviso sale tapado en el registro, y el área que lo recibe lo lee completo.
> 8. Si aparece una tarea nueva en la base, el registro tiene la línea que la creó.
> 9. Dos corridas con valores distintos en `prompt` usaron instrucciones distintas.

Quien reciba las notas va a decidir con ellas qué pasó y qué no: lo que no corrijas, lo va a creer.
