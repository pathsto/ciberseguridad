---
original: 86ca4efb1272
---
# The place decides

Escaping is enough between two tags. In other places on the page the browser reads by other rules, and the same precaution lets things through. Here are three, all from the page of a repair.

## An attribute without quotes

An **attribute** is a piece of data that goes inside the tag. Here, `value` is what a field shows; `apellido` is surname:

```html
<input name="apellido" readonly value={{ reparacion.apellido }}>
```

If the surname is `De la Fuente`, what comes out is `value=De la Fuente`. Without quotes, the value ends at the first space: the field shows `De`, and the browser takes `la` and `Fuente` as two more attributes. It is correct data, and it looks wrong.

There are attributes that carry a program. `onfocus` runs it when somebody enters the field. This surname adds one:

```text
Rivas onfocus=document.title='cambiado'
```

It has no `<` or `>`. Jinja escapes the apostrophes, but when reading an attribute the browser undoes the change. The space is never escaped, and it is all that was needed.

**The fix is two things together:** the quotes, `value="{{ reparacion.apellido }}"`, and the escaping. The quotes make the space part of the value. The escaping stops a quote in the surname from closing them early.

## The address of a link

```html
<a href="{{ reparacion.foto }}">Ver la foto</a>
```

It has quotes and it is escaped. There is something else to look at. An address starts with a **scheme**, which says how to open it: `https:` requests a page; `mailto:` writes an email. The scheme `javascript:` requests no page: when somebody touches the link, the browser runs what follows.

```text
javascript:void(document.title = 'cambiado')
```

`void` keeps the browser from replacing the page with the result. There is no sign in that text that breaks the tag, so escaping does not change what it does.

**The fix is a list of allowed schemes**, an *allowlist*: only `https` and `http`. Python splits off the scheme; `direccion` is the address and `permitida`, allowed:

```python
from urllib.parse import urlsplit

permitida = urlsplit(direccion).scheme in {"https", "http"}
```

`scheme` returns the scheme in lower case, or an empty text if there is none. Forbidding `javascript:` looks like the same thing and is not: `JavaScript:` works too, browsers skip over a space in front, and there are other schemes. The list of what is allowed does not need to guess them.

This list does not say that the site is a good one. An `https` address can lead to a fake page.

## Data for JavaScript

The page leaves some data for its own program:

```html
<script>
const REPARACION = {{ datos | safe }};
</script>
```

`datos` is a text that Python built with `json.dumps`. **JSON** is a way of writing data that JavaScript understands. The text is well built, with its quotes. The problem is who reads first: before running anything, the browser looks for where the script ends, and it ends at the first `</script>`, even if it is inside quotes. A device with that name cuts the program off and opens another:

```text
</script><script>document.title = 'cambiado'</script>
```

Escaping as in HTML does not work either. Inside `<script>`, the browser does not turn `&lt;` into `<`: the program would receive a device called `Radio &amp; reloj`.

**The fix is `tojson`.** You give it the Python dictionary, not an already built text: `{{ datos | tojson }}`. It writes `<` as `\u003c`. The browser finds no `</script>`, and JavaScript reads `\u003c` as `<`. `tojson` already puts in the quotes: do not add more.

## To complete

Fictional case. A club shows profiles. People write their nickname (`apodo`), the address of their page (`sitio`) and a notice (`aviso`):

```html
<p title="{{ perfil.apodo }}">Perfil</p>
<a href="{{ perfil.sitio }}">Su página</a>
<script>const AVISO = {{ perfil.aviso | tojson }};</script>
```

- The first one is fine: it is an attribute that is only shown, with quotes and escaped.
- The third one is fine, because ____.
- The second one is missing ____, and the quotes do not replace it because ____.

Complete the three reasons before going on.

> **Source:** attributes with quotes, a different encoding for each context and the list of schemes, adapted from “Output Encoding” and “XSS Prevention Rules Summary” in [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The `javascript:` scheme and `void`, from [javascript: URLs](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. Attributes without quotes in Jinja, from [Security Considerations](https://flask.palletsprojects.com/en/stable/web-security/); `tojson`, from [Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/), both by Pallets; and `urlsplit`, from [urllib.parse](https://docs.python.org/3/library/urllib.parse.html), by Python Software Foundation: all three are link only. Taking care of `</script` inside a script, from the [HTML Standard](https://html.spec.whatwg.org/multipage/scripting.html#restrictions-for-contents-of-script-elements), by WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The cases are our own.
