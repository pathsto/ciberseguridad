---
original: 0f4f5722d086
---
# Solution: the filter and the new row

There are many correct programs. Compare what you see in each case, not the lines. The outputs come from the lab’s automated test, on Linux, with Chrome 158 and Firefox 161. We have not looked at it in Safari, in Edge or on a phone.

## 1. Reading the sources

1. `let`, `const` and `var`. With `const`: trying to do so gives an error.
2. `undefined`.
3. The name of the event, `"click"`, and the function that will be called.
4. When either of the two fields is empty. It prevents the form from being sent, so that a message can be shown.
5. A name made only of spaces or of numbers: the field is not empty.

## 2. The same program in two languages

| Python | JavaScript | What changed |
| --- | --- | --- |
| `macetas = [...]` | `const macetas = [...];` | `const` and the semicolon |
| `def contar(lista, buscado):` | `function contar(lista, buscado) {` | `function` and a brace |
| `total = 0` | `let total = 0;` | `let`, because it is going to change |
| `for estado in lista:` | `for (const estado of lista) {` | `of`, parentheses and a brace |
| `if estado == buscado:` | `if (estado === buscado) {` | `===`, parentheses and a brace |
| `total = total + 1` | `total = total + 1;` | The semicolon |
| `return total` | `return total;` | The semicolon |
| `print("Secas: " + str(...))` | `console.log("Secas: " + ...);` | `str` is not needed |

The lines without a partner are the closing braces. In Python, the indentation does that job.

```text
Secas: 2
```

That is what Python shows (`Secas`, dry). JavaScript, with the original and with each change (`cambio`), in Chrome:

```text
original: Secas: 2
cambio 1: Secas: 2
cambio 2: Secas: 0
cambio 3: Secas: 011
cambio 4: Uncaught TypeError: Assignment to constant variable.
```

1. **Nothing changes.** The `return` is still after the brace that closes the `for`. In Python, with that indentation it would be inside the loop: it would return on the first pass, with 0.
2. **`in` goes over the positions,** `"0"`, `"1"` and `"2"`. None of them is equal to `"seca"`. There is no error: there is a zero that looks like a result. In Python, `in` is the right one.
3. **`+` joins.** `"0"` and 1 give `"01"`, and then once more, `"011"`. In Python, `"0" + 1` stops with a `TypeError`.
4. **A single `=` assigns.** Since `estado` is a `const`, JavaScript stops. With `let` there would be no error, and it would count all three. In Python, `if estado = buscado:` never gets to run: it is a syntax error. The message changes in each browser.

Of the four, the dangerous ones are 2 and 3: they finish without trouble and give a wrong number.

## 3 and 4. The program

`arreglos.js`, complete:

```js
// 1. Buscar en la página lo que vamos a usar.
const filtro = document.querySelector("#filtro");
const filas = document.querySelector("#filas");
const aviso = document.querySelector("#aviso");

// 2. Armar el texto del aviso.
function resumen(visibles, total) {
  if (visibles === 0) {
    return "Ningún arreglo coincide.";
  } else if (visibles === 1) {
    return "Se ve 1 de " + total + ".";
  } else {
    return "Se ven " + visibles + " de " + total + ".";
  }
}

// 3. Dejar a la vista solo las filas del estado elegido.
function filtrar() {
  const elegido = filtro.value;
  let visibles = 0;
  for (const fila of filas.rows) {
    const coincide = elegido === "" || fila.dataset.estado === elegido;
    fila.hidden = !coincide;
    if (coincide) {
      visibles = visibles + 1;
    }
  }
  aviso.textContent = resumen(visibles, filas.rows.length);
}

filtro.addEventListener("change", filtrar);
filtrar();

// 4. Agregar una fila desde el formulario.
const formulario = document.querySelector("#carga");
const titulo = document.querySelector("#titulo");
const sector = document.querySelector("#sector");

function celda(texto) {
  const td = document.createElement("td");
  td.textContent = texto;
  return td;
}

formulario.addEventListener("submit", function (evento) {
  evento.preventDefault();
  const fila = document.createElement("tr");
  fila.dataset.estado = "nuevo";
  fila.append(celda("sin guardar"), celda(titulo.value), celda(sector.value), celda("Nuevo"));
  filas.prepend(fila);
  formulario.reset();
  titulo.focus();
  filtrar();
});
```

`titulo.focus()` leaves the cursor in the field, so that you can add another one without using the mouse. It was not asked for.

The error in the console at the start is the first gap: JavaScript looks for a variable called `____` and it does not exist. Since the program stops there, it does not get to listen to the filter either.

What was seen when using the page, in Chrome and in Firefox. In order: just opened, each option of the filter (with how many are in view, *a la vista*), after adding, after reloading, and after going to the form and coming back with the link:

```text
recién abierta: Se ven 3 de 3.
En curso: 2 a la vista. Se ven 2 de 3.
Cerrados: 1 a la vista. Se ve 1 de 3.
Nuevos: 0 a la vista. Ningún arreglo coincide.
Todos: 3 a la vista. Se ven 3 de 3.
después de agregar: 4 a la vista. Se ven 4 de 4.
después de recargar: 3 a la vista. Se ven 3 de 3.
después de ir al formulario y volver por el enlace: 3 a la vista. Se ven 3 de 3.
```

- **If you see nothing with “Todos”,** the case of `value=""` is missing: no row has an empty status.
- **If the rows do not come back,** `hidden` is set only when a row has to be hidden. You have to give it a value on every pass.
- **The hidden rows are in the inspector,** with the `hidden` attribute. They arrived with the page.

**The quick form, before programming it.** The browser goes off to `/arreglos`, which nobody answers, and shows an error. That is its default behaviour.

**With “Cerrados” chosen,** the new repair is added and is not seen: the notice changes to “Se ve 1 de 5.”. It is correct, and it can be confusing. Going back to “Todos” after adding is fine too, if the rows, the notice and the chosen option change together. What is wrong is for them to say different things.

**Why `sin guardar`.** The number has to come from whoever saves the repairs, because they are the only one who sees them all. If two people add one at the same time and each page makes up the 4, there are two repairs with the same number. Besides, a 4 would make people believe that it is already saved.

## 5. A repair called `<b>gotera</b>`

In Chrome and in Firefox (*se ve* is “you see”; *en negrita*, “in bold”):

```text
textContent, <b>gotera</b>: se ve <b>gotera</b>
textContent, Canilla <la del patio>: se ve Canilla <la del patio>
innerHTML, <b>gotera</b>: se ve gotera en negrita
innerHTML, Canilla <la del patio>: se ve Canilla
```

**You choose `textContent`.** A person wrote the title, and this way it looks just as they wrote it. With `innerHTML`, the first one changes its look and the second is missing half, without any warning. And whoever adds a repair would be deciding which elements there are on other people’s page.

“Timbre roto” is no use for deciding: it looks the same both ways.

**Why the row disappears.** The program added the row to the page that the browser had in memory. It did not change `arreglos.html` or tell anyone. On reloading, the browser reads that file again, and it still has three rows. For it to stay, it has to travel to a server that saves it.

The checker with this program. The lines cover, in order: loading without errors, each option of the filter, adding a row, the filter after adding, the empty title, the three titles with signs and no errors while the page was being used. `Todo bien.` means everything is fine:

```text
bien  arreglos.js carga sin errores
bien  Todos: 3 a la vista
bien  Todos: el aviso dice «Se ven 3 de 3.»
bien  En curso: 2 a la vista
bien  En curso: el aviso dice «Se ven 2 de 3.»
bien  Cerrados: 1 a la vista
bien  Cerrados: el aviso dice «Se ve 1 de 3.»
bien  Nuevos, sin coincidencias: 0 a la vista
bien  Nuevos, sin coincidencias: el aviso dice «Ningún arreglo coincide.»
bien  Todos, otra vez: 3 a la vista
bien  Todos, otra vez: el aviso dice «Se ven 3 de 3.»
bien  al agregar, la página no se va
bien  al agregar uno hay 4 filas
bien  la fila de arriba tiene 4 celdas
bien  la fila de arriba es la nueva: sin guardar, título, sector, Nuevo
bien  el campo del título queda vacío
bien  Todos, con la fila nueva: 4 a la vista
bien  Todos, con la fila nueva: el aviso dice «Se ven 4 de 4.»
bien  Nuevos, con la fila nueva: 1 a la vista
bien  Nuevos, con la fila nueva: el aviso dice «Se ve 1 de 4.»
bien  al agregar con el filtro puesto, lo que se ve coincide con lo elegido: 1 a la vista
bien  al agregar con el filtro puesto, lo que se ve coincide con lo elegido: el aviso dice «Se ve 1 de 5.»
bien  con el título vacío no agrega nada
bien  el título «<b>gotera</b>» se ve tal como se escribió
bien  el título «Canilla <la del patio>» se ve tal como se escribió
bien  el título «Luz & timbre: 2 < 3» se ve tal como se escribió
bien  ningún error mientras se usaba la página

Todo bien.
```

If it says `MIRÁ` (look), your program uses `innerHTML` somewhere. It is not a failure: with a fixed text, written by you, there is no problem. Check where what it receives comes from.

Everything coming out fine does not demonstrate that the page is comfortable to use, or that a server is going to accept what is entered.

## 6. No help: the radio station’s greetings

| Proposal | Decision | Reason | Case that shows it |
| --- | --- | --- | --- |
| A | It is accepted | The text is fixed and was written by the programmer. Nobody from outside decides anything | You see the sentence in bold, always the same |
| B | It is sent back | Other people say the name and the greeting, and they are read as HTML | With the greeting `Para Ana <la del kiosco>` (“For Ana <the one from the kiosk>”) you only see “Para Ana” |
| C | It is sent back | Assigning `textContent` to the row replaces everything it had inside: the three cells disappear and a single text is left | “Ana” and “Feliz cumple” (happy birthday) become “AnaFeliz cumpleNuevo (leído)” |
| D | It is accepted | It changes the text of one cell and does not touch the rest | The cell says “Leído” and the others are still there |

**How to get what they wanted.** B: create the row and the cells, and insert each value with `textContent`. C: do what D does, or add “ (leído)” in one cell only.

**The note.** It is true which proposal uses which. There are two conclusions that do not follow:

- That `innerHTML` is enough to send something back and `textContent` to accept it. What decides is who wrote the text and what is lost on inserting it. In A there is no risk; in C there is damage without `innerHTML`.
- That whoever presents in the evening will see which ones were read. D changes the page open in the studio. On another computer there are no marks and no greetings either.

If you sent A back because you would rather create the `<strong>`, that is fine as a preference or as a team rule. What does not hold up is saying that that text is dangerous.

If you sent D back because the mark is lost on reloading or does not reach the other computer, what you saw is true. It does not single out D: the same happens with all four, because the page sends nothing. D does what it says, marking one as read on the open page. What fails is the note’s promise.

**What you cannot know:** how the program picks the row or the cell in C and in D, whether the page is reloaded at some point in the day, and whether anyone needs to keep the greetings. That last one changes everything: today, when the tab is closed, they are lost.
