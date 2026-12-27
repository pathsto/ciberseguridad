# Separar lo que se lee de lo que se obedece

El laboratorio de la clase 8 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes, las visitas y los pagos son inventados. No se paga ni se manda nada. Un fake model obediente ocupa el lugar del modelo. Los textos con órdenes son inofensivos y se usan solo contra estos programas.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `armados` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py ARMADO MENSAJE` corre un armado con un mensaje. Los armados son `pegado`, `marcas`, `resumen` y `campos`; los mensajes, `M-1` a `M-7`.
3. `python3 tabla.py` corre los cuatro armados con los cinco primeros mensajes y los compara con tu `prediccion.py`.
4. `python3 seis.py` prueba tu `validador.py` con seis respuestas del lector.
5. `sh check.sh CARPETA` prueba tu `validador.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera de `aceptar`, en `validador.py`:

- **Acepta** un diccionario con `tipo` y `unidad`, y nada más, si los dos valores están en `TIPOS` y en `UNIDADES`.
- **Rechaza** todo lo demás, sin cortarse con un error.
- No importa cómo lo escribas. En lugar de `True` y `False`, vale cualquier valor que Python tome por verdadero o por falso.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya seis fallas. Usa copias propias de los demás archivos: si los cambiaste, no se entera. No prueba mayúsculas ni espacios de más, salvo un salto de línea al final del valor, y no revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `armados` con `cd` |
| `SyntaxError` o `IndentationError` | Falta algo o quedó corrido un renglón en el archivo que nombra. Comparalo con el de `inicial/` |
| `TypeError: unhashable type` | Un campo trajo una lista o un diccionario, y lo buscaste en un `set` o como clave. Buscalo en `TIPOS` o en `UNIDADES` como vienen |
| `KeyError` o `TypeError` en `aceptar` | Miraste un campo antes de saber que la respuesta es un diccionario y que lo tiene |
| Rechaza todo, también R-1 | Un camino termina sin `return`, y Python devuelve `None`, que cuenta como falso |
| `tabla.py` marca todo como distinto | `prediccion.py` todavía tiene signos de pregunta |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte validadores correctos distintos y rechace los que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
