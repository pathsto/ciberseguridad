---
original: 7905a57c70f0
---

An application remembers people who have already logged out, shows each person things that belong to others, and loses deliveries without a warning. You find out what fails in each request, fix it and show, request by request, what changed.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Parts 1, 3 and 4 use classes 9, 11 and 12, to go deeper: you can skip them. Do part 2, the one about the permissions, which is the one for objective 2. For that part it is enough to read “The case” up to the end of “The permissions”. It takes about 45 minutes.
-->

- **Allowed help: documentation.** Classes 9 to 12 and the documentation for what they use are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case. **The programs and the logs are prepared:** we wrote them for the challenge, with errors put in on purpose. The people, the deliveries and the tokens are made up.

A cooperative grows saffron. Each family takes its flowers to the shed, a scale weighs them and records the delivery, and then they are dried. The application is built with Flask and SQLite. The code is in Spanish: an `entrega` is a delivery; `cultivo`, the grower; `fecha`, the date; `gramos`, grams; `estado`, the state, `fresca` (fresh) or `seca` (dry); `nota`, a note; `clave`, the key of an operation.

### Who is who

| Account | Role | What it can do |
| --- | --- | --- |
| `ines`, `omar` | `cultivo`, growers | See **their own** deliveries |
| `lidia` | `secadero`, the drying room | See them all and mark one as dry |
| `balanza`, `balanza-2` | `balanza`, scales | They are programs. They record deliveries and see the ones each of them recorded |
| `pagos` | `pagos`, payments | It is a program. It sees them all |
| `teo` | `limpieza`, cleaning | Has an account because of another application. Here, nothing |

What is not in the table is not allowed. Whoever cannot see a delivery gets the same answer as if it did not exist: 404. Whoever sees it and cannot do something with it, 403. On the pages, anyone who has not logged in is sent to `/entrar` (log in) with a 303.

For parts 2 and 3, the database has two deliveries: 41, from Inés, and 42, from Omar. `balanza` recorded both.

### What is fine and should not be touched

- `buscar(numero)` gives the row for that delivery, or `None`. `todas()` gives them all. Each row has `id`, `cultivo_id`, `cultivo` (the account's name), `fecha`, `gramos`, `estado`, `cargada_por` (the `id` of the account that recorded it), `clave` and `nota`, which is internal: a problem with a payment, for example, is written there.
- `conexion()` gives this request's connection; `hash_de(token)`, its SHA-256; `ahora()`, the UTC time in the same form as `vence_en` (expires at).
- On login, the server generates a new token, sends it in the `sesion` cookie and stores a row in `sesiones` with `hash_token`, `cuenta_id` and `vence_en`, two hours later.

### The sessions

Logging out (`salir`) has to close **only** the session of the device it is done from. An expired session is not valid.

```python
def persona_actual():
    token = request.cookies.get("sesion")
    if token is None:
        return None
    return conexion().execute(
        "SELECT c.id, c.nombre, c.rol FROM sesiones AS s"
        " JOIN cuentas AS c ON c.id = s.cuenta_id WHERE s.hash_token = ?",
        (hash_de(token),),
    ).fetchone()


@app.post("/salir")
def salir():
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

### The permissions

`puede` means “can”; `ver`, see; `secar`, dry; `etiqueta`, label; `exportar`, export.

```python
RUTAS = {
    "entrar": PUBLICA,
    "salir": PUBLICA,
    "ver_entregas": "ver",
    "ver_entrega": "ver",
    "ver_etiqueta": "ver",
    "marcar_seca": "secar",
}


@app.before_request
def controlar():
    if request.endpoint is None:
        return None
    if request.endpoint not in RUTAS:
        abort(403)
    if RUTAS[request.endpoint] != PUBLICA and persona_actual() is None:
        return redirect("/entrar", 303)
    return None


def puede(cuenta, accion, entrega):
    if cuenta["rol"] == "cultivo":
        return accion == "ver" and entrega["cultivo_id"] == cuenta["id"]
    return True


@app.get("/entregas")
def ver_entregas():
    return render_template("lista.html", entregas=todas())


@app.get("/entregas/<int:numero>")
def ver_entrega(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    return render_template("entrega.html", entrega=entrega)


@app.get("/entregas/<int:numero>/etiqueta")
def ver_etiqueta(numero):
    entrega = buscar(numero)
    if entrega is None:
        abort(404)
    return render_template("etiqueta.html", entrega=entrega)


@app.post("/entregas/<int:numero>/secar")
def marcar_seca(numero):
    entrega = buscar(numero)
    if entrega is None:
        abort(404)
    if not puede(persona_actual(), "secar", entrega):
        abort(403)
    cambiar_estado(numero, "seca")
    return redirect("/entregas", 303)


@app.get("/entregas/exportar")
def exportar():
    return render_template("exportar.html", entregas=todas())
```

### The API

Three kinds of client use it. The scales record. `pagos`, in Python, reads `datos["gramos"]` and multiplies it by the price per gram. And a screen in the shed, in JavaScript, shows `datos.cultivo` and `datos.gramos` with `textContent`. The programs send their token in `Authorization`; the screen uses the cookie of whoever logged in.

| Operation | Receives | Returns |
| --- | --- | --- |
| `GET /api/entregas/<number>` | The number, in the address | 200 and the delivery |
| `POST /api/entregas` | `cultivo`, `fecha` and `gramos`, in JSON. `gramos` is a whole number from 1 to 5000 | 201 and the stored delivery |

The delivery that goes out through the API has **exactly** `id`, `cultivo`, `fecha`, `gramos` and `estado`. If something fails, the answer is the first of these that applies: 401 if it is not known who is asking; 404 if it does not exist or they cannot see it; 403 if their account cannot do that; 415 if the body does not say it is JSON; 400 if it says so and cannot be read; 422 if a value does not follow a rule.

`cuenta_del_token()` and `leer_entrega(cuenta)` already follow that order. This is what was programmed for recording:

```python
@app.post("/api/entregas")
def api_cargar():
    cuenta = cuenta_del_token()
    datos = leer_entrega(cuenta)
    clave = request.headers.get("Idempotency-Key")
    try:
        numero = guardar(cuenta["id"], datos, clave)
    except sqlite3.IntegrityError:
        fila = conexion().execute(
            "SELECT id FROM entregas WHERE clave = ?", (clave,)
        ).fetchone()
        return jsonify(dict(buscar(fila["id"]))), 200
    return jsonify(dict(buscar(numero))), 201
```

In the `entregas` table, the column is `clave TEXT UNIQUE`. `guardar` tries the `INSERT` and, if the database rejects it as repeated, it ends with `IntegrityError`. Without `Idempotency-Key`, the key is `None` and it is always stored.

Each scale's program sends like this. `pedir` returns the code and the data, and gives up after 10 seconds with `TimeoutError`. `registro` is a file on the scale that is sent to whoever repairs it.

```python
def mandar(entrega):
    clave = entrega["cultivo"] + "-" + entrega["fecha"]
    for intento in range(3):
        try:
            return pedir("POST", "/api/entregas", entrega, clave)
        except TimeoutError:
            print("timeout", clave, "Authorization: Bearer " + TOKEN, file=registro)
```

### October 20

What each scale weighed, written down by hand. It is right:

| Time | Scale | Whose | Grams |
| --- | --- | --- | --- |
| 08:10 | `balanza` | `ines` | 340 |
| 17:40 | `balanza` | `ines` | 215 |
| 18:05 | `balanza-2` | `ines` | 90 |

The first scale's log has one line from that day. The token is made up:

```text
08:10:12 timeout ines-2027-10-20 Authorization: Bearer 4vTqGm-inventado
```

The server log, complete for that day. `cargada` means it stored a new row; `repetida`, that it answered with one that was already there:

```text
08:10:02 cargada  entrega=57 cuenta=balanza   clave=ines-2027-10-20
08:10:14 repetida entrega=57 cuenta=balanza   clave=ines-2027-10-20
17:40:31 repetida entrega=57 cuenta=balanza   clave=ines-2027-10-20
18:05:09 repetida entrega=57 cuenta=balanza-2 clave=ines-2027-10-20
```

## What you have to do

1. **The sessions**<!-- con-niveles  (to go deeper)-->. Inés logs in at 08:00 on the shed's tablet; a program on the tablet keeps a copy of the token. Omar logs in at 09:00 on the tablet and at 09:10 on a phone. Nobody else logs in that day.

   | | Moment |
   | --- | --- |
   | a | 08:30. Inés logs out. Right after, the tablet requests `/entregas` |
   | b | 08:35. Someone requests `/entregas` with the copy of Inés's token |
   | c | 09:30. Omar logs out on the tablet. Right after, Omar's phone requests `/entregas` |
   | d | 12:00. Omar's phone requests `/entregas` |

   - For each moment, say whether it gets in or is sent to `/entrar`, **today** and **with your fix**.
   - Write the changes to `persona_actual` and to `salir`.
   - Write a test that fails today because of moment b and passes with your fix. You have `entrar(cuenta)`, which logs in and returns the token, and `pedir(token, metodo, direccion)`, which sends that token with a method and an address and returns the code. `pedir` does not keep cookies.
2. **The permissions.** Write `puede` and the routes that need changing, so that the “Who is who” table is followed. Then fill in what each request answers, **today** and **with your version**. All the accounts in the list have already logged in.

   | | Who | Request |
   | --- | --- | --- |
   | a | Inés | `GET /entregas/41` |
   | b | Inés | `GET /entregas/42` |
   | c | Inés | `GET /entregas/42/etiqueta` |
   | d | Inés | `POST /entregas/41/secar` |
   | e | Inés | `POST /entregas/42/secar` |
   | f | Teo | `GET /entregas/41` |
   | g | Teo | `POST /entregas/41/secar` |
   | h | Lidia | `POST /entregas/42/secar` |
   | i | Someone who has not logged in | `GET /entregas/41` |
   | j | Lidia | `GET /entregas/exportar` |
   | k | Inés | `GET /entregas`: which deliveries are shown |
   | l | Lidia | `GET /entregas/99`, which does not exist |

   Explain j: why it answers that, and what would have to be decided before changing it.
3. **The API**<!-- con-niveles  (to go deeper)-->.
   - **a.** Which code does each one answer, according to the contract?

     | | Request | Token | Body |
     | --- | --- | --- | --- |
     | 1 | `GET /api/entregas/41` | none | |
     | 2 | `GET /api/entregas/41` | `balanza` | |
     | 3 | `GET /api/entregas/42` | `balanza-2` | |
     | 4 | `POST /api/entregas` | `pagos` | JSON, with `gramos` at −5 |
     | 5 | `POST /api/entregas` | `balanza` | Correct data, without saying it is JSON |
     | 6 | `POST /api/entregas` | `balanza` | Says it is JSON and is cut in half |
     | 7 | `POST /api/entregas` | `balanza` | JSON, with `gramos` at 0 |
     | 8 | `POST /api/entregas` | `balanza` | JSON, all correct |
     | 9 | `POST /api/entregas` | none | Says it is JSON and is cut in half |

     Which header do responses 1 and 9 have to carry?
   - **b.** What goes out through the API today that the contract does not mention? Write `publicar(entrega)` (publish) and where it is used.
   - **c.** Three proposals: adding `"humedad": 12` (moisture); renaming `gramos` to `peso` (weight); keeping the name `gramos` and making it carry kilos, `0.34`. With each one, what happens to the screen and to `pagos`, and how would they find out?
4. **The retries**<!-- con-niveles  (to go deeper)-->.
   - **a.** At 08:10:12, could the scale know whether the delivery had been stored? Which line from the server answers that later?
   - **b.** How many rows were left from that day, and of how many grams? What did each scale receive at 17:40 and at 18:05? What has to be recorded again?
   - **c.** Write what changes in `mandar` (send), in the table and in `api_cargar`. The scale can be switched off between one attempt and the next.
   - **d.** With your version, what does the server answer and how many rows does each one add? A retry with the same key and the same data; the same key from the same account with different grams; Inés's second delivery of the day; `balanza-2` using, by chance, a key that `balanza` already used.
   - **e.** What should not be in the scale's log? What has to be done with what is already written?

## What you hand in

A single text with the four parts<!-- con-niveles , or with part 2 if you do the essential version-->. There is no need to copy what does not change. A typo does not matter if it is clear what the line does.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the four moments, the corrected functions, the twelve requests before and after, the API codes and what was left of each delivery.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A request:** follow it through the program, `if` by `if`, up to the response.
   - **A retry:** write down which key it carries and whether the table accepts it.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, the second one counts.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all your parts in a single message.<!-- con-niveles  In the essential version, leave out what you skipped.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can mix up 403 and 404, skip an account, or accept a key that repeats. Do not believe it without looking:

- Ask it for a specific request: who makes it, what your program answers and on which line it is decided. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

### On your computer, if you like

This is optional. The labs for classes 9 to 12 come with a similar application, with sessions, permissions, an API and retries. You can try your ideas there. You do not need it to complete the challenge.

## If you get stuck

- **You do not know whether a token gets in after logging out.** Look at what is left in the database, not in the browser. Go back to [reading 3 of class 9](../../clases/09-sesiones/lectura-3.en.md).
- **You do not know whether it is 403 or 404.** Ask first whether they can see it. Go back to [reading 2 of class 10](../../clases/10-cada-pedido-pregunta/lectura-2.en.md).
- **An account can do too much.** Look for what `puede` answers when no `if` matches. Go back to [reading 1](../../clases/10-cada-pedido-pregunta/lectura-1.en.md) and [reading 3 of class 10](../../clases/10-cada-pedido-pregunta/lectura-3.en.md).
- **A request to the API has two problems at once.** The first one in the contract's order applies. Go back to [reading 2 of class 11](../../clases/11-una-api/lectura-2.en.md).
- **You do not know what the key belongs to.** Ask yourself whether two different deliveries could carry the same one. Go back to [reading 3 of class 12](../../clases/12-cuando-algo-falla/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the programs and the logs are our own. That logging out has to take effect on the server, from “Logout Button”, in the [OWASP sheet on sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Denying by default, from the [OWASP sheet on authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Codes 401, 403, 404, 415 and 422, from §15.5 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). The key for each operation, from “[Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key)”, on MDN. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
