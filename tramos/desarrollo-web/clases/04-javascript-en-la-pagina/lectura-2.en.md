---
original: 8b84f2b4ecd0
---
# The page responds

## The file and what you see

With the HTML it receives, the browser builds a tree of elements in memory: the table, inside it the rows, inside them the cells. That tree is called the **DOM** (*Document Object Model*) and it is what you see on the screen.

JavaScript changes the tree. **It does not change the file** the tree came from. They are two different things, and from that difference comes the most important idea of the class: what a program changes on the page holds in that tab, for as long as it stays open. On reloading, the browser reads the file again and builds the tree afresh.

For a change to stay, someone has to save it. A server does that, and there is none yet.

## A solved case

Fictional case. A community kitchen has the list of what has to be bought. When you tick a box, what has already been bought is hidden. `compras` is purchases, `comprado` is bought (`si` or `no`), `ocultar` is hide and `quedan` is what is left.

```html
<label for="ocultar">Ocultar lo comprado</label>
<input id="ocultar" type="checkbox">
<ul id="compras">
  <li data-comprado="si">Harina</li>
  <li data-comprado="no">Aceite</li>
</ul>
<p id="quedan"></p>
```

`data-comprado` is a **data attribute**: one we made up, with `data-` in front, so that the program knows something about that element. The list has flour (*harina*) and oil (*aceite*).

```js
const ocultar = document.querySelector("#ocultar");
const compras = document.querySelector("#compras");
const quedan = document.querySelector("#quedan");

function mostrar() {
  let pendientes = 0;
  for (const cosa of compras.children) {
    const comprada = cosa.dataset.comprado === "si";
    cosa.hidden = ocultar.checked && comprada;
    if (!comprada) {
      pendientes = pendientes + 1;
    }
  }
  quedan.textContent = "Falta comprar: " + pendientes;
}

ocultar.addEventListener("change", mostrar);
mostrar();
```

1. **`document.querySelector("#ocultar")`** looks on the page for the element with that `id`. The `#` is the same one as in CSS. If it does not find it, it gives `null`, which means “nothing”.
2. **`compras.children`** are the elements it has inside. In a table, `.rows` gives the rows, and in a row, `.cells` gives the cells.
3. **`cosa.dataset.comprado`** reads the attribute `data-comprado`. It always gives a string.
4. **`cosa.hidden`** hides the element if it is `true` and shows it if it is `false`. You have to give it a value on every pass, also for the ones that are shown: otherwise, what was hidden stays hidden.
5. **`quedan.textContent`** is the text of the element. Assigning another one replaces what was there.

## Listening

The program cannot sit there waiting. Instead, it leaves the browser an instruction: “when this happens, call this function”. The thing that happens is an **event**.

```js
ocultar.addEventListener("change", mostrar);
```

- `"change"` is the name of the event: the value changed. With a `<select>`, it happens when someone chooses another option. A click on a button is `"click"` and sending a form, `"submit"`.
- `mostrar` (show) goes **without parentheses**. That hands over the function, for the browser to call. `mostrar()` calls it at that moment, just once, and hands the browser what it returned, which is nothing.

If the name of the event is misspelt, there is no error. The browser is left waiting for something that never happens, and the page does not respond.

The last line, `mostrar()`, does take parentheses: it runs once on opening, so that the notice and the list match the box from the start. Firefox, for example, may remember whether a box was ticked before reloading.

## Hiding is not removing

An element with `hidden` is not drawn, and it is still on the page. With the browser’s tools, under “Inspector” or “Elements”, anyone can read it. For keeping the flour out of the way, it is enough. For someone **not to be able to see** a piece of data, it is not: that data must not reach their browser.

## To complete

This version shows only the things in the category (*rubro*) chosen in a `<select>` with the `id` `rubro`. Each `<li>` has its `data-rubro`. Before you go on, write what goes in each gap and what you would see if it were missing.

```js
for (const cosa of compras.children) {
  cosa.hidden = cosa.____.rubro !== rubro.____;
}
```

Then think: what do you see if someone chooses an “All” option, with `value=""`? What would you have to add?

> **Source:** events, `addEventListener()` and why the function goes in without being called, adapted from [Introduction to events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events); the tree and `querySelector`, from [DOM scripting introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting); `dataset`, from [Use data attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Use_data_attributes); `hidden`, from [its page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden); `change`, from [its own](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/change_event); Firefox remembering the box, from [`<input type="checkbox">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/checkbox). All of them by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, a different case and our own examples.
