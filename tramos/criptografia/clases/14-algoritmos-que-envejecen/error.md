# El plan que armó un asistente

Caso ficticio. El equipo del valle le pidió a un asistente un plan de una página, a partir del inventario de la práctica. La campaña es la misma, y las fichas usan las dos versiones del laboratorio. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé, o el lugar de una fuente que hayas leído. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Plan de reemplazo**
>
> 1. En el archivo de coordenadas, AES-256-GCM se queda: lo que se cambia es la manera de proteger la clave de cada archivo.
> 2. Al pasar esa clave a ML-KEM, quedan protegidas también las copias que alguien se haya llevado antes.
> 3. La conexión del campamento va antes que la firma de las fichas, aunque las fichas tengan que durar más años.
> 4. Los plazos del NIST no obligan al equipo, pero sirven de referencia para poner fechas propias.
> 5. Según el IR 8547, después de 2030 ya no se permite firmar con Ed25519; hasta ese día está desaconsejado.
> 6. La estación de humedad puede seguir con HMAC-MD5 por ahora, pero su reemplazo tendría que usar otra cosa.
> 7. Si alguien aprende a falsificar la versión 1, la base lo frena: comprueba cada ficha con el algoritmo de su versión.
> 8. Una ficha vieja se convierte solo si su firma pasa; si no pasa, se aparta y se busca otra prueba.
> 9. Antes de sacar la versión 1 de la lista hay que actualizar la tablet vieja, o sus fichas se van a rechazar.

El equipo va a seguir el plan al pie de la letra: lo que no corrijas, lo va a hacer.
