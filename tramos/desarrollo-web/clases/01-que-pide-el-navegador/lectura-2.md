# Cuando las dos listas no coinciden

Tenés dos maneras de ver los pedidos, y cada una mira desde un lado:

- El **panel Red** (*Network*) de las **herramientas de desarrollo** (*developer tools*) del navegador: qué necesitó la página y de dónde lo sacó.
- El **registro del servidor**: qué pedidos le llegaron.

Si las comparás con lo que habías previsto leyendo el HTML, casi nunca coinciden del todo. Hay cuatro motivos comunes.

## 1. Nadie lo escribió: lo pide el navegador

Estas son las dos líneas que faltaban en el registro de la biblioteca:

```text
127.0.0.1 - - [23/Dec/2026 21:42:40] code 404, message File not found
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /favicon.ico HTTP/1.1" 404 -
```

Las dos hablan del mismo pedido: este servidor agrega una línea que explica cada error. `favicon.ico` es el dibujo chico de la pestaña. Si el HTML no dice cuál usar, el navegador puede probar con ese nombre. El 404 no rompe nada: la página simplemente no tiene dibujo propio.

Es un permiso, no una obligación. Puede pasar que tu navegador no lo pida, o que lo pida una sola vez.

## 2. Está escrito, pero en otro archivo

Una hoja de estilos puede nombrar una imagen de fondo, con `url("fondo.png")`. El navegador se entera cuando lee la hoja, no cuando lee el HTML. Un script también puede pedir cosas mientras corre. Para prever todos los pedidos hay que leer también esos archivos.

## 3. Ya lo tenía guardado

El navegador guarda copias de lo que recibe, en su **caché**. La próxima vez que necesita ese archivo puede hacer dos cosas:

- **Preguntar si cambió.** Manda el pedido con la fecha de su copia. Si el archivo sigue igual, el servidor contesta **304** (*Not Modified*), sin el contenido, y el navegador usa lo que tenía.
- **Usar la copia sin preguntar.** En ese caso no hay pedido, y en el registro no aparece nada.

¿Cuándo pregunta? El servidor puede decirlo con una cabecera, `Cache-Control`. Si no dice nada, el navegador estima: un archivo que no cambia desde hace un año probablemente tampoco cambie mañana, así que usa la copia por un tiempo. Uno que cambió hace un minuto lo vuelve a consultar enseguida.

De acá sale una regla: **que un archivo no esté en el registro no demuestra que la página no lo use.** Y otra: ver algo en la pantalla no demuestra que el servidor lo siga teniendo.

## 4. Se pidió y no estaba

Si el HTML nombra `foto.jpg` y el archivo se llama de otra manera, el pedido sale igual y vuelve un 404. Cada pedido tiene su propia respuesta: los demás archivos llegan, y la página se muestra sin esa parte. En el lugar de la imagen, el navegador puede mostrar el texto de `alt`, que está para eso.

Por eso «la página anda» y «la página no anda» dicen poco. Lo útil es qué pedido falló, con qué código y qué dependía de él.

## Para completar

Caso ficticio: la página de una verdulería. La primera fila está resuelta. Completá las otras con uno de los cuatro motivos y con lo que mirarías para confirmarlo.

| Lo que se observa | Motivo | Cómo se confirma |
| --- | --- | --- |
| En el registro hay un `GET /papel.png` que no figura en el HTML | Está escrito en otro archivo | Buscar `papel.png` en la hoja de estilos y en los scripts |
| Se ve el logo, y en el registro no hay ningún pedido del logo | … | … |
| En lugar de la foto de las frutas se lee «Cajones de fruta» | … | … |
| Hay un `GET /favicon.ico` y ningún archivo lo nombra | … | … |

> **Fuente:** el pedido de `/favicon.ico`, de [«Link type "icon"»](https://html.spec.whatwg.org/multipage/links.html#rel-icon), en el estándar de HTML de WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es): dice que el navegador *puede* pedirlo. La caché, el 304 y la estimación por antigüedad, adaptado de «Caché heurística» y «Validación», en [HTTP caching](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Caching), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). El panel, de [What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools), y el texto de `alt`, de [`<img>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/img), también de MDN y con la misma licencia. Cambios en todas: resumen y ejemplos propios. Las dos líneas del registro son del laboratorio de esta clase.
