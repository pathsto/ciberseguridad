# Registros: lo que el agente dijo y lo que pasó

El laboratorio de la clase 10 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `registros` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá los pasos 1 y 2 en `registro.py`, y los pasos 3 y 4 en `agente.py`.
3. `python3 correr.py GUION` arma de cero `mesa.db` y `registro.jsonl`, y corre tu agente. Los guiones son `completa`, `rechazada` y `se-corta`.
4. `python3 ver.py ARCHIVO` muestra un registro en renglones cortos. `python3 estado.py` muestra la base.
5. `python3 tocar.py` hace cuatro copias cambiadas del registro de `R-23`, y `python3 revisar.py ARCHIVO` busca huecos.
6. `sh check.sh CARPETA` prueba tus funciones. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera el verificador:

- `tapar(datos)` devuelve otro diccionario con los mismos nombres. El valor queda igual si el nombre está en `SE_ANOTAN`; si no, se reemplaza por un texto como `[tapado]`. No cambia el que recibe.
- `anotar(corrida, hecho, detalle)` suma uno a `corrida["paso"]` y agrega al final de `ARCHIVO` una línea de JSON con `corrida`, `paso`, `hora`, `modelo`, `prompt`, `hecho` y todo lo que trae `detalle`.
- `atender` anota una `decision` por pedido, antes de ejecutar, con `pedido`, `herramienta`, `argumentos`, `permitido` y `motivo`. Si se ejecutó, anota después un `resultado` con `pedido`, `herramienta`, `resultado` y `ms`.

Cada renglón empieza con `bien` o con `FALLA`. Trabaja en una carpeta temporal, con sus propias herramientas: no toca tu `mesa.db` ni tu registro. No revisa tus líneas de tiempo, tus predicciones ni tus explicaciones: esas se comparan con la solución.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `registros` con `cd` |
| `Decime un archivo de registro` | El archivo no existe en esa carpeta. Si es `registro.jsonl`, todavía no anotó nada: falta el paso 2 o correr `correr.py` |
| `no such table` al correr `estado.py` | Todavía no hay base en esa carpeta. Corré antes `correr.py` |
| `IndentationError` | El paso 3 va con ocho espacios al comienzo; el 4, con doce, adentro del `if` |
| `NameError` | Usaste un nombre antes de guardar algo en él |
| `KeyError: 'paso'` u otro campo, al correr `ver.py` | A la línea le falta ese campo. Revisá el diccionario del paso 2 |
| `JSONDecodeError` al correr `ver.py` | Hay un renglón que no es JSON, o dos líneas pegadas: revisá el `"\n"` del paso 2 |

Para volver al principio, copiá de nuevo `registro.py` y `agente.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución, vuelve a armar las tres corridas guardadas y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. `referencia.py` arma esas corridas. Los dos tienen respuestas: no los uses como referencia del ejercicio.
