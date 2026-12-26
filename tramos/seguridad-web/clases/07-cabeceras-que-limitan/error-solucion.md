# Solución: las notas de quien activó la política

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Que salga del mismo servidor no alcanza.** `script-src` lleva solo un nonce. No dice `'self'`, así que la política no pregunta de dónde viene el archivo: pregunta si la etiqueta tiene el nonce. Sin él, `costo.js` se bloquea y el costo queda vacío. **Evidencia:** la política que describe el caso, y el aviso por `costo.js` de la parte 2. **Prueba mínima:** sacarle el nonce a esa etiqueta, recargar la página para cargar una reparación y mirar el costo y la consola. **Qué hacía falta para darse cuenta:** leer la política tal como está escrita, y no como la idea general de «lo nuestro pasa».

**5. El nonce copiado ya venció.** El valor que se ve en la página es el de **esa** respuesta. Al volver a abrirla, el servidor inventa otro, y el del comentario no coincide. **Evidencia:** en el caso, cada respuesta lleva uno nuevo, de 16 bytes al azar. **Prueba mínima:** dejar un comentario con el nonce copiado, recargar y mirar el título. No cambia, y la consola anota el bloqueo. **Qué hacía falta:** preguntarse cuándo se inventa el valor. Con un nonce fijo, la nota sería cierta.

**8. Que la cabecera esté no quiere decir que haga algo.** El navegador ignora HSTS si llegó por HTTP, y tampoco la guarda para una dirección IP. El taller cumple las dos condiciones. **Evidencia:** la dirección del caso, `http://127.0.0.1:8018`. **Prueba mínima:** escribir otra vez esa dirección, con `http`. Entra igual, sin HTTPS. **Qué hacía falta:** separar lo que el servidor manda de lo que el navegador hace con eso.

## Las correctas que se les parecen

- **2** también habla de un script propio sin nonce. Ahí la conclusión es la correcta: el código de un atributo no tiene dónde llevarlo.
- **1** y **4** describen límites de la política. La 1, porque el HTML sin código pasa. La 4, porque el modo de solo aviso no bloquea.
- **6** es correcta: `frame-ancestors` limita los marcos y nada más.
- **7** es correcta: `app.after_request` vale también para el 404. Con el `after_request` de un blueprint, no lo sería.
- **9** es correcta en sus dos partes. `same-origin` no le manda nada a otro sitio, y esa cabecera no toca el historial.
