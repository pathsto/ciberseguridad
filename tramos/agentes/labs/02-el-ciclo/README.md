# El ciclo: el modelo pide, el programa hace

El laboratorio de la clase 2 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `ciclo` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá los cuatro pasos de `atender` en `agente.py`.
3. `python3 correr.py GUION` arma `mesa.db` de cero y corre tu agente. Los guiones son `tres-vueltas`, `dice-que-si`, `otra-herramienta` y `propio`, que escribís vos.
4. `python3 estado.py` muestra lo que quedó en la base.
5. `sh check.sh CARPETA` prueba tu función. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera de `atender(modelo, pedido, herramientas, funciones)`:

- Llama a `modelo(mensajes, herramientas)` con todos los mensajes anteriores.
- Agrega cada respuesta del modelo con `"rol": "modelo"` y todos sus campos.
- Si el `tipo` es `respuesta`, devuelve la lista.
- Si es `herramienta`, ejecuta la función y agrega `"rol": "herramienta"`, el `id` del pedido y `resultado`. Si el nombre no está en `funciones`, `resultado` es un diccionario con la clave `error`.
- Corta si el modelo no cierra nunca.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa sus propias herramientas y no toca tu `mesa.db`. No revisa tu guion `propio`, tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `ciclo` con `cd` |
| `no such table` al correr `estado.py` | Todavía no hay base en esa carpeta. Corré antes `correr.py` |
| `IndentationError` | Las líneas de los pasos van con ocho espacios al comienzo, dentro del `for` |
| `NameError` | Usaste un nombre antes de guardar algo en él. Por ejemplo, falta `nombre = respuesta["nombre"]` |
| `KeyError` | El nombre entre corchetes no está en ese diccionario. Comparalo con el guion |
| `TypeError` con `unexpected keyword argument` | En tu guion, los argumentos no se llaman como en `HERRAMIENTAS` |
| Al correr un guion, no termina | Apretá Ctrl y C, y revisá si cambiaste el `for` |

Para volver al principio, copiá de nuevo `agente.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
