# Solución: las notas para quien sigue

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Quedan dos filas.** El 303 hace que una **recarga** repita un `GET`. Volver atrás y tocar el botón manda otro `POST`, y el servidor no tiene cómo saber que quisieron decir lo mismo. **Evidencia:** en `guardar` no hay nada que compare el arreglo con los anteriores: cada envío que cumple llega a `base.guardar`. **Prueba mínima:** contar las filas, correr `python enviar.py 1` dos veces y volver a contar: dos veces 303 y dos filas más. **Qué hacía falta:** preguntar qué evita el 303, y no solo que «evita duplicados».

**5. No queda nada a medias.** La base acepta la fila entera o la rechaza entera. **Evidencia:** en la parte 2, los diez envíos sin reglas sumaron una fila por cada 200; los que dieron 500 no sumaron ninguna. **Prueba mínima:** con la versión sin reglas, contar, mandar el 8 y volver a contar: da igual. Quien siga esta nota va a buscar filas rotas que no existen y puede borrar una buena. **Qué hacía falta:** separar «falló» de «se hizo una parte».

**7. El 422 lo pone nuestra ruta, y no daría lo mismo.** Con `formulario[campo]`, un campo que falta hace que Flask corte ahí y conteste 400 con una página suya, sin formulario ni motivo. Con `get`, el campo queda en `""` y la regla lo encuentra. **Evidencia:** el `422` está escrito en el `return` de `guardar`; en la guía de Flask, lo que responde sola la biblioteca es 400. **Prueba mínima:** cambiar `limpiar` para que use corchetes, volver a levantar el servidor y mandar el 8: llega 400. Después, dejarlo como estaba. **Qué hacía falta:** preguntar quién elige el código.

## Las correctas que se les parecen

- **1** es lo que dieron el envío 3 y la pantalla. Para `required`, un espacio ya es algo.
- **2** separa dos cosas que se mezclan seguido: cuidar la base y decidir qué se acepta.
- **4** habla de recargar, como la 3 habla de volver atrás, y es correcta: acá el `POST` se repite, pero no cumple. Por eso no hace falta un 303 después de un error.
- **6** también habla de filas de la versión anterior, y es correcta: poner una regla no corrige lo que entró sin ella. Se ve en `sin-reglas.db`, que sigue con su fila de «Terraza».
- **8** es la idea de la clase. La lista de la página es una ayuda; la del servidor, la regla.
- **9** es correcta: 422 es una elección. Lo que rompe algo es cambiarlo sin avisar.

Los atajos no sirven: hay pares con las dos correctas y otros con una sola, y las equivocadas no son las más largas ni las más cortas.

> **Fuente:** que recargar después de un 303 no repite el envío, de «Temporary responses to unsafe requests», en [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); el 400 de un campo ausente, de «The Request Object», en el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El caso es propio, y las tres pruebas se corrieron en la del laboratorio.
