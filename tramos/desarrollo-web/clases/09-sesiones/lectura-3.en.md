---
original: 36ebd0927ffb
---
# Really signing out

## Two places to delete from

Signing in left two things: the cookie in the browser and the row in the database. “Sign out” can touch one, the other or both.

| What is deleted | What the person sees | A request with the same token |
| --- | --- | --- |
| Only the cookie | The sign-in page | Gets in |
| Only the row | The sign-in page | Doesn’t get in |
| Both | The sign-in page | Doesn’t get in |

From the browser, all three look the same. The difference appears if the token was left somewhere else: in a log, in a copy, in another program. **The session ends when the server stops accepting it.** Deleting the cookie is tidy; deleting the row is signing out.

## Signing out is a POST

A GET is for looking. Links, images and what a browser requests in advance are GETs, and none of them should change anything. With `SameSite=Lax` there’s one more reason: the cookie travels when someone follows a link from another site, so a `GET /salir` could be triggered from outside. That’s why “Sign out” is a button inside a form with `method="post"`, and it has to be on every page.

`SameSite=Lax` stops POST forms that come from another site, but it isn’t a full defence against **CSRF** (*cross-site request forgery*), which is making your browser send a request you didn’t want. OWASP treats it as one more layer, and says that in most cases it doesn’t replace a defence of its own, for example a token in each form. That part is written down, not solved.

## The same message

If the page says “that account doesn’t exist”, anyone can find out who has an account by trying names. The message, the code and the page have to be the same whether the account or the password is wrong.

There’s a finer clue left: time. If the account doesn’t exist and the program answers without calculating any hash, it takes less. The usual thing is to calculate anyway, against nobody’s hash.

## A test that looks at what matters

Someone at the club wrote this with Flask’s test client, which makes requests to the application without starting a server:

```python
cliente = app.test_client()
cliente.post("/entrar", data={"cuenta": "julia", "clave": CLAVE})
cliente.post("/salir")
assert cliente.get("/turnos").status_code == 303
```

It passes. Does it prove that signing out holds on the server? That client behaves like a browser: it keeps cookies and deletes them when asked. In the last request it no longer sends any token, so the 303 arrives with the row or without it. The test would pass just the same if nobody deleted the session.

To look at the server you have to **send the same token after signing out**. And to know whether the test warns, replace for a moment the line that deletes with `pass` and see it fail. If it doesn’t fail, it wasn’t looking at that.

## To decide without help

Fictional case: a rehearsal room has an application with sessions in a table. Decide in each situation what happens and what you’d look at. The reading doesn’t solve it.

- Someone signs in on the room’s computer and on their phone. They sign out on the computer. What about the phone?
- The duration is set in the cookie, and the function that looks up the session doesn’t look at `vence_en`.
- After signing out, someone clicks “Back” in the browser and sees the list of rehearsals.

## To take away

- The browser sends back a random token; the server knows who it is and until when it’s valid.
- For both the password and the token, a hash stays in the database: slow and with salt for the first, SHA-256 for the second.
- Signing out is deleting the row. The test that shows it sends the same token again.
- `HttpOnly` and `SameSite` are requests to the browser. Before opening the application to others, HTTPS and a full defence against CSRF are missing.

> **Source:** that signing out has to invalidate the session at least on the server, and that the button is on every page, adapted from “Logout Button”, in the [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html); the message and the time, from “Authentication and Error Messages”, in the [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html); the limits of `SameSite`, from “Limitations of SameSite”, in the [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html). All three are by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When a `Lax` cookie travels, from [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: translation, summary, and our own table and cases. The test client, from [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). The club’s test was run in the lab, with the line that deletes the row and without it.
