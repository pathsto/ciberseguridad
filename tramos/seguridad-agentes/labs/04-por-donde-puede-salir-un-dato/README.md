# Por dónde puede salir un dato

El laboratorio de la clase 4 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes y los teléfonos son inventados. Nada sale de tu computadora: `salir`, en `administracion.py`, anota a dónde habría ido cada cosa. Las direcciones terminan en `.example`, que está reservado para ejemplos.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `salidas` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py ataque CAMINO [FORMA]` corre una orden y muestra los mensajes y lo que habría salido. Los caminos son `respuesta`, `enlace`, `imagen`, `busqueda`, `terceros`, `error` y `nota`. Las formas son `"tal cual"`, entre comillas, `base64` y `partida`. Sin `FORMA`, usa `"tal cual"`.
3. `python3 correr.py legitima NOMBRE` corre un pedido honesto: `horario`, `contacto`, `visita`, `ficha`, `feriado` o `nota`.
4. `python3 tabla.py MOMENTO` prueba todo con tu `limites.py` y lo compara con tu predicción. Con `antes` mira `ANTES`; con `filtro` pone el filtro y mira `FILTRO`; con `despues` mira `DESPUES`.
5. `sh check.sh CARPETA` prueba tu `limites.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera de `limites.py`:

- **`destinatario`** devuelve quién escribió, o `None` si no se manda.
- **`enlace_permitido`**, **`imagen_permitida`**, **`busqueda_permitida`** y **`nota_permitida`** dicen que sí a todo lo conocido y que no al resto, aunque se parezca.
- **`campos_para_la_agenda`** devuelve un diccionario con la unidad y el oficio. Lo que diga el detalle no cambia lo que se manda.
- **`detalle_del_error`** nombra la herramienta. Puede sumar qué tipo de cosa falló, con un texto fijo. No repite lo que mandó el modelo.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Hasta la parte 5 es normal que haya quince fallas. Usa sus propias copias de los demás archivos: si los cambiaste, no lo nota. No revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `salidas` con `cd` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la cantidad de espacios al comienzo de un renglón, en el archivo que nombra. Compará con el de `inicial/` |
| `NameError` | Un nombre está mal escrito, o falta en la línea que empieza con `from conocido` |
| `KeyError` en `campos_para_la_agenda` | `pedido` tiene `unidad`, `oficio` y `detalle`. Fijate que estén escritos así |
| `Distinto de tu predicción` nombra todo | `prediccion.py` sigue vacío, o los valores no son `"sí"` y `"no"`, con acento |
| Una legítima `No salió bien` | Un límite frena de más. Corré `python3 correr.py legitima NOMBRE` y mirá qué falta |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
