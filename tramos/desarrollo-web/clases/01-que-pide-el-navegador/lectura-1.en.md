---
original: 68eb6af22bb5
---
# A page is several requests

## What arrives first isn’t enough

Fictional case. A neighbourhood library has a page with a title, a photo of its front and a link to its opening hours. When you open it, it looks like a single thing, but it doesn’t travel in one piece.

Two sentences to recall how you talk to a server. An HTTP **request** starts with a method and a path, such as `GET /horarios.html`; `GET` means “bring me this”. The **response** starts with a code, such as 200 if it went well or 404 if there’s nothing at that path, and it usually brings some content.

The browser first asks for the **HTML**: a text file that says what’s on the page and names the other files it needs. It reads it, finds those names and makes one request for each file. At the end it puts everything together. The page is that result: it doesn’t exist as a single file.

## A worked case

This is the library’s HTML, without a few lines that don’t name other files:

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

You don’t need to know HTML to follow it. What goes between `<` and `>` is a **tag**, and it can carry data inside in the form `name="value"`. Look for which tags name a file, and what for:

| Tag | Names | Needed to show this page? |
| --- | --- | --- |
| `<link rel="stylesheet" href="…">` | The **style sheet** (CSS): colours, fonts, margins | Yes: it’s requested |
| `<img src="…">` | An image | Yes: it’s requested |
| `<a href="…">` | Another page, which you reach with a click | No: it’s requested if someone follows it |

One is missing because the library doesn’t use it: `<script src="…">` names a **script**, a JavaScript program that runs in the browser. It’s requested too.

`title`, `h1` and `p` hold text that already came in the HTML, so they produce no request.

**Prediction:** three requests. The HTML, `biblioteca.css` and `frente.svg`. Not `horarios.html`.

**Check.** The server writes one line for each request it handles. That’s its **log**:

```text
127.0.0.1 - - [23/Dec/2026 21:42:39] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /biblioteca.css HTTP/1.1" 200 -
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /frente.svg HTTP/1.1" 200 -
```

Each line says who asked, when, what they asked for and which code the answer had. `127.0.0.1` is the machine itself. It matches the prediction: all three are there and `horarios.html` doesn’t appear.

## Three details for reading the log properly

- **`GET /` is the page.** When you type the address without a file name, the browser asks for `/`. For `/`, this server delivers `index.html`.
- **Short addresses get completed.** The HTML says `frente.svg` and the request says `/frente.svg`: the browser builds the address from the page it’s on.
- **The order tells you something.** On a first visit, the HTML always goes ahead: until it has read it, the browser doesn’t know there’s a photo. The order of the others can change from one time to the next.

We removed two lines from the log above that don’t come from any of the library’s files. The next reading explains where they come from.

> **Source:** how the browser puts a page together, adapted from “Components of HTTP-based systems”, in [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); changes: summary, table and example of our own. The case is our own. The log is real output from this class’s lab: its example page, opened with Chrome 158 without a window and served by Python 3.12.3.
