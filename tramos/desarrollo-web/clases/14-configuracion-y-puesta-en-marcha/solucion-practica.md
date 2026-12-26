# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué pasa en cada caso, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Ubuntu 24.04, Python 3.12.3, Flask 3.1.3 y Waitress 3.0.2.

## 1. Leer y separar

- Flask: «only “true” and “false”, lowercase, are valid values», y «any non-empty string is considered True by Python». Solo valen `true` y `false`, en minúscula; y un texto que no está vacío vale como verdadero.
- Twelve-Factor: que el código se pueda hacer público en cualquier momento sin comprometer las credenciales.
- Waitress: sin `--host`, escucha en todas las direcciones de la máquina.
- **Cambian de una instalación a otra:** la ruta de la base, el puerto, los minutos de la sesión y `Secure`.
- **Son parte de la aplicación:** `HttpOnly`, porque ninguna instalación gana algo dejando que JavaScript lea esa cookie; el largo del título y el orden de la lista, porque son reglas para todos.
- **La dirección** se puede defender de las dos maneras. En otra aplicación sería configuración. Acá queda fija en `127.0.0.1` porque a esta le faltan defensas, y una variable permitiría abrirla sin querer.

## 2. La configuración

`Secure` es obligatoria porque nadie notaría el error: sin ella, la página se ve igual. Los minutos pueden faltar: 480 es un valor razonable y una sesión más corta o más larga no abre otra base ni ocupa otro puerto. También es defendible pedirla siempre; lo que importa es la razón. El puerto podría tener un valor por defecto, porque uno equivocado se nota enseguida; la cooperativa lo pide para que cada instancia elija el suyo.

`configuracion.py`, completo:

```python
"""La configuración: lo que cambia entre una instalación y otra."""
import sys
from pathlib import Path


def entero(entorno, nombre, maximo, si_falta=""):
    texto = entorno.get(nombre, si_falta)
    if not texto.isdecimal() or not 1 <= int(texto) <= maximo:
        sys.exit(f"{nombre} tiene que ser un entero de 1 a {maximo}.")
    return int(texto)


def leer(entorno):
    """Recibe las variables de entorno y devuelve la configuración, un diccionario."""
    obligatorias = ("ARREGLOS_DATABASE", "ARREGLOS_PUERTO", "ARREGLOS_COOKIE_SECURE")
    faltan = [nombre for nombre in obligatorias if not entorno.get(nombre)]
    if faltan:
        sys.exit("Falta " + ", ".join(faltan) + ". Mirá «Configurar» en el README.")
    if not Path(entorno["ARREGLOS_DATABASE"]).is_absolute():
        sys.exit("ARREGLOS_DATABASE tiene que ser una ruta completa.")
    if entorno["ARREGLOS_COOKIE_SECURE"] not in ("true", "false"):
        sys.exit("ARREGLOS_COOKIE_SECURE tiene que ser true o false.")
    return {
        "DATABASE": entorno["ARREGLOS_DATABASE"],
        "PUERTO": entero(entorno, "ARREGLOS_PUERTO", 65535),
        "MINUTOS_DE_SESION": entero(entorno, "ARREGLOS_MINUTOS_DE_SESION", 1440, "480"),
        "COOKIE_SECURE": entorno["ARREGLOS_COOKIE_SECURE"] == "true",
    }
```

- Si faltan varias, las nombra juntas: quien instala las pone de una vez.
- Aceptar `False` y entenderlo como falso también vale. Lo que no vale es que prenda `Secure`.

Los dos valores que nadie usaba. En `app.py`:

```python
        respuesta.set_cookie(sesiones.COOKIE, sesiones.abrir(cuentas[0]["id"]),
                             secure=app.config["COOKIE_SECURE"], httponly=True, samesite="Lax")
```

En `sesiones.py` se va `MINUTOS`, `current_app` se suma a lo que se importa de `flask`, y la línea del vencimiento queda así:

```python
    vence = ahora() + timedelta(minutes=current_app.config["MINUTOS_DE_SESION"])
```

La prueba:

```python
    def test_cookie_secure(self):
        for secure in (True, False):
            with self.subTest(secure=secure):
                respuesta = self.entrar(self.cliente(secure=secure))
                partes = respuesta.headers["Set-Cookie"].split("; ")
                self.assertEqual("Secure" in partes, secure)
```

Con `secure=False` fijo falla el caso `True`; con `secure=True` fijo falla el caso `False`. Si probaste un solo valor, una de las dos roturas pasa sin aviso.

**Lo que esto no demuestra:** qué hace cada navegador con esa cookie. El cliente de prueba lee la cabecera; no decide si la guarda. En la prueba del laboratorio, Chrome 158 entró igual con `Secure` puesto, en `http://127.0.0.1`. Que Safari no lo hace en `localhost` lo dice MDN; no lo probamos.

## 3. Servir, avisar y fallar

El final de `servir.py`:

```python
if __name__ == "__main__":
    config = leer(os.environ)
    print(f"http://127.0.0.1:{config['PUERTO']} con la base {config['DATABASE']}", flush=True)
    serve(create_app(config), host="127.0.0.1", port=config["PUERTO"])
```

La ruta de estado, con `import sqlite3` al comienzo de `app.py`:

```python
    @app.get("/estado")
    def estado():
        try:
            base.filas("SELECT id FROM arreglos LIMIT 1")
        except sqlite3.Error:
            app.logger.exception("La base no contesta")
            return "la base no contesta\n", 503
        return "en marcha\n"
```

- Con la base renombrada, `/estado` da 503 y `POST /entrar`, 500. La página del 500 dice que hubo un error interno, sin código, rutas ni consultas. En la terminal del servidor está todo: `sqlite3.OperationalError: unable to open database file`, con la línea que lo causó.
- Al volver el nombre, `/estado` da 200 sin reiniciar: se abre una conexión por pedido.
- `SELECT 1` no lee ninguna tabla. Con un archivo vacío contesta bien, y la lista falla con `no such table`.
- `escucha.py` dice `si` para `127.0.0.1` y `no` para la otra dirección. Sin `host` habría dicho `si` dos veces.

`.gitignore` suma una línea. Una regla para `arreglos.db` solo no cubriría las bases de la parte 5:

```text
*.db
```

**Lo que esto no demuestra:** que el servicio ande bien. `/estado` solo dice que esa tabla se pudo leer en ese momento.

## 4. Una carpeta limpia

El README de partida se frena en `python servir.py`. Esto fue lo que hubo que adivinar:

| Paso | Qué pasó | Qué hubo que adivinar |
| --- | --- | --- |
| `python servir.py` | `No module named 'waitress'` | Que los paquetes están en `requirements.txt` |
| `python servir.py` | `Falta ARREGLOS_DATABASE, …` | Las variables y qué acepta cada una |
| Entrar | Error 500 | Que hay que correr `crear_base.py` |
| Entrar | «no coinciden» | Con qué cuenta se entra: está en `datos.py` |

También falta lo que nadie nota porque no da error: que hay pruebas para correr y que no se publica. En el clon no estaban `.venv`, `arreglos.db` ni `__pycache__`: Git los ignora.

Un `README.md` que alcanza:

````markdown
# Los arreglos de la cooperativa

Una aplicación en Flask para ver y cargar arreglos, con los datos en SQLite. Corre en tu máquina, en `127.0.0.1`. **No está lista para publicarla en Internet**: le faltan HTTPS y una defensa completa contra CSRF.

Hacen falta Python 3.10 o posterior e Internet la primera vez. Todo se corre en esta carpeta y en la misma terminal.

## 1. Instalar

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En Windows, con PowerShell: `py -m venv .venv`, `.venv\Scripts\Activate.ps1` y el mismo `pip install`.

## 2. Configurar

| Variable | Qué es |
| --- | --- |
| `ARREGLOS_DATABASE` | Obligatoria. La ruta completa de la base |
| `ARREGLOS_PUERTO` | Obligatoria. De 1 a 65535 |
| `ARREGLOS_COOKIE_SECURE` | Obligatoria. `true` solo si hay HTTPS; si no, `false` |
| `ARREGLOS_MINUTOS_DE_SESION` | De 1 a 1440. Si falta, 480 |

```sh
export ARREGLOS_DATABASE="$PWD/arreglos.db"
export ARREGLOS_PUERTO=8141
export ARREGLOS_COOKIE_SECURE=false
```

En PowerShell se escribe `$env:ARREGLOS_PUERTO = "8141"`, y así con las demás. Valen en esta terminal: si abrís otra, hay que ponerlas de nuevo.

## 3. Crear la base

```sh
python crear_base.py
```

Si ya tiene cuentas, no cambia nada.

## 4. Probar

```sh
python -m unittest
```

Usa una base temporal, no la tuya.

## 5. Poner en marcha

```sh
python servir.py
```

Abrí la dirección que muestra y entrá con la cuenta `taller` y la contraseña `solo-para-practicar`. Son datos inventados, de `datos.py`. Se cierra con Ctrl-C. `/estado` contesta 200 si la base responde y 503 si no.
````

En la prueba del laboratorio, los comandos de este README se corrieron en un clon nuevo, sin ninguna variable puesta antes: `git status --porcelain` no mostró nada.

**Lo que esto no demuestra:** que alcance en otro sistema. Se probó en Ubuntu.

## 5. Dos instancias

- Después de cargar uno en la primera, el total es 4 en el puerto 8141 y 3 en el 8142.
- En el navegador, al volver a la primera y recargar, pide entrar de nuevo. La cookie se llama igual y el navegador no separa por puerto: la de la segunda pisó la de la primera. Ese token no está en `uno.db`, así que la primera no lo reconoce. Las bases no se mezclaron; se compartió el navegador. Con dos perfiles, o con una ventana privada para una de las dos, no pasa.
- Con `uno.db` renombrada, `/estado` da 503 en el 8141 y 200 en el 8142.

La tabla de comprobaciones:

| N.º | Observado | Por qué |
| --- | --- | --- |
| 1 | no | `leer` termina antes de crear la aplicación |
| 2 | no | `False` no es `true` ni `false`. Si tu `leer` lo entiende como falso, sí |
| 3 | si | El valor llega hasta `set_cookie` |
| 4 | 200 | La tabla se pudo leer |
| 5 | 503 | `mode=rw` no crea el archivo que falta: falla |
| 6 | 500 | La función se frenó con un error que nadie atrapó |
| 7 | no | El detalle queda en la terminal |
| 8 | no | `host="127.0.0.1"` |
| 9 | 4 | Tres de ejemplo y el nuevo |
| 10 | 3 | Es otro archivo |
| 11 | 0 | Todo lo que se creó está ignorado |

## 6. Los turnos de la huerta

1. **Falsa.** `bool("false")` es `True`: es un texto que no está vacío. La cookie sale con `Secure`, y también si la variable falta, porque el valor por defecto es el mismo texto.
2. **Cierta.** `entorno["HUERTA_PUERTO"]` se frena con `KeyError: 'HUERTA_PUERTO'`. No es un mensaje amable, pero nombra la variable.
3. **Falsa.** Usa `turnos.db`, en la carpeta desde la que se corre. `connect` lo crea si no está, y nadie avisa.
4. **Falsa.** `serve` no recibe `host`, y el valor por defecto es `0.0.0.0`: todas las direcciones.
5. **Cierta.** Las dos abren `turnos.db` de la misma carpeta. El puerto no separa los datos.
6. **Falsa.** La función no toca la base: contesta 200 aunque el archivo no esté.

**Los cambios**, que piden importar `sys`, `Path` y `sqlite3`:

```python
def leer(entorno):
    for nombre in ("HUERTA_DATABASE", "HUERTA_PUERTO", "HUERTA_COOKIE_SECURE"):
        if not entorno.get(nombre):
            sys.exit(f"Falta {nombre}.")
    if not Path(entorno["HUERTA_DATABASE"]).is_absolute():
        sys.exit("HUERTA_DATABASE tiene que ser una ruta completa.")
    if entorno["HUERTA_COOKIE_SECURE"] not in ("true", "false"):
        sys.exit("HUERTA_COOKIE_SECURE tiene que ser true o false.")
    return {
        "DATABASE": entorno["HUERTA_DATABASE"],
        "PUERTO": int(entorno["HUERTA_PUERTO"]),
        "COOKIE_SECURE": entorno["HUERTA_COOKIE_SECURE"] == "true",
    }
```

```python
if __name__ == "__main__":
    config = leer(os.environ)
    serve(create_app(config), host="127.0.0.1", port=config["PUERTO"])
```

```python
    @app.get("/estado")
    def estado():
        try:
            base.filas("SELECT id FROM turnos LIMIT 1")
        except sqlite3.Error:
            return "la base no contesta\n", 503
        return "bien\n"
```

**Primero, el `host`.** Es el único que puede dejar que otras personas de la red lleguen a la aplicación mientras corregís lo demás. También se puede empezar por la base: con dos instancias, los turnos de una ya se están guardando con los de la otra. Lo que importa es que tu razón compare qué daño sigue creciendo.

**La comprobación:** con el cliente de prueba, entrar con `HUERTA_COOKIE_SECURE` en `false` y leer `Set-Cookie`. Antes del cambio aparece `Secure`; después, no. Y repetirlo con `true`.

> **Fuente:** las frases citadas en inglés, de [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El código y los casos son propios.
