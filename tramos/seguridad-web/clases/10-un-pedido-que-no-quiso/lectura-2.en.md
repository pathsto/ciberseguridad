---
original: ce08b7da6389
---
# Where the request came from

## Two words that get mixed up: origin and site

Browsers compare addresses in two ways, and almost all of this class depends on not mixing them.

- The **origin** is the scheme, the name and the port, all three together: `https://foro.example.org` and `https://tienda.example.org` are two origins.
- The **site** is broader. It takes the scheme and the **registrable domain**, the part that someone registered in their name: `example.org`. It doesn’t look at the port or at what comes before. The two addresses above are **the same site**.

When there’s no domain but a bare name or an IP address, it’s compared whole:

| Page | Destination | Same origin? | Same site? |
| --- | --- | --- | --- |
| `http://127.0.0.1:8018` | `http://127.0.0.1:8018` | Yes | Yes |
| `http://127.0.0.1:8019` | `http://127.0.0.1:8018` | No: the port changes | Yes: the port doesn’t count |
| `http://localhost:8019` | `http://127.0.0.1:8018` | No | No: it’s another name, even though it’s the same machine |

Being the same site doesn’t mean belonging to the same person. In many organizations, the subdomains are run by different teams or companies: there are pages on the same site that you don’t control.

## What `SameSite` asks of the browser

`SameSite` is an attribute of the cookie. It tells the browser when to send it in a request that comes from **another site**:

- `Strict`: never. Not when following a link either, so the person arrives as if they hadn’t signed in.
- `Lax`: only if the request changes the page shown in the tab **and** uses a method that shouldn’t change anything, such as `GET`. Following a link, yes. Sending a form with `POST`, no.
- `None`: always. It also requires `Secure`.

And if the cookie doesn’t carry the attribute? It depends. Some browsers treat it as `Lax`, and others send it. Among those that treat it as `Lax` there’s an exception: during the **two minutes** after it was set, it also travels in a `POST` from another site. The same application, with the same cookie, can give two results five minutes apart. That’s why it’s better to write the attribute than to let each browser choose.

MDN says that `SameSite` adds protection and **is not a complete defence**. Two reasons are in plain sight: with `Lax`, a link travels with the cookie; and with all three values, **a page on the same site is not from another site**. The cookie goes.

## Asking the browser

There’s a defence that looks at exactly what is missing. When the destination uses HTTPS or is on your own machine, current browsers send with each request a header that says how the page relates to the destination:

| `Sec-Fetch-Site` | What it means |
| --- | --- |
| `same-origin` | It came from a page of this same origin |
| `same-site` | From the same site and another origin |
| `cross-site` | From another site |
| `none` | The person asked for it, for example by typing the address |

A page can’t write it or change it: the browser sets it. A program that isn’t a browser can send whatever it likes, but it doesn’t have Ana’s cookie. Here Ana’s browser isn’t the problem: it’s the one telling the truth.

An old browser may not send it, and without HTTPS it doesn’t arrive. For those there’s `Origin`, another header, which carries the whole origin and goes in `POST` requests. If `Sec-Fetch-Site` is missing, `Origin` is compared with your own. And if both are missing? You have to decide. The shop rejects.

Watch which values you accept. MDN’s example lets through `same-origin` and `same-site`, and that works where the whole site is trusted.

## A note about ports

Cookies don’t tell ports apart either. When you open `http://127.0.0.1:8019`, that server **receives** the shop’s cookie. In the practice it doesn’t matter, because the program is yours and doesn’t look at it. It’s one more reason not to run two services that don’t trust each other on the same machine. With subdomains it’s different: a cookie without `Domain` goes back only to the name that set it, and the page on the neighbouring subdomain doesn’t see it. What that page can do is send requests that carry it.

## To complete: the rehearsal room

A rehearsal room has its application at `https://turnos.example.org`. At `https://bandas.example.org`, each band uploads its own page. One part is missing:

```python
PROPIO = "https://turnos.example.org"


def salio_de_aca(cabeceras):
    sitio = cabeceras.get("Sec-Fetch-Site")
    if sitio is not None:
        return ____
    return cabeceras.get("Origin") == PROPIO
```

Think about what goes in the gap. Then, about what would happen with a band’s page if you copied MDN’s example there.

**To compare:** it’s `sitio == "same-origin"`. With MDN’s example, a band’s page would say `same-site` and get through.

> **Source:** the three values of `SameSite`, their limits and the check with `Sec-Fetch-Site`, adapted from [Cross-site request forgery (CSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF); the two minutes and what happens without the attribute, from [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie); the header’s values, from [Sec-Fetch-Site](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site); when `Origin` is sent, from [Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin), and the definition of site, from [Site](https://developer.mozilla.org/en-US/docs/Glossary/Site). All by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). How an IP address and a bare name are compared, from “Sites” in the [HTML Standard](https://html.spec.whatwg.org/multipage/browsers.html#sites), by WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Using `Origin` when the other is missing, from [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That cookies aren’t separated by port, from section 8.5 of [RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-8.5), by Adam Barth, IETF; link only. Changes: summary, translation and our own examples.
