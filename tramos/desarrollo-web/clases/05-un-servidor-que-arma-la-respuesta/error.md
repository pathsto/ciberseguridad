# La guía de la aplicación

Caso ficticio. Iara hizo la aplicación de los arreglos, la misma de la práctica, y deja esta guía para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué pedido harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de la aplicación de los arreglos**
>
> 1. El 404 de `/arreglos/99` lo decide nuestra función, después de buscar en la lista; el de `/arreglo` lo decide Flask, porque ninguna ruta tiene esa forma.
> 2. `/arreglos/siete` da 404 sin que corra nuestra función.
> 3. `POST /arreglos/7` da 404, aunque el arreglo 7 exista, porque la ruta la escribimos solo para `GET`.
> 4. Las páginas de los tres arreglos salen de una sola plantilla.
> 5. Si la función no encuentra el arreglo y devuelve solo una página que dice «Ese arreglo no está», Flask contesta 404.
> 6. En el HTML del arreglo 12 llega `&lt;b&gt;`, y en `datos.py` el título sigue diciendo `<b>`.
> 7. Si en la página del arreglo 12 se leen los signos `<b>`, es porque la plantilla no escapó el título.
> 8. Después de cambiar `app.py` hay que cerrar el servidor y volver a levantarlo, porque lo usamos sin el modo debug.
> 9. El entorno virtual separa los paquetes de esta aplicación de los de otras, pero no limita qué archivos puede leer el programa.

Quien reciba la aplicación va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
