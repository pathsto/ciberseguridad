# Las notas sobre la función que arma el contexto

Caso ficticio. La cooperativa va a usar tu `contexto.py` terminado, con `FIJOS = [1, 2, 4, 8, 14]`, y la conversación de los veinte mensajes sin cambios. Alguien le pidió a un asistente unas notas para quien lo mantenga. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, con qué tope o con qué fijos, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas de mantenimiento**
>
> 1. Con la forma `ultimo` y tope 145, el primer mensaje que recibe el modelo es un resultado sin su pedido.
> 2. Con cualquier lista de fijos, si los cuatro controles dan `bien`, al modelo le llega el día que la persona quiere.
> 3. El resumen de la clase nombra un equipo, y el control del equipo da `FALTA`.
> 4. Si en `FIJOS` ponés un resultado, como el 6, también entra su pedido, el 5, aunque no esté en la lista: `con_fijos` elige grupos enteros y no mensajes sueltos.
> 5. En la forma `ultimo`, subir el tope de 145 a 149 no agrega ningún mensaje, y subirlo a 150 agrega uno.
> 6. Cuando los fijos no entran en el tope, `con_fijos` va sacando los más viejos hasta que lo que queda entra.
> 7. Con los cuatro controles en `bien`, `ultimo` puede pedir la tarea para otro equipo.
> 8. Un mensaje que quedó afuera en una llamada se pierde: en la siguiente ya no se puede mandar.
> 9. Con los mismos fijos, si subís el tope, `con_fijos` no deja afuera ningún mensaje que antes entraba.

Quien reciba la función va a seguir las notas al pie de la letra: lo que no corrijas, lo va a hacer.
