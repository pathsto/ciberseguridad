---
original: 6169b698836b
---
# Solution: the two repair pages

There are many correct pages. Compare what each element says and what happened in the tests, not the lines. The outputs and the browser results come from the lab’s automated test, on Linux, with Chrome 158 and Firefox 161. We did not look at them on a phone or in Safari.

## 1. Reading the sources

1. Because not everyone sees the colour and the size. The text puts it this way: “visuals don’t tell the whole story”.
2. `<header>`, `<nav>` and `<main>`.
3. That the page is shown on a screen, not printed, and that the available width is 80rem or more.
4. 980 pixels. When smartphones first arrived, most sites were not ready for them; the phone laid the page out wide and showed it shrunk.

## 2. Two pages without styles

`arreglos.html`:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Cooperative repairs</title>
    <link rel="stylesheet" href="estilos.css">
  </head>
  <body>
    <header>
      <p>Housing cooperative</p>
      <nav>
        <a href="arreglos.html">Repairs</a>
        <a href="nuevo.html">Add a repair</a>
      </nav>
    </header>
    <main>
      <h1>Repairs</h1>
      <table>
        <caption>Repairs added, newest to oldest</caption>
        <thead>
          <tr>
            <th scope="col">No.</th>
            <th scope="col">Repair</th>
            <th scope="col">Area</th>
            <th scope="col">Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>4</td>
            <td class="arreglo">Courtyard tap, spare part CANILLA_PATIO_2026_0017_B</td>
            <td>Courtyard</td>
            <td>New</td>
          </tr>
          <tr>
            <td>3</td>
            <td class="arreglo">Dead light bulb in the corridor</td>
            <td>Stairs</td>
            <td>In progress</td>
          </tr>
          <tr>
            <td>2</td>
            <td class="arreglo">Water leak under the sink</td>
            <td>Laundry</td>
            <td>In progress</td>
          </tr>
          <tr>
            <td>1</td>
            <td class="arreglo">Loose tile in the entrance</td>
            <td>Entrance</td>
            <td>Closed</td>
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
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Add a repair</title>
    <link rel="stylesheet" href="estilos.css">
  </head>
  <body>
    <header>
      <p>Housing cooperative</p>
      <nav>
        <a href="arreglos.html">Repairs</a>
        <a href="nuevo.html">Add a repair</a>
      </nav>
    </header>
    <main>
      <h1>Add a repair</h1>
      <form method="post" action="/arreglos">
        <label for="titulo">What needs repairing (required)</label>
        <input id="titulo" name="titulo" type="text" required>

        <label for="sector">Area</label>
        <select id="sector" name="sector">
          <option>Courtyard</option>
          <option>Stairs</option>
          <option>Laundry</option>
          <option>Entrance</option>
        </select>

        <label for="detalle">Detail</label>
        <textarea id="detalle" name="detalle" rows="4"></textarea>

        <button type="submit">Save</button>
      </form>
    </main>
  </body>
</html>
```

The `class="arreglo"` attributes were added only in part 4.

The gaps in reading 2 were `for`, `id`, `name` and `select`. `id` and `name` can go in either order. Without `for` or without `id`, clicking the label does not activate the field; without `name`, the area is not sent; without `</select>`, what follows may be swallowed by the list.

Without styles, the list makes sense. Five things that stand out on their own: the large heading (`<h1>`), the underlined links (`<a>`), the columns (`<table>`), the column headers in bold (`<th>`) and the title of the table, centred above it (`<caption>`). The form looks cramped, with the labels and the fields on the same line, and it can be used.

With the title empty, the browser warns you and does not send: that is `required`. With the title filled in, it leaves the page and shows an error, because nothing answers at `/arreglos` yet. Neither of the two saved a repair.

## 3. The program that counts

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

| Field | Does it have a label? | What the program says |
| --- | --- | --- |
| `nombre` | Yes | Nothing: it is fine |
| `correo` | No: the text is next to it and is not a label | Missing |
| `telefono` | No: `for="tel"` looks for an `id` that does not exist | Missing |
| `comentario` | No: it is a `placeholder` | Missing |
| `turno` | **Yes: the label wraps it** | Missing, and it is wrong |

`origen` is of type `hidden`: nobody sees it or fills it in, and it takes no label.

On `turno`, the program is wrong because it only looks at `for`. A failure reported by a program also has to be checked. With your own page:

```text
nuevo.html: 3 campos, 0 sin etiqueta []
```

## 4. The style sheet and the four tests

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

`box-sizing: border-box` makes the border and the padding fit inside the 100%. Without it, each field is slightly wider than the page. `border-collapse: collapse` joins the borders of the cells.

| Test | `arreglos.html` | `nuevo.html` |
| --- | --- | --- |
| Without the style sheet | It makes sense: heading, table and statuses in writing | It makes sense: each field still has its label |
| Keyboard | Two links | Two links, title, area, detail and button |
| Labels | Does not apply | All three activate their field |
| 320 pixels | It fits | It fits |

What the automated test measured in Chrome with these pages; in Firefox the same was tested, except for the width, and came out the same (*con Tab*, with Tab; *marca del foco*, focus marker; *el contenido mide*, the content measures; *al tocar la etiqueta de… se activa*, clicking the label of… activates):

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

That the focus **is visible** was decided by a measurement, an `outline` of 3 pixels, and not by an eye. Looking at it is your part.

**The spare part row.** Without `overflow-wrap`, the code does not break and the table is wider than the screen:

```text
arreglos.html sin overflow-wrap, a 320 píxeles: el contenido mide 436
```

The number depends on the fonts your system has; what matters is that it goes past 320.

If you put `overflow-wrap: anywhere` on every cell, the page fits, but the browser may also split “Laundry” or “Status”. That is why it goes only on the repair column.

Another valid way out is to put the table inside a box with `overflow-x: auto`. That way the table scrolls and the page does not. The W3C’s rule allows that scrolling for data tables. In that case, check that it can also be moved with the keyboard.

## 5. Someone else’s page

```text
taller.html: 3 campos, 0 sin etiqueta []
```

What the automated test measured (*nada* is nothing; *al tocar «…»*, clicking “…”):

```text
con Tab: nombre, correo, turno
marca del foco: nada
al tocar «Nombre»: se activa correo
al tocar «Correo»: se activa nombre
al tocar «Turno»: se activa turno
a 320 píxeles: el contenido mide 648
```

| Mistake | Test that shows it | Fix |
| --- | --- | --- |
| The title is a `<div class="titulo">` | Without styles, it is just one more line | `<h1>` |
| “Nombre” and “Correo” have their `for` values swapped | Clicking “Nombre” activates the email field | Each `for` gets the `id` of its own field |
| “Anotarme” is a `<div>` | `Tab` never gets there | `<button type="submit">` |
| `outline: none` with nothing in its place | With `Tab` you cannot see where the focus is | Remove the rule or add a marker |
| `width: 640px` | At 320 you have to scroll sideways | `max-width: 40rem` |

The program answered its question properly: all three `id` values are in some `for`. It did not ask whether it was the right `for`.

On counting them with another rule: you could look for `outline: none`, and that would report as a failure a sheet that replaces it with a clearly visible border. You could require an `<h1>`, and that would pass a page whose `<h1>` says “Welcome” and does not say what it is about. You could require a `<button>`, and that would pass one that sends nothing. For the swapped `for` values, the program would have to understand that “Nombre” and `correo` are not about the same thing. Adding rules is useful, and none of them replaces the test.

## 6. No help: the film club’s listings

| Proposal | Decision | Reason | Test |
| --- | --- | --- | --- |
| A | Accepted | A `class` does not change what the row is. The background gives no information: it only helps you follow the line | Without styles it makes just as much sense |
| B | Sent back | An `<h4>` after an `<h1>` says that two levels are missing. It was chosen for its size | Read the list of headings: it goes from 1 to 4 |
| C | Sent back | With the styles on, only the colour says that a showing is sold out | Look at it in greys, or ask yourself what red means with nobody there to explain it |
| D | Accepted | It changes the size; it is still a `<button>` | That `Tab` gets there and you can see it, and that it fits at 320: it has to be measured |

**How to get what they wanted.** B: leave the `<h2>` elements and make their letters smaller in the CSS. C: keep the column, or write “Sold out” next to the name of the film, and add the colour to it.

**The note.** It is true that A and B touch the HTML and that C and D do not. It does not follow that whatever touches the HTML changes the meaning, nor that a CSS change is harmless. What decides is what someone loses after the change, not which file it was made in.

**What you cannot know:** whether the grey in A leaves the text easy to read, whether the red in C can be told apart from black, and how D turns out on a phone. We have neither the colours nor the page. If you accepted A or D on condition of testing them, that is fine.
