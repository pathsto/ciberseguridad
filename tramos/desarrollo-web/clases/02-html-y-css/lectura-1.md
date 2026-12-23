# Qué es cada cosa

## Dos páginas que se ven iguales

Caso ficticio, el de todo el tramo. Una cooperativa de vivienda lleva una lista de los **arreglos** que piden quienes viven ahí: una canilla que pierde, una luz quemada. Alguien escribió así el título de la página:

```html
<div class="grande">Arreglos</div>
```

Otra persona lo escribió así:

```html
<h1>Arreglos</h1>
```

Con un poco de trabajo sobre el aspecto, las dos se ven exactamente iguales. No son iguales. La primera dice «acá hay un bloque de texto». La segunda dice «este es el encabezado principal de la página».

Eso lo usa el navegador, y también otros programas. Un **lector de pantalla** es un programa que lee la página en voz alta, para quien no la ve o no puede leerla. Muchos pueden saltar de un encabezado al siguiente, o mostrar la lista de todos. Con el `<div>`, en esa lista no hay nada.

De ahí sale la idea de la clase: **HTML dice qué es cada cosa; CSS, cómo se ve.** El elemento se elige por lo que la cosa es, no por el tamaño de letra que trae.

## Cómo se escribe

```html
<a href="nuevo.html">Cargar un arreglo</a>
```

- `<a ...>` es el **tag** de apertura y `</a>`, el de cierre. Juntos, y con lo que tienen adentro, forman un **elemento**. `a` es un enlace.
- `href="nuevo.html"` es un **atributo**: un dato del elemento, con su nombre y su valor. Este dice adónde lleva el enlace.
- Algunos elementos no tienen contenido ni cierre, como `<meta>`, `<link>` e `<input>`.

En español, «etiqueta» se usa para dos cosas: el tag y el texto que nombra un campo de un formulario. En esta clase, **etiqueta** es solo lo segundo.

## La lista, línea por línea

```html
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Arreglos de la cooperativa</title>
    <link rel="stylesheet" href="estilos.css">
  </head>
  <body>
    <header>
      <p>Cooperativa de vivienda</p>
      <nav>
        <a href="arreglos.html">Arreglos</a>
        <a href="nuevo.html">Cargar un arreglo</a>
      </nav>
    </header>
    <main>
      <h1>Arreglos</h1>
      <!-- Acá va la tabla. -->
    </main>
  </body>
</html>
```

1. **`<!doctype html>`** avisa que el documento es HTML actual. **`lang="es"`** dice en qué idioma está: sirve, por ejemplo, para que un lector de pantalla lo pronuncie bien.
2. **`<head>`** tiene datos sobre la página, que no se ven en ella. `charset="utf-8"` dice cómo están guardadas las letras; si falta, las `ñ` y los acentos pueden salir mal. `<title>` es el nombre que muestra la pestaña. `<link>` pide la hoja de estilos. El `viewport` se explica en la lectura 3.
3. **`<body>`** es lo que se ve. `<header>` es la presentación, `<nav>` reúne los enlaces para moverse y **`<main>`**, lo propio de esta página. Va uno solo.
4. **`<h1>`** es el encabezado principal; conviene que haya uno. Los de adentro son `<h2>`, después `<h3>`, sin saltear niveles.
5. **`<p>`** es un párrafo. Lo que está entre `<!--` y `-->` es un **comentario**: el navegador no lo muestra.

Los espacios del comienzo de cada renglón son para quien lee el código. El navegador no los necesita.

## Una tabla de verdad

Los arreglos tienen los mismos datos cada uno: número, qué hay que arreglar, sector y estado. Eso es una tabla.

```html
<table>
  <caption>Arreglos cargados, del más nuevo al más viejo</caption>
  <thead>
    <tr><th scope="col">Arreglo</th><th scope="col">Estado</th></tr>
  </thead>
  <tbody>
    <tr><td>Luz quemada en el pasillo</td><td>En curso</td></tr>
  </tbody>
</table>
```

- `<tr>` es una fila (*table row*). `<td>` es una celda con un dato y `<th>`, una celda que es **encabezado**.
- `scope="col"` dice que ese encabezado vale para su columna. Así, un programa sabe que «En curso» es un estado.
- `<caption>` es el título de la tabla. `<thead>` y `<tbody>` separan los encabezados de los datos.

Con espacios y renglones se podría dibujar algo parecido, y nadie más que quien lo mira sabría qué dato es de qué columna.

> **Fuente:** elegir el elemento por lo que significa, y `header`, `nav` y `main`, adaptado de «HTML para estructurar el contenido» en [Estructurar documentos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Structuring_content/Structuring_documents); qué hace un lector de pantalla con los encabezados y con `scope`, de [HTML: Una buena base para la accesibilidad](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Accessibility/HTML); un solo `h1` y no saltear niveles, de [Encabezados y párrafos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Structuring_content/Headings_and_paragraphs). Las tres, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, otro caso y ejemplos propios.
