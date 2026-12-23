# Solución: las dos páginas de los arreglos

Hay muchas páginas correctas. Compará qué dice cada elemento y qué pasó en las pruebas, no los renglones. Las salidas y los resultados del navegador son de la prueba automática del laboratorio, en Linux, con Chrome 158 y Firefox 161. No los miramos en un teléfono ni en Safari.

## 1. Leer las fuentes

1. Porque no todas las personas ven el color y el tamaño. El texto lo dice así: «lo visual no lo cuenta todo».
2. `<header>`, `<nav>` y `<main>`.
3. Que la página se muestre en una pantalla, y no impresa, y que el ancho disponible sea de 80rem o más.
4. 980 píxeles. Cuando aparecieron los teléfonos inteligentes, la mayoría de los sitios no estaba preparada para ellos; el teléfono armaba la página ancha y la mostraba achicada.

## 2. Dos páginas sin estilos

`arreglos.html`:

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
      <table>
        <caption>Arreglos cargados, del más nuevo al más viejo</caption>
        <thead>
          <tr>
            <th scope="col">N.º</th>
            <th scope="col">Arreglo</th>
            <th scope="col">Sector</th>
            <th scope="col">Estado</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>4</td>
            <td class="arreglo">Canilla del patio, repuesto CANILLA_PATIO_2026_0017_B</td>
            <td>Patio</td>
            <td>Nuevo</td>
          </tr>
          <tr>
            <td>3</td>
            <td class="arreglo">Luz quemada en el pasillo</td>
            <td>Escalera</td>
            <td>En curso</td>
          </tr>
          <tr>
            <td>2</td>
            <td class="arreglo">Pérdida de agua bajo la pileta</td>
            <td>Lavadero</td>
            <td>En curso</td>
          </tr>
          <tr>
            <td>1</td>
            <td class="arreglo">Baldosa floja en la entrada</td>
            <td>Entrada</td>
            <td>Cerrado</td>
          </tr>
        </tbody>
      </table>
    </main>
  </body>
</html>
```

`nuevo.html`:

```html
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Cargar un arreglo</title>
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
      <h1>Cargar un arreglo</h1>
      <form method="post" action="/arreglos">
        <label for="titulo">Qué hay que arreglar (obligatorio)</label>
        <input id="titulo" name="titulo" type="text" required>

        <label for="sector">Sector</label>
        <select id="sector" name="sector">
          <option>Patio</option>
          <option>Escalera</option>
          <option>Lavadero</option>
          <option>Entrada</option>
        </select>

        <label for="detalle">Detalle</label>
        <textarea id="detalle" name="detalle" rows="4"></textarea>

        <button type="submit">Guardar</button>
      </form>
    </main>
  </body>
</html>
```

Las `class="arreglo"` se agregaron recién en la parte 4.

Los huecos de la lectura 2 eran `for`, `id`, `name` y `select`. `id` y `name` pueden ir en cualquier orden. Sin `for` o sin `id`, tocar la etiqueta no activa el campo; sin `name`, el sector no se envía; sin `</select>`, lo que sigue puede quedar tragado por la lista.

Sin estilos, la lista se entiende. Cinco cosas que se distinguen solas: el encabezado grande (`<h1>`), los enlaces subrayados (`<a>`), las columnas (`<table>`), los encabezados de columna en negrita (`<th>`) y el título de la tabla, centrado arriba (`<caption>`). El formulario queda apretado, con las etiquetas y los campos en el mismo renglón, y se puede usar.

Con el título vacío, el navegador avisa y no envía: es el `required`. Con el título escrito, sale de la página y muestra un error, porque nadie atiende `/arreglos` todavía. Ninguna de las dos cosas guardó un arreglo.

## 3. El programa que cuenta

```python
def campos_sin_etiqueta(campos, destinos):
    """Devuelve una lista con el name de cada campo cuyo id no está en destinos."""
    faltan = []
    for campo in campos:
        if campo["id"] not in destinos:
            faltan.append(campo["name"])
    return faltan
```

```text
prueba.html: 5 campos, 4 sin etiqueta ['correo', 'telefono', 'comentario', 'turno']
```

| Campo | ¿Tiene etiqueta? | Qué dice el programa |
| --- | --- | --- |
| `nombre` | Sí | Nada: está bien |
| `correo` | No: el texto está al lado y no es una etiqueta | Falta |
| `telefono` | No: `for="tel"` busca un `id` que no existe | Falta |
| `comentario` | No: es un `placeholder` | Falta |
| `turno` | **Sí: la etiqueta lo envuelve** | Falta, y se equivoca |

`origen` es de tipo `hidden`: nadie lo ve ni lo completa, y no lleva etiqueta.

En `turno`, el programa se equivoca porque solo mira `for`. Una falla que marca un programa también hay que revisarla. Con la página propia:

```text
nuevo.html: 3 campos, 0 sin etiqueta []
```

## 4. La hoja de estilos y las cuatro pruebas

`estilos.css`:

```css
body {
  max-width: 50rem;
  margin: 0 auto;
  padding: 1rem;
  font-family: sans-serif;
  line-height: 1.5;
}

nav a {
  margin-right: 1rem;
}

table {
  width: 100%;
  border-collapse: collapse;
}

caption {
  text-align: left;
}

th, td {
  padding: 0.25rem;
  border-bottom: 1px solid #767676;
  text-align: left;
  vertical-align: top;
}

.arreglo {
  overflow-wrap: anywhere;
}

label {
  display: block;
  margin-top: 1rem;
  font-weight: bold;
}

input, select, textarea {
  box-sizing: border-box;
  width: 100%;
  font: inherit;
}

button {
  margin-top: 1rem;
  padding: 0.5rem 1rem;
  font: inherit;
}

:focus-visible {
  outline: 3px solid #b3261e;
  outline-offset: 2px;
}

@media (width >= 40rem) {
  th, td {
    padding: 0.5rem 1rem;
  }
}
```

`box-sizing: border-box` hace que el borde y el relleno entren en el 100 %. Sin eso, cada campo mide un poco más que la página. `border-collapse: collapse` junta los bordes de las celdas.

| Prueba | `arreglos.html` | `nuevo.html` |
| --- | --- | --- |
| Sin la hoja de estilos | Se entiende: encabezado, tabla y estados escritos | Se entiende: cada campo sigue con su etiqueta |
| Teclado | Dos enlaces | Dos enlaces, título, sector, detalle y botón |
| Etiquetas | No corresponde | Las tres activan su campo |
| 320 píxeles | Entra | Entra |

Lo que midió la prueba automática en Chrome con estas páginas. En Firefox se probó lo mismo, menos el ancho, y dio igual:

```text
arreglos.html, con Tab: arreglos.html, nuevo.html
arreglos.html, marca del foco: solid 3px
arreglos.html, a 320 píxeles: el contenido mide 320
nuevo.html, con Tab: arreglos.html, nuevo.html, titulo, sector, detalle, button
nuevo.html, marca del foco: solid 3px
nuevo.html, a 320 píxeles: el contenido mide 320
nuevo.html, al tocar la etiqueta de titulo: se activa titulo
nuevo.html, al tocar la etiqueta de sector: se activa sector
nuevo.html, al tocar la etiqueta de detalle: se activa detalle
```

Que el foco **se vea** lo decidió una medida, `outline` de 3 píxeles, y no un ojo. Mirarlo es tu parte.

**La fila del repuesto.** Sin `overflow-wrap`, el código no se corta y la tabla mide más que la pantalla:

```text
arreglos.html sin overflow-wrap, a 320 píxeles: el contenido mide 424
```

El número depende de las letras que tenga tu sistema; importa que pase de 320.

Si le ponés `overflow-wrap: anywhere` a todas las celdas, la página entra, pero el navegador puede partir también «Lavadero» o «Estado». Por eso va solo en la columna del arreglo.

Otra salida válida es poner la tabla adentro de una caja con `overflow-x: auto`. Así se desplaza la tabla y no la página. La regla del W3C admite ese desplazamiento para las tablas de datos. En ese caso, comprobá que también se pueda mover con el teclado.

## 5. La página de otra persona

```text
taller.html: 3 campos, 0 sin etiqueta []
```

Lo que midió la prueba automática:

```text
con Tab: nombre, correo, turno
marca del foco: nada
al tocar «Nombre»: se activa correo
al tocar «Correo»: se activa nombre
al tocar «Turno»: se activa turno
a 320 píxeles: el contenido mide 648
```

| Error | Prueba que lo muestra | Corrección |
| --- | --- | --- |
| El título es un `<div class="titulo">` | Sin estilos, queda como un renglón más | `<h1>` |
| «Nombre» y «Correo» tienen los `for` cruzados | Al tocar «Nombre» se activa el campo del correo | Que cada `for` tenga el `id` de su campo |
| «Anotarme» es un `<div>` | Con `Tab` nunca se llega | `<button type="submit">` |
| `outline: none` sin nada en su lugar | Con `Tab` no se ve dónde está el foco | Sacar la regla o poner una marca |
| `width: 640px` | A 320 hay que ir de costado | `max-width: 40rem` |

El programa contestó bien su pregunta: los tres `id` están en algún `for`. No preguntó si era el `for` correcto.

Sobre contarlos con otra regla: se podría buscar `outline: none`, y se marcaría como falla una hoja que lo reemplaza por un borde bien visible. Se podría exigir un `<h1>`, y pasaría una página cuyo `<h1>` dice «Bienvenidos» y no dice de qué trata. Se podría exigir un `<button>`, y pasaría uno que no envía nada. Para los `for` cruzados, el programa tendría que entender que «Nombre» y `correo` no hablan de lo mismo. Sirve sumar reglas, y ninguna reemplaza la prueba.

## 6. Sin ayuda: la cartelera del cine club

| Propuesta | Decisión | Motivo | Prueba |
| --- | --- | --- | --- |
| A | Se acepta | Una `class` no cambia qué es la fila. El fondo no informa nada: solo ayuda a seguir el renglón | Sin estilos se entiende igual |
| B | Se devuelve | Un `<h4>` después de un `<h1>` dice que faltan dos niveles. Se eligió por el tamaño | Leer la lista de encabezados: pasa de 1 a 4 |
| C | Se devuelve | Con los estilos puestos, que una función está agotada lo dice solo el color | Mirarla en grises, o preguntarse qué quiere decir el rojo sin nadie que lo explique |
| D | Se acepta | Cambia el tamaño; sigue siendo un `<button>` | Que con `Tab` se llegue y se vea, y que a 320 entre: hay que medirlo |

**Cómo lograr lo que pedían.** B: dejar los `<h2>` y achicarles la letra en el CSS. C: dejar la columna, o escribir «Agotadas» junto al nombre de la película, y sumarle el color.

**La nota.** Es cierto que A y B tocan el HTML y que C y D no. No se sigue que lo que toca el HTML cambie el significado, ni que un cambio de CSS sea inofensivo. Lo que decide es qué pierde alguien después del cambio, no en qué archivo se hizo.

**Qué no se puede saber:** si el gris de A deja leer bien el texto, si el rojo de C se distingue del negro, y cómo queda D en un teléfono. No tenemos los colores ni la página. Si aceptaste A o D con la condición de probarlas, está bien.
