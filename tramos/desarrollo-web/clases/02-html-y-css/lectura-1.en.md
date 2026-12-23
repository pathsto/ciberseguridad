---
original: c2fb07e2f626
---
# What each thing is

## Two pages that look the same

Fictional case, the one used throughout the stage. A housing cooperative keeps a list of the **repairs** its residents ask for: a dripping tap, a dead light bulb. Someone wrote the page title like this:

```html
<div class="grande">Repairs</div>
```

Someone else wrote it like this:

```html
<h1>Repairs</h1>
```

With a little work on their look, the two appear exactly the same. They are not the same. The first says “here is a block of text”. The second says “this is the main heading of the page”.

The browser uses that, and so do other programs. A **screen reader** is a program that reads the page aloud, for people who do not see it or cannot read it. Many can jump from one heading to the next, or show the list of all of them. With the `<div>`, there is nothing in that list.

That is the idea of the class: **HTML says what each thing is; CSS, how it looks.** You choose the element for what the thing is, not for the letter size it comes with.

## How it is written

```html
<a href="nuevo.html">Add a repair</a>
```

- `<a ...>` is the opening **tag** and `</a>`, the closing one. Together, with what is inside them, they form an **element**. `a` is a link.
- `href="nuevo.html"` is an **attribute**: a piece of data about the element, with its name and its value. This one says where the link goes.
- Some elements have no content and no closing tag, such as `<meta>`, `<link>` and `<input>`.

Tag and label are not the same thing. In this class, **label** is only the text that names a field in a form.

## The list, line by line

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
      <!-- The table goes here. -->
    </main>
  </body>
</html>
```

1. **`<!doctype html>`** says that the document is current HTML. **`lang="en"`** says which language it is in: it helps, for example, a screen reader pronounce it properly.
2. **`<head>`** holds data about the page, which is not shown in it. `charset="utf-8"` says how the letters are stored; without it, `ñ` and accented letters may come out wrong. `<title>` is the name shown on the tab. `<link>` asks for the style sheet. The `viewport` is explained in reading 3.
3. **`<body>`** is what you see. `<header>` is the introduction, `<nav>` gathers the links for moving around and **`<main>`**, what belongs to this page. There is only one.
4. **`<h1>`** is the main heading; it is best to have one. The ones inside are `<h2>`, then `<h3>`, without skipping levels.
5. **`<p>`** is a paragraph. What is between `<!--` and `-->` is a **comment**: the browser does not show it.

The spaces at the start of each line are for whoever reads the code. The browser does not need them.

## A real table

Every repair has the same data: number, what needs repairing, area and status. That is a table.

```html
<table>
  <caption>Repairs added, newest to oldest</caption>
  <thead>
    <tr><th scope="col">Repair</th><th scope="col">Status</th></tr>
  </thead>
  <tbody>
    <tr><td>Dead light bulb in the corridor</td><td>In progress</td></tr>
  </tbody>
</table>
```

- `<tr>` is a row (*table row*). `<td>` is a cell with a piece of data and `<th>`, a cell that is a **header**.
- `scope="col"` says that this header applies to its column. That way, a program knows that “In progress” is a status.
- `<caption>` is the title of the table. `<thead>` and `<tbody>` separate the headers from the data.

You could draw something similar with spaces and line breaks, and nobody except the person looking at it would know which piece of data belongs to which column.

> **Source:** choosing the element for what it means, and `header`, `nav` and `main`, adapted from “HTML for structuring content” in [Structuring documents](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents); what a screen reader does with headings and with `scope`, from [HTML: A good basis for accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML); a single `h1` and not skipping levels, from [Headings and paragraphs](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Headings_and_paragraphs). All three, by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, a different case and our own examples.
