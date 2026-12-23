# De la dirección a la función

## Una página que nadie guardó

Caso ficticio. Un club de barrio presta herramientas. Cada una tiene su página, en una dirección como `/herramientas/18`, que dice dónde se guarda. La lista cambia seguido y nadie escribe esas páginas: en el servidor no hay ningún archivo `18.html`.

Dos frases para recordar cómo se habla con un servidor. Un **pedido** (*request*) empieza con un método y una ruta: `GET /herramientas/18` quiere decir «traeme esto». La **respuesta** (*response*) trae un código, como 200 si salió bien o 404 si ahí no hay nada, y casi siempre un contenido, que en una página es HTML.

Un servidor de archivos busca el que tiene ese nombre y lo entrega. Este hace otra cosa: **corre un programa** y entrega lo que el programa arma. Lo que se escribe es una función, y la misma sirve para todas las herramientas.

## Un caso resuelto

El programa usa **Flask**, una biblioteca de Python que recibe los pedidos, busca qué función le toca a cada uno y manda la respuesta. Este es `herramientas.py`, completo:

```python
from flask import Flask, abort, render_template

HERRAMIENTAS = [
    {"numero": 31, "nombre": "Escalera de tijera", "lugar": "Depósito"},
    {"numero": 18, "nombre": "Taladro", "lugar": "Estante 2"},
]

app = Flask(__name__)


@app.get("/herramientas/<int:numero>")
def ver_herramienta(numero):
    for herramienta in HERRAMIENTAS:
        if herramienta["numero"] == numero:
            return render_template("ficha.html", herramienta=herramienta)
    abort(404, description="Esa herramienta no está en la lista.")
```

- **`app = Flask(__name__)`** crea la aplicación. `__name__` es el nombre de este archivo, y le sirve a Flask para saber en qué carpeta buscar lo demás.
- **La línea con `@`** se llama **decorador** y habla de la función que está justo debajo. Dice: «cuando llegue un `GET` a una dirección con esta forma, llamá a esta función». Esa unión entre una dirección y una función es una **ruta** (*route*).
- **`<int:numero>`** es la parte que cambia. Flask toma lo que hay en ese lugar, lo convierte en un número entero y se lo pasa a la función.
- **`return`** entrega la página. Cómo se arma, en la próxima lectura.
- **`abort(404, …)`** corta la función ahí mismo y contesta 404. `description` es el texto que acompaña.

Sigamos `GET /herramientas/18`. La forma coincide, `numero` vale 18, el bucle encuentra el taladro y vuelve su página, con 200. Con `GET /herramientas/40` la forma también coincide y la función corre igual. Pero el bucle termina sin encontrar nada, y la función contesta 404.

## Cuándo la función no corre

Antes de llamar a nadie, Flask compara el pedido con las rutas escritas. Hay dos maneras de quedar afuera:

- **Ninguna ruta tiene esa forma.** Flask contesta 404 por su cuenta. Pasa con una palabra mal escrita, y también si en el lugar del número hay algo que no es un número: para `<int:numero>`, esa dirección no coincide.
- **La forma coincide, pero el método no.** `@app.get` acepta `GET` y no acepta `POST`. Flask contesta **405** (*Method Not Allowed*) y agrega una cabecera, `Allow`, con los métodos que esa dirección sí acepta.

Entonces un 404 puede venir de dos lugares: de Flask, porque no encontró la ruta, o de tu función, porque no encontró el dato. El código es el mismo. El texto que llega ayuda a distinguirlos, si le pusiste uno propio.

## El número no es la posición

El taladro es la herramienta 18 y está segundo en la lista. `HERRAMIENTAS[18]` no lo trae: pide la posición 18, que no existe, y el programa se frena con un error. Por eso la función **busca** el que tiene ese número. El que vino en la dirección lo escribió alguien de afuera, y puede ser cualquiera.

> **Fuente:** rutas, partes variables, convertidores y métodos, adaptado de «Routing», en [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#routing), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); `abort` con `description`, de [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), con la misma licencia. Cambios: traducción, resumen y ejemplo propios. El 405 y `Allow`, de [405 Method Not Allowed](https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Status/405), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). El caso es propio, y el programa se corrió en la prueba del laboratorio.
