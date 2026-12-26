# Lo que cambia y lo que no

## El mismo programa en dos lugares

Caso ficticio. Un club de astronomía presta telescopios con una aplicación chica. Anda bien en la computadora de quien la escribió. La copian a la computadora de la sede y no anda: el programa busca la base en `/home/ines/telescopios.db`, una carpeta que ahí no existe. Alguien edita esa línea en la sede. Desde ese día hay dos programas distintos, y copiar la próxima mejora puede borrar ese cambio.

El problema no es la ruta. Es que la ruta está **en el código**, y el código tendría que ser el mismo en todos lados.

La **configuración** es lo que puede cambiar de una instalación a otra sin que sea otro programa. Para separarla sirve una pregunta: si mañana lo instalo en otra computadora, ¿esto cambia? La ruta de la base, sí. El largo máximo de un título, no: es una regla de la aplicación, y si cambia, cambia para todos.

## Variables de entorno

Un lugar habitual para la configuración son las **variables de entorno** (*environment variables*): pares de nombre y valor que cada programa recibe al arrancar, de parte de quien lo arrancó. En Linux y macOS se ponen así, en la terminal:

```sh
export CLUB_DATABASE=/srv/club/telescopios.db
```

En PowerShell, la terminal habitual de Windows:

```powershell
$env:CLUB_DATABASE = "C:\club\telescopios.db"
```

Hay tres cosas que conviene saber antes de usarlas:

- **Valen en esa terminal** y en los programas que arranques desde ella. Si abrís otra, no están.
- **El programa las recibe al arrancar.** Si cambiás una, hay que cerrarlo y volver a levantarlo.
- **Siempre son texto.** `15` llega como `"15"`, y `false`, como `"false"`.

En Python están en `os.environ`, que se usa como un diccionario.

## Leerlas en un solo lugar

El club deja la lectura en una función:

```python
import sys


def leer(entorno):
    if not entorno.get("CLUB_DATABASE"):
        sys.exit("Falta CLUB_DATABASE: la ruta de la base.")
    dias = entorno.get("CLUB_DIAS_DE_PRESTAMO", "15")
    if not dias.isdecimal() or int(dias) == 0:
        sys.exit("CLUB_DIAS_DE_PRESTAMO tiene que ser un entero mayor que cero.")
    return {"DATABASE": entorno["CLUB_DATABASE"], "DIAS_DE_PRESTAMO": int(dias)}
```

- **`leer(entorno)`** recibe las variables en lugar de ir a buscarlas. Quien arranca el programa le pasa `os.environ`; una prueba le puede pasar un diccionario cualquiera.
- **`entorno.get("CLUB_DATABASE")`** devuelve `None` si la variable no está. El `not` también frena un valor vacío.
- **`sys.exit("…")`** termina el programa, muestra ese texto y avisa a la terminal que algo salió mal. Pasa **antes** de atender a nadie.
- **`CLUB_DIAS_DE_PRESTAMO`** es optativa: si falta, vale 15. **`CLUB_DATABASE`** es obligatoria. La lectura que sigue explica cómo elegir.
- **`isdecimal()`** es verdadero si el texto tiene solo cifras. Recién entonces se convierte con `int`.
- Los avisos dicen **qué variable es**, no el valor que llegó. Entre las variables puede haber una contraseña, y lo que se muestra en la terminal suele terminar guardado.

El resto del programa usa el diccionario y no vuelve a mirar el entorno.

## El texto que parece un «no»

Flask, la biblioteca de Python con la que se atienden los pedidos, trae una función que lee todas las variables que empiezan igual: `app.config.from_prefixed_env()`. Intenta convertir cada valor como si fuera JSON, un formato de datos. `15` pasa a ser un número y `false`, el valor falso. Pero `False`, con mayúscula, no es JSON: queda como texto.

Y un texto que no está vacío, para Python, vale como verdadero. ¿Qué hace entonces `if app.config["AVISOS"]` cuando alguien escribió `False` para apagarlos? No hay error ni aviso. Lo mismo pasa con `bool("false")`, escrito a mano. Un «no» que se lee como «sí» es peor que un error, porque nadie lo busca.

> **Fuente:** qué es la configuración y por qué va en el entorno, de [Configuración](https://12factor.net/es/config), en The Twelve-Factor App, de Adam Wiggins y colaboradores, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Lo que hace `from_prefixed_env`, de «Configuring from Environment Variables», en [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. `os.environ`, de la [documentación de Python](https://docs.python.org/es/3/library/os.html#os.environ), que solo se enlaza. El caso es propio, y el código se corrió en la prueba del laboratorio.
