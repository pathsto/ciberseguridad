---
original: a6a6b876e2a2
---
# The cookie that can be read and cannot be cut off

## What a cookie is for

In HTTP each request arrives on its own. The server does not know whether whoever asks for the list of repairs is the same person who typed their password correctly a minute ago.

The **cookie** solves that. It is a short text that the server sends in a header, `Set-Cookie`, and that the browser keeps and returns with each later request, in another header, `Cookie`. That is how a **session** is built: what the application remembers about a person from when they sign in until they sign out.

The most important point of the class follows from that. After sign-in, the server no longer asks for the password. **Whoever presents the cookie is, for the server, that person.** A copy is worth the same as the original.

## Two places to remember things

What is remembered can be in two places:

- **In the cookie.** Inside it travels “this is account 1”. The server keeps nothing.
- **On the server.** The cookie carries only an identifier, a random text. Which account it is sits in a table.

Flask, the tool this class’s workshop is written with, does the first unless told otherwise. This is the shape of its cookie, with its three parts separated by dots:

```text
eyJjdWVudGFfaWQiOjF9.<momento>.<firma>
```

`momento` is the moment and `firma` is the signature. The first part looks encrypted and is not. It is **base64**, a way of writing data with letters and digits. Anyone can undo it without any key: it says `{"cuenta_id":1}`, that is, account 1. That is why nothing the person should not see goes there.

The moment says when it was signed. The **signature** is a code that the server works out from the data, the moment and a key that only it has. If someone changes the `1` to a `2`, the code no longer matches and the server rejects the cookie.

## What the signature says and what it does not

The signature answers a single question: did I write this, exactly as it is? It does not say **who is presenting it** or whether the session **has already ended**.

## A worked case: Ana signs out

Fictional case, the same one throughout the class. Ana signs in to the workshop from a shared computer. Someone copies that browser’s cookie. Then Ana presses “Salir” (sign out). Look at what happens in each place:

1. **On the server.** The application empties that request’s session and answers with a `Set-Cookie` that asks the browser to delete the cookie.
2. **In Ana’s browser.** It deletes it. The next request goes without a cookie and the application sends her to sign in.
3. **In the copy.** Nothing happens. That response reached only one browser.
4. **When someone uses the copy.** The data arrives with its correct signature. The server checks it and lets it in. It has nowhere to see that Ana signed out, because it wrote nothing down.

Signing out was a polite request to **one** browser. The same happens if Ana changes her password: the cookie does not carry it, and the signature is still good.

How long does the copy work? With the configuration it comes with, Flask rejects signatures more than 31 days old. That is an end, but nobody can bring it forward for a single session.

## What it takes to cut it off

The server has to **remember something** and look at it on each request. There is more than one way:

- **Change the signing key,** if there is a single one for all accounts. It cuts off the copy, and everyone else too.
- **Keep a date per account** and reject what was signed before it. It cuts off all of that account’s sessions at once.
- **A table with one row per session.** It lets you cut off a single one: its row is deleted.

In this class we use the third. How that table is built is studied in Software and web development; here it comes ready-made and what is missing is the rules.

The table does not tell Ana from a copy either. As long as the row exists, both get in. What changes is that now there is something to delete. The next question is **when**.

> **Source:** that the person can read the session cookie and not change it, from “Sessions” in [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), and the 31-day limit, from `PERMANENT_SESSION_LIFETIME` in [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), by Pallets; link only. That deleting the cookie does not invalidate a copy and that the session is ended on the server, adapted from [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The other ways of cutting off, from requirement 7.4.1 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x16-V7-Session-Management.md), by OWASP, CC BY-SA 4.0. Changes: summary and our own example.
