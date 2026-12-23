# Solución: las notas para quien siga

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. El puerto no cuenta para `SameSite`.** Las dos direcciones tienen el mismo esquema y el mismo nombre, así que son el mismo sitio. `Lax` limita los pedidos de otro sitio, y este no lo es. **Evidencia:** tu tabla de la parte 2: el renglón de `servir.py` dice `cookie: sí` y `Sec-Fetch-Site: same-site`. **Prueba mínima:** abrir `http://127.0.0.1:8019`, mandar el formulario y leer ese renglón. **Qué hacía falta para darse cuenta:** preguntarse si el atributo compara orígenes o sitios. El puerto cambia el origen.

**5. No se sabe quién contestó.** El pedido fallaba por dos motivos: venía de otra página y no traía token. **Evidencia:** `regla-mdn-con-token.txt`. Con la regla que deja pasar al mismo sitio, la columna «sin token» da 403 en todas las filas. **Prueba mínima:** poner `return True` en `origen_propio` y repetir ese pedido: sigue dando 403. El mismo pedido con el token correcto cambia el correo, y ahí se ve la falla. **Qué hacía falta:** contar cuántas razones había para rechazarlo.

**8. El script está en la página donde está el token.** Que sea distinto en cada sesión sirve contra quien no puede ver la página. Un script que corre en «Mi cuenta» la lee. **Evidencia:** la línea que escribiste en la consola devolvió el largo del token, y era código corriendo en esa página. **Prueba mínima:** esa misma línea. **Qué hacía falta:** preguntarse desde dónde corre el script. Además, sus pedidos salen con `same-origin`.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 2. El programa es el mismo, y el navegador compara la dirección con la que se abrió la página. `localhost` es otro sitio; `127.0.0.1`, el mismo.
- **3** es correcta: al ingresar no hay sesión de la que sacar un token. `revisar` mira el origen antes de preguntar si hay sesión.
- **4** describe lo que le faltaba a la 5. Con el token correcto queda una sola razón para el rechazo.
- **6** es correcta: el error habla de la respuesta. Lo muestra la base, no el mensaje.
- **7** es correcta: se compara con el token de la sesión del pedido.
- **9** es correcta: la pestaña tiene el token de la sesión anterior. Es el costo de atarlo a la sesión.
