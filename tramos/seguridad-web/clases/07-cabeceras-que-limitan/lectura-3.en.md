---
original: ae841f10f9e7
---
# Other headers, and every response

## Three more limits

**`X-Content-Type-Options: nosniff`.** Each response declares its type in `Content-Type`: a page, a text, an image. Sometimes the browser looks at the content and decides it is something else. With `nosniff` it uses the declared type: a text that contains HTML is shown as text, and a script loads only if it came with a JavaScript type. **It does not correct** a type that was declared wrongly: if the server says that someone else’s file is a page, the browser believes it.

**`Referrer-Policy`.** When you follow a link, the browser may tell the other site which address you are coming from, in the `Referer` header (spelled that way, with an old mistake that stayed). That address can give something away, such as `/reparaciones/1`.

- `strict-origin-when-cross-origin` sends another site, at most, the beginning: `https://taller.example`, without the path. It is what current browsers do if you tell them nothing. Writing it down makes it definite.
- `same-origin` sends another site nothing.
- `no-referrer` never sends it. It has a cost: with that value, the application’s own forms arrive with `Origin: null`. The workshop looks at `Origin` to know whether a request came from one of its pages, when it has nothing better.

**It does not erase** what is already in an address: it stays in the history and in the server’s logs.

**`frame-ancestors`.** This is another CSP directive. It says which pages can show this one inside a **frame** (`<iframe>`). Another page could put the workshop in a frame, cover it with a picture and get someone to press a button they cannot see. It is called **clickjacking**. With `frame-ancestors 'none'`, nobody can show it in a frame. `default-src`, the directive that stands in for the missing ones, does not replace this one: if you do not write it, there is no limit. **It does not prevent** another page from linking to the workshop or copying it.

## Where they go

A header counts for the response that brings it. If an error page shows someone else’s text and went out without the policy, there is no second barrier there. The OWASP guide asks for the CSP to be sent in every response, not only in the main page.

Flask can call a function after each request:

```python
def agregar(respuesta):
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta

app.after_request(agregar)
```

What matters is **what** it is registered on:

- `app.after_request` counts for the whole application. Also for an address that does not exist (404) and for a program failure (500).
- A **blueprint** is a group of routes. Its `after_request` counts only for those in that group. An address that does not exist belongs to no group.
- A line written inside a route counts for that route, and only if the program gets that far.

`app.after_request` does not reach everything either. If there is another server in front of the application that answers on its own, for example because the application is down, that response did not go through Flask.

So the test cannot look at a single page. It has to go through responses of several kinds, and fail if one of them is missing something.

## HSTS, which cannot be tested here

`Strict-Transport-Security`, or **HSTS**, tells the browser: for this long, go to this name only over HTTPS.

```text
Strict-Transport-Security: max-age=86400
```

- **`max-age`** is in seconds. 86400 is one day.
- **`includeSubDomains`** extends it to every name that ends in that one, such as `stock.taller.example`.
- The browser **ignores it if it arrived over HTTP**, and does not keep it for an IP address. The practice workshop is at `http://127.0.0.1`: for both reasons it would do nothing.
- With HSTS, if the certificate is not valid, the person **cannot** carry on anyway.
- No longer sending it does not erase it. The browser remembers it until the period is up, or until it receives `max-age=0` over HTTPS.

It is the only one in this class that the browser remembers after the page is closed. A mistake lasts as long as `max-age` does. That is why you begin with a short period.

## You decide

The workshop wants to show a “status of your repair” page inside an insurance company’s page. Before the check, think about which header prevents it today, what value you would give it and in which responses.

## To take away

- Escaping fixes the cause. Headers limit what happens when it is missing.
- A nonce is new in each response, cannot be guessed and goes only in your own scripts.
- First report-only, then adapt your own, and only then block. In report-only there is no protection.
- A header limits the response that brings it. The test goes through the 404 and the 500 too.

> **Source:** what each header does and which value is advisable, adapted from “X-Content-Type-Options”, “Referrer-Policy” and “Strict-Transport-Security” in the [HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the short period to begin with, from its [HSTS guide](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html), under the same licence. That the CSP goes in every response, from “Policy Delivery” in its [CSP guide](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), also under that licence. The details of each one, from the MDN pages on [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options), [Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy), [frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors) and [Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security), by its contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, translation and our own examples. Which responses `after_request` reaches, from the [Flask API](https://flask.palletsprojects.com/en/stable/api/), by Pallets; link only.
