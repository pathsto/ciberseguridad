---
original: 078286dad935
---
# What someone wrote is text

## Staying on the page

When a form is sent, it does something without anyone programming it: it sends the data to the address in its `action`, and the browser moves on to the page it gets in reply. That is its **default behaviour**. To add something to the open page you have to stop it:

```js
formulario.addEventListener("submit", function (evento) {
  evento.preventDefault();
  // Here, whatever has to be done.
});
```

When the browser calls the function, it passes it an object that describes what happened. Here it is called `evento` (event). Its `preventDefault()` cancels what the browser was going to do.

It is best to listen to the form’s `submit`, not to the button’s `click`. The browser checks the `required` fields first: if something is missing, it says so and the `submit` does not happen.

## Creating an element

Back to the community kitchen. The page has a form with the `id` `agregar` (add) and, inside it, a field with the `id` `cosa` (thing). This is how something is added to the list:

```js
const agregar = document.querySelector("#agregar");
const campo = document.querySelector("#cosa");

agregar.addEventListener("submit", function (evento) {
  evento.preventDefault();
  const nueva = document.createElement("li");
  nueva.dataset.comprado = "no";
  nueva.textContent = campo.value;
  compras.append(nueva);
  agregar.reset();
  mostrar();
});
```

1. **`document.createElement("li")`** creates an element, which is not anywhere yet.
2. **`campo.value`** is what the person typed or chose.
3. **`compras.append(nueva)`** puts it at the end of the list; `prepend` puts it at the beginning. `append` takes several elements at once, separated by commas.
4. **`agregar.reset()`** leaves the form as it was when the page opened.
5. **`mostrar()`** is called again, because now there is one more thing to count and perhaps to hide.

## `textContent` or `innerHTML`

There are two ways of putting content in an element, and they look very much alike:

- **`textContent`** inserts text. The signs `<` and `>` are just two more characters.
- **`innerHTML`** takes the string **as HTML**: the browser reads it, builds the elements it finds and puts them on the page.

With “Aceite” they give the same result. That is why a test with “Aceite” is no use for choosing between the two. With `Aceite <sin sal>` (“Oil <no salt>”), `textContent` shows `Aceite <sin sal>`. `innerHTML` shows “Aceite”: the browser thought that `<sin sal>` was a tag, did not know it and drew nothing.

Losing a piece of text is already an error. There is something worse: whoever types in that field gets to decide **which elements there are on your page**, and with HTML you can also slip in code, which would run in the browser of whoever is looking at it. That problem has a name, cross-site scripting or XSS, and MDN warns that `innerHTML` is a common way in. It is studied in depth in Web security. Here it is enough not to open that door:

**What another person wrote is inserted with `textContent`.** Also if it comes from a file or a database: what counts is who wrote it, not which way it arrived.

`textContent` does not check or clean the text. It shows it whole, as text. That is why there is no need to delete the signs, and deleting them would be changing what the person said.

And if one part has to be in bold? You create that element, `document.createElement("strong")`, and set its `textContent`. Your program decides the form; the text comes from whoever wrote it.

## The page helps, it does not decide

`required` and your program run in another person’s browser, and that person can change them or send data without using the page. They are good for responding quickly and pointing out something forgotten. Once there is a server, it will have to check everything again.

## You decide

You are going to add rows to the table of repairs. Before the check, think: which number does the new repair have to show in the “N.º” (No.) column? Who knows it?

## To take away

- JavaScript changes the open page, not the file. What nobody saved is lost on reloading.
- You hand the browser a function, without parentheses, for it to call when something happens.
- What a person wrote goes in with `textContent`.
- Hiding something does not take it off the page, and checking a value on the page does not replace checking it on the server.

> **Source:** the form example and `preventDefault()`, adapted from “Preventing default behavior” in [Introduction to events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events); when sending happens, from [`submit`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event); creating and placing elements, from [DOM scripting introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting); `textContent` compared with `innerHTML`, from [`textContent`](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent) and from “Security considerations” in [`innerHTML`](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML). All of them by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, a different case and our own examples.
