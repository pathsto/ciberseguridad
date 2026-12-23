# Lo que agrega el navegador, y lo que no arregla

## Un comentario que llega después

Los comentarios no vienen en la página. Cuando ya está abierta, un programa los pide, recibe una lista en JSON y agrega un renglón por cada uno:

```js
renglon.innerHTML = comentario.nombre + ": " + comentario.texto;
```

El servidor hizo bien su parte: mandó datos y avisó que son JSON. La falla está en esta línea. **`innerHTML` lee el texto como HTML** y arma las etiquetas que encuentre.

La variante con `<script>` acá no hace nada: un script agregado con `innerHTML` no se ejecuta. Pero hay otras etiquetas. Esta es una imagen que no existe, con un programa para cuando no se puede cargar:

```html
<img src=x onerror="document.title = 'cambiado'">
```

**Que una variante no funcione en un lugar no dice que el lugar sea seguro.** Dice que ahí hace falta otra.

**El arreglo es `textContent`**, que pone el texto como texto y no busca etiquetas. No hay que escapar antes. Si el servidor mandara `&lt;`, la persona leería `&lt;`.

## El resumen del agente

El taller tiene un agente que resume las reparaciones a la vista. Lee los títulos y los comentarios, y escribe un párrafo. La página lo mostraba con `| safe`, porque «lo escribe nuestro agente».

Un agente puede repetir lo que leyó, y lo que leyó lo escribió Ana. Su resumen es texto ajeno, igual que el título. Pedirle en las instrucciones que no escriba HTML no lo asegura. Se elige la salida según el lugar donde cae, como con cualquier otro.

## Borrar «script» no arregla la causa

Una idea frecuente es limpiar el texto al recibirlo: borrar `<script` y listo. Falla por tres lados:

- Lo que no lleva esa palabra pasa entero. Tres de las cinco variantes de la clase no la usan.
- Borrar puede **armar** lo que se quería sacar, cuando lo que queda a los costados se junta.
- Arruina textos buenos. «No entiendo dónde va `<script`» es una pregunta razonable en un foro de programación.

La causa no es una palabra. Es que un texto quedó en un lugar donde se lee como otra cosa.

Hay también una cabecera, *Content Security Policy*, que le dice al navegador qué programas puede ejecutar. Es una segunda barrera: limita el daño si algo se escapó, y no corrige la salida. La copia de la práctica no la usa para los scripts, para que las fallas se vean.

Si alguna vez hay que mostrar formato que escribió otra persona, como negritas y listas, escapar no sirve: se leerían los signos y no el formato. Ahí se usa una herramienta que limpia HTML, mantenida por otros, como DOMPurify. En esta clase no hace falta: todos los textos se muestran como texto.

## Qué ve cada prueba

El **cliente de prueba** de Flask es un objeto de Python que le hace pedidos a tu aplicación y te da la respuesta, sin abrir un puerto ni un navegador.

| | Cliente de prueba de Flask | Navegador |
| --- | --- | --- |
| Qué recibe | El HTML que sale del servidor | Lo mismo |
| Qué hace con él | Nada: es un texto que podés revisar | Lo lee, arma la página y ejecuta |
| Sirve para | Comprobar comillas, escape, enlaces y `tojson` | Ver si algo se ejecuta, y todo lo que agrega un script |

Una prueba con el cliente no puede ver qué pasa con `innerHTML`. Y mirar el navegador una vez no avisa si la falla vuelve mañana. Se usan las dos.

Conviene que la prueba compare **que se vea lo que se escribió**, y no que falte una palabra. Una página que muestra el título vacío tampoco tiene `<script`.

## Los cinco lugares

| Dónde cae | Qué lee ahí el navegador | Qué va |
| --- | --- | --- |
| Entre etiquetas | HTML | Escape |
| En un atributo común | HTML, hasta la comilla o el espacio | Comillas y escape |
| En la dirección de un enlace | Además, un esquema | Lista de esquemas, comillas y escape |
| En un `<script>` | JavaScript, hasta `</script>` | `tojson` |
| Agregado por un script | Lo que diga la función | `textContent` |

## Decidí vos

El taller quiere que el apodo de quien comenta aparezca también como ayuda al pasar el mouse, en un atributo `title`, y dentro del mensaje que arma `pagina.js`. Antes del chequeo, pensá qué va en cada lugar y qué prueba lo mostraría.

## Para llevarte

- XSS corre en el navegador de quien lee, con lo que esa persona puede hacer.
- La salida se elige por el lugar donde cae el texto, y se aplica al mostrar.
- Lo que escribe un agente es texto ajeno.
- Que una variante no funcione no prueba que el lugar sea seguro. Borrar palabras, tampoco.

> **Fuente:** `textContent` como destino seguro, limpiar HTML solo cuando hace falta formato y la política de contenido como segunda capa, adaptados de «Safe Sinks», «HTML Sanitization» y «Other Controls» en [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), de OWASP; tratar la salida de un modelo según el lugar donde se usa, de [LLM10:2026 Improper Output Handling](https://genai.owasp.org/llm2026/llm102026-improper-output-handling/), de OWASP, los dos con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que `innerHTML` no ejecuta `<script>` y sí otras formas, de [Element: innerHTML](https://developer.mozilla.org/es/docs/Web/API/Element/innerHTML), y la comparación con [textContent](https://developer.mozilla.org/es/docs/Web/API/Node/textContent), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué hace el cliente de prueba, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), de Pallets; solo se enlaza.
