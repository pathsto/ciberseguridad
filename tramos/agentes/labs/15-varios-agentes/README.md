# Cuándo repartir el trabajo entre varios agentes

El laboratorio de la clase 15 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las respuestas de los modelos son inventados: unos fake models, funciones que contestan siempre lo mismo, ocupan el lugar de los modelos. Prueban la coordinación, no cuánto acierta un modelo real.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `varios` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá los tres pasos de `contrato.py`. Los demás archivos no se cambian.
3. `python3 tabla.py` corre los seis casos con los tres armados. Con `misma-lectura` al final, quien revisa entiende el pedido igual que quien hizo.
4. `python3 ver.py ARMADO CASO` muestra una corrida. Los armados son `uno`, `coordina` y `revisa`; los casos, del 1 al 6.
5. `sh check.sh CARPETA` prueba tu contrato. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera el verificador:

- `problemas(encargo, mesa)` devuelve una lista: vacía si el encargo se puede entregar, o con un texto por cada cosa que está mal. No importan los textos que elijas. No cambia el encargo.
  - `tarea` y `resultado_esperado` están y no son un texto vacío; `permisos` está.
  - `datos` trae los cuatro nombres de `ORIGEN`, cada uno con un `valor` que no esté vacío y con el `origen` que dice `ORIGEN`.
  - El valor de `area` es `mesa.area_de(equipo)`. Si el equipo no existe, esa función da `None`, y el encargo tiene un problema.
- `permiso_para(encargo, permiso)` devuelve un permiso con las herramientas que pide el encargo y además permite la tarea, y con el equipo y el área de la tarea. No cambia lo que recibe.
- `PARA_REVISAR` tiene `ver_tareas` y ninguna herramienta que cambie algo.

Cada renglón empieza con `bien` o con `FALLA`. La base vive en la memoria: ningún programa deja archivos. No revisa tus predicciones, tus explicaciones ni tu decisión: esas se comparan con la solución.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `varios` con `cd` |
| `IndentationError` | Lo de adentro de una función va con cuatro espacios; lo de adentro de un `for` o un `if`, con cuatro más |
| `KeyError: 'permisos'` | Está hecho el paso 2 y falta el 1: llegó un encargo incompleto |
| `KeyError` con otro nombre, adentro de `problemas` | Usaste corchetes con un campo que puede faltar. Probá con `.get` |
| `KeyError` con el nombre de una herramienta, en `armados.py` | El nombre en `PARA_REVISAR` no es igual al de `mesa.py`, o faltan los corchetes: `["…"]` |
| `TypeError: 'NoneType' object is not subscriptable` | A `permiso_para` le falta el `return` |
| `coordina` cumple solo el 1 y el 5, y dice `No pude encargar` | `problemas` rechaza también un encargo completo. Miralo con `python3 ver.py coordina 3`: el motivo está en el renglón que dice `error` |

Para volver al principio, copiá de nuevo `contrato.py` desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
