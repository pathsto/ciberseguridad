# Un dato no es una etiqueta

## El mismo texto, leído de dos maneras

En el club, alguien carga una herramienta con este nombre: `Llave <i>Allen</i>`. Lo copió de otra página y vino con los signos. ¿Qué tiene que mostrar la ficha?

Lo que esa persona escribió es **un texto**. Para el navegador, en cambio, `<` empieza una etiqueta. Si esos signos llegan tal cual, el navegador no muestra `<i>`: lo obedece, y pone «Allen» en cursiva. Una parte del dato pasó a ser parte de la página.

Con la cursiva no pasa nada grave. Pero las etiquetas también cargan imágenes, arman formularios y corren programas. Si un dato puede convertirse en etiqueta, quien escribe el dato decide qué hace la página de los demás. Seguridad web se ocupa de eso a fondo. Acá alcanza con que no pase.

## Escapar: que el navegador lo muestre

HTML tiene una manera de escribir esos signos como texto. `&lt;` se muestra como `<`, y `&gt;`, como `>`. Reemplazarlos se llama **escapar** (*escape*).

Las plantillas de Flask lo hacen solas con cada `{{ … }}`, si el archivo termina en `.html`. Con el mismo dato:

| | Qué llega en el HTML | Qué muestra el navegador |
| --- | --- | --- |
| Con la plantilla | `Llave &lt;i&gt;Allen&lt;/i&gt;` | Llave &lt;i&gt;Allen&lt;/i&gt; |
| Pegando textos | `Llave <i>Allen</i>` | Llave *Allen* |

La segunda fila sale de una función que arma la página sumando textos:

```python
return "<h1>" + herramienta["nombre"] + "</h1>"
```

Python suma y nada más: no sabe cuál de los tres pedazos escribió el programa y cuál escribió una persona. La plantilla sí lo sabe, porque el dato entró por las llaves.

Tres cosas para no confundirse:

- **El dato no cambia.** En la lista de Python sigue diciendo `<i>`. Se escapa al armar la página, que es donde el signo tiene otro significado.
- **Ver los signos en la pantalla es lo correcto.** Es lo que la persona escribió. Si molestan, se corrige el dato.
- **Se puede apagar.** En una plantilla, `|safe` quiere decir «esto ya es HTML de confianza, no lo escapes». Con un dato que escribió alguien de afuera, abre de nuevo el problema.

## Mirar lo que llegó, no lo que se ve

La pantalla muestra el resultado, y dos HTML distintos pueden verse parecidos. Para saber qué mandó el servidor hay que mirar el texto que llegó. Podés hacerlo con un programa que pida la página y la imprima sin interpretarla, o con «Ver código fuente de la página» del navegador.

Cuidado con el inspector de elementos de las herramientas de desarrollo: muestra lo que el navegador entendió después de leer el HTML, no los caracteres que viajaron.

## Para decidir sin ayuda

Caso ficticio: la aplicación de una radio muestra los mensajes de sus oyentes. Para cada lugar, decidí si el texto llega escapado y qué mirarías para comprobarlo. La lectura no lo resuelve.

- La plantilla `mensajes.html` tiene `<li>{{ mensaje.texto }}</li>`.
- Otra función termina con `return f"<p>Gracias, {nombre}</p>"`.
- La plantilla `aire.html` tiene `<p>{{ mensaje.texto|safe }}</p>`.

## Para llevarte

- Una ruta une una forma de dirección y un método con una función. Si algo de eso no coincide, la función no corre.
- El 404 puede ser de Flask, que no encontró la ruta, o de tu función, que no encontró el dato.
- La plantilla recibe datos y devuelve HTML terminado. Si la función devuelve una página y nada más, el código es 200.
- Lo que escribió una persona entra por `{{ … }}`, no sumando textos. Y se comprueba en el HTML que llegó.

> **Fuente:** qué escapa Flask y cuándo, `|safe` y el ejemplo de armar la página en Python, adaptado de «HTML Escaping» y «Rendering Templates», en [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#html-escaping), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `&lt;` y los caracteres reservados, de [Entidad](https://developer.mozilla.org/es/docs/Glossary/Entity), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios en todas: traducción, resumen y ejemplos propios. Lo que llega en cada caso se comprobó en la prueba del laboratorio.
