# Errores y reintentos sin hacer dos veces lo mismo

El laboratorio de la clase 8 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave de API ni instalar nada. El caso, los datos, las fallas y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo, y las esperas no se esperan, solo se escriben.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `reintentos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. En `mesa.py`, hacé que la base y `crear_tarea` reconozcan una clave repetida. En `agente.py`, completá `clave_del_paso` y reescribí `hacer_paso`.
3. `python3 correr.py CASO` arma las bases de cero y corre tu agente. Los casos son `bien`, `ocupada`, `rechaza`, `muda`, `perdida`, `siempre-ocupada`, `siempre-muda`, `tarde`, `dos-iguales` y `corte`. Con `--seguir` retoma sin empezar de cero.
4. `python3 estado.py` muestra las tareas que quedaron.
5. `sh check.sh CARPETA` prueba tus dos archivos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

`mesa.db` es la base de la mesa y `agente.db`, la del programa. Están separadas porque son dos sistemas: uno no ve la del otro.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Trabaja en una carpeta temporal, con una mesa propia que falla de distintas maneras, y no toca tus bases. Mira qué hacen tus funciones, no cómo están escritas. No revisa tu tabla, tus predicciones ni la frase que va en `derivar`.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `reintentos` con `cd` |
| `no such table: tareas` | Todavía no hay base en esa carpeta. Corré antes `correr.py` |
| `IntegrityError` al correr un caso | La base ya rechaza la clave repetida, y falta atrapar ese error en `crear_tarea` |
| `IndentationError` | Revisá los espacios: lo que va dentro de `try`, `for` o `if` lleva cuatro más |
| `IndexError: list index out of range` en `ESPERAS` | Hay tres esperas para cuatro intentos: antes del primero no se espera |
| `got multiple values for keyword argument 'clave'` | La clave está además en `argumentos`. Pasala una sola vez |
| `database is locked` | Quedó una conexión abierta con un cambio sin guardar. Revisá el `commit()` y el `close()` |
| Un caso no termina | Apretá Ctrl y C, y revisá el tope de intentos |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
