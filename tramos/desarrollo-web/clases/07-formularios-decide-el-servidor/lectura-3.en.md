---
original: c56cc65eb685
---
# Answering: yes, or what to correct

What was missing in the library in the second reading: `("2", "3", "4", "5", "6", "7", "8")`, because what arrives is text, and `len(datos["motivo"]) > 100`, with no need to ask whether it’s empty, because an empty text has length 0 and is accepted.

## The route stays short

With the rules in their function, the route only chooses between two answers:

```python
@app.post("/inscripciones")
def anotar():
    datos = limpiar(request.form)
    errores = revisar(datos)
    if errores:
        return render_template("nueva.html", datos=datos, errores=errores), 422
    guardar(datos)
    return redirect("/inscripciones", code=303)
```

`render_template` completes a template: HTML with marked places, `{{ … }}`, where the data go. `errores` is errors, and `guardar`, save. The order matters: **nothing is saved before checking**, and if there are errors the function ends there.

## If something doesn’t meet a rule: 422 and the form again

`, 422` chooses the response’s code. Without it, Flask answers 200, “it went well”, even if the page says the opposite. A person reads the text; a program looks at the code.

Codes that start with 4 say the problem is in what was sent, and with 5, in the server. **422** (*Unprocessable Content*) says something more precise: the request was read fine, but what it asks for can’t be done like that. **It’s this application’s choice.** Others answer 400, and that’s correct too. What isn’t a good idea is using one on one page and the other on the next.

The page that comes back is the same form, with two more things:

```html
<label for="nombre">Nombre</label>
<input id="nombre" name="nombre" required maxlength="60" value="{{ datos.nombre }}"
  {% if errores.nombre %}aria-invalid="true" aria-describedby="error-nombre"{% endif %}>
{% if errores.nombre %}<strong id="error-nombre">{{ errores.nombre }}</strong>{% endif %}
```

- **What was typed comes back.** `value` is what the field shows when it opens. Without it, someone who got one field wrong types all three again.
- **The reason goes next to the field.** `{% if … %}` shows that part only if there’s an error. `aria-invalid` and `aria-describedby` say the same to a screen reader: this field has a problem, and the reason is in the element with that `id`.

Each kind of field keeps its value in a different place. In `<textarea>` it goes **between** the tags: `<textarea>{{ datos.nota }}</textarea>`, with no extra spaces or line breaks, because they’d be seen too. In `<select>` you mark the option with `selected`.

What comes back to the page was typed by someone else. Inside `{{ … }}`, the template escapes it: a `<` arrives as `&lt;` and is seen as text.

## If it meets them: 303

You could answer 200 with a page that says “Done”. The problem appears on reloading. The browser repeats the last request, and the last one was the `POST`: it may show a warning first, but if you accept it there’s another registration.

**303** (*See Other*) doesn’t bring the page: it brings an address, in the `Location` header, and means “that’s done; now request this with `GET`”. The browser does it on its own. The last thing it requested becomes a `GET`, and reloading repeats that, which saves nothing:

```text
"POST /inscripciones HTTP/1.1" 303 -
"GET /inscripciones HTTP/1.1" 200 -
"GET /inscripciones HTTP/1.1" 200 -
```

The third line is the reload. In this class’s version of Flask, `redirect` answers 302 unless you tell it otherwise; `code=303` says beyond doubt that what follows is a `GET`.

The 303 prevents **that** duplicate and no others. If someone goes back and presses the button again, those are two `POST`s and two rows are left: the server doesn’t know they meant the same thing.

## You decide

Fictional case. A club lends out its courts (*canchas*), by time slot (*turno*). This route works “nearly always”:

```python
@app.post("/turnos")
def pedir_turno():
    datos = limpiar(request.form)
    guardar(datos)
    errores = revisar(datos)
    if errores:
        return redirect("/turnos/nuevo", code=303)
    return render_template("listo.html")
```

There are three problems. Look for them before the check: what ends up saved, what someone who made a mistake sees and what happens on reloading “Listo” (done).

## To take away

- Names and values arrive with the request, not the page’s rules. The rule that counts is on the server.
- Write what’s accepted. Check the same thing you’re going to save, and gather all the errors.
- If it doesn’t meet a rule: no row, a code that says so, the reason next to the field and what was typed in its place.
- If it does: it’s saved once and a 303 leads to a page that can be reloaded.

> **Source:** the 303 after a `POST` and what happens on reloading, adapted from “Temporary responses to unsafe requests”, in [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections); the 422, from [422 Unprocessable Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422), and `aria-invalid`, from [aria-invalid](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid), all three by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). `redirect`, from “Redirects and Errors”, in Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. The code was run in the lab’s test; the three log lines came up in the practice’s test, and here the address is different.
