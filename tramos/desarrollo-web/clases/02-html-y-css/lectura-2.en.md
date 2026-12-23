---
original: 6340b22e74d7
---
# A field has a name and the keyboard gets there

## A field with its label

The second page adds a new repair. This is the first field:

```html
<label for="titulo">What needs repairing</label>
<input id="titulo" name="titulo" type="text" required>
```

There are three names that look like the same thing and do different things:

- **`id="titulo"`** identifies that element on the page. It cannot be repeated.
- **`for="titulo"`** ties the label to the element that has that `id`. The two values have to be equal, letter by letter.
- **`name="titulo"`** is the name this piece of data travels to the server with. A field without a `name` is not sent.

(`titulo` is Spanish for title. The application’s data keeps its Spanish names throughout the stage.)

Tying `for` to `id` gives you two things. Clicking the text of the label activates the field, so there is more room to click. And a screen reader says the name of the field when you reach it.

Having a text **next to** a field does not tie them together. It looks fine and neither of the two things happens.

`placeholder="What needs repairing"` is not a label either. It is a grey hint that disappears as you type: halfway through the form you no longer know what each field asked for.

You can also put the field **inside** the label, without `for`. That is valid. MDN recommends using `for`, because not all assistive programs understand the other form. In this class we use `for`.

## The whole form

```html
<form method="post" action="/arreglos">
  <!-- The fields go here. -->
  <button type="submit">Save</button>
</form>
```

- `<form>` groups the fields. `method` and `action` say with which HTTP method and to which address they are sent. There is no server to receive them yet: in this class, the button does not save anything.
- `<select>` offers a list to choose from, with one `<option>` per option. `<textarea>` is a text of several lines and is closed with `</textarea>`.
- `required` makes the browser warn you if the field was left empty. It helps the person filling in the form; it is not a check: a server can also receive data that did not go through this page.

## Using the page without a mouse

Some people cannot use a mouse, and some have a broken one or would rather not use it. With the keyboard:

- `Tab` moves to the next element that can be used and `Shift` + `Tab`, to the previous one.
- `Enter` opens a link. `Enter` or the space bar activates a button.
- The arrow keys choose in a `<select>`.

The element that will receive what you type has the **focus**. The browser marks it, nearly always with a border.

Links with `href`, fields and `<button>` elements receive the focus on their own, in the order in which they are written in the HTML. A `<div>` does not. That is why this button looks perfect and, with the keyboard, does not exist:

```html
<div class="boton">Save</div>
```

On a Mac, a setting may make `Tab` skip links or buttons. In Safari, try `Option` + `Tab`. That comes from the browser, not from your page.

## To complete: the area

This field offers a list of areas (*sector*, in the application’s data). Copy it and fill in the four gaps, `____`, before going on. You will use it in the practice.

```html
<label ____="sector">Area</label>
<select ____="sector" ____="sector">
  <option>Courtyard</option>
  <option>Stairs</option>
</____>
```

For each gap, write down what would stop working if it were missing.

> **Source:** what you gain by tying the label and the two ways of doing it, from “Usage notes” in [`<label>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label); `name`, `method` and `action`, from [Your first form](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Your_first_form); the order of the focus and which elements receive it, from [Keyboard accessible](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Keyboard). All three, by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, a different case and our own examples. The `Tab` setting on a Mac, from [Safari’s keyboard shortcuts](https://support.apple.com/guide/safari/keyboard-shortcuts-and-gestures-cpsh003/mac), by Apple; link only.
