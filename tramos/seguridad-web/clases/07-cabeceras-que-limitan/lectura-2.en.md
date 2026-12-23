---
original: 4208919c8be5
---
# Warn first, block later

## A policy that breaks your own

The policy in the previous reading does not tell “someone else’s” from “ours”. It tells “with nonce” from “without nonce”. The scripts the workshop has always had do not carry it, so the day you enforce it they stop working too.

That is why there is another header with the same directives:

```text
Content-Security-Policy-Report-Only: script-src 'nonce-kX3vT9qLw2ZbN8rYc5HfGg'; object-src 'none'; base-uri 'none'
```

**Report-Only** means it only warns. The browser compares everything just the same, **blocks nothing** and notes in the console what it would have blocked. The console is a tab in the developer tools, which many browsers open with F12.

The order of work is this:

1. Send the policy in report-only mode.
2. Go through **every** page and read the warnings.
3. Sort each warning: is the script ours or not?
4. Adapt ours. Leave the others alone: they are what you want to stop.
5. Repeat until there is no warning left for a script of our own.
6. Only then change the header’s name to `Content-Security-Policy`.

Until step 6 there is no protection at all. A policy forgotten in report-only looks a lot like one that works: it is in the response and it fills the console with messages.

In the console you see your own warnings. To collect other people’s, the policy can name an address that receives them, with `report-to`. We do not use it here.

## The three cases

A script of your own can be written in three ways, and they are not all adapted alike.

**A file.** Coming from our server is not enough: the policy asks for the nonce.

```html
<script nonce="{{ nonce() }}" src="/static/reparacion.js"></script>
```

The server fills in what is between `{{ }}` when it builds the page.

**A block written in the page.** It carries the nonce in the same tag:

```html
<script nonce="{{ nonce() }}">
  document.getElementById("paso").textContent = "Paso 1 de 3.";
</script>
```

**An attribute.** Here there is no `<script>` tag to put it in:

```html
<button id="imprimir" onclick="window.print()">Imprimir</button>
```

The code has to come out of the attribute and go into a script that does carry it:

```js
document.getElementById("imprimir").addEventListener("click", () => window.print());
```

`addEventListener` does the same as the attribute: when “click” happens, run this function.

You will find a fourth way on the internet: adding `'unsafe-inline'` to the policy. It allows all the code written in the page, ours and the comment’s. The warnings go quiet because there is no limit any more. If there is also a nonce, browsers ignore that word, and then it fixes nothing.

## The server: one nonce per response

The header and the page have to carry **the same** value, and each response a new one. In Flask, the tool the application is written with, `g` is a place to keep things for as long as a request lasts:

```python
def nonce():
    if "nonce" not in g:
        g.nonce = secrets.token_urlsafe(16)
    return ____
```

1. The first time someone asks for it, during a request, it makes it up and keeps it.
2. The next times it returns the one it kept. That is why the header and the page match.
3. With the next request, `g` starts empty.

Think about what goes in the gap, and what would happen if the function made up a value every time it is called.

> **Source:** report-only mode and its use before blocking, and moving attributes to `addEventListener`, adapted from “Policy Delivery” and “Refactoring inline code” in the [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a nonce counts for files and blocks but not for attributes, and what `'unsafe-inline'` does, from [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. The case and the program are our own.
