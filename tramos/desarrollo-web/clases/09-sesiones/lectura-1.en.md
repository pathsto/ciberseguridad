---
original: c2941c4ad578
---
# A number that comes back in every request

## The server doesn’t remember

Fictional case. A rowing club has a page with the boats’ turns. Julia types her account and her password, and the page says “Hello, Julia”. She clicks “My turns”. That is another HTTP request, and the server receives it with nothing tying it to the previous one. How does it know it’s still Julia?

HTTP doesn’t solve it on its own. A bad way out would be to send the password in every request. The usual one is different: on signing in, the server makes up a value, gives it to the browser and writes down whose it is. The browser sends it back in every request, and the server looks it up in its list.

- The value is the **token**.
- What the server wrote down is the **session**: whose token that is and until when it’s valid.
- The **cookie** is the envelope: a named piece of data that the server sends and the browser keeps and sends back by itself.

In the protocol they are two headers. The server answers with the first, and the browser sends the second in the requests that follow:

```text
Set-Cookie: turno=Zk3…; HttpOnly; Path=/; SameSite=Lax
Cookie: turno=Zk3…
```

## The token says nothing

What if the cookie said `cuenta=julia`? Anyone can write that header with another name: the browser sends it, but nobody is forced to use a browser. A number that goes up by one doesn’t work either, because you can guess the next person’s.

The token has to come out at random and be long. In Python, `secrets.token_urlsafe()` gives a text made for this. The `random` module doesn’t work: it’s for games and simulations, and what it gives can be predicted. Who the person is stays on the server’s side.

This is how someone signs in at the club, worked out. `comprobar` returns the person, or `None` if the account or the password don’t match:

```python
@app.post("/entrar")
def entrar():
    persona = comprobar(request.form.get("cuenta", ""), request.form.get("clave", ""))
    if persona is None:
        return render_template("entrar.html", error="No coinciden."), 422
    token = secrets.token_urlsafe()
    guardar_sesion(token, persona["id"])
    respuesta = redirect("/turnos", 303)
    respuesta.set_cookie("turno", token, httponly=True, samesite="Lax")
    return respuesta
```

- **The token is created after checking**, and a new one each time. One that the browser brought isn’t accepted.
- **`redirect("/turnos", 303)`** says “request this other address with GET”. That way, reloading the page doesn’t send the password again.
- **`set_cookie`** goes on the response: it adds the `Set-Cookie` header.
- **422** is the code this application uses when a form is read fine and breaks a rule. It’s a choice; others answer 401 or 200.

## What the browser is asked to do

| Attribute | What it asks | What it doesn’t solve |
| --- | --- | --- |
| `HttpOnly` | Not to show the cookie to the page’s JavaScript | The browser still sends it in every request |
| `SameSite=Lax` | Not to send it in POST forms that come from another site. It does send it on following a link | It isn’t a full defence against those submissions |
| `Secure` | To send it only over HTTPS | Whoever can read that computer’s disk sees it all the same |
| `Path=/` | To send it at every address on the site | It doesn’t protect: it only says where it goes |

They are requests to the **browser**. A program of your own can ignore them all. What decides whether a token is valid is always on the server.

`Secure` is needed in any application other people use. On your machine, without HTTPS, not every browser accepts that cookie: MDN warns that Safari doesn’t make the exception for `localhost`. That’s why in the practice it’s written down as pending.

> **Source:** what a cookie is and what each attribute limits, adapted from “Cookies Secure y HttpOnly” and “Cookies SameSite”, in [HTTP cookies](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Cookies), in Spanish, and from “Block access to your cookies”, in [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). That the value has to say nothing and comes from a generator for secrets, adapted from “Session ID Content” and “Session ID Entropy”, in the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own case. `secrets`, from the [Python documentation](https://docs.python.org/3/library/secrets.html), which is only linked.
