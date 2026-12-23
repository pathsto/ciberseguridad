# El instructivo de los vitrales

Caso ficticio. El taller de vitrales manda este instructivo a los talleres que bajan sus plantillas. Las plantillas y `HUELLAS.txt`, con el SHA-256 entero de cada una, están en la misma carpeta, y las publica una sola cuenta. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o un paso de tu práctica y qué esperás que dé. Para las correctas, escribí qué las sostiene.

Alcanza con escribir el comando y lo que esperás. Si querés correrlo, cambiale el nombre a `trabajo/` y armá otra ronda con `bash preparar.sh`.

> **Cómo comprobar nuestras plantillas**
>
> 1. Si se corta la conexión y una plantilla baja incompleta, el control con la lista de la misma carpeta lo va a mostrar.
> 2. Que coincida no dice que las medidas estén bien: una plantilla equivocada también tiene huella.
> 3. Si todos los renglones del control dan `OK`, quiere decir que nadie cambió ninguna plantilla desde que las publicamos.
> 4. Una lista nueva no se hace con MD5, porque ya se sabe fabricar dos archivos distintos con la misma huella.
> 5. Las huellas que anotaste en papel el lunes siguen sirviendo aunque el martes alguien cambie la carpeta entera.
> 6. Para comparar por teléfono bastan los primeros 6 dígitos: nadie va a lograr otra plantilla que empiece igual.
> 7. Cualquiera que baje una plantilla puede calcular la misma huella que nosotros, sin pedirnos ninguna contraseña.
> 8. Desde mayo la lista va a estar en otra página, que se edita con la misma cuenta: ahí ya nadie la cambia sin permiso.
> 9. Un `FAILED` indica que el archivo y la lista no se corresponden, y no dice cuál cambió.

Quien reciba el instructivo lo va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
