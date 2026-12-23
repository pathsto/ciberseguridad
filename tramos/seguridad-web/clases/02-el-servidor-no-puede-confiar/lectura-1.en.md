---
original: 788952ddab0d
---
# What the screen takes for granted

## A form that looks closed

Fictional case, the same one throughout the class. A workshop repairs phones. Each client enters their repair on this page (shortened):

```html
<form method="post" action="/reparaciones">
  <select name="tipo" required>
    <option value="pantalla">pantalla</option>
    <option value="bateria">bateria</option>
    <option value="revision">revision</option>
  </select>
  <input name="titulo" required maxlength="80">
  <input type="date" name="fecha" required min="2027-03-10" max="2027-06-08">
  <input type="hidden" name="costo" value="45000">
  <button>Cargar</button>
</form>
```

Each `name` is the name of a piece of data that will be sent. The rest are limits:

- **`<select>`** offers three types and no more. (`pantalla` is a screen, `bateria` a battery and `revision` a check-up.)
- **`required`** does not let you send the field empty. **`maxlength`** cuts what you type at 80 characters.
- **`min`** and **`max`** do not let you send a date from another period.
- **`type="hidden"`** is a hidden field: it travels with the others and the page does not show it.

Whoever uses the page cannot pick a fourth type or see the cost. It looks closed.

## What the server receives

When someone clicks “Cargar” (submit), the browser builds an HTTP request. This one is shortened too:

```text
POST /reparaciones HTTP/1.1
Host: 127.0.0.1:8018
Content-Type: application/x-www-form-urlencoded

tipo=bateria&titulo=No+carga&apellido=Rivas&fecha=2027-03-15&costo=30000
```

That is all that arrives: names and texts. **The form does not arrive.** The server does not know whether there was a list of three options, whether the date had a minimum or whether the cost was hidden. It does not know whether there was a page at all.

The limits are applied by the browser, on the machine of the person using the page. That person can change the HTML with their browser’s tools, which also show them the hidden field. And any program that can send a `POST` reaches the same route without opening the page.

It does not take bad intentions. Someone left the page open since yesterday and the workshop changed its costs. An agent enters the repair for its owner and builds the request on its own. An old version of the phone app sends a type that no longer exists.

**So the screen helps and the server decides.** The page’s limits are useful for warning straight away, without waiting for a response. They are not removed. But each one has to be repeated on the server.

## Two questions for each piece of data

1. **Does it have the form it should have?** `mañana` (tomorrow) is not a date. That is **syntax**.
2. **Does it make sense for what is going to be done?** `2019-01-05` is a perfect date, and it is no use for bringing in a phone. That is **semantics**.

The rules come out of those two questions:

| What arrives | What is checked |
| --- | --- |
| An option from a list | That it is exactly one of the allowed ones |
| A number or a date | That it can be read as such, and that it is between a minimum and a maximum |
| A text | That it is not missing and does not exceed a length |

The list of what is allowed is called an **allowlist**. It says what gets in, and everything else stays out without being named. The opposite, writing down what is forbidden, forces you to guess everything someone could send.

## A piece of data you should not ask for

The cost is different. Checking that it is a positive number is not enough: `1` is one, and a battery costs 30000.

The server **already knows** how much each type costs. If it takes the cost from the request, it lets the person paying choose it. If it looks it up in its own table, there is nothing to check. The question that comes before any rule is: does the other person have to tell me this, or do I know it?

## A worked case

In the workshop you can also leave comments. This route is well made. In Flask, the tool the application is written with, `request.form` holds the data that arrived:

```python
texto = request.form.get("texto", "").replace("\r\n", "\n").strip()
if not texto or len(texto) > 500:
    return pagina(reparacion, "El comentario lleva entre 1 y 500 caracteres."), 400
```

1. **`.get("texto", "")`** asks for the data and, if it did not arrive, uses an empty text. Missing and empty end the same way.
2. **`.replace(...)`** counts each line break as a single character. The browser sends two.
3. **`.strip()`** removes the spaces at both ends. A comment made of five spaces ends up empty.
4. **`if`** checks both rules: that there is something and that it does not exceed the length.
5. **`return ..., 400`** ends there. Code 400 says that the request cannot be accepted as it came. The part that saves is further down and never runs. The message says that a comment takes between 1 and 500 characters.

The page also has `required` and `maxlength="500"`. The server checks it anyway.

> **Source:** the difference between syntax and semantics, the table of rules and the preference for an allowlist, adapted from “Input Validation Strategies” in [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation and our own examples. That browser validation can be bypassed, from [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation), and that a hidden field can be seen and edited, from [`<input type="hidden">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/hidden), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary. The case and the code are our own.
