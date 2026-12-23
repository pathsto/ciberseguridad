---
original: 359cfe33d030
---
# What the browser adds, and what fixes nothing

## A comment that arrives later

The comments do not come in the page. Once it is open, a program requests them, receives a list in JSON and adds a line for each one. `renglon` is the line, and `comentario` has a name (`nombre`) and a text (`texto`):

```js
renglon.innerHTML = comentario.nombre + ": " + comentario.texto;
```

The server did its part well: it sent data and said that it is JSON. The flaw is in this line. **`innerHTML` reads the text as HTML** and builds whatever tags it finds.

The variant with `<script>` does nothing here: a script added with `innerHTML` does not run. But there are other tags. This is an image that does not exist, with a program for when it cannot be loaded:

```html
<img src=x onerror="document.title = 'cambiado'">
```

**That one variant does not work in a place does not mean the place is safe.** It means that a different one is needed there.

**The fix is `textContent`**, which puts text in as text and does not look for tags. There is no need to escape beforehand. If the server sent `&lt;`, the person would read `&lt;`.

## The agent’s summary

The workshop has an agent that summarizes the repairs in view. It reads the titles and the comments, and writes a paragraph. The page showed it with `| safe`, because “our agent writes it”.

An agent can repeat what it read, and what it read was written by Ana. Its summary is someone else’s text, just like the title. Asking it in its instructions not to write HTML does not guarantee it. The output is chosen by the place where it lands, as with any other.

## Deleting “script” does not fix the cause

A common idea is to clean the text on receiving it: delete `<script` and that is that. It fails on three sides:

- What does not carry that word gets through whole. Three of the class’s five variants do not use it.
- Deleting can **build** what you wanted to remove, when what is left on either side joins up.
- It ruins good texts. “I don’t understand where `<script` goes” is a reasonable question in a programming forum.

The cause is not a word. It is that a text ended up in a place where it is read as something else.

There is also a header, *Content Security Policy*, that tells the browser which programs it may run. It is a second barrier: it limits the harm if something slipped through, and does not correct the output. The practice’s copy does not use it for scripts, so that the flaws can be seen.

If you ever have to show formatting that another person wrote, such as bold text and lists, escaping is no use: the signs would be read and not the formatting. There you use a tool that cleans HTML, maintained by others, such as DOMPurify. It is not needed in this class: all the texts are shown as text.

## What each test sees

Flask’s **test client** is a Python object that makes requests to your application and gives you the response, without opening a port or a browser.

| | Flask’s test client | Browser |
| --- | --- | --- |
| What it receives | The HTML that leaves the server | The same |
| What it does with it | Nothing: it is a text you can check | It reads it, builds the page and runs |
| It is good for | Checking quotes, escaping, links and `tojson` | Seeing whether something runs, and everything a script adds |

A test with the client cannot see what happens with `innerHTML`. And looking at the browser once gives no warning if the flaw comes back tomorrow. You use both.

It is best for the test to compare **that what was written is what is seen**, and not that a word is missing. A page that shows an empty title does not have `<script` either.

## The five places

| Where it lands | What the browser reads there | What goes there |
| --- | --- | --- |
| Between tags | HTML | Escaping |
| In an ordinary attribute | HTML, up to the quote or the space | Quotes and escaping |
| In the address of a link | A scheme as well | List of schemes, quotes and escaping |
| In a `<script>` | JavaScript, up to `</script>` | `tojson` |
| Added by a script | Whatever the function says | `textContent` |

## You decide

The workshop wants the nickname of whoever comments to appear also as help when the mouse passes over, in a `title` attribute, and inside the message that `pagina.js` builds. Before the check, think about what goes in each place and which test would show it.

## To take away

- XSS runs in the reader’s browser, with what that person can do.
- The output is chosen by the place where the text lands, and it is applied on showing.
- What an agent writes is someone else’s text.
- That one variant does not work does not prove that the place is safe. Nor does deleting words.

> **Source:** `textContent` as a safe destination, cleaning HTML only when formatting is needed and the content policy as a second layer, adapted from “Safe Sinks”, “HTML Sanitization” and “Other Controls” in [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), by OWASP; treating a model’s output according to the place where it is used, from [LLM10:2026 Improper Output Handling](https://genai.owasp.org/llm2026/llm102026-improper-output-handling/), by OWASP, both under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That `innerHTML` does not run `<script>` and does run other forms, from [Element: innerHTML property](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML), and the comparison with [textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. What the test client does, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), by Pallets; link only.
