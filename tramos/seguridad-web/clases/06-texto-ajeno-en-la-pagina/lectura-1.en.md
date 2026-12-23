---
original: 34fb1b55822a
---
# Text that is read as a page

## Two people on the same page

Fictional case, the same one for the whole class. A workshop repairs devices. Ana, a client, loads her repair and gives it a title. Carla, who coordinates the workshop, opens the page to hand out the work.

Ana wrote `Cambiar <b>vidrio</b>` (change the glass). Carla sees “Cambiar **vidrio**”, with one word in bold. Nobody programmed that. Where did it come from?

The server built this line and sent it:

```html
<h1>Cambiar <b>vidrio</b></h1>
```

The browser receives a single piece of text. It does not know that the workshop put in `<h1>` and that Ana put in `<b>`. It reads both as **tags**, which is how the parts of a page are written in HTML.

## From bold to code

Among HTML’s tags there is one, `<script>`, that carries a program. The browser runs it as soon as it reads it. If Ana’s title brings that tag and the page pastes it in as it came, the program runs.

That is **cross-site scripting**, or **XSS**: someone else’s text that the page includes in a way that makes the browser run it. **Someone else’s text** is everything your application did not write: what arrives from a form, from another application or from an agent.

The program runs **in the browser of whoever is looking**, inside that page. It can read what the page shows Carla and send requests with Carla’s session, and Carla sees every repair. Ana, with her own account, cannot. That is why the harm is not measured by what whoever wrote it can do, but by what whoever reads it can do.

Nothing harmful is needed to test it. Throughout the class we use a text that tries to change the title of the page, the one seen on the tab, to “cambiado” (changed):

```html
<script>document.title = 'cambiado'</script>
```

`document.title` is that title, seen from JavaScript, the language of a page’s programs. If the tab says “cambiado”, someone else’s text ran. It is a signal and nothing more.

## Escaping

We want Carla to read what Ana wrote, signs included. For that, each sign that HTML uses for itself is written another way:

| Sign | It is written |
| --- | --- |
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&#34;` or `&quot;` |
| `'` | `&#39;` |

Making that change is **escaping**. The line ends up like this:

```html
<h1>Cambiar &lt;b&gt;vidrio&lt;/b&gt;</h1>
```

The browser reads `&lt;`, shows `<` and opens no tag. Carla sees `Cambiar <b>vidrio</b>`, letter by letter. Nothing was deleted.

## A solved case

The application is made with Flask, which builds its pages with **Jinja**. A Jinja template is HTML with gaps: what goes between `{{ }}` is replaced with a value. `reparacion` is the repair and `titulo`, its title.

```html
<h1>{{ reparacion.titulo | safe }}</h1>
```

1. **Whose text is it?** Ana’s. It is someone else’s.
2. **Where does it land?** Between two tags, `<h1>` and `</h1>`.
3. **What comes out today?** The same thing Ana wrote. In Flask, Jinja escapes every value on its own in templates that end in `.html`. But `| safe` tells it “this is already safe HTML, leave it alone”. Whoever put it there wanted to keep some bold text of the workshop’s, and since then everything gets through.
4. **What goes there?** Take it out. With `{{ reparacion.titulo }}`, Jinja escapes again.

## On showing, not on saving

What if it were escaped just once, on saving? The database would hold `Cambiar &lt;b&gt;vidrio&lt;/b&gt;`. The template would escape it again, and Carla would read `&lt;b&gt;` on the screen. Besides, the same title may go to a page, to an email or to a file, and each place has its own signs.

That is why what the person wrote is what gets saved, and it is escaped **just before it is shown**, which is when you know where it is going to land.

> **Source:** what XSS is, what untrusted data is and the table of signs, adapted from “XSS Defense Philosophy” and “Output Encoding” in [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), by OWASP, and applying the output just before delivering it, from [Codificar y Escapar Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/04-encode-escape-data/), by OWASP, in Spanish, both under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). What code running in a page can do, from [Cross-site scripting (XSS)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. What Flask escapes and what `safe` does, from [Templates](https://flask.palletsprojects.com/en/stable/templating/), by Pallets; link only. The case is our own.
