---
original: f847404c5764
---
# From the function to the page

## HTML with places to fill in

The function found the drill. The page is missing. The club’s pages are all the same, except for a few pieces of data, so the HTML is written only once, marking where each piece goes. That’s a **template**.

Flask looks for them in a folder called `templates`, next to the program. This is `templates/ficha.html`; *Se guarda en* means “kept at”:

```html
<!doctype html>
<html lang="es">
<title>{{ herramienta.nombre }}</title>
<h1>{{ herramienta.nombre }}</h1>
<p>Se guarda en: {{ herramienta.lugar }}</p>
</html>
```

Double braces, `{{ … }}`, mean “put this value here”. `herramienta.nombre` looks for `nombre` in the dictionary `herramienta`. The rest is ordinary HTML and goes through unchanged.

Where does `herramienta` come from? From this line of the function:

```python
return render_template("ficha.html", herramienta=herramienta)
```

To the left of the `=` goes the name the template uses; to the right, the value the function has. **The template only sees what it’s given.** If the template asks for a piece of data the dictionary doesn’t have, such as `{{ herramienta.lugr }}`, there’s no error: nothing appears in that place. If what’s missing is the whole of `herramienta`, the page does stop, with a 500: the code that says the server failed.

The program that fills in the templates is called **Jinja** and is installed along with Flask. For `GET /herramientas/18`, what goes out to the browser is this:

```html
<!doctype html>
<html lang="es">
<title>Taladro</title>
<h1>Taladro</h1>
<p>Se guarda en: Estante 2</p>
</html>
```

There isn’t a single brace left. The browser receives finished HTML and doesn’t know there was a template, a list or a Python program.

## Repeating a part

A list has one row per piece of data, and you don’t know how many. With `{% … %}` you give orders, which aren’t shown:

```html
<ul>
  {% for herramienta in herramientas %}
  <li>{{ herramienta.nombre }}</li>
  {% endfor %}
</ul>
```

Everything between `for` and `endfor` is repeated once for each element. In Python, indentation marks the end of the loop; here you have to write it, with `endfor`. Whatever has to appear only once, such as `<ul>`, goes outside.

## The code doesn’t come out by itself

If the function returns a page and nothing else, Flask answers **200**, whatever the text says. A function that doesn’t find the data and returns a page with the words “It isn’t here” sends a 200: for whoever reads it, it’s missing; for a program that looks at the code, all is well.

The one that knows the data is missing is the function, and it has to say so. The shortest way is `abort(404)`.

## To complete

Fictional case: a plant nursery. The data are in `PLANTAS`, a list of dictionaries with `codigo` (code), `nombre` (name) and `riego` (watering). Think about what goes in each `…` and why. The first reason is written.

```python
@app.get("/plantas/<…:codigo>")
def ver_planta(codigo):
    for planta in PLANTAS:
        if planta["codigo"] == codigo:
            return render_template("planta.html", planta=…)
    …
```

1. The first gap takes `int`, because the nursery’s codes are numbers and that way a word doesn’t reach the function.
2. The second takes … because the template …
3. The third takes … because, if nothing is written, …

A hint for the last one: a Python function that ends without `return` returns `None`. Flask can’t build a response from that and answers 500.

> **Source:** the `templates` folder, `render_template` and the 200 of a function that returns text, adapted from “Rendering Templates” and “About Responses”, in [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The braces, `for` and what happens with a name that doesn’t exist, from “Variables” and “For”, in [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/), by Jinja, also from Pallets and under [BSD-3-Clause](https://github.com/pallets/jinja/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. The HTML of the tool’s page is real output, from the lab’s test.
