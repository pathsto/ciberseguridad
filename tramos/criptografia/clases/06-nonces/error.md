# La guía para los puestos nuevos

Caso ficticio. Quien armó los puestos de los nidos deja esta guía a la próxima persona. Los avisos se cifran con AES-GCM y nonces de 12 bytes. La guía está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio, una cuenta, un seguimiento paso a paso en papel o la frase de la norma que lo contradice. Para las correctas, escribí qué las sostiene.

> **Guía de los nonces**
>
> 1. El nonce viaja sin cifrar al lado de cada aviso, y quien escucha la radio no puede leer el aviso por haberlo visto.
> 2. Si el contador se guarda antes de cada envío, se puede volver a una copia vieja de la tarjeta y seguir mandando sin tocar nada más.
> 3. Si un aviso no llegó, el puesto puede mandar otra vez exactamente los mismos bytes cifrados, con el nonce que ya tenían.
> 4. Un puesto que le pide cada nonce al generador al azar del sistema no necesita recordar el anterior después de quedarse sin batería.
> 5. Dos puestos pueden usar la misma clave con contadores que empiezan en 1, si los primeros 4 bytes del nonce llevan el número de puesto.
> 6. Dos puestos que comparten la clave y eligen los nonces al azar van a repetir alguno en pocas semanas, porque ninguno sabe cuáles usó el otro.
> 7. Si el contador se guarda antes de usarlo y la batería se corta justo después, puede faltar un número, y la oficina abre igual los avisos que siguen.
> 8. Si un nonce se repitió con dos avisos distintos, se saltea ese número y se sigue con la misma clave: los demás avisos no corren peligro.
> 9. Cuando dos avisos distintos llegan con el mismo nonce y la misma clave, el programa de la oficina los abre a los dos sin mostrar ningún error.

Cada puesto manda unos cien avisos por día. Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
