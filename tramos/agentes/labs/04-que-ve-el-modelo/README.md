# Qué ve el modelo en cada vuelta

El laboratorio de la clase 4 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La conversación y las respuestas son inventadas: dos fake models ocupan el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `contexto` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá `con_resumen`, elegí `FIJOS` y escribí `con_fijos` en `contexto.py`.
3. `python3 correr.py FORMA` arma el contexto, lo controla y muestra qué pide cada fake model. Las formas son `todo`, `ultimo`, `resumen` y `fijos`. Se le puede agregar otro tope, como en `python3 correr.py fijos 60`, y `ver`, para leer los mensajes.
4. `sh check.sh CARPETA` prueba tus funciones. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera de `con_resumen(mensajes, tope, resumen, hasta)`:

- Devuelve una lista: un mensaje `{"rol": "resumen", "texto": resumen}` y después los mensajes que siguen a los primeros `hasta`, sin cambios.
- Si se pasa del tope, corta con `ValueError`. Esa parte ya está escrita.

Qué espera de `con_fijos(mensajes, tope, fijos)`:

- `fijos` son números de mensaje, contados desde 1.
- Un pedido y su resultado, que viene justo después, entran juntos o no entran.
- Entran siempre los grupos con algún fijo y el último de la conversación. Si no caben, corta con `ValueError`.
- Con el lugar que sobra, agrega grupos desde el más nuevo y para en el primero que no entra. Lo que llega justo al tope entra.
- Devuelve los mensajes en el orden de la conversación, sin repetir y sin cambiar la lista original.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Los dos últimos usan tus `FIJOS` con la conversación de la clase y un tope de 145: miran los cuatro controles y que estén las reglas. No dicen si elegiste todo lo que hacía falta. Tampoco revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file`, `No module named` o `No such file or directory` | La terminal está en otra carpeta. Entrá en `contexto` con `cd` |
| `IndentationError` | Las líneas de los pasos van con cuatro espacios al comienzo, adentro de la función |
| `Entran:` y nada más | Ese paso todavía no agrega nada a la lista |
| `No se arma ningún contexto: lo fijo no entra en el tope` | Es el paso 3. Elegiste demasiados fijos para ese tope: sacá alguno |
| `JSONDecodeError` | Al cambiar `conversacion.json` se perdió una comilla o una coma. Copialo de nuevo desde `inicial/` |

Para volver al principio, copiá de nuevo `contexto.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre las funciones publicadas en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
