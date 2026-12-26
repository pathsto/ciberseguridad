# Una carpeta limpia y una lista

## «En mi máquina anda»

En tu carpeta hay cosas que el código no trae: el entorno virtual con sus paquetes, la base, las variables de tu terminal. Tu aplicación anda **con todo eso**. Quien la reciba tiene solo lo que guardaste en Git.

Para verlo con sus ojos, se **clona**. `git clone origen destino` crea en `destino` una copia del repositorio, con sus commits. No van los archivos que Git ignora ni los que nunca guardaste. Tampoco van los cambios sin commit.

Después se abre una **terminal nueva** y se hace solo lo que dice el README, al pie de la letra. La terminal importa: en la de siempre siguen puestas tus variables, y un README que se olvidó de nombrarlas parecería completo. Cada vez que hay que adivinar algo, falta un renglón. Se corrige en el repositorio de origen, no en el clon, y se empieza con otro clon.

## Un servidor para dejar andando

`flask run` levanta el servidor de desarrollo, que la documentación de Flask pide no usar en producción, es decir, para dar servicio de verdad. **Waitress** es un servidor hecho para eso, escrito en Python, y anda en Windows, macOS y Linux. Que sea apto para producción no vuelve apta a la aplicación: a la de la práctica le faltan, entre otras cosas, HTTPS y una defensa completa contra pedidos hechos desde otros sitios (CSRF).

```python
from waitress import serve

serve(app, host="127.0.0.1", port=8050)
```

`host` dice por qué dirección de la máquina escucha. Con `127.0.0.1`, solo contesta a programas de esa misma máquina. Y si no lo escribís, el valor por defecto es `0.0.0.0`: **todas** las direcciones, también la que usa el resto de la red. Es un valor por defecto que no avisa: en tu navegador se ve igual.

## Preguntarle si está bien

Una **ruta de estado** contesta si el servicio puede trabajar. La puede consultar una persona o un programa que vigila. Si siempre dice que sí, solo prueba que el servidor atiende.

Para saber de la base hay que usarla, y **cómo** se usa importa. En SQLite, `SELECT 1` no lee ninguna tabla: contesta bien aunque el archivo esté vacío. Leer una fila de una tabla que la aplicación necesita dice más. Si falla, se responde **503**, *Service Unavailable*: el servidor atiende y ahora no puede cumplir.

El motivo no va en la respuesta. La página de error le dice a quien visita que algo falló; la ruta del archivo, la consulta y la línea del programa quedan en la terminal del servidor.

## Dos instancias

Una **instancia** es una copia del programa andando con su configuración. El mismo código puede tener dos a la vez, cada una con su base y su puerto. ¿Cómo se muestra que no se mezclan? Se cambia algo en una y se mira la otra.

En el navegador hay una sorpresa. Las cookies se guardan por nombre de máquina, **sin distinguir el puerto**. Si dos instancias en `127.0.0.1` usan una cookie con el mismo nombre, entrar en la segunda pisa la de la primera. Las bases siguen separadas; lo que se comparte es el navegador.

## Para decidir sin ayuda

Caso ficticio: una cooperadora escolar lleva las rifas en una aplicación como esta. Decidí qué pasa en cada situación y qué mirarías para comprobarlo. La lectura no lo resuelve.

- El README dice «instalá y corré `servir.py`». Quien lo escribió lo probó en un clon nuevo, en la terminal donde trabaja siempre, y anduvo a la primera.
- `/estado` contesta 200. La página de las rifas da un error 500.
- Dos instancias tienen puertos distintos. Se carga una rifa en una y aparece en la otra.

## Para llevarte

- El código es el mismo en todos lados; lo que cambia entra desde afuera y se lee en un solo lugar.
- Si falta un dato que nadie va a notar, el programa no arranca y dice cuál.
- Leer un valor no es usarlo: se comprueba el efecto, con los dos valores.
- Un README está probado cuando alcanza en un clon nuevo, con una terminal nueva.

> **Fuente:** Waitress y `host`, de [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), y de [Arguments to waitress.serve](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html), de Pylons Project, que solo se enlaza. El 503, de [503 Service Unavailable](https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Status/503), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: traducción, resumen y ejemplos propios. Que las cookies no se separan por puerto, del [§8.5 del RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-8.5), y `git clone`, de su [manual](https://git-scm.com/docs/git-clone); los dos solo se enlazan. Lo de `SELECT 1` se comprobó en la prueba del laboratorio.
