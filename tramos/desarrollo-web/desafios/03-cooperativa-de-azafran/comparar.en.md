---
original: 279dfcfc2645
---

It follows the same order as the assignment: you can read one part and fix yours before moving on to the next. If you use an assistant, it also helps you check what it answers.

<!-- con-niveles
**If you did the essential version,** go straight to part 2: it is the only one that counts.
-->

## 1. The sessions

| | Today | With the fix |
| --- | --- | --- |
| a. The tablet, after Inés logs out | To `/entrar` | To `/entrar` |
| b. The copy of Inés's token | **Gets in** | To `/entrar` |
| c. Omar's phone | Gets in | Gets in |
| d. Omar's phone, at 12:00 | **Gets in** | To `/entrar`: it expired at 11:10 |

In **a** nothing is noticeable: the tablet no longer has the cookie. The row is still in the database, and that is why in **b** the copy gets in. In **c**, each device has its own token and its own row, so logging out on one does not touch the other.

```python
def persona_actual():
    token = request.cookies.get("sesion")
    if token is None:
        return None
    return conexion().execute(
        "SELECT c.id, c.nombre, c.rol FROM sesiones AS s"
        " JOIN cuentas AS c ON c.id = s.cuenta_id"
        " WHERE s.hash_token = ? AND s.vence_en > ?",
        (hash_de(token), ahora()),
    ).fetchone()


@app.post("/salir")
def salir():
    token = request.cookies.get("sesion")
    if token is not None:
        base = conexion()
        base.execute("DELETE FROM sesiones WHERE hash_token = ?", (hash_de(token),))
        base.commit()
    respuesta = redirect("/entrar", 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

The test sends **the same token** after logging out:

```python
def test_salir_corta_la_sesion(self):
    token = entrar("ines")
    self.assertEqual(pedir(token, "GET", "/entregas"), 200)
    pedir(token, "POST", "/salir")
    self.assertEqual(pedir(token, "GET", "/entregas"), 303)
```

**This works too:** comparing the expiry in Python, and a test without the first `assert`. **Not valid:**

- Deleting all of the person's sessions on logout, by `cuenta_id`. Moment c would give `/entrar`, and only that device's session has to close.
- Giving the cookie a duration instead of looking at `vence_en`. Whoever sends the request can ignore it.
- A test that requests `/entregas` without a token after logging out. It already gives 303 today.

**Objective 1 is “achieved”** with the four moments before and after, the row deleted, the expiry checked on the server, and a test that fails today.

## 2. The permissions

```python
def puede(cuenta, accion, entrega):
    if accion == "ver":
        if cuenta["rol"] in ("secadero", "pagos"):
            return True
        if cuenta["rol"] == "cultivo":
            return entrega["cultivo_id"] == cuenta["id"]
        if cuenta["rol"] == "balanza":
            return entrega["cargada_por"] == cuenta["id"]
    if accion == "secar":
        return cuenta["rol"] == "secadero"
    return False


@app.get("/entregas")
def ver_entregas():
    cuenta = persona_actual()
    visibles = [entrega for entrega in todas() if puede(cuenta, "ver", entrega)]
    return render_template("lista.html", entregas=visibles)


@app.get("/entregas/<int:numero>/etiqueta")
def ver_etiqueta(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    return render_template("etiqueta.html", entrega=entrega)


@app.post("/entregas/<int:numero>/secar")
def marcar_seca(numero):
    entrega = buscar(numero)
    if entrega is None or not puede(persona_actual(), "ver", entrega):
        abort(404)
    if not puede(persona_actual(), "secar", entrega):
        abort(403)
    cambiar_estado(numero, "seca")
    return redirect("/entregas", 303)
```

`ver_entrega` was already asking and stays as it is.

| | Who and what | Today | With the fix |
| --- | --- | --- | --- |
| a | Inés, see 41 | 200 | 200 |
| b | Inés, see 42 | 404 | 404 |
| c | Inés, label for 42 | **200** | 404 |
| d | Inés, dry 41 | 403 | 403 |
| e | Inés, dry 42 | **403** | 404 |
| f | Teo, see 41 | **200** | 404 |
| g | Teo, dry 41 | **303**, and it ends up dry | 404 |
| h | Lidia, dry 42 | 303, and it ends up dry | 303, and it ends up dry |
| i | Someone not logged in, see 41 | 303 to `/entrar` | 303 to `/entrar` |
| j | Lidia, export | 403 | 403 |
| k | Inés, the list | **41 and 42** | Only 41 |
| l | Lidia, see 99 | 404 | 404 |

- **c.** The label route is in `RUTAS`, and that is enough to get past the control. The control does not know whose 42 is: the route has to ask.
- **e.** A 403 tells Inés that 42 exists. First “can they see it?” and then “can they dry it?”.
- **f and g.** `puede` ends in `return True`: anyone nobody named is let through.
- **j.** `exportar` is not in `RUTAS`, and the control denies what is not listed. Someone forgot, and it stayed closed. **It is not a permissions error.** Before opening it, someone has to decide who can export and which deliveries go out, and write it in the table. Adding it with the action `ver` and leaving `todas()` would give everything to anyone who has logged in.

**This works too:** `puede` written with a dictionary or with the `if`s in another order; Teo getting an empty list or a 403 at `/entregas`; and including the scales' recording in `puede`, which is already checked elsewhere. Naming Teo and leaving the `return True` is **not** valid: the next new role gets in just the same. Nor is letting `balanza` see what `balanza-2` recorded, or letting it dry.

**Objective 2 is “achieved”** with the twelve requests right, before and after; a `puede` that denies what is not foreseen, for `pagos` and the scales too; the two routes and the list asking; and j explained.

## 3. The API

**a. The codes:**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 401 | 200 | 404 | 403 | 415 | 400 | 422 | 201 | 401 |

- **3.** `balanza` recorded 42. `balanza-2` cannot see it, and the answer is as if it did not exist.
- **4 and 9.** They have two problems, and the first one applies. In 4, `pagos` cannot record, so nobody looks at the grams. In 9 it is not known who is asking.
- 1 and 9 carry `WWW-Authenticate`, for example `WWW-Authenticate: Bearer realm="entregas"`.

**b.** `dict(...)` sends the whole row. `cultivo_id`, `cargada_por`, `clave` and, worst of all, `nota`, which is internal, should not go out.

```python
CAMPOS = ("id", "cultivo", "fecha", "gramos", "estado")


def publicar(entrega):
    return {campo: entrega[campo] for campo in CAMPOS}
```

It is used in both `jsonify` calls in `api_cargar`, and also in `GET /api/entregas/<number>`. Taking `nota` out of a copy of the `dict` is not enough: the other three would still go out, and the next column would go out on its own.

**c. The proposals.** All three still answer 200:

| | The screen | `pagos` |
| --- | --- | --- |
| Add `humedad` | Stays the same | Stays the same |
| `gramos` becomes `peso` | Shows an empty space, with no error | Stops with `KeyError` |
| `gramos` carries kilos | Shows 0.34 as if nothing had happened | **Pays a thousand times less, with no error** |

The first one does not break these two, but it changes the contract, which says “exactly”: it has to be updated. The others show up with a test that compares names and values, not just the code.

**Objective 3 is “achieved”** with the nine codes and the header; `publicar` with the list of what goes out, used in both responses of `api_cargar`; and the three proposals. Other words are fine for saying that `pagos` notices `peso` and the screen does not.

## 4. The retries

**a. No.** A timeout says the response did not arrive. It may or may not have been stored. `08:10:02 cargada entrega=57` answers it later: it was already stored ten seconds before the scale gave up.

**b. A single row, of 340 grams.** At 17:40, `balanza` received a 200 with delivery 57, the morning one. At 18:05, `balanza-2` received the same: a delivery it cannot even see. Both believed they had stored theirs. **The 215 and 90 gram ones have to be recorded again,** each with a new key. The 340 one does not.

The key is made from the grower and the date, so it is the same for two different deliveries on the same day.

**c. The three changes.** On the scale:

```python
def mandar(entrega):
    clave = secrets.token_hex(16)
    anotar_pendiente(clave, entrega)
    return enviar(clave, entrega)


def enviar(clave, entrega):
    for intento in range(3):
        try:
            codigo, datos = pedir("POST", "/api/entregas", entrega, clave)
        except TimeoutError:
            print("timeout", clave, file=registro)
        else:
            if codigo in (200, 201):
                borrar_pendiente(clave)
            return codigo, datos
```

`anotar_pendiente` (write down as pending) and `borrar_pendiente` (delete it) work on a file. When it is switched on, the scale calls `enviar` with each pending one and **its own** key. It is deleted only with a 200 or a 201: with a 401, for example, the delivery was not stored.

In the table, `clave TEXT` is left without `UNIQUE` and this is added at the end:

```sql
UNIQUE (cargada_por, clave)
```

On the server:

```python
CAMPOS = ("id", "cultivo", "fecha", "gramos", "estado")


def publicar(entrega):
    return {campo: entrega[campo] for campo in CAMPOS}


@app.post("/api/entregas")
def api_cargar():
    cuenta = cuenta_del_token()
    datos = leer_entrega(cuenta)
    clave = request.headers.get("Idempotency-Key")
    try:
        numero = guardar(cuenta["id"], datos, clave)
    except sqlite3.IntegrityError:
        fila = conexion().execute(
            "SELECT id FROM entregas WHERE cargada_por = ? AND clave = ?",
            (cuenta["id"], clave),
        ).fetchone()
        entrega = buscar(fila["id"])
        for campo in ("cultivo", "fecha", "gramos"):
            if entrega[campo] != datos[campo]:
                abort(422, description="Esa clave ya se usó con otra entrega.")
        return jsonify(publicar(entrega)), 200
    return jsonify(publicar(buscar(numero))), 201
```

**d. With that version:**

| | It answers | Rows it adds |
| --- | --- | --- |
| Same key, same data | 200, with the delivery that was already there | 0 |
| Same key and account, different grams | 422 | 0 |
| Inés's second delivery, with its own key | 201 | 1 |
| `balanza-2`, with a key that `balanza` used | 201 | 1 |

**This works too:** answering 201 on the retry, if you say that the contract promises it; a `uuid4` as the key; explaining in words how it is saved on the scale; and adding the time or a weighing number to the key, **if** it is written down before sending and never repeats. **Not valid:**

- Making up a new key inside the `for`: each attempt would be another operation, and it is duplicated.
- Removing the `UNIQUE` and looking before storing. Two requests at once may both find nothing and both store.
- Answering with the old row if the grams are different. The scale believes it stored the new value.

**e. `Authorization`, with the token, should not be there.** Whoever reads it can make requests as if they were the scale. It has to stop being written, be deleted from the file and its copies and, since it has already left, **that scale's token has to be changed**. Fixing the program does not clean what is written.

**Objective 4 is “achieved”** with the “no” and the 08:10:02 line; the row that was left and the two that are missing; one key per operation, saved before sending; the constraint on account and key; the 422; the four cases; and the token changed.

## What to do next

- **<!-- con-niveles Your version's objectives--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> are “achieved”:** the challenge is complete.<!-- con-niveles  In the essential one, it is the second.--> Keep your work.
- **One is “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the specific case and follow it yourself.

> **Source:** the case and the solutions are our own. The sessions, the permissions, the API requests and the retries were run, before and after the fix, with SQLite and on a small imitation of Flask made for testing them, not on Flask. The scale's program was run against simulated responses. That a 401 has to carry `WWW-Authenticate` and that a 404 can hide that something exists, from §15.5 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). The 422 for a repeated key with different content, from “[Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key)”, on MDN. That tokens do not belong in a log, from the [OWASP sheet on logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Linked only.
