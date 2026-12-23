# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido, no los renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 23 de diciembre de 2026 con Python 3.12.3, Flask 3.1.3 y Chrome 158 sin ventana.

## 1. Leer e instalar

- La frase del Quickstart: «By default, a route only answers to `GET` requests». Si no se aclara nada, una ruta contesta solo `GET`. Flask le suma `HEAD` y `OPTIONS` por su cuenta.
- Sin entornos, las dos aplicaciones comparten una sola versión de cada paquete, y alguna se queda con la que no le sirve. Con un entorno cada una, no hay conflicto.
- Jinja2 completa las plantillas. Vino porque Flask lo necesita, igual que los otros cinco: Werkzeug recibe y contesta los pedidos, MarkupSafe escapa, Click arma el comando `flask`, ItsDangerous firma datos y Blinker avisa cuando pasa algo.

**Lo que esto no demuestra:** que los paquetes sean buenos. El hash dice que el archivo es el que figura en la lista. Tampoco que el entorno encierre al programa: separa paquetes, y lo que corre ahí adentro puede leer tus archivos como cualquier otro.

## 2. Un servidor en tu máquina

- La ruta dada atiende `/pegado/` y un número. Si no está, `abort(404)`.
- El PIN protege la entrada al depurador, pero la documentación avisa que no hay que confiar en él: quien pase puede ejecutar código en tu máquina.
- `GET /pegado/7` dejó una línea en el registro, con 200. Lo que llegó se armó en el `return` que suma textos.
- Con el servidor cerrado no llega ningún código: no hay quien conteste. `pedir.py` muestra un error de conexión.

## 3 y 4. Las dos rutas

`app.py`, completo:

```python
from flask import Flask, abort, render_template

from datos import ARREGLOS


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(config or {})

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=ARREGLOS)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return render_template("detalle.html", arreglo=arreglo)
        abort(404, description="Ese arreglo no está en la lista.")

    # Ruta dada, para comparar en la parte 5. Tiene un defecto a propósito.
    @app.get("/pegado/<int:numero>")
    def ver_pegado(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return "<!doctype html>\n<p>" + arreglo["titulo"] + "</p>\n"
        abort(404)

    return app
```

En `templates/lista.html` cambia solo lo que está dentro de `<tbody>`:

```html
        <tbody>
          {% for arreglo in arreglos %}
          <tr>
            <td><a href="/arreglos/{{ arreglo.id }}">{{ arreglo.titulo }}</a></td>
            <td>{{ arreglo.sector }}</td>
            <td>{{ arreglo.estado }}</td>
          </tr>
          {% endfor %}
        </tbody>
```

En `templates/detalle.html`, lo que está dentro de `<main>`:

```html
    <main>
      <h1>{{ arreglo.titulo }}</h1>
      <p>{{ arreglo.detalle }}</p>
      <dl>
        <dt>Sector</dt>
        <dd>{{ arreglo.sector }}</dd>
        <dt>Estado</dt>
        <dd>{{ arreglo.estado }}</dd>
      </dl>
      <p><a href="/arreglos">Volver a la lista</a></p>
    </main>
```

- Salen **tres** filas, una por arreglo. En el título del 12 se leen los signos `<b>`.
- Antes de escribir el detalle, cada enlace da 404, y lo contesta Flask: ninguna ruta tiene esa forma.
- `ARREGLOS[7]` pide la posición 7 de una lista de tres. Python se frena con `IndexError` y el servidor contesta 500. `ARREGLOS[1]` sería peor: devolvería un arreglo, y no el que se pidió.
- También vale escribir el enlace con `url_for`, mostrar «En curso» en vez de `en_curso` o armar un diccionario por `id`.

## 5. Seis pedidos

| Pedido | Código | Contestó | En qué se nota |
| --- | --- | --- | --- |
| `GET /arreglos` | 200 | función | Las tres filas |
| `GET /arreglo` | 404 | Flask | El texto propio de Flask: ninguna ruta tiene esa forma |
| `GET /arreglos/99` | 404 | función | Está tu `description` |
| `GET /arreglos/siete` | 404 | Flask | El mismo texto de Flask: `siete` no es un entero |
| `POST /arreglos/7` | 405 | Flask | `Allow` nombra los métodos que sí acepta |
| `GET /arreglos/12` | 200 | función | El título, con `&lt;b&gt;` |

El `POST` da 405 aunque el arreglo 7 existe: Flask no llegó a buscarlo. Tampoco lo buscaría con el 99.

**El mismo título, dos páginas:**

| | Llega en el HTML | Se ve en el navegador |
| --- | --- | --- |
| `/arreglos/12` | `Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje`: texto | Los signos `<b>` y `</b>`, y SALIDA igual que el resto del título |
| `/pegado/12` | `Cambiar el cartel <b>SALIDA</b> del garaje`: elemento | Ningún signo, y SALIDA en negrita |

La primera muestra lo que se escribió. La diferencia está en el `return` de `ver_pegado`, que suma el título al HTML: ahí el navegador recibe una etiqueta que no escribió el programa. En el detalle, el mismo dato entró por `{{ arreglo.titulo }}` y Jinja lo escapó.

**Lo que esto no demuestra:** que toda la aplicación esté a salvo. Se comprobó el título; si mañana alguien suma textos en otra ruta, hay que mirarla también.

## 6. Los turnos de la veterinaria

1. **«El turno 70 está cargado»: no alcanza.** `ver_turno` contesta 200 si lo encuentra y también si no, porque devuelve `no-esta.html` sin decir otro código. Hay que leer la página o la lista. El código refuta el motivo, no la afirmación: el turno 70 puede estar cargado igual.
2. **«Dio 404 porque el turno 7 no está»: el código la contradice.** Ninguna ruta empieza con `/turno/`, en singular. Daría 404 aunque el turno estuviera, y ninguna de las dos funciones contesta 404.
3. **«Lo atendió `ver_dia`»: se sostiene.** `martes` no es un entero, así que la primera ruta no coincide. La segunda acepta ese texto.
4. **«Llegó a `ver_turno`»: el código y el 405 la contradicen.** Las dos rutas son `@app.get`. Flask contestó sin llamar a ninguna, y en `ver_turno` no hay nada que rechace.
5. **«Llega siempre como texto»: el código la contradice.** `ver_dia` suma `dia` al HTML antes de la plantilla, y `dia` sale de la dirección. Las plantillas escapan lo que pasa por ellas; esa parte no pasa.

**Los dos cambios**, en `turnos.py`:

```python
@app.get("/turnos/<int:numero>")
def ver_turno(numero):
    for turno in TURNOS:
        if turno["numero"] == numero:
            return render_template("turno.html", turno=turno)
    abort(404, description="Ese turno no está.")


@app.get("/turnos/<dia>")
def ver_dia(dia):
    elegidos = [turno for turno in TURNOS if turno["dia"] == dia]
    return render_template("dia.html", dia=dia, turnos=elegidos)
```

En `dia.html` se agrega `<h1>Turnos del {{ dia }}</h1>`. También vale conservar `no-esta.html` si se devuelve con su código: `return render_template("no-esta.html"), 404`.

**Después:** `/turnos/martes` sigue en 200, `/turno/7` en 404 y el `POST` en 405. De `/turnos/7` y de `/turnos/70` no hay seguridad: 200 si están cargados, 404 si no. Antes daban 200 en los dos casos.

**Las comprobaciones:** para el 404, pedir un número que sepas que no está cargado y mirar el código: antes da 200; después, 404. Para el día, pedir `/turnos/<b>martes` con un programa que muestre el HTML. Antes llega `<b>`; después tiene que llegar `&lt;b&gt;`. Mirar solo la pantalla no alcanza para saber qué caracteres viajaron. El `</b>` de cierre no se puede poner en esa dirección, porque lleva una barra y la ruta no la acepta.

> **Fuente:** la frase sobre `GET` y para qué está cada paquete, de [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods) e [Installation](https://flask.palletsprojects.com/en/stable/installation/#dependencies); el PIN, de [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/). Todo de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El código y los casos son propios.
