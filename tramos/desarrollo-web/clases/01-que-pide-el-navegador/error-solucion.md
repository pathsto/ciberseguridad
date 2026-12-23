# Solución: la guía para mantener la página

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. El registro muestra lo que se pidió, no lo que se usó.** El navegador puede sacar un archivo de su caché sin avisarle al servidor. **Evidencia:** en la segunda visita con Chrome, el plano se vio y en el registro no hay ningún `GET /plano.svg`. **Prueba mínima:** repetir la visita sin usar copias; el pedido aparece, con 200. Si alguien borra el archivo siguiendo la guía, quien entre por primera vez verá un 404. **Qué hacía falta:** preguntar de qué lado mira cada lista.

**6. Nadie escribió esa dirección.** El navegador prueba con `/favicon.ico` cuando el HTML no dice qué dibujo usar. **Evidencia y prueba mínima:** buscar `favicon` en los archivos de `trabajo/sitio`: no está en ninguno, así que no hay nada mal escrito. **Qué hacía falta:** buscar la dirección antes de culpar a un archivo.

**8. Saber quién pide no convierte un enlace en un botón de borrar.** Seguir un enlace es un `GET`, y un `GET` dice que no se pide ningún cambio. Con la comprobación, el servidor frena a los extraños, pero no a un programa que sigue enlaces con la sesión de alguien que sí puede borrar, ni a un navegador que se adelanta a cargarlos. **Evidencia:** el §9.2.1 del RFC 9110 pide impedir que un método seguro haga una acción así. **Prueba mínima:** seguir el enlace «Cargar un arreglo nuevo» y mirar el registro: dice `GET /nuevo.html`. Lo mismo pasaría con un enlace «Borrar». Hacen falta las dos cosas: `POST` y comprobar quién pide. **Qué hacía falta:** separar quién puede de qué pide el método.

## Las correctas que se les parecen

- **1 y 2** hablan de qué se pide y las dos son correctas. La 1 aclara «en una primera visita»: después, el navegador puede tener copias. En la 2, el enlace se pide cuando alguien lo sigue.
- **4** se parece a la 3 y es correcta: con un 304 sí hubo un pedido, y por eso está en el registro. Lo que no viajó fue el contenido.
- **5** es correcta: se vio en la parte 4. También desaparece el pedido de las rayas, y la frase no lo niega.
- **7** es correcta: la anotación la decide el servidor. Quien hizo el `GET` no la pidió.
- **9** es correcta: cerrar dos veces el arreglo 7 lo deja igual, y cargarlo dos veces, no. Los dos son `POST`.

Los atajos no sirven: hay pares con las dos correctas, la 6 no tiene pareja y las equivocadas no son las más largas.

> **Fuente:** el §9.2.1 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), que solo se enlaza. El caso es propio.
