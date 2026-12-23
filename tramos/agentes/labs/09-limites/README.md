# Límites: cuándo se corta y cómo termina

El laboratorio de la clase 9 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos, los costos y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo, y el reloj es simulado.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `limites` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá los tres pasos de `atender` en `agente.py`.
3. Ajustá los números de `topes.py`.
4. `python3 correr.py CASO` arma `mesa.db` de cero y corre tu agente. Los casos son `repite`, `alterna`, `avanza`, `larga`, `espera` y `dice-listo`. Con `todos` corre los cinco primeros y muestra una tabla.
5. `python3 estado.py` muestra lo que quedó en la base.
6. `sh check.sh CARPETA` prueba tu función y tus topes. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

| Opción de `correr.py` | Qué hace |
| --- | --- |
| `--tope NOMBRE=N` | Cambia un tope en esa corrida. Se puede repetir |
| `--solo NOMBRE` | Usa solo ese tope y saca los demás |
| `--tarda S` | Segundos que tarda cada herramienta. Por defecto, 2 |
| `--demora S` | Segundo en el que E-4 queda al día. Por defecto, 45 |
| `--aviso-en S` | Segundo en el que alguien pide detener |
| `--sin-borrar` | Sigue con la base que dejó la corrida anterior |

El verificador hace 24 comprobaciones. Cada renglón empieza con `bien` o con `FALLA`, y muestra qué pasó. Usa sus propias herramientas y no toca tu `mesa.db`. De los topes mira si cumplen las condiciones de la parte 5, no si son los de la solución. No revisa tus motivos, tus predicciones ni tus mensajes.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `limites` con `cd` |
| `no such table` | Todavía no hay base en esa carpeta. Corré antes un caso, sin `--sin-borrar` |
| `invalid choice` o `No entiendo --tope` | Hay un nombre mal escrito. `python3 correr.py -h` muestra los que hay |
| `IndentationError` | Los pasos 1 y 3 van con ocho espacios al comienzo, dentro del `while`; el 2, con doce, dentro del `if` |
| `KeyError` | El nombre entre corchetes no está en ese diccionario. Los topes son `vueltas`, `iguales`, `segundos` y `costo` |
| «Tu programa seguía» | Ningún tope actuó antes de las 200 vueltas. Revisá el número en `topes.py` y que la condición termine en `return` |
| Todas las corridas se cortan en la vuelta 0 | Una comparación está al revés |

Para volver al principio, copiá de nuevo `agente.py` y `topes.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
