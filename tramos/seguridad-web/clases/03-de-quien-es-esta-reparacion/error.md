# La guía para sumar los comentarios

Caso ficticio. El taller va a sumar comentarios a cada reparación. Los puede leer solo la cuenta dueña de la reparación. Parten de la aplicación ya arreglada, y alguien le pidió a un asistente una guía. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para los comentarios**
>
> 1. La ruta que muestra los comentarios de una reparación llama primero a `reparaciones_de` con la cuenta de la sesión. Si la lista vuelve vacía, corta ahí.
> 2. Si un comentario se puede abrir por su propio número, hay que averiguar igual de quién es la reparación a la que pertenece.
> 3. El total de comentarios de todo el taller no revela nada de otras cuentas: es un número, sin nombres ni textos.
> 4. Si lo ajeno y lo que no existe reciben el mismo código y el mismo texto, la respuesta no dice cuál es cuál.
> 5. El agente puede leer los comentarios con un permiso propio, porque su resumen le llega solo a quien lo pidió.
> 6. Un enlace con 16 bytes al azar no se adivina: quien lo tiene ya mostró que la reparación es suya.
> 7. Un arreglo que deja afuera también a la cuenta dueña no sirve, aunque la prueba desde la cuenta ajena pase.
> 8. Una condición con `OR` va entre paréntesis cuando se suma a la de la cuenta, porque SQLite resuelve `AND` primero.
> 9. Que hoy pasen todas las pruebas no dice nada de una ruta que se agregue mañana.

Quien sume los comentarios va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
