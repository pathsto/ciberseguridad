# Las notas para quien sigue

Caso ficticio. Delfina terminó la aplicación de los arreglos, la misma de la práctica, con las reglas en el servidor. Deja estas notas para quien siga. Están ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué mandarías y qué esperás ver. Para las correctas, escribí qué las sostiene. La aplicación usa `limpiar` como vino, y las reglas y la ruta de la solución de la práctica.

> **Notas sobre el formulario de los arreglos**
>
> 1. Un título de tres espacios sale del navegador sin problemas y vuelve con 422: `required` no lo frena, y nuestra función sí.
> 2. Un detalle con «D'Arco» se guarda con su apóstrofo. No hace falta sacarlo, porque el dato va aparte de la consulta.
> 3. Si alguien guarda, vuelve atrás y toca «Guardar» otra vez con los mismos datos, queda una sola fila, porque contestamos 303.
> 4. Recargar la página de un 422 puede repetir el envío, pero no suma una fila: con los mismos datos y las mismas reglas, vuelve a dar 422.
> 5. Cuando la base rechazaba un envío, en la versión sin reglas, quedaba una fila a medias. Conviene buscarlas y borrarlas.
> 6. Los arreglos con sector «Terraza» que entraron antes de tener reglas siguen en aquella base. `revisar` mira lo que llega, no lo que ya está.
> 7. Si falta un campo, el 422 lo pone Flask. Por eso, en `limpiar`, daría lo mismo `formulario[campo]` que `formulario.get(campo, "")`.
> 8. El sector se compara con la lista en el servidor, aunque la página ofrezca solo esos cinco. No está de más.
> 9. Podríamos contestar 400 en vez de 422 cuando un dato no cumple. Habría que avisarles a quienes ya esperan el 422.

Quien reciba la aplicación va a trabajar con estas notas: lo que no corrijas, lo va a creer.
