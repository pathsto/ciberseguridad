# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 23 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1.

## 1. Leer y preparar

- MDN: las cookies que mantienen una sesión del lado del servidor no necesitan estar disponibles para JavaScript, por eso llevan `HttpOnly`.
- OWASP, contra qué no protege guardar el hash: «It does not protect against stolen cookies, modification of session records, or compromise of the application». Las cookies robadas, los cambios en la tabla y una aplicación tomada quedan afuera.
- Dónde se anula: «the web application must invalidate the session at least on server side».
- Cuando la cuenta no existe, `comprobar` compara contra `DE_NADIE`, el hash de una contraseña que nadie conoce. El resultado no se usa: sirve para hacer el mismo trabajo y tardar parecido.

## 2. Dos cuentas

`crear_cuenta`, en `cuentas.py`:

```python
@click.command("crear-cuenta")
@click.argument("usuario")
@click.argument("nombre")
@click.option("--rol", type=click.Choice(["vive", "mantenimiento"]), default="vive")
def crear_cuenta(usuario, nombre, rol):
    clave = click.prompt("Contraseña", hide_input=True, confirmation_prompt=True)
    try:
        with conexion() as con:
            con.execute(
                "INSERT INTO personas (usuario, nombre, rol, hash_clave) VALUES (?, ?, ?, ?)",
                (usuario, nombre, rol, generate_password_hash(clave)),
            )
    except sqlite3.IntegrityError:
        raise click.ClickException(f"La cuenta {usuario} ya existe. No se cambió nada.")
    click.echo(f"Lista la cuenta {usuario}.")
```

- La terminal guarda un historial de comandos. Una contraseña escrita ahí queda en un archivo, a la vista de quien lo abra.
- El método es `scrypt`, con sus tres números. Están adelante para que la comprobación sepa cómo rehacer la cuenta.
- La cuenta `cuaderno` no tiene hash: está para que los arreglos del cuaderno tengan a quién apuntar. Quien intente entrar con ella recibe el mismo 422 que cualquiera.
- También vale dejar que el segundo `INSERT` falle con su error, o preguntar antes si la cuenta está. Lo que no cumple es reemplazar la fila: dejaría a la persona sin poder entrar.

**Lo que esto no demuestra:** que la contraseña sea buena. El comando acepta cualquiera que no esté vacía.

## 3 y 4. Entrar, preguntar y salir

De `sesiones.py`, las tres funciones:

```python
def abrir(persona_id, minutos):
    token = secrets.token_urlsafe()
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
            (hash_de(token), persona_id, momento(minutos)),
        )
    return token


def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT p.id, p.usuario, p.nombre, p.rol"
        " FROM sesiones AS s JOIN personas AS p ON p.id = s.persona_id"
        " WHERE s.hash_token = ? AND s.vence_en > ?",
        (hash_de(token), momento()),
    ).fetchone()


def cerrar(token):
    if token is None:
        return
    with conexion() as con:
        con.execute("DELETE FROM sesiones WHERE hash_token = ?", (hash_de(token),))
```

`app.py`, completo:

```python
import os

from flask import Flask, abort, redirect, render_template, request

import base
import cuentas
import sesiones

AVISO = "La cuenta o la contraseña no coinciden."


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config["MINUTOS_DE_SESION"] = 480
    app.config.update(config or {})
    base.registrar(app)
    cuentas.registrar(app)

    @app.get("/arreglos")
    def ver_lista():
        persona = sesiones.quien(request.cookies.get("sesion"))
        if persona is None:
            return redirect("/entrar", 303)
        filas = base.conexion().execute(
            "SELECT id, titulo, estado FROM arreglos ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=filas, persona=persona)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        persona = sesiones.quien(request.cookies.get("sesion"))
        if persona is None:
            return redirect("/entrar", 303)
        fila = base.conexion().execute(
            "SELECT titulo, detalle, sector, estado, creado_en FROM arreglos WHERE id = ?",
            (numero,),
        ).fetchone()
        if fila is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=fila, persona=persona)

    @app.get("/entrar")
    def ver_entrada():
        return render_template("entrar.html")

    @app.post("/entrar")
    def entrar():
        persona = cuentas.comprobar(request.form.get("usuario", ""), request.form.get("clave", ""))
        if persona is None:
            return render_template("entrar.html", error=AVISO), 422
        token = sesiones.abrir(persona["id"], app.config["MINUTOS_DE_SESION"])
        respuesta = redirect("/arreglos", 303)
        respuesta.set_cookie("sesion", token, httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        sesiones.cerrar(request.cookies.get("sesion"))
        respuesta = redirect("/entrar", 303)
        respuesta.delete_cookie("sesion")
        return respuesta

    return app
```

- Las dos respuestas a un intento que no coincide son iguales: el mismo código, el mismo texto y ninguna cookie.
- El token no está en la base. Está su SHA-256, de 64 letras y números. Entrar dos veces da dos tokens y deja dos filas: son dos sesiones de la misma persona.
- En `/arreglos/<id>` se pregunta quién es **antes** de buscar el arreglo. Al revés, alguien sin sesión sabría qué números existen por la diferencia entre el 404 y el 303.
- La sesión dura 480 minutos, ocho horas. Es una elección: la hoja de OWASP da entre 4 y 8 horas como ejemplo para quien usa la aplicación durante su jornada.
- También vale contar el vencimiento en Python, o ponerle a la cookie un `max_age`. Lo que no alcanza es ponerlo solo en la cookie.
- En la consola, `document.cookie` no muestra `sesion`. En Chrome, probado en el CI, devolvió un texto vacío.
- Al tocar «Atrás», el navegador puede mostrar la página que tenía guardada, sin hacer ningún pedido; en Chrome, probado en el CI, pasó eso. La sesión está cerrada igual: al recargar, el servidor manda a `/entrar`. Para que no quede guardada se usa la cabecera `Cache-Control: no-store`, que esta clase no agrega.

| Caso | Observado | Por qué |
| --- | --- | --- |
| 1. Sin cookie | 303 | `quien` recibe `None` |
| 2. Otra contraseña | 422 | El hash no coincide |
| 3. La cuenta no existe | 422 | Se compara contra el hash de nadie |
| 4. Filas después de 2 y 3 | 0 | `abrir` corre recién cuando coincide |
| 5. El token recién entregado | 200 | Hay una fila con su hash, y no venció |
| 6. Una letra cambiada | 303 | El hash es otro, y no hay fila |
| 7. Después de salir | 303 | La fila ya no está |
| 8. Vencida | 303 | La fila está, pero su hora ya pasó |
| 9. `GET /salir` | 405 | La ruta acepta solo POST, y no cierra nada |

**Lo que esto no demuestra:** quién puede ver qué. Hoy toda persona que entra ve todos los arreglos. Saber quién pide es una cosa, y decidir si puede, otra.

## 5. La prueba que tiene que fallar

Las tres pruebas, dentro de la clase `Sesiones`:

```python
    def test_salir(self):
        token = self.token()
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 200)
        self.pedir("POST", "/salir", token)
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 303)

    def test_vencida(self):
        token = self.token()
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 200)
        self.cambiar_base("UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 303)

    def test_mismo_mensaje(self):
        otra_clave = self.entrar(clave="no es la frase")
        otra_cuenta = self.entrar(usuario="nadie", clave="no es la frase")
        self.assertEqual(otra_clave.status_code, 422)
        self.assertEqual(otra_cuenta.status_code, 422)
        self.assertEqual(otra_clave.text, otra_cuenta.text)
```

- **`use_cookies=False`** hace que el cliente no se porte como un navegador. Con las cookies prendidas, al salir borraría la suya, y el último pedido iría sin token: la prueba pasaría aunque la fila siguiera ahí.
- Con `pass` en lugar del `DELETE`, la salida que importa es esta. El 200 dice que el token volvió a entrar:

  ```text
  AssertionError: 200 != 303
  ```

- El primer `assertEqual` de `test_salir` y de `test_vencida` también hace falta. Sin él, una aplicación que rechaza todo pasaría las dos.

Un `pendientes.txt` posible:

- **HTTPS y `Secure`.** Sin eso, quien esté en el camino entre el navegador y el servidor puede leer la contraseña y la cookie.
- **Una defensa completa contra CSRF.** `SameSite=Lax` frena los formularios con POST de otro sitio en los navegadores que lo respetan, pero no reemplaza a un token en cada formulario.
- Otras que valen: no hay límite de intentos; cambiar la contraseña no existe, y no cortaría las otras sesiones; las filas vencidas se acumulan; el costo de scrypt que trae Werkzeug por defecto es menor que el mínimo que recomienda OWASP; la página puede quedar guardada en el navegador.

## 6. Las herramientas de la huerta

1. **Falsa.** `quien` no mira `vence_en`: la columna se guarda y nadie la lee. El `max_age` le pide al navegador que borre la cookie, pero un pedido hecho a las nueve horas por un programa que guardó el token entra.
2. **Cierta.** `salir` borra todas las filas de esa socia, y entre ellas está la de ese token. `quien` ya no la encuentra.
3. **Falsa.** El `INSERT` guarda `token` tal cual. El hash está en las contraseñas. Quien tenga la copia pone ese valor en la cookie y entra mientras la fila siga en la base de la huerta.
4. **Cierta.** El `DELETE` filtra por `socia_id`, no por el token.
5. **Cierta.** Es lo que pide `httponly=True`.
6. **Falsa.** Ese cliente guarda las cookies y borra `huerta` cuando `delete_cookie` se lo pide. El último pedido va sin token y da 303 con el `DELETE` o con `pass`.

**Los cambios.** Guardar el hash y mirar el vencimiento:

```python
    with conexion() as con:
        con.execute(
            "INSERT INTO sesiones (hash_token, socia_id, vence_en) VALUES (?, ?, ?)",
            (hash_de(token), socia["id"], momento(480)),
        )
```

```python
def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT s.id, s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.hash_token = ? AND x.vence_en > ?",
        (hash_de(token), momento()),
    ).fetchone()
```

La columna pasa a llamarse `hash_token`. Las filas viejas tienen tokens sin hash y se borran: cada socia vuelve a entrar una vez. En la prueba, un cliente con `use_cookies=False` que mande el mismo token antes y después de salir.

**Primero.** Hay dos respuestas que se pueden defender. El vencimiento primero, porque hoy una sesión olvidada sirve para siempre, y es una línea. O el hash primero, si hay copias de la base en más manos que la aplicación. Lo que no conviene es empezar por la prueba y dejar las dos fallas abiertas: la prueba avisa, no corrige.

**La frase 4 es una decisión**, y el código la cumple. En tu práctica la cooperativa pidió lo contrario. OWASP admite las dos: cortar la sesión que sale es lo mínimo, y cortar también las otras es una regla más amplia. La pregunta para la huerta: «Si salís en la computadora de la huerta, ¿querés que se cierre también tu teléfono?». Si marcaste que era una falla, fijate qué regla del caso no cumple.

> **Fuente:** las frases citadas, de «Server-Side Session Token Storage» y «Logout Button», en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); las horas de ejemplo, de «Session Expiration», y `no-store`, de «Web Content Caching and Clear-Site-Data», en la misma hoja. El mínimo para scrypt, de [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). El código y los casos son propios.
