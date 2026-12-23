# Una página son varios pedidos

## Lo que llega primero no alcanza

Caso ficticio. La biblioteca de un barrio tiene una página con un título, una foto del frente y un enlace a los horarios. Cuando la abrís parece una sola cosa, pero no viaja entera.

Dos frases para recordar cómo se habla con un servidor. Un **pedido** (*request*) de HTTP empieza con un método y una ruta, como `GET /horarios.html`; `GET` quiere decir «traeme esto». La **respuesta** (*response*) empieza con un código, como 200 si salió bien o 404 si en esa ruta no hay nada, y suele traer un contenido.

El navegador pide primero el **HTML**: un archivo de texto que dice qué hay en la página y nombra los otros archivos que hacen falta. Lo lee, encuentra esos nombres y hace un pedido por cada archivo. Al final junta todo. La página es ese resultado: no existe como un archivo único.

## Un caso resuelto

Este es el HTML de la biblioteca, sin algunas líneas que no nombran otros archivos:

```html
<head>
  <title>Biblioteca del barrio</title>
  <link rel="stylesheet" href="biblioteca.css">
</head>
<body>
  <h1>Biblioteca del barrio</h1>
  <img src="frente.svg" alt="El frente de la biblioteca">
  <p>Abre de lunes a viernes. <a href="horarios.html">Ver los horarios</a></p>
</body>
```

No hace falta saber HTML para seguirlo. Lo que va entre `<` y `>` es una **etiqueta** (*tag*), y adentro puede llevar datos con la forma `nombre="valor"`. Se busca qué etiquetas nombran un archivo y para qué:

| Etiqueta | Nombra | ¿Hace falta para mostrar esta página? |
| --- | --- | --- |
| `<link rel="stylesheet" href="…">` | La **hoja de estilos** (CSS): colores, letras, márgenes | Sí: se pide |
| `<img src="…">` | Una imagen | Sí: se pide |
| `<a href="…">` | Otra página, a la que se llega con un clic | No: se pide si alguien la sigue |

Falta una que la biblioteca no usa: `<script src="…">` nombra un **script**, un programa en JavaScript que corre en el navegador. También se pide.

`title`, `h1` y `p` llevan texto que ya vino en el HTML, así que no generan ningún pedido.

**Predicción:** tres pedidos. El HTML, `biblioteca.css` y `frente.svg`. `horarios.html`, no.

**Comprobación.** El servidor escribe una línea por cada pedido que atiende. Eso es su **registro** (*log*):

```text
127.0.0.1 - - [23/Dec/2026 21:42:39] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /biblioteca.css HTTP/1.1" 200 -
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /frente.svg HTTP/1.1" 200 -
```

Cada línea dice quién pidió, cuándo, qué pidió y con qué código se contestó. `127.0.0.1` es la propia máquina. Coincide con la predicción: están los tres y `horarios.html` no aparece.

## Tres detalles para leer bien el registro

- **`GET /` es la página.** Al escribir la dirección sin nombre de archivo, el navegador pide `/`. Este servidor, para `/`, entrega `index.html`.
- **Las direcciones cortas se completan.** El HTML dice `frente.svg` y el pedido dice `/frente.svg`: el navegador arma la dirección a partir de la página en la que está.
- **El orden cuenta algo.** En una primera visita, el HTML va siempre adelante: hasta leerlo, el navegador no sabe que hay una foto. El orden de los demás puede cambiar de una vez a otra.

Al registro de arriba le sacamos dos líneas que no salen de ningún archivo de la biblioteca. La lectura que sigue explica de dónde vienen.

> **Fuente:** cómo arma una página el navegador, adaptado de «Arquitectura de los sistemas basados en HTTP», en [Generalidades del protocolo HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Overview), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); cambios: resumen, tabla y ejemplo propios. El caso es propio. El registro es una salida real del laboratorio de esta clase: su página de ejemplo, abierta con Chrome 158 sin ventana y servida por Python 3.12.3.
