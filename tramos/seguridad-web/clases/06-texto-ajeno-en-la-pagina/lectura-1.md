# Un texto que se lee como página

## Dos personas en una misma página

Caso ficticio, el mismo de toda la clase. Un taller repara aparatos. Ana, una clienta, carga su reparación y le pone un título. Carla, que coordina el taller, abre la página para repartir el trabajo.

Ana escribió `Cambiar <b>vidrio</b>`. A Carla le aparece «Cambiar **vidrio**», con una palabra en negrita. Nadie programó eso. ¿De dónde salió?

El servidor armó esta línea y la mandó:

```html
<h1>Cambiar <b>vidrio</b></h1>
```

El navegador recibe un solo texto. No sabe que `<h1>` lo puso el taller y que `<b>` lo puso Ana. Lee las dos cosas como **etiquetas**, que es como se escriben las partes de una página en HTML.

## De la negrita al código

Entre las etiquetas de HTML hay una, `<script>`, que lleva un programa. El navegador lo ejecuta apenas la lee. Si el título de Ana trae esa etiqueta y la página la pega como vino, el programa corre.

Eso es **cross-site scripting**, o **XSS**: un texto ajeno que la página incluye de un modo que el navegador lo ejecuta. **Texto ajeno** es todo lo que tu aplicación no escribió: lo que llega de un formulario, de otra aplicación o de un agente.

El programa corre **en el navegador de quien mira**, dentro de esa página. Puede leer lo que la página le muestra a Carla y mandar pedidos con la sesión de Carla, que ve todas las reparaciones. Ana, con su propia cuenta, no puede. Por eso el daño no se mide por lo que puede hacer quien escribió, sino por lo que puede hacer quien lee.

Para probarlo no hace falta nada dañino. En toda la clase usamos un texto que intenta cambiar el título de la página, el que se ve en la pestaña, por «cambiado»:

```html
<script>document.title = 'cambiado'</script>
```

`document.title` es ese título, visto desde JavaScript, el lenguaje de los programas de una página. Si la pestaña dice «cambiado», un texto ajeno se ejecutó. Es una señal y nada más.

## Escapar

Queremos que Carla lea lo que Ana escribió, con sus signos. Para eso, cada signo que HTML usa para sí mismo se escribe de otra manera:

| Signo | Se escribe |
| --- | --- |
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&#34;` o `&quot;` |
| `'` | `&#39;` |

Hacer ese cambio es **escapar** (*escaping*). La línea queda así:

```html
<h1>Cambiar &lt;b&gt;vidrio&lt;/b&gt;</h1>
```

El navegador lee `&lt;`, muestra `<` y no abre ninguna etiqueta. Carla ve `Cambiar <b>vidrio</b>`, letra por letra. No se borró nada.

## Un caso resuelto

La aplicación está hecha con Flask, que arma las páginas con **Jinja**. Una plantilla de Jinja es HTML con huecos: lo que va entre `{{ }}` se reemplaza por un valor.

```html
<h1>{{ reparacion.titulo | safe }}</h1>
```

1. **¿De quién es el texto?** De Ana. Es ajeno.
2. **¿En qué lugar cae?** Entre dos etiquetas, `<h1>` y `</h1>`.
3. **¿Qué sale hoy?** Lo mismo que escribió Ana. En Flask, Jinja escapa por su cuenta todos los valores en las plantillas que terminan en `.html`. Pero `| safe` le dice «este ya es HTML seguro, no lo toques». Quien lo puso quería conservar una negrita del taller, y desde entonces pasa todo.
4. **¿Qué va?** Sacarlo. Con `{{ reparacion.titulo }}`, Jinja vuelve a escapar.

## Al mostrar, no al guardar

¿Y si se escapara una sola vez, al guardar? En la base quedaría `Cambiar &lt;b&gt;vidrio&lt;/b&gt;`. La plantilla lo escaparía de nuevo, y Carla leería `&lt;b&gt;` en la pantalla. Además, un mismo título puede ir a una página, a un correo o a un archivo, y cada lugar tiene sus propios signos.

Por eso se guarda lo que la persona escribió y se escapa **justo antes de mostrarlo**, que es cuando se sabe dónde va a caer.

> **Fuente:** qué es XSS, qué es un dato no confiable y la tabla de signos, adaptados de «XSS Defense Philosophy» y «Output Encoding» en [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), de OWASP, y aplicar la salida justo antes de entregarla, de [Codificar y Escapar Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/04-encode-escape-data/), de OWASP, los dos con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Qué puede hacer el código que corre en una página, de [Cross-site scripting (XSS)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué escapa Flask y qué hace `safe`, de [Templates](https://flask.palletsprojects.com/en/stable/templating/), de Pallets; solo se enlaza. El caso es propio.
