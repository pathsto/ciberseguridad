---
original: 34f20f78e16d
---
# Who is asking, and what they can do

## Two ways to introduce yourself

The server doesn’t remember who made the previous request. Every request has to bring something that says whose it is.

**The page uses a cookie.** When a person signs in with their account, the server creates a **session**: it generates a long random text, stores it in a table and sends it to the browser in a cookie. The browser adds it on its own to the requests that follow. With the `HttpOnly` option, the page’s JavaScript can’t read it.

**A program uses a token.** A program doesn’t fill in a sign-in form. It gets an account of its own and a **token**, another long random text. It sends it with every request, in the `Authorization` header:

```text
GET /api/semillas HTTP/1.1
Authorization: Bearer 7Qm…
```

*Bearer* means the server attends to whoever carries that token, without asking anything else. That’s why it’s looked after like a password:

- **It doesn’t go in the page’s JavaScript.** Anything that reaches the browser can be read by whoever opens the page, with “View page source”. The page doesn’t need it: it already has the cookie.
- **It doesn’t go in the code or in Git.** The program reads it from a separate file or from a system variable.
- **The database stores its hash, not the token.** A **hash** is a fingerprint: the same token always gives the same one, and there’s no way back from the fingerprint to the token. Whoever reads the table doesn’t take away anything they can use.

With an account of its own, what the program did stays under its name, and it can be cut off without closing the door on anyone else.

## Four questions, in order

A worked case. In the library, the sign has its account: it can view the seeds and nothing else. This arrives, with the sign’s token (`retiros` are withdrawals):

```text
POST /api/semillas/4/retiros
{"sobres": 2}
```

| | Question | If not | Here |
| --- | --- | --- | --- |
| 1 | Do I know who is asking? | **401** | Yes: the token is the sign’s |
| 2 | Can it view that seed? | **404** | Yes, it views them all |
| 3 | Can it do that with it? | **403** | No: it can only view |
| 4 | Can the body be read, and does it follow the rules? | 415, 400 or 422 | Never gets looked at |

The answer is 403, and nothing is withdrawn.

- **401** (*Unauthorized*) means “I don’t know who you are”: the credential is missing or the one that came isn’t valid. The standard requires it to carry the `WWW-Authenticate` header, which says how to introduce yourself: `WWW-Authenticate: Bearer realm="semillas"`. `realm` is a name for the place that asks for the credential.
- **403** (*Forbidden*) means “I know who you are, and your account can’t”. Sending the same token again changes nothing.
- **404** also appears when the seed exists and that account can’t view it. With a 403, the server would confirm that it exists. The standard allows answering 404 so as not to tell.

This order is the one in the class’s contract. It isn’t the only possible one, but asking about the body before the permission makes someone correct their data when they weren’t going to be allowed anyway.

## Errors a program can read

If something fails, Flask answers with an HTML page. A program expecting JSON doesn’t understand it. `errorhandler` tells Flask which function builds the response to an error:

```python
@app.errorhandler(HTTPException)
def contestar_error(error):
    if not request.path.startswith("/api/"):
        return error                        # a page: it stays as it was
    respuesta = error.get_response()        # keeps the code and the headers
    respuesta.data = app.json.dumps({"error": error.description})
    respuesta.content_type = "application/json"
    return respuesta
```

`HTTPException` covers every HTTP error: also the 404 of an address that doesn’t exist and the 415 of a body that isn’t JSON, which nobody wrote with `abort`.

## To complete

Fictional case, the same library. Whoever works at the counter can record withdrawals. `pedir_semilla` looks up the seed and answers 404 or 403 if appropriate. Think about what goes in each `…` and why. The first reason is written.

```python
@app.post("/api/semillas/<int:numero>/retiros")
def api_retirar(numero):
    pedir_semilla(numero, "…")
    datos = request.get_json()
    errores = buscar_errores(datos)
    if errores:
        return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), …
    guardar_retiro(numero, datos)
    return jsonify(publicar(buscar_semilla(numero))), …
```

1. In the first one goes `retirar` (withdraw), the action being asked about, because viewing a seed and withdrawing it are different permissions.
2. In the second one goes … because the body …
3. In the third one goes … because what was left …

`request.get_json()` answers 415 by itself if the request doesn’t say it’s JSON, and 400 if it can’t read it. You don’t have to write those two.

For the last one: storing something new gives 201; changing something that was already there, 200.

> **Source:** 401, 403 and 404, from [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2), §§15.5.2, 15.5.4 and 15.5.5; `Bearer` and `realm`, from [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750.html), §§2.1 and 3. Both are only linked. `HttpOnly`, from [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). `errorhandler`, adapted from “Generic Exception Handlers”, in [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#generic-exception-handlers), and `get_json`, from [API](https://flask.palletsprojects.com/en/stable/api/#flask.Request.get_json), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples.
