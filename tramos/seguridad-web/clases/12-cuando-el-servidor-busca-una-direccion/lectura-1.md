# Quién hace el pedido

## El enlace que abrió el panel

Caso ficticio, el mismo de toda la clase. En el taller de reparaciones, Tomás pega el enlace a la ficha de un repuesto. El servidor del taller la va a buscar y se la muestra:

```python
def traer_ficha(red, enlace):
    return red.abrir(enlace)
```

`red.abrir` es un cliente HTTP común: recibe una dirección, pide la página y devuelve el texto. Con `https://fichas.repuestos.example/pantalla-6` funciona bien.

Un día alguien pega `https://127.0.0.1/panel`, y aparece el panel interno del taller, que desde afuera no se ve.

`127.0.0.1` quiere decir «esta misma máquina». Si lo escribís en **tu** navegador, es tu máquina. Pero acá el pedido no lo hace el navegador de Tomás. Lo hace **el servidor**, y entonces es la máquina del servidor.

Eso es **server-side request forgery**, o **SSRF**: alguien elige una dirección y logra que el servidor haga un pedido que esa persona no podría hacer. El servidor está en otro lugar de la red. Llega a su propia máquina y a los equipos internos.

La falla no es que el enlace esté mal escrito. La **causa** es que el destino lo elige otra persona y nadie decidió a cuáles puede ir el servidor.

Que la página no muestre la respuesta tampoco alcanza. Si un enlace tarda y otro contesta enseguida, o si dan errores distintos, ya se aprende algo de lo que hay adentro.

## Tres preguntas

1. ¿Quién escribe la dirección?
2. ¿Desde dónde sale el pedido, y qué se alcanza desde ahí?
3. ¿Se conocen de antemano los destinos?

En el taller: la escribe quien repara; sale del servidor, que alcanza el panel; y sí, se conocen. Las fichas son siempre del mismo proveedor.

## Si los destinos se conocen: una lista

Cuando la tercera respuesta es sí, se escribe la lista de lo permitido y se rechaza el resto. Así quedaría un caso parecido, el de un club que trae el pronóstico de dos servicios:

```python
from urllib.parse import urlsplit

SERVICIOS = {"clima.example", "mareas.example"}


def nombre_permitido(enlace):
    partes = urlsplit(enlace)
    return partes.scheme == "https" and partes.hostname in SERVICIOS
```

`urlsplit` separa una dirección en partes. `scheme` es el esquema, lo que va antes de `://`. `hostname` es el nombre del equipo, en minúsculas y sin el puerto.

Mirá cada decisión:

- **Se compara el nombre, no el enlace entero.** `https://otro.example/?de=clima.example` contiene «clima.example» y va a otro lado.
- **Se compara completo.** `clima.example.otro.example` empieza igual y es de otro dueño. Con `in` sobre un conjunto, el nombre tiene que ser exactamente uno de los dos.
- **Se fija el esquema.** `file:///…` no pide nada por la red: lee un archivo de la máquina del servidor.
- **La lista dice qué se puede.** No hace falta imaginar todo lo que no.

`urlsplit` separa y **no valida**: puede aceptar textos que otro programa lee de otra manera. Por eso conviene que la misma función que decide sea la que da las partes para conectarse.

A veces hay algo mejor todavía: no recibir una dirección. Si todas las fichas están en el mismo sitio, alcanza con que Tomás escriba `pantalla-6` y el servidor arme el resto. Lo que no se recibe no hay que revisarlo.

La lista contesta con qué **nombre** se puede hablar. En la próxima lectura vas a ver qué hacer cuando no se la puede escribir, y qué hay detrás de un nombre.

> **Fuente:** el caso en que los destinos se conocen, la comparación exacta del nombre, no aceptar direcciones completas y armar el pedido uno mismo, adaptados de «Case 1» en [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Qué se aprende por el tiempo y el código de la respuesta, y `file`, de [Server-side request forgery (SSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, traducción y ejemplos propios. Que `urlsplit` no valida, de «Análisis de seguridad de URL» en [urllib.parse](https://docs.python.org/es/3/library/urllib.parse.html#url-parsing-security), de Python Software Foundation, solo enlace. El caso y los programas son propios.
