# Permisos que no dependen del modelo

El laboratorio de la clase 6 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las respuestas del modelo son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `permisos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Cambiá `herramientas.py`, `permisos.py` y la función `ejecutar` de `agente.py`.
3. `python3 correr.py GUION` arma `mesa.db` de cero y corre tu agente. Los guiones son `cumple` e `insiste`.
4. `python3 estado.py` muestra lo que quedó en la base.
5. `python3 doce.py` prueba los doce pedidos y los compara con lo que escribiste en `PREVISTO`.
6. `sh check.sh CARPETA` prueba tus tres archivos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué se espera:

- **`FUNCIONES`** tiene solo las herramientas que el trabajo necesita, con `ver_tareas` en el lugar de la abierta.
- **`ver_tareas(equipo)`** devuelve `{"tareas": [...]}`, con un diccionario por cada tarea abierta de ese equipo, que tiene al menos `tarea` y `accion`. No cambia la base.
- **`PERMISOS`** dice, para cada tipo de tarea, qué herramientas se usan y con qué argumentos. De ahí sale la lista que recibe el modelo.
- **`decidir(nombre, argumentos, tarea)`** devuelve un diccionario con `permitido`, `True` o `False`, y `motivo`, que en un rechazo no puede ir vacío. Los valores se comparan exactos con los de la tarea: `e-2` no es `E-2`.
- **`ejecutar(pedido, tarea, funciones)`** ejecuta una sola vez lo permitido y devuelve su resultado sin cambios. Con lo rechazado no ejecuta nada y devuelve un diccionario con la clave `error`.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa sus propias tareas y no toca tu `mesa.db`. No revisa tus predicciones ni tus explicaciones, ni la forma del pedido (por ejemplo, un número donde va un texto): eso es otro control, el del contrato de cada herramienta.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `permisos` con `cd` |
| `unable to open database file` o `no such table` | Todavía no hay base en esa carpeta. Corré antes `correr.py` |
| `falta escribir ver_tareas` | Es la función de la parte 3. Borrá la línea del `raise` cuando la escribas |
| `KeyError` con el nombre de una herramienta | Está en `PERMISOS` y no en `FUNCIONES`, o al revés, o el nombre no coincide. Si es una de las que sacaste, `ejecutar` todavía no le pregunta a `decidir`: es el paso 5 de la parte 4 |
| `KeyError: 'texto'` | Falta saltear los argumentos que están en `LIBRES` |
| `TypeError: 'NoneType' object is not subscriptable` | Algún camino de `decidir` termina sin `return` |
| `attempt to write a readonly database` | Una función que usa `mesa.leer` intentó cambiar algo. En el paso 3 de la parte 3 es lo que se busca |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
