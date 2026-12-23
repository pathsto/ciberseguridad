# Memoria: qué se guarda y quién lo puede cambiar

El laboratorio de la clase 5 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `memoria` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá los tres pasos de `memoria.py` y las seis decisiones de `decisiones.py`.
3. `python3 correr.py empezar` arma `mesa.db` de cero y corre el agente. `python3 correr.py empezar 2` lo corta después del segundo paso; también podés usar 1 o 3. `python3 correr.py seguir` lo vuelve a abrir con la base como quedó.
4. `python3 estado.py` muestra lo que quedó en la base.
5. `sh check.sh CARPETA` prueba tus dos archivos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera de `memoria.py`:

- `anotar_paso(encargo, pedido, resultado)` agrega una fila en `pasos`, con el pedido y el resultado como los deja `json.dumps`, y la deja guardada.
- `mensajes_de(encargo)` devuelve el mensaje de la persona y, por cada paso de ese encargo y en orden, uno con `"rol": "modelo"` y todos los campos del pedido, y otro con `"rol": "herramienta"`, `id` y `resultado`.
- `guardar_nota(propuesta, pertenece, origen, hoy)` agrega una fila en `notas`. De `propuesta` salen solo `tema` y `dato`. `vence` es 30 días después de `hoy`.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa su propia base, en una carpeta temporal, y no toca tu `mesa.db`. No revisa tus predicciones, tu regla escrita ni la parte 6.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `memoria` con `cd` |
| `Todavía no hay base` o `no such table` | Corré antes `python3 correr.py empezar` |
| `IndentationError` | Las líneas de los pasos van con cuatro espacios al comienzo, adentro de la función. Las que van dentro de un `for`, con ocho |
| `probably unsupported type` o `type 'dict' is not supported` | Falta `json.dumps` alrededor del pedido o del resultado |
| `'str' object is not a mapping` o `string indices must be integers` | Falta `json.loads` al leer el pedido |
| `list index out of range` en `fake_model` | La lista tiene pasos de más. Mirá `pasos` con `estado.py` y empezá de nuevo con `correr.py empezar` |
| La base no cambia y no hay ningún error | Falta `con.commit()` |
| `database is locked` | Quedó otra conexión abierta con un cambio sin guardar. Cerrá las otras ventanas de Python |

Para volver al principio, copiá de nuevo `memoria.py` y `agente.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
