---
original: ac0f961b9bf7
---
# Data isn’t a tag

## The same text, read in two ways

At the club, someone adds a tool with this name: `Llave <i>Allen</i>`, an Allen key. They copied it from another page and it came with the signs. What should the tool’s page show?

What that person wrote is **a text**. For the browser, on the other hand, `<` starts a tag. If those signs arrive as they are, the browser doesn’t show `<i>`: it obeys it, and puts “Allen” in italics. One part of the data has become part of the page.

Nothing serious happens with italics. But tags also load images, build forms and run programs. If a piece of data can turn into a tag, whoever writes the data decides what other people’s page does. Web security covers that in depth. Here it’s enough that it doesn’t happen.

## Escaping: having the browser show it

HTML has a way of writing those signs as text. `&lt;` is shown as `<`, and `&gt;`, as `>`. Replacing them is called **escaping**.

Flask’s templates do it by themselves with each `{{ … }}`, if the file ends in `.html`. With the same data:

| | What arrives in the HTML | What the browser shows |
| --- | --- | --- |
| With the template | `Llave &lt;i&gt;Allen&lt;/i&gt;` | Llave &lt;i&gt;Allen&lt;/i&gt; |
| Joining texts | `Llave <i>Allen</i>` | Llave *Allen* |

The second row comes from a function that builds the page by adding texts together:

```python
return "<h1>" + herramienta["nombre"] + "</h1>"
```

Python adds and nothing more: it doesn’t know which of the three pieces the program wrote and which one a person wrote. The template does know, because the data came in through the braces.

Three things to keep clear:

- **The data doesn’t change.** In the Python list it still says `<i>`. Escaping happens when the page is built, which is where the sign has another meaning.
- **Seeing the signs on the screen is correct.** It’s what the person wrote. If they’re a nuisance, you correct the data.
- **It can be turned off.** In a template, `|safe` means “this is already trusted HTML, don’t escape it”. With data written by someone outside, it opens the problem again.

## Looking at what arrived, not at what you see

The screen shows the result, and two different pieces of HTML can look alike. To know what the server sent you have to look at the text that arrived. You can do it with a program that requests the page and prints it without interpreting it, or with the browser’s “View page source”.

Be careful with the element inspector in the developer tools: it shows what the browser understood after reading the HTML, not the characters that travelled.

## To decide without help

Fictional case: a radio station’s application shows its listeners’ messages. For each place, decide whether the text arrives escaped and what you’d look at to check it. The reading doesn’t solve it.

- The template `mensajes.html` has `<li>{{ mensaje.texto }}</li>`.
- Another function ends with `return f"<p>Gracias, {nombre}</p>"`.
- The template `aire.html` has `<p>{{ mensaje.texto|safe }}</p>`.

## To take away

- A route links a form of address and a method with a function. If any of that doesn’t match, the function doesn’t run.
- The 404 can be Flask’s, which didn’t find the route, or your function’s, which didn’t find the data.
- The template receives data and returns finished HTML. If the function returns a page and nothing else, the code is 200.
- What a person wrote goes in through `{{ … }}`, not by adding texts together. And you check it in the HTML that arrived.

> **Source:** what Flask escapes and when, `|safe` and the example of building the page in Python, adapted from “HTML Escaping” and “Rendering Templates”, in [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#html-escaping), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `&lt;` and the reserved characters, from [Character reference](https://developer.mozilla.org/en-US/docs/Glossary/Character_reference), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes in all of them: translation, summary and our own examples. What arrives in each case was checked in the lab’s test.
