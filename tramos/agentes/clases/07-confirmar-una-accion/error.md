# Las notas para cancelar una visita

Caso ficticio. La cooperativa quiere sumar otra herramienta, y alguien le pidió a un asistente unas notas sobre cómo se va a confirmar. Están escritas para esta clase: son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

La herramienta es `cancelar_visita`, con dos argumentos, `visita` y `motivo`. Al ejecutarse borra la visita del calendario y le manda el motivo por mensaje a cada inscripto. Los mensajes no se pueden retirar.

«El programa» es el de la práctica, terminado y sin fallas, con esta herramienta agregada a las permitidas. Una confirmación dura diez minutos desde que se muestra.

> **Notas para `cancelar_visita`**
>
> 1. Si la acción se mostró a las 10:00 y la persona dijo que sí a las 10:08, a las 10:12 esa confirmación ya no sirve.
> 2. Si después del sí el agente cambia el `motivo` y deja la misma `visita`, la confirmación sigue sirviendo.
> 3. Si el agente vuelve a pedir lo mismo con los argumentos en otro orden, la confirmación sirve.
> 4. Aunque la visita se pueda volver a cargar en el calendario con los mismos datos, la cancelación tiene que esperar a una persona.
> 5. Una confirmación marcada como usada muestra que los inscriptos recibieron el mensaje.
> 6. Una confirmación usada a las 10:03 no sirve para cancelar otra vez a las 10:04.
> 7. Si nadie agrega `cancelar_visita` a la lista de lo que sigue sin preguntar, el programa pregunta.
> 8. Un sí a tiempo, para los mismos argumentos y sin usar, muestra que la persona leyó el motivo.
> 9. Si la persona escribe «sí, pero mañana», el programa no cancela nada.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías en el laboratorio, con el aviso en lugar de la visita si hace falta, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

Quien sume la herramienta va a seguir las notas al pie de la letra: lo que no corrijas, lo va a dar por cierto.
