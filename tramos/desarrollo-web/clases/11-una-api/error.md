# La guía para quien use la API

Caso ficticio. Teo terminó la API de los arreglos, la misma de la práctica, y escribió esta guía para quien haga otro cliente. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué pedido o qué cambio harías, y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de la API de los arreglos**
>
> 1. Un 401 y un 403 se corrigen distinto: con el primero hay que revisar la credencial; con el segundo, los permisos de la cuenta.
> 2. Si `fetch` recibe un 403, salta al `catch`, así que ahí conviene escribir el aviso.
> 3. Quien vive en la cooperativa recibe 404 al pedir un arreglo ajeno, igual que si ese número no existiera.
> 4. Si el agente carga un JSON sin la llave del final, recibe 400; si está bien escrito y el sector no existe, 422.
> 5. El botón de la página no manda ningún token: la API lo reconoce por la cookie, que el navegador agrega solo.
> 6. Si la página ya revisó el formulario, la API puede guardar el dato sin volver a revisarlo.
> 7. El agente puede mandar `"estado": "cerrado"` al cargar un arreglo, y el arreglo entra igual como `nuevo`.
> 8. Si todos los casos de `test_contrato` pasan, los nombres de los campos son los del contrato.
> 9. Si alguien copia la tabla `tokens`, no puede usar lo que copió para hacerse pasar por el agente.

Quien haga el próximo cliente va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
