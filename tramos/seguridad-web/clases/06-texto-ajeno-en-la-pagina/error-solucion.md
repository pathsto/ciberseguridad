# Solución: las notas sobre los cinco lugares

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Que una variante no funcione no hace seguro al lugar.** Un `<script>` agregado con `innerHTML` no se ejecuta, pero `innerHTML` arma las demás etiquetas. **Evidencia:** en la parte 2, con ese mismo `pagina.js`, la variante de la imagen cambió la pestaña. **Prueba mínima:** con `innerHTML` puesto, abrir la reparación cuyo comentario es `<img src=x onerror="document.title = 'cambiado'">` y mirar la pestaña: dice «cambiado». **Qué hacía falta para darse cuenta:** leer «no pasó nada» como un dato sobre esa variante, y preguntarse qué hace `innerHTML` con cualquier otra etiqueta.

**6. Escapar ahí hace que se lean mal.** El JSON lleva datos, y `textContent` los pone como texto. Si llegan escapados, nadie deshace el cambio. **Evidencia:** `textContent` no interpreta etiquetas ni `&lt;`. **Prueba mínima:** hacer que la ruta escape el texto, cargar el comentario `¿5 < 7?` y abrir la página: se lee `¿5 &lt; 7?`. Sin escapar, se lee bien. **Qué hacía falta:** preguntarse dónde termina el texto. El cuidado va en el último paso, que acá es `pagina.js`.

**8. Esas pruebas no ejecutan `pagina.js`.** El cliente de prueba recibe el HTML y el JSON, y no es un navegador. **Evidencia:** en el paso 4 de la parte 4, con `innerHTML` puesto otra vez, las pruebas siguen pasando. **Prueba mínima:** volver a poner `innerHTML`, correr las seis pruebas, que pasan, y abrir en el navegador la reparación del comentario, que cambia la pestaña. La conclusión puede ser cierta en esta versión, pero estas pruebas no la comprueban. **Qué hacía falta:** preguntar qué parte del recorrido ve cada prueba.

## Las correctas que se les parecen

- **1** es correcta: `| safe` era lo que apagaba el escape. Sacarlo alcanza, porque el título cae entre etiquetas.
- **2** no promete de más. Es lo que la nota 3 no hace: decir hasta dónde llega lo que se comprobó.
- **4** es correcta. Las comillas arreglan el espacio y el escape arregla las comillas.
- **5** también habla de un texto que viaja escrito de otra manera, como la 6. La diferencia es que en un `<script>` JavaScript deshace `\u003c`, y con `textContent` nadie deshace `&lt;`.
- **7** es correcta: importa de dónde salió el texto, no quién lo escribió último.
- **9** es correcta. Si la lista estuviera solo en el formulario, las direcciones que ya están en la base saldrían igual que antes.
