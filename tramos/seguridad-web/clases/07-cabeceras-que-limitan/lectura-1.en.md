---
original: d69067952b12
---
# A second barrier

## The comment that changed the page

Fictional case, the same one throughout the class. In the repair workshop, each client can leave comments on their repair. Someone wrote this one:

```html
Hola <script>document.title += " A"</script>
```

Whoever opened that page saw “Hola” (hello). And the tab title said “Reparación 1 A” (Repair 1 A).

The server pasted the comment into the page just as it arrived. The browser does not receive “page” on one side and “comment” on the other: it receives a single text. It read `<script>` as one of the page’s tags and ran what was inside. That is **cross-site scripting**, or **XSS**: someone else’s text that ends up running as if it were part of the application. Here it adds a letter to the title. It could have done the same as the workshop’s scripts, with the account of whoever is looking.

The **cause** is on the server, which pasted a text without converting it. So is the fix: writing `&lt;` instead of `<`, so that the browser shows it and does not read it as a tag. It is called **escaping**, and it is the first thing to do.

But an application has many pages, and forgetting in one place is enough. That is why a second barrier is worth having.

## Telling the browser what it may run

An HTTP response brings **headers** before the page: lines with a name and a value. Some of them set limits on the browser. The most important one for XSS is `Content-Security-Policy`, or **CSP**: a policy that says what that page may load and run.

```text
Content-Security-Policy: script-src 'nonce-kX3vT9qLw2ZbN8rYc5HfGg'; object-src 'none'; base-uri 'none'
```

These are three **directives**, separated by semicolons:

- **`script-src`** says which scripts may run. Here, only those that carry that nonce.
- **`object-src 'none'`** does not allow content to be embedded with `<object>` or `<embed>`.
- **`base-uri 'none'`** does not let a `<base>` tag change the place the page’s files are loaded from.

A policy like this, which chooses scripts one by one, is called a **strict CSP**. The alternative is a list of allowed sites. It is harder to get right, because it only takes one of those sites serving something you did not expect.

## The nonce, step by step

A **nonce** is a value that is used only once. In a CSP it is a random text that the server makes up **for each response** and writes in two places:

```html
<script nonce="kX3vT9qLw2ZbN8rYc5HfGg" src="/static/reparacion.js"></script>
```

1. The server makes up the value and puts it in the header.
2. When it builds the page, it also puts it in **its own** `<script>` tags.
3. The browser compares. If the two values match, it runs the script. If not, it blocks it and notes that in the console.

The comment’s `<script>` has no nonce, so it does not run. Whoever wrote it, yesterday or an hour ago, could not know which value was going to come out in this response.

Two conditions follow from that. The nonce **cannot be guessed**: it is made with a generator meant for security, such as `secrets.token_urlsafe(16)` in Python, which uses 16 random bytes. And it **is not repeated**: if the server always uses the same one, anyone can read it in the page source and copy it into their comment.

For the same reason, the nonce is written in the template, tag by tag. A program that adds it to every `<script>` in the finished page also gives it to the comment’s one.

## What it blocks and what it does not

With that policy, the browser also blocks what is not a `<script>` tag: code written in an attribute such as `onclick` or `onerror`, and addresses that start with `javascript:`. Those cannot carry a nonce.

Now look at this comment:

```html
<strong>El taller se mudó</strong>
```

It says “The workshop has moved”, and it has no code. The policy does not look at it, and the page shows it in bold, as if the workshop were saying it. **The flaw is still there**: the server keeps pasting someone else’s text. What changed is how far it reaches.

| | Escaping | CSP with a nonce |
| --- | --- | --- |
| What it does | Turns someone else’s text into text | Limits which code runs |
| Where it acts | On the server, when building the page | In the browser, when reading it |
| A `<script>` in a comment | It is shown as written | It does not run |
| A `<strong>` in a comment | It is shown as written | It appears in bold |
| If someone forgets on one page | That page is left open | It keeps limiting, if the header is there |

Neither replaces the other. The first fixes the cause. The second limits the damage when the first one fails.

> **Source:** CSP as a second layer, the strict policy with a nonce and the warning not to add it to every script, adapted from “Defense in Depth” and “Strict CSP” in the [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). How the browser compares, which inline code it blocks and the conditions for the nonce, from [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation, table and our own examples.
