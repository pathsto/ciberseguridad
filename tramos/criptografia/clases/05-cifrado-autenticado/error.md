# La guía para la próxima temporada

Caso ficticio. La persona que armó la libreta de la comparsa deja esta guía a quien sigue. El programa usa AES-GCM, con un nonce nuevo al azar para cada registro y el nombre de la persona como datos asociados, tomado de la fila que se está por pagar. La clave la tiene la oficina. La guía está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra. Puede ser un comando del laboratorio o un paso que harías en papel, con lo que esperás que dé. Para las correctas, escribí qué las sostiene.

> **Guía de la libreta de pagos**
>
> 1. AES-CTR esconde los montos a quien no tiene la clave, pero no impide que esa persona los cambie.
> 2. Si se guarda el hash SHA-256 de cada texto cifrado en la misma carpeta, con AES-CTR nadie puede cambiar un monto sin que se note.
> 3. Cuando aparece `InvalidTag` no sabemos si falló la clave, el nonce, el texto cifrado, el tag o los datos asociados.
> 4. Cada registro cifrado ocupa 16 bytes más que el texto, sin contar el nonce, y por su largo se puede saber cuántos bytes tenía el texto.
> 5. En los datos asociados también se puede poner el número de documento: como entran al cifrar, nadie los ve sin la clave.
> 6. Un registro de Tomasa puesto en la fila de Ilda se rechaza, aunque nadie le haya cambiado un solo byte.
> 7. Si restauran una copia vieja de toda la carpeta, los registros que hayan cambiado desde entonces se van a rechazar.
> 8. Si un registro no abre, no se paga con el último monto conocido: se avisa y se busca otra copia o se vuelve a cargar.
> 9. El nonce se guarda al lado del texto cifrado, a la vista, y eso no debilita la protección mientras no se repita con la misma clave.

Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
