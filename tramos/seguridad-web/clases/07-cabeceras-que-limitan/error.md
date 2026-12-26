# Las notas de quien activó la política

Caso ficticio. Alguien hizo el trabajo de la práctica y dejó estas notas. En su versión, una función anotada con `app.after_request` agrega a cada respuesta la política activa `script-src 'nonce-…'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'`, `X-Content-Type-Options: nosniff` y `Referrer-Policy: same-origin`. El nonce sale de `secrets.token_urlsafe(16)`, uno por respuesta. Todos los scripts propios están adaptados. **Todavía no sacó `| safe`** de los comentarios. El taller corre en `http://127.0.0.1:8018`, sin otro servidor delante. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. Un comentario con `<strong>` todavía aparece en negrita. No tiene código, y la política no lo mira.
> 2. Con la política activa, el botón no anduvo hasta que pasé su código a `reparacion.js`, aunque ese archivo ya llevaba el nonce. El nonce vale para una etiqueta, no para un atributo.
> 3. `costo.js` sale de nuestro propio servidor, así que con la política activa andaba también sin el nonce. Se lo puse para que las plantillas queden parejas.
> 4. Tuve la política unos días en solo aviso. Durante esos días, el código de los comentarios se siguió ejecutando.
> 5. Si alguien copia el nonce que ve en la página y lo pone en el `<script>` de un comentario, ese script se ejecuta cuando se vuelve a abrir la reparación.
> 6. Una página en otro puerto no puede mostrar el taller en un marco. Un enlace que lo abra sí puede tener, y esta política no lo impide.
> 7. La respuesta a una dirección que no existe trae la política, aunque ninguna ruta la atienda, porque la función está anotada en la aplicación entera.
> 8. Sumé `Strict-Transport-Security: max-age=86400` y la veo en la respuesta. Desde ahora, el navegador entra al taller por HTTPS.
> 9. Desde una reparación enlazo al sitio de un fabricante. Ese sitio no se entera de qué reparación venimos, pero la dirección queda igual en el historial del navegador.

Con estas notas, otra persona va a publicar el taller y a escribir las páginas que faltan.
