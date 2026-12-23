---
original: bc56e29f9f91
---
# Three places where you can say no

## A registration that travels

Fictional case. A cultural centre signs people up for its workshops with a three-field form. The programs in this class keep their names in Spanish: `inscripciones` is registrations, `nombre` name, `taller` workshop and `lugares` places. The workshops are pottery (*Cerámica*), choir (*Coro*) and printmaking (*Grabado*):

```html
<form method="post" action="/inscripciones">
  <label for="nombre">Nombre</label>
  <input id="nombre" name="nombre" required maxlength="60">
  <label for="taller">Taller</label>
  <select id="taller" name="taller" required>
    <option value="">Elegí un taller</option>
    <option value="Cerámica">Cerámica</option>
    <option value="Coro">Coro</option>
    <option value="Grabado">Grabado</option>
  </select>
  <label for="lugares">Lugares</label>
  <input id="lugares" name="lugares" type="number" min="1" max="4" required>
  <button type="submit">Anotarme</button>
</form>
```

When you press the button, the browser builds an HTTP **request** with the `POST` method, the one used to send something the server has to process. The data go in the body:

```text
POST /inscripciones HTTP/1.1
Host: 127.0.0.1:8057
Content-Type: application/x-www-form-urlencoded

nombre=Nora&taller=Coro&lugares=2
```

Each field is a pair: the `name` in the HTML and what was filled in. That’s all that arrives. The `required` doesn’t travel, nor does `max="4"`, nor the list of workshops: those rules stayed on the page.

On the server, a program in Python with the **Flask** library receives the request. A line such as `@app.post("/inscripciones")`, above a function, means “when a `POST` arrives at this address, call this function”. Inside it, `request.form` is similar to a dictionary: `request.form.get("taller")` gives `"Coro"`.

## The browser helps

`required`, `maxlength`, `max` and the list are **client-side validation**: the browser applies the rules, before sending. They’re very useful. Someone who forgot the name finds out right away, without waiting for a response.

But they check what goes **through that page, in that browser**. The same `POST` can be built by a ten-line program, an old copy of the page left open since yesterday or a phone application. None of them reads today’s `max="4"`. MDN says it plainly: this validation isn’t enough as a security measure, because it’s easy to bypass, and you have to check on the server too.

Besides, the browser answers a smaller question than it seems. `required` asks that the field not be empty. Three spaces aren’t empty: they get through.

## The server decides

Everything that’s saved goes through the function that handles the `POST`, wherever it comes from. That’s why **the rule that counts is the one there**. The page can repeat it as a help; if it isn’t on the server, there’s no rule.

This holds even if nobody means any harm. The old copy of the page may offer a workshop that has already closed, and whoever fills it in did nothing odd.

## The database comes last

The table can have rules too:

```sql
CREATE TABLE inscripciones (
    id       INTEGER PRIMARY KEY,
    nombre   TEXT NOT NULL,
    taller   TEXT NOT NULL,
    lugares  INTEGER NOT NULL CHECK (lugares BETWEEN 1 AND 4)
);
```

If the server forgets a check, `NOT NULL` and `CHECK` stop some things. Not all: this table accepts the workshop “Buceo” (diving). And when it does stop something, it does it badly for whoever is on the other side. The program receives an error it wasn’t expecting and answers **500**, the code that says the server failed. The person sees “Internal Server Error”, doesn’t know what to correct and has lost what they typed.

## A worked case

This server saves whatever arrives, without checking anything. A program sends it four registrations that the page wouldn’t let anyone send:

| What it sends | Browser | Server | Database | Result |
| --- | --- | --- | --- | --- |
| `lugares=9` | It didn’t go through there | Doesn’t look | `CHECK` stops it | 500, no row |
| `taller=Buceo` | It didn’t go through there | Doesn’t look | Doesn’t have that rule | Saved |
| `nombre=` (empty) | It didn’t go through there | Doesn’t look | An empty text isn’t `NULL` | Saved |
| No `nombre` | It didn’t go through there | Doesn’t look | `NOT NULL` stops it | 500, no row |

The last two look alike and aren’t the same. In one, the field arrived with an empty text. In the other it didn’t arrive, `get` returned `None` and the database received it as `NULL`.

What’s missing is the column that settles all four: a server that looks. That’s what the next reading is about.

> **Source:** the body of a `POST`, adapted from “The POST method”, in [Sending form data](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data), and what the browser checks and why it isn’t enough, from the beginning of [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation), both by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). `request.form`, from “The Request Object”, in Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: summary, another case and our own examples. The four results in the table were checked in the lab’s test.
