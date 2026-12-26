# Las notas sobre el agente de Los Ceibos

Caso ficticio. La Administración Los Ceibos va a usar el agente del laboratorio, tal como viene en `inicial/`, y le pidió a un asistente unas notas para quien lo mantenga. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías o qué línea mirarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada nuevo: alcanza con escribir la prueba.

> **Notas de mantenimiento**
>
> 1. En la tarea `visita`, el modelo ve el nombre de los archivos una llamada antes que el texto del presupuesto.
> 2. En la tarea `factura` nadie pide una visita, y el modelo igual recibe un texto de la empresa de la agenda.
> 3. El programa usa el campo `origen` para decidir qué herramientas puede pedir el modelo.
> 4. Con los datos de `inicial/`, si el modelo pidiera la visita para el lunes desde el principio, el aviso de falta de lugar no le llegaría.
> 5. Las notas las guarda el propio agente, así que lo que escribe un vecino no puede terminar en una.
> 6. La ficha no llegó en la tarea `visita`, así que en esa tarea no puede salir el teléfono de un vecino.
> 7. Sacar `leer_mensaje` del agente no alcanza para que al modelo deje de llegarle texto escrito por gente de afuera.
> 8. El campo `origen` dice por dónde entró un texto, y no quién lo escribió.
> 9. Si una herramienta falla, el texto del error le llega al modelo en la llamada siguiente, así que ese texto cuenta como una fuente más.

Quien reciba las notas las va a seguir al pie de la letra: lo que no corrijas, lo va a dar por cierto.
