---
original: 000000000000
---
# The cookie comes along by itself

## What the browser sends with each request

When you sign in to an application, the server gives you a **cookie**: a small text that the browser stores and returns with every later request to that server. Inside goes the identifier of your **session**, and with it the server knows it’s you without asking for your password each time.

What matters is who adds it. Neither the page nor the person does: **the browser** does, by looking at **where the request is going**. If it’s going to the server that gave the cookie, the browser adds it. Which page the request came from is another question, and for years it hardly mattered.

## A page can send a form somewhere else

A form has a destination address in `action`, and it can be on any server. The web has worked that way from the start, and many pages use it well: a search box on your blog, a payment that continues at another company.

Put the two things together. Another page can hold a form that goes to your application, with the data already filled in. It’s sent by the browser of someone who has the session open. If the cookie travels, your server receives a request with a correct session.

That is **cross-site request forgery**, or **CSRF**: a request that changes something in a person’s name, and that the person did not mean to make. Nobody stole their password or read their cookie.

## A worked case: Ana’s email

Fictional case, the same one for the whole class. Ana has open the repair shop where they left their phone. To change the email address, the shop receives this:

```http
POST /correo HTTP/1.1
Host: 127.0.0.1:8018
Cookie: sesion=<Ana’s identifier>

correo=ana.nuevo@example.com
```

In another tab, Ana opens a page they don’t know and presses a button that says something else entirely. Look at what happens:

1. **On the other page.** The button sends a form to the shop’s `/correo`, with `correo=ajeno@example.org`. The page doesn’t know who Ana is.
2. **In the browser.** The request is going to the shop, and the browser has a cookie from the shop. If that cookie’s rules allow it, the browser adds it.
3. **In the shop.** A request arrives that looks just like the one above. The session exists, it’s Ana’s, and the email has the expected form. The shop changes it.
4. **Afterwards.** The notices about the repair reach somebody else. And if the shop sends the account recovery link there, so does that.

What did the server check wrongly? Nothing it checked was wrong. The cookie says **which session** the request belongs to. It doesn’t say **who built it**. One question is missing: did this come from a page of mine?

## When it’s possible

MDN gives three conditions, and all three have to hold:

- the application changes something when it receives a request;
- to know whether the request is valid, it looks only at the cookie;
- all the other data can be guessed from outside.

In Ana’s case, the only item of data is an email address, and whoever builds the form chooses it. Each defence in this class breaks the second condition or the third.

## The cheapest case: a `GET` that changes something

A request’s method says what is expected of it. `GET` is for **asking for** a page: it has to be repeatable without anything changing. `POST` is for sending something that may change data.

If `/avisos?recibir=no` turns off the notices with a `GET`, not even a form is needed any more. A link is enough. And since following links between sites is the most normal thing in the world, browsers are more permissive with cookies in that case, as you’ll see in the next block.

That’s why the first rule needs no secret at all: **no `GET` changes data**. It doesn’t fix the `POST`s. It gives the other defences a single place to look.

> **Source:** what CSRF is, its three conditions and the request with `GET`, adapted from “Overview” in [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own example.
