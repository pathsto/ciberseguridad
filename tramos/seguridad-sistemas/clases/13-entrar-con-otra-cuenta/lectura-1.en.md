---
original: fc10b3a8dbf8
---
# Two tokens for two questions

## Signing in without a new password

Fictional case. A rowing federation has a web application, `botes`, for booking boats. Nadia clicks “Sign in with your federation account”. She’s taken to another page, types her password there, comes back to `botes` and she’s in. `botes` never saw that password.

This is called **federated identity**: an application accepts what another service states about who you are. There are three parties:

| Party | In the case | What it does |
| --- | --- | --- |
| The person | Nadia, with her browser | Wants to get in |
| The **application** (*client*) | `botes` | Needs to know who signed in |
| The **identity provider** | `https://entrada.example/remo` | Knows Nadia’s account and checks that it’s her |

The rules of that conversation are in **OpenID Connect**, which builds on another standard, **OAuth 2.0**. Addresses ending in `.example` are reserved for examples: they don’t lead anywhere.

## The minimum about HTTP

**HTTP** is how the browser and a site talk to each other. The browser sends a **request** and the site answers with a **response**. Three things are enough:

- A response can be a **redirect**: “go to this other address”. The browser goes on its own. That’s how Nadia gets from `botes` to the provider and back.
- The address can carry data, such as `?codigo=8f2c`. The browser sees it, and it can stay in its history.
- HTTP doesn’t remember who made the previous request. For that, the site gives the browser a **cookie**, a piece of data that comes back with every request. With it the site recognises the **session**: “this is the browser from a moment ago”.

`botes` and the provider can also talk to each other **directly**, server to server, without going through Nadia’s browser.

## What comes back from the provider

A **token** is a text that the provider hands over and that another program will accept or reject. Only a single-use **code** comes back through the browser, and it doesn’t say who signed in. `botes` sends it directly to the provider, and then receives two tokens:

| | ID token | Access token |
| --- | --- | --- |
| Question it answers | Who signed in? | What can be requested with this? |
| Who reads it and decides | The application | The **API**: the service that keeps the data |
| What `botes` uses it for | To open Nadia’s session | To attach it when it asks the API for bookings |

Both come from the same provider. Sometimes both have the same shape and carry almost the same fields. What changes is what they were made for.

## A worked case

`botes` has Nadia’s two tokens. Which one goes at each moment?

1. **Showing “Hello, Nadia” and opening her session.** It has to know who signed in: the ID token.
2. **Asking the API for Nadia’s bookings.** It has to show a permission: the access token. The API checks it on every request.
3. **Sending the API the ID token, because “it says Nadia too”.** No. It says who signed in, not that anyone gave permission to read bookings.
4. **Opening the session with an access token.** No again. It shows that someone can request certain data. It wasn’t made to tell `botes` who is on the other side of the screen.

The OAuth standard also says that the access token is usually opaque to the application: the application carries it, and the API is the one that interprets it.

Before the check, cover the last table and say from memory which question each token answers and who decides with it.

> **Source:** that the access token represents a permission with a scope and a duration, and that it’s usually opaque to the application, from §1.4 of [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html). That the API checks on every request whether the token was meant for it, from §2.3 of [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html). The steps and the ID token, from §§2 and 3.1.1 of [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html). The three standards are only linked; the text is our own. Redirects and cookies, from [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections) and [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.en). Changes: summary in our own words, with our own example.
